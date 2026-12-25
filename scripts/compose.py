"""Semantic primitives and recipe compiler. Positions are in print points."""

import hashlib

import numpy as np
from art import Art, bounds, ident, mixed


def tone(color, t):
    return mixed(color, "#ffffff" if t >= 0 else "#071521", abs(t))


def stack(a, e):
    name = e["id"]
    az, el = np.deg2rad(e.get("angles", [45, 15]))
    if not (0 < az < np.pi / 2 and 0 <= el < np.pi / 2):
        raise ValueError("Use 0 < azimuth < 90 and 0 <= elevation < 90.")
    w, d, h = e["size"]
    rows, cols, slices = e["grid"]
    if min(w, h, d, rows, cols, slices) <= 0:
        raise ValueError("Positive sizes and grid dimensions required.")
    x, y = e["at"]
    pitch = e.get("pitch", w + d + 5)
    slabs = []
    for category in e.get("layers", [{"count": 1, "color": e.get("color", "cold"), "name": name}]):
        if not 1 <= category["count"] <= 150:
            raise ValueError("Check layer count.")
        slabs.extend([category] * category["count"])
    if len(slabs) * (rows * cols + rows * slices + cols * slices) > 60000:
        raise ValueError("Use a representative grid and label the true tensor shape.")
    if pitch <= 0:
        raise ValueError("Positive pitch required")
    # Perspective-free basis: rotate about world Z, elevate, then project to screen.
    # size denotes horizontal projected widths of X and Y plus projected Z height.
    u = np.array([w, w * np.tan(az) * np.sin(el)])
    v = np.array([d, -d / np.tan(az) * np.sin(el)])
    z = np.array([0.0, h])
    top = np.array([x, y]) - (u + v + z) * [0, 0.5]
    a.group(name, role="stack", pitch=pitch, count=len(slabs))
    corners = []
    for i in reversed(range(len(slabs))):
        category = slabs[i]
        k = f"{name}-L{i + 1:02d}"
        base = a.color(category["color"])
        a.group(k, role="layer", index=i + 1, series=category.get("name", name), color=base, pitch=pitch)
        p = top + np.array([i * pitch, 0])
        rng = np.random.default_rng(
            int.from_bytes(
                hashlib.sha256((str(a.cfg.get("seed", 42)) + k).encode()).digest()[:4], "little"
            )
        )
        faces = [
            ("front", p, u, z, rows, cols, 0.47),
            ("top", p + v, u, -v, slices, cols, 0.75),
            ("side", p + u, v, z, rows, slices, -0.16),
        ]
        for label, start, U, V, m, n, t in faces:
            face = k + "-" + label
            a.group(face, role="face")
            points = [start, start + U, start + U + V, start + V]
            corners += points
            # Continuous backing eliminates thin white seams in anti-aliased PDF renderers.
            a.shape(
                (name, k, face),
                face + "-base",
                points,
                fill=tone(base, t),
                stroke=tone(base, 0.02),
                lw=0.19,
            )
            grid = e.get("rule", 0.27)
            colors = category.get("front", e.get("front")) if label == "front" else None
            if colors is not None and np.shape(colors) != (m, n):
                raise ValueError("front must match rows x columns for " + name)
            mask = category.get("front_mask", e.get("front_mask")) if label == "front" else None
            if mask is not None and np.shape(mask) != (m, n):
                raise ValueError("front_mask must match rows x columns for " + name)
            for row in range(m):
                for col in range(n):
                    amount = t + rng.uniform(-0.105, 0.105) * e.get("texture", 1)
                    if colors is not None:
                        amount = float(colors[row][col])
                    cell = face + f"-r{row + 1:02d}c{col + 1:02d}"
                    at = start + U * col / n + V * row / m
                    # Face colours are diagrammatic unless explicitly supplied as data.
                    poly = [at, at + U / n, at + U / n + V / m, at + V / m]
                    a.shape(
                        (name, k, face),
                        cell,
                        poly,
                        fill=tone(base, amount),
                        stroke=mixed(base, "#ffffff", 0.87 if label != "side" else 0.47)
                        if grid
                        else None,
                        lw=grid,
                        tone=amount,
                    )
                    # Keep exclusion marks inside the correct head, including after a pitch edit.
                    if mask is not None and mask[row][col]:
                        q = at + 0.2 * U / n + 0.75 * V / m
                        a.shape(
                            (name, k, face),
                            face + f"-mask-{row + 1:02d}-{col + 1:02d}",
                            [q, q + 0.6 * U / n - 0.5 * V / m],
                            stroke=e.get("mask_color", "#a39088"),
                            lw=e.get("mask_width", 0.54),
                            closed=False,
                        )
    return bounds(corners)


def matrix(a, e):
    name = e["id"]
    x, y = e["at"]
    w, h = e["size"]
    values = e["values"]
    m = len(values)
    n = len(values[0])
    if not n or any(len(row) != n for row in values):
        raise ValueError(f"Nonrectangular matrix {name}")
    gap = e.get("gap", 1)
    cw = w / n
    rh = h / m
    if not 0 <= gap < min(cw, rh):
        raise ValueError(f"Invalid gutter in {name}")
    a.group(name, role="matrix")
    for r, row in enumerate(values):
        for c, v in enumerate(row):
            cell = f"{name}-r{r + 1:02d}c{c + 1:02d}"
            ix = x + cw * c + gap / 2
            iy = y + rh * r + gap / 2
            if v is None:
                continue
            color = e.get("color", "cold")
            if isinstance(v, (int, float)):
                if not 0 <= v <= 1:
                    raise ValueError(f"Intensity outside [0,1] in {cell}")
                color = mixed("white", a.color(color), v)
            else:
                color = v
            a.box(
                name,
                cell,
                ix,
                iy,
                cw - gap,
                rh - gap,
                fill=color,
                stroke=e.get("stroke"),
                lw=e.get("rule", 0.3),
            )
            if "labels" in e:
                s = e["labels"][r][c]
                if s is not None:
                    a.text(
                        cell + "-label",
                        ix + (cw - gap) / 2,
                        iy + (rh - gap) / 2,
                        str(s),
                        size=e.get("font_size", 8),
                        parent=name,
                        color="paper" if sum(bytes.fromhex(a.color(color)[1:])) < 390 else "ink",
                    )
    return [x, y, x + w, y + h]


