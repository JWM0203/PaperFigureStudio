"""Optional bridge from a true Mitsuba solid stack to editable flat SVG cells.
Only visible cell interiors are sampled. Hidden geometry keeps its recipe tones.
"""

import hashlib
import json

import numpy as np
from art import save_json
from matplotlib.colors import to_hex, to_rgb
from PIL import Image


def trace(a, e, out, draft):
    from gpu import runtime
    from packing import frame
    from physical import rgb, save_rgba
    from shapely import contains_xy
    from shapely.geometry import MultiPoint, Polygon

    mi, dr = runtime()
    name = e["id"]
    obj = [o for o in a.items if o["path"][0] == name and "tone" in o]
    layers = sorted({o["path"][1] for o in obj}, key=lambda k: a.groups[k]["index"])
    allpts = np.vstack([o["points"] for o in obj])
    center = (allpts.max(0) + allpts.min(0)) / 2
    W, H = np.ceil(np.ptp(allpts, axis=0) + 6).astype(int).tolist()
    settings = a.cfg.get("studio_light", {})
    scale, spp = settings.get("draft" if draft else "final", [4, 16] if draft else [9, 96])
    if W * H * scale**2 > 18000000:
        raise ValueError("Reduce studio_light resolution, points × pixels per point.")
    basis = frame({"angles": e.get("angles", [45, 15])})
    w, d, h = e["size"]
    right, down, view = basis
    shape = np.array([w / right[0], d / right[1], -h / down[2]])
    if max(shape) > max(W, H) * 8:
        raise ValueError("Choose a less oblique view for the physical bake.")
    pitch = e.get("pitch", w + d + 5)
    step = max(0.0, (shape[1] + 0.6 - pitch * right[1]) / (-view[1]))
    span = max(W, H) + step * len(layers)
    T = mi.ScalarTransform4f
    sc = {
        "type": "scene",
        "integrator": {"type": "path", "max_depth": 6, "rr_depth": 3, "hide_emitters": True},
        "sensor": {
            "type": "orthographic",
            "near_clip": 0.001,
            "far_clip": 12 * span,
            "to_world": T().look_at(origin=(view * 5 * span).tolist(), target=[0, 0, 0], up=[0, 0, 1])
            @ T().scale([W / 2, W / 2, 1]),
            "film": {
                "type": "hdrfilm",
                "pixel_format": "rgba",
                "width": W * scale,
                "height": H * scale,
                "rfilter": {"type": "box"},
            },
        },
        "sky": {"type": "constant", "radiance": rgb([settings.get("ambient", 0.64)] * 3)},
    }
    for n, (pos, half, power) in enumerate(
        settings.get(
            "lights", [[[-0.75, -1.45, 1.7], [1.5, 1.4], 1.25], [[1.4, -0.7, 0.7], [0.86, 0.9], 0.73]]
        )
    ):
        lamp = T().look_at(origin=(np.array(pos) * span).tolist(), target=[0, 0, 0], up=[0, 0, 1])
        sc["lamp" + str(n)] = {
            "type": "rectangle",
            "to_world": lamp @ T().scale([half[0] * span, half[1] * span, 1]),
            "emitter": {"type": "area", "radiance": rgb([power] * 3)},
        }
    material = mi.load_dict(
        {
            "type": "principled",
            "base_color": {"type": "mesh_attribute", "name": "face_albedo"},
            "metallic": 0.015,
            "specular": 0.09,
            "roughness": 0.65,
        }
    )
    coverage = None
    visible = []
    for n, k in enumerate(layers):
        tag = [x for x in obj if x["path"][1] == k]
        offset = np.array([e["at"][0] + (w + d) / 2 + pitch * n, e["at"][1]]) - center
        c = offset @ basis[:2] + view * step * ((len(layers) - 1) / 2 - n)
        lo = c - shape / 2
        vertices = []
        tri = []
        albedo = []
        corners = []
        for cell in tag:
            points = np.array(cell["points"])
            projected = (points - center + [W / 2, H / 2]) * scale
            corners.extend(projected)
            domain = Polygon(projected)
            if coverage is not None:
                domain = domain.difference(coverage)
            if domain.area > 1:
                visible.append((cell, domain))
            side = cell["path"][2].split("-")[-1]
            # Invert the orthographic projection on the specified plane.
            fixed, normal = {"front": (1, -1), "side": (0, 1), "top": (2, 1)}[side]
            other = [i for i in range(3) if i != fixed]
            xyz = np.zeros((4, 3))
            xyz[:, fixed] = lo[fixed] + (shape[fixed] if normal > 0 else 0.0)
            xyz[:, other] = (points - center - xyz @ basis[:2].T) @ np.linalg.inv(basis[:2, other].T)
            if np.max(np.abs((xyz - c) / shape)) > 0.500001:
                raise ValueError("Face reprojection mismatch")
            al = np.array(to_rgb(cell["fill"])) ** 2.2
            for back in [False, True]:
                i = len(vertices)
                if back:
                    xyz[:, fixed] -= normal * shape[fixed]
                vertices.extend(xyz[::-1].copy() if back else xyz.copy())
                tri.extend([(i, i + 2, i + 1), (i, i + 3, i + 2)])
                albedo.extend([al, al])
        silhouette = MultiPoint(corners).convex_hull
        coverage = silhouette if coverage is None else coverage.union(silhouette)
        mesh = mi.Mesh(k, face_normals=True)
        mesh.set_bsdf(material)
        mesh.from_fields(
            mi.TensorXu(np.array(tri, "uint32")),
            mi.TensorXf(np.array(vertices, "f")),
            mi.TensorXf(),
            mi.TensorXf(),
        )
        mesh.add_attribute("face_albedo", mi.TensorXf(np.array(albedo, "f")))
        sc[k] = mesh
    scene = mi.load_dict(sc, parallel=False)
    batch = max(1, min(48, 10000000 // (W * H * scale**2)))
    pixels = np.zeros((H * scale, W * scale, 4), "f")
    for i in range(0, spp, batch):
        n = min(batch, spp - i)
        v = mi.render(scene, spp=n, seed=a.cfg.get("seed", 42) + i)
        dr.eval(v)
        dr.sync_thread()
        pixels += np.array(v) * n
        del v
    pixels /= spp
    if not np.isfinite(pixels).all() or pixels[:, :, 3].max() < 0.99:
        raise ValueError("No physical signal")
    save_rgba(pixels, out / (name + ".png"))
    with Image.open(out / (name + ".png")) as im:
        source = np.array(im)
    swatches = {}
    for cell, area in visible:
        l, t, r, b = area.bounds
        xs = np.arange(max(0, int(l)), min(W * scale, int(np.ceil(r))))
        ys = np.arange(max(0, int(t)), min(H * scale, int(np.ceil(b))))
        xx, yy = np.meshgrid(xs, ys)
        inside = contains_xy(area, xx + 0.5, yy + 0.5) & (source[yy, xx, 3] > 248)
        if inside.any():
            rgb8 = source[yy[inside], xx[inside], :3]
            swatches[cell["id"]] = to_hex(rgb8.mean(0) / 255.0)
    if len(swatches) < len(visible) * 0.8:
        raise ValueError("Too few valid cell interiors. Increase bake resolution.")
    return swatches, {
        "id": name,
        "slabs": len(layers),
        "triangles": 4 * len(obj),
        "total": len(obj),
        "sampled": len(swatches),
        "fallback": len(obj) - len(swatches),
        "scale": scale,
        "spp": spp,
        "dimensions": shape.tolist(),
        "depth_step": float(step),
    }


def apply(a, out, draft, refresh):
    config = a.cfg
    stacks = [e for e in config["elements"] if e["kind"] == "stack"]
    data = [stacks, config.get("palette", {}), config.get("studio_light", {}), config.get("seed", 42)]

    def canonical(v):
        if isinstance(v, dict):
            return {k: canonical(x) for k, x in v.items()}
        if isinstance(v, (list, tuple)):
            return [canonical(x) for x in v]
        if isinstance(v, float) and v.is_integer():
            return int(v)
        return v

    stamp = hashlib.sha256(
        json.dumps(canonical(data), sort_keys=True, ensure_ascii=False).encode("utf8")
    ).hexdigest()
    if refresh:
        result = {"signature": stamp, "swatches": {}, "objects": [], "draft": draft}
        for e in stacks:
            table, meta = trace(a, e, out, draft)
            result["swatches"].update(table)
            result["objects"].append(meta)
            print("Baked cells:", meta["id"], meta["sampled"], "/", meta["total"], flush=True)
        config["baked"] = result
        save_json(out / "bake.json", result)
    b = config["baked"]
    if stamp != b["signature"]:
        raise ValueError("Stack configuration changed. Run --bake again or remove the baked field.")
    for obj in a.items:
        if obj["id"] in b["swatches"]:
            obj["fill"] = b["swatches"][obj["id"]]
