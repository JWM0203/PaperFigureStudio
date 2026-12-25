"""Analytic spherical sections, cut edges and exploded views for the shell recipe."""

from pathlib import Path

import numpy as np
from art import save_json
from gpu import probe, runtime


def geometry(c):
    """Return true radii, shell opening axis and offsets. Offsets are diagram choices."""
    r = np.array(c["radii"], dtype=float)
    if r.shape != (5,) or not np.all(np.diff(np.r_[0.0, r]) > 0) or not np.isfinite(r).all():
        raise ValueError("Supply five positive, strictly increasing radii.")
    a = np.asarray(c["axis"], dtype=float)
    if a.shape != (3,) or not np.isfinite(a).all() or np.linalg.norm(a) < 1e-6:
        raise ValueError("Nonzero opening axis required.")
    axis = a / np.linalg.norm(a)
    d = np.asarray(c.get("offsets", [0.0, 0.0]), dtype=float)
    if d.shape != (2,) or not np.isfinite(d).all() or min(d) < 0:
        raise ValueError("Use two nonnegative display offsets, from outer to inner.")
    centers = np.array([0.0, d[0], d.sum()])[:, None] * axis
    return r, axis, centers


def hemisphere(center, axis, inner, outer, steps=216):
    """Revolve a half-annulus with a small quarter-round on both cut edges."""
    u = np.cross(axis, [0, 0, 1] if abs(axis[2]) < 0.90 else [0, 1, 0])
    u /= np.linalg.norm(u)
    v = np.cross(axis, u)
    theta = np.linspace(0, np.pi * 2, steps, endpoint=False)
    radial = np.cos(theta)[:, None] * u + np.sin(theta)[:, None] * v
    bevel = min((outer - inner) * 0.09, inner * 0.035)
    # profile = (radial distance, axial position, normal in the same basis)
    arc = np.linspace(np.pi, np.pi / 2, steps // 4 + 1)
    wall = [(outer * np.sin(a), outer * np.cos(a) - bevel, np.sin(a), np.cos(a)) for a in arc]
    for a in np.linspace(0, np.pi / 2, 7)[1:]:
        wall.append((outer - bevel + bevel * np.cos(a), bevel * (np.sin(a) - 1), np.cos(a), np.sin(a)))
    for a in np.linspace(np.pi / 2, np.pi, 7):
        wall.append((inner + bevel + bevel * np.cos(a), bevel * (np.sin(a) - 1), np.cos(a), np.sin(a)))
    wall += [(inner * np.sin(a), inner * np.cos(a) - bevel, -np.sin(a), -np.cos(a)) for a in arc[-2::-1]]
    # Center both spherical walls on the same origin. The exposed face is at +bevel.
    vertices = np.vstack([center + x * radial + (y + bevel) * axis for x, y, nx, ny in wall])
    normals = np.vstack([nx * radial + ny * axis for x, y, nx, ny in wall])
    i, j = np.indices((len(wall) - 1, steps))
    a = (i * steps + j).ravel()
    b = (i * steps + (j + 1) % steps).ravel()
    faces = np.r_[np.c_[a, b, a + steps], np.c_[b, b + steps, a + steps]]
    p, q, r = vertices[faces].transpose(1, 0, 2)
    cross = np.cross(q - p, r - p)
    flip = np.sum(cross * normals[faces[:, 0]], axis=1) < 0
    faces[flip] = faces[flip, ::-1]
    return vertices, faces[np.sum(cross**2, axis=1) > 1e-24], normals


def start(folder):
    import physical as ph

    evidence = probe(folder)
    mi, dr = runtime()
    ph.mi, ph.dr, ph.T = mi, dr, mi.ScalarTransform4f
    return mi, dr, evidence


def draw(c, runtime_info, target, draft=False, quality=None):
    import physical as ph

    mi, dr, gate = runtime_info
    t = mi.ScalarTransform4f
    r, axis, pos = geometry(c)
    center = np.asarray(c.get("target", [0, 0, 0]), dtype=float)
    width, height, spp = quality or c["draft" if draft else "final"]
    fw = float(c["field_width"])
    if center.shape != (3,) or not np.isfinite(center).all():
        raise ValueError("Supply three finite target coordinates.")
    if min(width, height) < 64 or spp < 1 or not np.isfinite(fw) or fw <= 0:
        raise ValueError("Invalid film or quality settings.")
    steps = c.get("steps", 216)
    if type(steps) is not int or not 16 <= steps <= 512:
        raise ValueError("Supply 16 to 512 azimuthal steps.")
    scene = {
        "type": "scene",
        "integrator": {"type": "path", "max_depth": 8, "rr_depth": 4, "hide_emitters": True},
        "sky": {"type": "constant", "radiance": ph.rgb(c["env"])},
        "sensor": {
            "type": "orthographic",
            "to_world": t().look_at(
                origin=(center + [0, -10 * r[4], 0]).tolist(), target=center.tolist(), up=[0, 0, 1]
            )
            @ t().scale([fw / 2, fw / 2, 1]),
            "near_clip": 0.001,
            "far_clip": 20 * r[4],
            "film": {
                "type": "hdrfilm",
                "pixel_format": "rgba",
                "width": width,
                "height": height,
                "rfilter": {"type": "box"},
            },
        },
    }
    for i, (p, size, emission) in enumerate(c["lights"]):
        m = t().look_at(
            origin=(center + np.asarray(p) * r[4]).tolist(), target=center.tolist(), up=[0, 0, 1]
        )
        m = m @ t().scale([size[0] * r[4], size[1] * r[4], 1])
        scene["softbox_" + str(i)] = {
            "type": "rectangle",
            "to_world": m,
            "emitter": {"type": "area", "radiance": ph.rgb(emission)},
        }
    materials = {k: ph.mat(v) for k, v in c["materials"].items()}
    for label, center3, lo, hi in [("carbon", pos[0], r[3], r[4]), ("silica", pos[1], r[1], r[2])]:
        mesh = hemisphere(center3, axis, lo, hi, steps=steps)
        scene[label] = ph.mesh(label, *mesh, materials[label])
    scene["core"] = {
        "type": "sphere",
        "radius": float(r[0]),
        "center": pos[2].tolist(),
        "bsdf": materials["silicon"],
    }
    sc = mi.load_dict(scene, parallel=False)
    out = np.zeros((height, width, 4), dtype=np.float32)
    batch = max(1, min(64, 9500000 // (width * height)))
    for j in range(0, spp, batch):
        k = min(batch, spp - j)
        film = mi.render(sc, seed=int(c["seed"]) + j, spp=k)
        dr.eval(film)
        dr.sync_thread()
        out += np.asarray(film) * k
        del film
    out /= spp
    m = out[..., 3] > 0.5
    if (
        not np.isfinite(out).all()
        or m.mean() < 0.02
        or any(row.any() for row in (m[0], m[-1], m[:, 0], m[:, -1]))
    ):
        raise ValueError("The section is clipped or empty. Check the camera and offsets.")
    ph.save_rgba(out, target)
    return {
        "variant": gate["variant"],
        "width": width,
        "height": height,
        "spp": spp,
        "draft": draft,
        "seed": c["seed"],
        "radii": r.tolist(),
        "void_widths": [float(r[1] - r[0]), float(r[3] - r[2])],
        "axis": axis.tolist(),
        "centers": pos.tolist(),
        "orthographic": {"center": center.tolist(), "field_width": fw, "matrix": [[1, 0, 0], [0, 0, -1]]},
    }


def render(c, folder, draft=False):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    meta = draw(c, start(folder), folder / "physical.png", draft)
    save_json(folder / "trace.json", meta)
    save_json(folder / "parameters.json", c)
    print(
        "Rendered a silicon core and two sectioned shells", meta["width"], "x", meta["height"], flush=True
    )
    return meta
