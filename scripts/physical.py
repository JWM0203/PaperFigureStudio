"""Mitsuba 3 renderer. All lights, BSDF values and scene dimensions live in the recipe."""

import itertools
import json
import time
from pathlib import Path

import numpy as np
from gpu import probe, runtime
from packing import frame, grains, pack, radial_mesh, unit
from PIL import Image


def rgb(v):
    return {"type": "rgb", "value": list(map(float, v))}


def mat(a):
    c, m, s, r = a
    return mi.load_dict(
        {"type": "principled", "base_color": rgb(c), "metallic": m, "specular": s, "roughness": r}
    )


def mesh(name, v, f, n, material):
    g = mi.Mesh(name)
    g.set_bsdf(material)
    g.from_fields(
        mi.TensorXu(np.ascontiguousarray(f, dtype="uint32")),
        mi.TensorXf(np.ascontiguousarray(v, dtype="f")),
        mi.TensorXf(np.ascontiguousarray(n, dtype="f")),
        mi.TensorXf(),
    )
    return g


def roundbox(name, lo, hi, r, material):
    # A machined edge bevel with planar faces and rounded corners.
    lo = np.array(lo)
    hi = np.array(hi)
    charts = []
    normals = []
    faces = []
    count = 0
    for i in range(3):
        j = (i + 1) % 3
        k = (i + 2) % 3

        def rows(ax):
            return np.r_[np.linspace(lo[ax], lo[ax] + r, 5), np.linspace(hi[ax] - r, hi[ax], 5)]

        u, v = np.meshgrid(rows(j), rows(k))
        for up in [0, 1]:
            xyz = np.zeros((v.size, 3))
            xyz[:, i] = hi[i] if up else lo[i]
            xyz[:, j] = u.ravel()
            xyz[:, k] = v.ravel()
            center = np.clip(xyz, lo + r, hi - r)
            n = unit(xyz - center)
            charts.append(center + n * r)
            normals.append(n)
            m = np.arange(v.size).reshape(u.shape) + count
            for row in range(9):
                for col in range(9):
                    x = m[row, col]
                    for tri in [[x, x + 1, x + 11], [x, x + 11, x + 10]]:
                        faces.append(tri if up else tri[::-1])
            count += v.size
    return mesh(name, np.vstack(charts), faces, np.vstack(normals), material)


def save_rgba(a, path):
    # Mitsuba's film is linear and premultiplied. Convert to straight alpha
    # before sRGB transfer, so that the white paper stays outside the scene.
    alpha = a[:, :, 3:]
    c = np.clip(a[:, :, :3] / np.maximum(alpha, 1e-7), 0, 1)
    s = np.where(c < 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)
    raw = np.uint8(np.round(255 * np.clip(np.dstack([s, alpha]), 0, 1)))
    Image.fromarray(raw).save(path, compress_level=4)


