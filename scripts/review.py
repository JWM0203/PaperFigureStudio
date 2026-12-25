"""Conservative checks for editable SVG and embedded PDF. No external resources loaded."""

import argparse
import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np


def num(s):
    m = re.match(r"[-+.0-9]+(?:[eE][+-]?\d+)?", str(s or 0))
    return float(m.group()) if m else 0.0


def transform(s):
    mat = np.eye(3)
    for op, args in re.findall(r"(\w+)\(([^)]*)\)", s or ""):
        v = list(map(float, re.findall(r"[-+]?(?:\d*\.?\d+)(?:[eE][+-]?\d+)?", args)))
        t = np.eye(3)
        if op == "matrix":
            t[:2] = np.array(v).reshape(3, 2).T
        elif op == "scale":
            t[0, 0] = v[0]
            t[1, 1] = v[-1]
        elif op == "translate":
            t[:2, 2] = (v + [0])[:2]
        elif op == "rotate":
            k = math.radians(v[0])
            c, s = math.cos(k), math.sin(k)
            t[:2, :2] = [[c, -s], [s, c]]
            if len(v) == 3:
                t[:2, 2] = np.array(v[1:]) - t[:2, :2] @ v[1:]
        mat = mat @ t
    return mat


def review_structure(cfg):
    """Advisory only. Never delete visible text or infer a panel from a bare variable."""
    panels, headings, prompts = [], [], []
    for e in cfg.get("elements", []):
        if e.get("kind") != "label" or e.get("role") == "math":
            continue
        name = e.get("id", "")
        text = str(e.get("text", "")).strip()
        heading = e.get("role") == "heading"
        explicit = re.fullmatch(r"(?:panel|subfig(?:ure)?)[-_][a-z0-9]+", name, re.I)
        if re.fullmatch(r"(?:[a-z][.)]?|\([a-z]\)|（[a-z]）)", text, re.I) and (heading or explicit):
            panels.append(name)
        elif heading:
            headings.append(name)
    if panels and not str(cfg.get("panel_reason") or "").strip():
        prompts.append(
            "Check that readers need individual panel references or that the source requires them."
        )
    if headings and not str(cfg.get("heading_reason") or "").strip():
        prompts.append(
            "Try the flow without subtitles. Keep a title only when it adds an essential distinction."
        )
    return {"panel_candidates": panels, "heading_candidates": headings, "review": prompts}


