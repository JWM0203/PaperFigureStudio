"""One retained object model for native SVG, Matplotlib/PDF and editing tools.
Units are PostScript points, with the origin at the top left. No SVG gradients.
"""

from __future__ import annotations

import base64
import functools
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import itertools

from matplotlib import colors as col
from matplotlib import font_manager as fm
from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "assets" / "fonts"
INK = "#192b38"
PALETTE = {
    "ink": INK,
    "quiet": "#475762",
    "faint": "#9eabb2",
    "paper": "#ffffff",
    "cold": "#215981",
    "warm": "#b04c33",
    "neutral": "#8b99a4",
    "pale": "#e0e7eb",
    "dark": "#133955",
}
NS = "http://www.w3.org/2000/svg"
IK = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", NS)
ET.register_namespace("inkscape", IK)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")


def f(v):
    return f"{v:.4f}".rstrip("0").rstrip(".") or "0"


def mixed(a, b, t):
    return col.to_hex(np.clip(np.array(col.to_rgb(a)) * (1 - t) + np.array(col.to_rgb(b)) * t, 0, 1))


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode("ascii")


def save_json(p, x):
    Path(p).write_text(json.dumps(x, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf8")


def ident(x):
    if not re.fullmatch("[a-zA-Z][a-zA-Z0-9_.-]*", str(x)):
        raise ValueError(f"Use a simple unique ID: {x}")
    return str(x)


@functools.lru_cache(None)
def font(family, weight, italic):
    stem = family.replace(" ", "")
    if family in ("Lexend", "Roboto Serif"):
        face = (
            ("BoldItalic" if weight >= 600 else "Italic")
            if italic
            else ("Bold" if weight >= 700 else "SemiBold" if weight >= 600 else "Regular")
        )
        path = FONTS / f"{stem}-{face}.ttf"
        if not path.exists():
            raise ValueError(f"Missing {face} in {family}. Use Roboto Serif for variables.")
    else:
        prop = fm.FontProperties(family=[family], weight=weight, style="italic" if italic else "normal")
        path = Path(fm.findfont(prop, fallback_to_default=False))
    return path, ImageFont.truetype(str(path), size=512), fm.get_font(str(path)).get_charmap()


def bounds(p):
    v = np.asarray(p)
    return [*v.min(0), *v.max(0)]


def overlap(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


def collide(line, bb, pad=0.4):
    # Segment versus box using interval clipping; ignore the invisible font em box.
    for start, end in itertools.pairwise(line):
        t0, t1 = 0.0, 1.0
        for i in (0, 1):
            d = end[i] - start[i]
            lo, hi = bb[i] - pad, bb[i + 2] + pad
            if abs(d) < 1e-8:
                if not lo <= start[i] <= hi:
                    t1 = -1.0
                continue
            a, b = sorted(((lo - start[i]) / d, (hi - start[i]) / d))
            t0 = max(t0, a)
            t1 = min(t1, b)
        if t0 <= t1:
            return True
    return False


class Art:
    def __init__(self, cfg):
        self.cfg = cfg
        self.w, self.h = map(float, cfg["canvas"])
        if min(self.w, self.h) <= 0:
            raise ValueError("Positive canvas dimensions required")
        self.colors = {**PALETTE, **cfg.get("palette", {})}
        self.fonts = {
            "body": "Lexend",
            "heading": "Roboto Serif",
            "math": "Roboto Serif",
            "cjk": "Microsoft YaHei",
        }
        self.fonts.update(cfg.get("fonts", {}))
        self.items = []
        self.groups = {}
        self.ids = set()
        self.text_boxes = []
        self.lines = []
        self.notes = []
        self.assets = {}

    def color(self, x):
        return col.to_hex(self.colors.get(x, x))

    def group(self, name, **data):
        name = ident(name)
        if name in self.groups or name in self.ids:
            raise ValueError("Duplicate group " + name)
        self.groups[name] = data

    def add(self, kind, group, name, **kw):
        name = ident(name)
        group = tuple(group) if isinstance(group, (list, tuple)) else (group,)
        if name in self.ids or name in self.groups:
            raise ValueError("Duplicate ID " + name)
        self.ids.add(name)
        self.items.append(dict(kind=kind, path=group, id=name, **kw))

    def shape(self, g, key, points, fill=None, stroke=None, lw=0.45, closed=True, dash=None, **meta):
        p = np.array(points, dtype=float)
        if not np.isfinite(p).all():
            raise ValueError("Invalid coordinates in " + key)
        self.add(
            "polygon" if closed else "polyline",
            g,
            key,
            points=p.tolist(),
            fill=self.color(fill) if fill else "none",
            stroke=self.color(stroke) if stroke else "none",
            lw=lw,
            dash=dash,
            **meta,
        )

    def box(self, g, key, x, y, w, h, **kw):
        self.shape(g, key, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], **kw)

    def dot(self, g, key, x, y, r, fill="paper", stroke=None, lw=0.6):
        self.add(
            "circle",
            g,
            key,
            xy=[x, y],
            r=r,
            fill=self.color(fill) if fill else "none",
            stroke=self.color(stroke) if stroke else "none",
            lw=lw,
        )

    def arrow(self, name, points, color="ink", width=0.93, head=4, dash=None, start=False):
        p = np.array(points, dtype=float)
        if len(p) < 2 or min(np.linalg.norm(np.diff(p, axis=0), axis=1)) < 0.01:
            raise ValueError("Empty edge segment in " + name)
        self.group(name, role="connector")
        self.lines.append((name, p.tolist()))
        for i, j, s in [(-1, -2, "head"), (0, 1, "tail")]:
            if (i == 0 and not start) or not head:
                continue
            u = p[i] - p[j]
            L = np.linalg.norm(u)
            if L < head + 0.25:
                raise ValueError("Arrowhead exceeds final segment in " + name)
            u /= L
            a = p[i].copy()
            v = np.array([-u[1], u[0]])
            self.shape(
                name,
                name + "-" + s,
                [a, a - head * u + 0.47 * head * v, a - 0.79 * head * u, a - head * u - 0.47 * head * v],
                fill=color,
            )
            p[i] = a - 0.67 * head * u
        self.shape(name, name + "-line", p, stroke=color, lw=width, closed=False, dash=dash)

    def text(
        self,
        name,
        x,
        y,
        text,
        size=8,
        role="body",
        align="center",
        color="ink",
        weight=None,
        italic=False,
        family=None,
        parent=None,
        tex_layout=None,
    ):
        # A single editable text object for normal labels. True baseline shifts for scripts.
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Empty text for {name}")
        cjk = bool(re.search(r"[\u3400-\u9fff]", text))
        fam = family or self.fonts["cjk" if cjk else role]
        wt = weight or (600 if role == "heading" else 400)
        g = (parent, name) if parent else (name,)
        self.group(name, role="label")
        runs = []
        if tex_layout:
            for t in tex_layout["runs"]:
                runs.append(
                    [
                        t["text"],
                        size * t["em"],
                        t["x"] * size,
                        t["y"] * size,
                        700 if t["bold"] else 400,
                        t["italic"],
                    ]
                )
            total = tex_layout["width"] * size
        else:
            total = 0.0
            for s in re.split(r"([_^]\{[^{}]*\})", text):
                if not s:
                    continue
                shift = s[:2] in ("_{", "^{")
                ps = size * (0.76 if shift else 1.0)
                dy = (0.24 if s.startswith("_") else -0.39) * size if shift else 0.0
                if shift:
                    s = s[2:-1]
                run_it = italic and not shift
                face = font(fam, wt, run_it)[1]
                runs.append([s, ps, total, dy, wt, run_it])
                total += face.getlength(s) * ps / 512
        x0 = x - total * {"left": 0, "center": 0.5, "right": 1}[align]
        base = y + size * (0.35 if not cjk else 0.36)
        boxes = []
        for i, (s, ps, dx, dy, fw, it) in enumerate(runs):
            file, face, cmap = font(fam, fw, it)
            missing = {ch for ch in s if ord(ch) not in cmap and not ch.isspace()}
            if missing:
                raise ValueError(f"{name}: {fam} lacks {sorted(missing)}. Select a font with coverage.")
            px, py = x0 + dx, base + dy
            b = np.array(face.getbbox(s, anchor="ls"), float) * ps / 512 + [px, py, px, py]
            boxes.append(b)
            self.assets[(fam, fw, it)] = file
            self.add(
                "text",
                g,
                name + f"-run-{i}",
                xy=[px, py],
                family=fam,
                weight=fw,
                italic=it,
                size=ps,
                fill=self.color(color),
                text=s,
                bbox=b.tolist(),
                file=str(file),
            )
        b = np.array(boxes)
        self.text_boxes.append((name, [*b[:, :2].min(0), *b[:, 2:].max(0)]))

    def image(self, name, x, y, w, h, file):
        self.group(name, role="physical")
        self.add("image", name, name + "-raster", xy=[x, y], w=w, h=h, file=str(file))

    def inspect(self):
        issues = list(self.notes)
        floor = self.cfg.get("min_pt", 5.8)
        for e in self.items:
            if e["kind"] == "text":
                if e["size"] < floor - 0.001:
                    issues.append(e["id"] + f" below {floor} pt")
                b = e["bbox"]
            elif e["kind"] == "circle":
                x, y = e["xy"]
                r = e["r"]
                b = (x - r, y - r, x + r, y + r)
            elif e["kind"] == "image":
                x, y = e["xy"]
                b = (x, y, x + e["w"], y + e["h"])
            else:
                b = bounds(e["points"])
            if b[0] < -0.01 or b[1] < -0.01 or b[2] > self.w + 0.01 or b[3] > self.h + 0.01:
                issues.append("outside canvas: " + e["id"])
        for i, (n, b) in enumerate(self.text_boxes):
            for m, c in self.text_boxes[:i]:
                if overlap(b, c) > 0.7:
                    issues.append(f"labels overlap: {n}, {m}")
            for m, p in self.lines:
                if collide(p, b):
                    issues.append(f"line meets text: {m}, {n}")
        if len({k[0] for k in self.assets}) > 2:
            issues.append("more than two type families; review script coverage")
        return issues

    def svg(self, file):
        root = ET.Element(
            "svg",
            xmlns=NS,
            width=f(self.w) + "pt",
            height=f(self.h) + "pt",
            viewBox=f"0 0 {f(self.w)} {f(self.h)}",
        )
        ET.SubElement(root, "title").text = self.cfg["title"]
        ET.SubElement(root, "desc").text = self.cfg.get("source", "")
        notices = [
            (FONTS / (family.replace(" ", "") + "-OFL.txt")).read_text(encoding="utf8")
            for family in sorted({k[0] for k, p in self.assets.items() if p.parent == FONTS})
        ]
        if notices:
            ET.SubElement(root, "metadata").text = "\n".join(notices)
        css = ["text{font-kerning:normal;font-variant-ligatures:none}"]
        for (fam, w, it), path in self.assets.items():
            if path.parent == FONTS:
                css.append(
                    f"""@font-face{{font-family:'{fam}';font-style:{"italic" if it else "normal"};font-weight:{w};src:url(data:font/ttf;base64,{b64(path)}) format('truetype')}}"""
                )
        ET.SubElement(ET.SubElement(root, "defs"), "style").text = "\n".join(css)
        groups = {(): root}
        for e in self.items:
            key = ()
            for idx in e["path"]:
                last = key
                key += (idx,)
                if key in groups:
                    continue
                attr = {
                    "data-" + k.replace("_", "-"): str(v) for k, v in self.groups.get(idx, {}).items()
                }
                attr.update({"id": idx, "{" + IK + "}label": idx})
                groups[key] = ET.SubElement(groups[last], "g", attr)
            el = ET.SubElement(groups[key], e["kind"], id=e["id"])
            if "xy" in e:
                pre = "c" if e["kind"] == "circle" else ""
                for a, v in zip("xy", e["xy"]):
                    el.set(pre + a, f(v))
            if "fill" in e:
                el.set("fill", e["fill"])
            if "stroke" in e and e["stroke"] != "none":
                el.set("stroke", e["stroke"])
                el.set("stroke-width", f(e["lw"]))
                el.set("stroke-linejoin", "round")
                el.set("stroke-linecap", "round")
                if e.get("dash"):
                    el.set("stroke-dasharray", " ".join(map(f, e["dash"])))
            if e["kind"] == "text":
                el.set("font-family", e["family"])
                el.set("font-size", f(e["size"]))
                el.set("font-weight", str(e["weight"]))
                el.set("font-style", "italic" if e["italic"] else "normal")
                el.text = e["text"]
            elif e["kind"] == "image":
                el.set("width", f(e["w"]))
                el.set("height", f(e["h"]))
                el.set("{http://www.w3.org/1999/xlink}href", "data:image/png;base64," + b64(e["file"]))
            elif e["kind"] == "circle":
                el.set("r", f(e["r"]))
            else:
                el.set("points", " ".join(",".join(map(f, p)) for p in e["points"]))
                if "tone" in e:
                    el.set("data-tone", f(e["tone"]))
        ET.ElementTree(root).write(file, encoding="utf-8", xml_declaration=True)

    def pdf(self, file):
        from matplotlib.backends.backend_pdf import FigureCanvasPdf
        from matplotlib.collections import PolyCollection
        from matplotlib.figure import Figure
        from matplotlib.patches import Circle, Polygon

        fig = Figure(figsize=(self.w / 72, self.h / 72), dpi=72)
        FigureCanvasPdf(fig)
        ax = fig.add_axes([0, 0, 1, 1], xlim=(0, self.w), ylim=(self.h, 0))
        ax.set_axis_off()
        batch = []

        def flush():
            if not batch:
                return
            ax.add_collection(
                PolyCollection(
                    [e["points"] for e in batch],
                    closed=True,
                    facecolors=[e["fill"] for e in batch],
                    edgecolors=[e["stroke"] for e in batch],
                    linewidths=[e["lw"] for e in batch],
                    joinstyle="round",
                    zorder=1,
                ),
                autolim=False,
            )
            batch.clear()

        for e in self.items:
            if e["kind"] == "polygon" and not e.get("dash"):
                batch.append(e)
                continue
            flush()
            if e["kind"] == "text":
                ax.text(
                    *e["xy"],
                    e["text"],
                    fontsize=e["size"],
                    color=e["fill"],
                    ha="left",
                    va="baseline",
                    fontproperties=fm.FontProperties(fname=e["file"], size=e["size"]),
                    parse_math=False,
                    zorder=1,
                )
            elif e["kind"] == "image":
                x, y = e["xy"]
                with Image.open(e["file"]) as im:
                    ax.imshow(
                        np.asarray(im),
                        extent=(x, x + e["w"], y + e["h"], y),
                        interpolation="none",
                        aspect="auto",
                        zorder=1,
                    )
            elif e["kind"] == "polyline":
                x, y = np.array(e["points"]).T
                (path,) = ax.plot(
                    x,
                    y,
                    color=e["stroke"],
                    linewidth=e["lw"],
                    solid_capstyle="round",
                    solid_joinstyle="round",
                    dash_capstyle="round",
                    dash_joinstyle="round",
                    zorder=1,
                )
                if e.get("dash"):
                    path.set_dashes(e["dash"])
            else:
                kw = {
                    "facecolor": e["fill"],
                    "edgecolor": e["stroke"],
                    "linewidth": e["lw"],
                    "zorder": 1,
                    "capstyle": "round",
                    "joinstyle": "round",
                }
                if e.get("dash"):
                    kw["linestyle"] = (0, e["dash"])
                ax.add_patch(
                    Circle(e["xy"], e["r"], **kw)
                    if e["kind"] == "circle"
                    else Polygon(e["points"], closed=e["kind"] == "polygon", **kw)
                )
        flush()
        with matplotlib.rc_context(
            {
                "pdf.fonttype": 42,
                "pdf.use14corefonts": False,
                "image.composite_image": False,
                "lines.scale_dashes": False,
            }
        ):
            fig.savefig(
                file,
                format="pdf",
                transparent=True,
                metadata={"Title": self.cfg["title"], "Subject": self.cfg.get("source", "")},
            )
        fig.clear()

    def finish(self, dest, dpi=600):
        import pymupdf as fitz

        dest = Path(dest)
        dest.mkdir(parents=True, exist_ok=True)
        self.svg(dest / "figure.svg")
        self.pdf(dest / "figure.pdf")
        issues = self.inspect()
        with fitz.open(dest / "figure.pdf") as doc:
            page = doc[0]
            pdf_fonts = {v[3]: bool(doc.extract_font(v[0])[3]) for v in page.get_fonts()}
            if not all(pdf_fonts.values()):
                issues.append("unembedded PDF font")
            if self.text_boxes and not page.get_text().strip():
                issues.append("PDF lost all text")
            for name, res in [("figure", dpi), ("preview", min(dpi, round(72 * 1400 / self.w)))]:
                pix = page.get_pixmap(dpi=res)
                pix.save(dest / (name + ".png"))
            im = Image.open(dest / "preview.png").convert("L")
            im.thumbnail((360, 300), Image.Resampling.LANCZOS)
            im.save(dest / "squint.png")
        tree = ET.parse(dest / "figure.svg")
        from review import inspect_svg, review_structure

        style = inspect_svg(dest / "figure.svg", self.cfg.get("min_pt", 5.8))
        issues.extend(x for x in style["issues"] if x not in issues)
        ids = [e.get("id") for e in tree.iter() if "id" in e.attrib]
        if len(ids) != len(set(ids)):
            issues.append("duplicate SVG ids")
        cells = sum("tone" in e for e in self.items)
        matrix_cells = sum(
            e["kind"] == "polygon" and self.groups.get(e["path"][0], {}).get("role") == "matrix"
            for e in self.items
        )
        pdf_images = sum(e["kind"] == "image" for e in self.items)
        layer_ids = [k for k, v in self.groups.items() if v.get("role") == "layer"]
        report = {
            "title": self.cfg["title"],
            "source": self.cfg.get("source", ""),
            "issues": issues,
            "width_mm": round(self.w * 25.4 / 72, 2),
            "height_mm": round(self.h * 25.4 / 72, 2),
            "dpi": dpi,
            "min_pt": min(
                (round(e["size"], 3) for e in self.items if e["kind"] == "text"), default=None
            ),
            "pdf_embedded": pdf_fonts,
            "svg_groups": len(tree.findall(".//{*}g")),
            "layers": layer_ids,
            "editable_cells": cells,
            "text_runs": len(tree.findall(".//{*}text")),
            "raster_images": pdf_images,
            "matrix_cells": matrix_cells,
            "gradients": sum(e.tag.endswith("Gradient") for e in tree.iter()),
            "style_scan": style,
            "structure": review_structure(self.cfg),
        }
        save_json(dest / "audit.json", report)
        print(
            f"{dest.name}: {len(layer_ids)} layers, {cells} cells, {report['text_runs']} text runs, {len(issues)} warnings"
        )
        if issues:
            print("\n".join(issues[:15]))
        for item in report["structure"]["review"]:
            print("Composition review:", item)
        return report