def graph(a, e):
    name = e["id"]
    nodes = e["nodes"]
    a.group(name, role="graph")
    for k, (f, t) in enumerate(e.get("links", [])):
        a.shape(
            name,
            name + "-edge-" + str(k),
            [nodes[f][:2], nodes[t][:2]],
            stroke=e.get("stroke", "neutral"),
            lw=e.get("rule", 0.75),
            closed=False,
        )
    for i, v in enumerate(nodes):
        a.dot(
            name,
            name + "-node-" + str(i),
            *v[:2],
            e.get("radius", 3.3),
            fill=v[2] if len(v) > 2 else "cold",
            stroke="paper",
            lw=0.6,
        )
    r = e.get("radius", 3.3)
    return np.array(bounds([n[:2] for n in nodes])) + [-r, -r, r, r]


def point(a, pos):
    if isinstance(pos, list):
        return pos
    name, port = pos.split(":")
    l, t, r, b = a.anchors[name]
    x, y = (l + r) / 2, (t + b) / 2
    return {
        "N": [x, t - 1.6],
        "S": [x, b + 1.6],
        "E": [r + 1.6, y],
        "W": [l - 1.6, y],
        "C": [x, y],
        "NW": [l, t],
        "NE": [r, t],
        "SW": [l, b],
        "SE": [r, b],
    }[port]


def compile_recipe(cfg, dest, draft=False, reuse=False, bake=False):
    a = Art(cfg)
    a.anchors = {}
    a.scenes = {}
    a.provenance = {}
    if bake:
        if not any(e["kind"] == "stack" for e in cfg["elements"]):
            raise ValueError("--bake requires at least one stack.")
        from gpu import probe

        probe(dest / "bake")
    if not cfg.get("source"):
        raise ValueError("Supply a source or label the design as illustrative.")
    for name, c in cfg.get("scenes", {}).items():
        import json

        if c.get("kind", "bed") == "shell":
            from section import render
        elif c.get("kind", "bed") == "bed":
            from physical import render
        else:
            raise ValueError("Unknown scene kind for " + name)

        path = dest / "scenes" / ident(name)
        if reuse:
            meta = json.loads((path / "trace.json").read_text(encoding="utf8"))
            if (
                json.loads((path / "parameters.json").read_text(encoding="utf8")) != c
                or meta["draft"] != draft
            ):
                raise ValueError("Cached scene or quality changed. Render it again.")
        else:
            meta = render(c, path, draft)
        a.scenes[name] = (meta, path / "physical.png")
    tex = [e["text"] for e in cfg["elements"] if e["kind"] == "tex"]
    if tex:
        from labels import compile_labels

        layouts = compile_labels(tex, dest / "latex")
    for e in cfg["elements"]:
        name = ident(e["id"])
        typ = e["kind"]
        data = {k: v for k, v in e.items() if k not in ("id", "kind", "at")}
        box = None
        if typ == "stack":
            box = stack(a, e)
        elif typ == "matrix":
            box = matrix(a, e)
        elif typ == "graph":
            box = graph(a, e)
        elif typ in ("intervals", "xy"):
            from plots import chart

            box = chart(a, e)
        elif typ == "circle":
            x, y = e["at"]
            r = data.pop("radius")
            a.group(name, role="node")
            a.dot(name, name + "-circle", x, y, r, **data)
            box = [x - r, y - r, x + r, y + r]
        elif typ == "polygon":
            a.group(name, role="geometry")
            a.shape(name, name + "-shape", **data)
            box = bounds(e["points"])
        elif typ in ("label", "tex"):
            if typ == "tex":
                data["tex_layout"] = layouts[e["text"]]
                data["family"] = "Roboto Serif"
            a.text(name, *point(a, e["at"]), **data)
            box = a.text_boxes[-1][1]
        elif typ in ("arrow", "line"):
            pts = [point(a, q) for q in data.pop("points")]
            if typ == "line":
                data["head"] = 0
            a.arrow(name, pts, **data)
        elif typ == "physical":
            x, y = e["at"]
            w = e["width"]
            meta, file = a.scenes[e["scene"]]
            h = w * meta["height"] / meta["width"]
            a.image(name, x, y, w, h, file)
            box = [x, y, x + w, y + h]
            proj = meta["orthographic"]
            for id_, xyz in e.get("landmarks", {}).items():
                u, v = np.array(proj["matrix"]) @ (np.array(xyz) - proj["center"]) * w / proj[
                    "field_width"
                ] + [x + w / 2, y + h / 2]
                a.anchors[id_] = [u, v, u, v]
        else:
            raise ValueError(f"Unknown primitive: {typ}")
        if box is not None:
            a.anchors[name] = box
    if bake or "baked" in cfg:
        from bake import apply

        apply(a, dest / "bake", draft, bake)
    if cfg.get("edits"):
        from editor import apply_edits

        apply_edits(a, cfg["edits"])
    if a.provenance:
        from art import save_json

        save_json(dest / "data-sources.json", a.provenance)
    return a