def inspect_svg(file, min_pt=5.8):
    root = ET.parse(file).getroot()
    issues = []
    boxes = []
    faces = set()
    pts = []
    counts = {"images": 0, "text": 0, "gradients": 0, "shadow_filters": 0, "cells": 0}
    unit = {"mm": 72 / 25.4, "cm": 72 / 2.54, "in": 72.0, "pt": 1.0, "px": 0.75}
    width = root.get("width", "")
    vb = root.get("viewBox", "").replace(",", " ").split()
    scale = 0.75
    if len(vb) == 4 and width and not width.endswith("%") and float(vb[2]) > 0:
        scale = num(width) * next((v for s, v in unit.items() if width.endswith(s)), 0.75) / float(vb[2])

    def visit(el, mat, inherited):
        key = el.tag.rsplit("}", 1)[-1]
        if key in ("symbol", "clipPath", "marker", "pattern", "mask"):
            return
        attrs = dict(inherited)
        for k in ("font-size", "font-family", "display", "visibility"):
            if k in el.attrib:
                attrs[k] = el.get(k)
        attrs.update(
            {
                k.strip(): v.strip()
                for k, v in (x.split(":", 1) for x in el.get("style", "").split(";") if ":" in x)
            }
        )
        if attrs.get("display") == "none" or attrs.get("visibility") == "hidden":
            return
        loc = mat @ transform(el.get("transform"))
        if key == "text" or key == "tspan":
            if key == "text":
                counts["text"] += 1
            if "font-family" in attrs:
                faces.add(attrs["font-family"].strip("\"'"))
            size = attrs.get("font-size")
            if size and not size.endswith(("%", "em", "rem")):
                factor = 4 / 3 if size.endswith("pt") else 1
                pts.append(num(size) * factor * scale * float(np.linalg.norm(loc[:2, 1])))
        if key == "image":
            counts["images"] += 1
        if key in ("linearGradient", "radialGradient"):
            counts["gradients"] += 1
        if key in ("feDropShadow", "feGaussianBlur"):
            counts["shadow_filters"] += 1
        if key == "polygon" and el.get("data-tone") is not None:
            counts["cells"] += 1
        if key == "rect":
            x, y, w, h = (num(el.get(q)) for q in ("x", "y", "width", "height"))
            r = num(el.get("rx") or el.get("ry") or attrs.get("rx"))
            if min(w, h) > 0 and min(w, h) * scale >= 5:
                corners = (loc @ np.array([[x, x + w, x + w, x], [y, y, y + h, y + h], [1, 1, 1, 1]]))[:2]
                boxes.append(
                    (
                        el.get("id", "rect-" + str(len(boxes))),
                        *corners.min(1),
                        *corners.max(1),
                        r > 0,
                        2 * r >= 0.86 * min(w, h),
                    )
                )
        for child in el:
            visit(child, loc, attrs)

    visit(root, np.eye(3), {})
    nested = []
    # A bounding-box heuristic only. Ignore dense tables and repeated tiny rects.
    if len(boxes) < 2000:
        for i, (outer, l, t, r, b, rnd, pill) in enumerate(boxes):
            for j, (inner, x, y, u, v, curve, cap) in enumerate(boxes):
                if i == j or not (l < x and t < y and r > u and b > v):
                    continue
                if rnd or curve or (u - x) * (v - y) > 0.24 * (r - l) * (b - t):
                    nested.append(
                        {
                            "outer": outer,
                            "inner": inner,
                            "type": "pill-in-pill" if pill and cap else "nested-frame",
                        }
                    )
    else:
        issues.append("dense rectangle field: inspect nesting manually")
    if nested:
        issues.append(
            "review nested frames: "
            + ", ".join(f"{x['type']} {x['outer']} > {x['inner']}" for x in nested[:5])
        )
    if sum(b[-1] for b in boxes) >= 3:
        issues.append("repeated capsules: check whether each has a semantic role")
    if counts["gradients"] or counts["shadow_filters"]:
        issues.append("gradients or blur: check for decorative effects")
    if pts and min(pts) < min_pt - 0.01:
        issues.append(f"font below the selected {min_pt:g} pt floor")
    if len(faces) > 2:
        issues.append("more than two font families: check consistency and language coverage")
    return {
        **counts,
        "families": sorted(faces),
        "min_pt": round(min(pts), 3) if pts else None,
        "nested": nested[:30],
        "issues": issues,
    }


def inspect_pdf(file, min_pt):
    import pymupdf

    with pymupdf.open(file) as doc:
        fonts = {t[3]: bool(doc.extract_font(t[0])[3]) for pg in doc for t in pg.get_fonts()}
        pts = [
            s["size"]
            for pg in doc
            for b in pg.get_text("dict", flags=0)["blocks"]
            for l in b.get("lines", [])
            for s in l["spans"]
            if s["text"].strip()
        ]
        issues = []
        if not all(fonts.values()):
            issues.append("unembedded PDF font")
        if pts and min(pts) < min_pt - 0.01:
            issues.append("small PDF type")
        return {"fonts": fonts, "min_pt": round(min(pts), 3) if pts else None, "issues": issues}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path)
    p.add_argument("--min-pt", type=float, default=5.8)
    p.add_argument("--strict", action="store_true")
    p.add_argument("--json-out", type=Path)
    args = p.parse_args()
    if args.file.suffix.lower() not in (".pdf", ".svg"):
        p.error("Pass a PDF or SVG.")
    fn = inspect_svg if args.file.suffix.lower() == ".svg" else inspect_pdf
    r = fn(args.file, args.min_pt)
    s = json.dumps(r, indent=2, ensure_ascii=False)
    if args.json_out:
        args.json_out.write_text(s, encoding="utf8")
    print(s)
    if args.strict and r["issues"]:
        raise SystemExit(2)