def render(c, folder, draft=False):
    global mi, dr, T
    folder = Path(folder)
    folder.mkdir(exist_ok=True, parents=True)
    gate = probe(folder)
    mi, dr = runtime()
    T = mi.ScalarTransform4f
    start = time.perf_counter()
    W, D = float(c["W"]), float(c["D"])
    layers = sorted(c.get("layers", []), key=lambda t: t[1])
    regions = sorted([(a, b) for _, a, b in layers] + [tuple(c["bounds"])])
    if any(a >= b for a, b in regions) or any(x[1] > y[0] for x, y in itertools.pairwise(regions)):
        raise ValueError("Thicknesses must be positive. Keep films outside the particle bed.")
    gs = grains(c)
    p, r, checks = pack(c, gs)
    np.savetxt(
        folder / "beads.csv", np.c_[p, r], header="x,y,z,radius", comments="", delimiter=",", fmt="%.10g"
    )
    geometry = {}
    root = {
        "type": "scene",
        "integrator": {
            "type": "path",
            "max_depth": c.get("depth", 8),
            "rr_depth": 4,
            "hide_emitters": True,
        },
        "sky": {"type": "constant", "radiance": rgb(c["env"])},
    }
    mats = {k: mat(v) for k, v in c["materials"].items()}
    for i, (name, a, b) in enumerate(layers):
        bevel = min((b - a) * 0.19, c.get("bevel", 0.65))
        root[f"film_{i}_{name}"] = roundbox(name, [0, 0, a], [W, D, b], bevel, mats[name])
    for i, (x, sz) in enumerate(zip(p, r)):
        root[f"bead_{i:05}"] = {
            "type": "sphere",
            "center": x.tolist(),
            "radius": float(sz),
            "bsdf": mats["bead"],
        }
    for i, (center, N, d, size, V) in enumerate(gs):
        v, f, n = radial_mesh(N, d / size, size, center, samples=c.get("grain_samples", 4600))
        name = f"grain_{i}"
        geometry.update({name + "_v": v, name + "_f": f, name + "_n": n})
        root[name] = mesh(name, v, f, n, mats["grain"])
    if geometry:
        np.savez_compressed(folder / "grains.npz", **geometry)
    right, down, view = frame(c)
    zmin, zmax = regions[0][0], regions[-1][1]
    center = np.array([W, D, zmin + zmax]) / 2
    size3 = np.array([W, D, zmax - zmin])
    span = max(size3)
    width, spp = c["draft"] if draft else c["final"]
    if width < 64 or spp < 1:
        raise ValueError("Check render resolution and spp.")
    unit_w = (abs(right) @ size3) * (1 + c.get("padding", 0.05))
    unit_h = (abs(down) @ size3) * (1 + c.get("padding", 0.05))
    h = round(width * unit_h / unit_w)
    for i, (pos, half, power) in enumerate(c["lights"]):
        light = T().look_at(
            origin=(center + np.array(pos) * span).tolist(), target=center.tolist(), up=[0, 0, 1]
        )
        root[f"area_{i}"] = {
            "type": "rectangle",
            "to_world": light @ T().scale([half[0] * span, half[1] * span, 1]),
            "emitter": {"type": "area", "radiance": rgb(power)},
        }
    tr = T().look_at(
        origin=(center + 4 * span * view).tolist(), target=center.tolist(), up=[0, 0, 1]
    ) @ T().scale([unit_w / 2, unit_w / 2, 1])
    root["sensor"] = {
        "type": "orthographic",
        "near_clip": 0.001 * span,
        "far_clip": 10 * span,
        "to_world": tr,
        "sampler": {"type": "independent", "sample_count": 16},
        "film": {
            "type": "hdrfilm",
            "pixel_format": "rgba",
            "width": width,
            "height": h,
            "rfilter": {"type": "box"},
        },
    }
    sc = mi.load_dict(root, parallel=False)
    batch = max(1, min(64, int(10000000 / (width * h))))
    acc = np.zeros((h, width, 4), "f")
    for k in range(0, spp, batch):
        n = min(batch, spp - k)
        v = mi.render(sc, spp=n, seed=c["seed"] + k)
        dr.eval(v)
        dr.sync_thread()
        acc += np.asarray(v) * n
        del v
    acc /= spp
    mask = acc[..., 3] > 0.5
    if (
        not np.isfinite(acc).all()
        or not 0.02 < mask.mean() < 0.99
        or any(line.any() for line in (mask[0], mask[-1], mask[:, 0], mask[:, -1]))
    ):
        raise ValueError("Invalid or clipped render. Check framing and lights.")
    save_rgba(acc, folder / "physical.png")
    meta = {
        "variant": gate["variant"],
        "seed": c["seed"],
        "width": width,
        "height": h,
        "spp": spp,
        "batch": batch,
        "packing": checks,
        "seconds": round(time.perf_counter() - start, 3),
        "shapes": len(sc.shapes()),
        "orthographic": {
            "matrix": [right.tolist(), down.tolist()],
            "center": center.tolist(),
            "field_width": unit_w,
        },
        "coverage": float(mask.mean()),
        "draft": draft,
    }
    (folder / "trace.json").write_text(json.dumps(meta, indent=2, allow_nan=False), encoding="utf8")
    (folder / "parameters.json").write_text(json.dumps(c, indent=2, ensure_ascii=False), encoding="utf8")
    print("Rendered", len(sc.shapes()), "objects at", width, "x", h, spp, "spp", flush=True)
    return meta
