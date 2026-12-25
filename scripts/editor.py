"""Offline SVG editor, with a portable sequence of non-destructive overrides."""

import json
from collections import defaultdict

import numpy as np
from art import ROOT, font, mixed


def make_editor(dest, cfg):
    svg = (dest / "figure.svg").read_text(encoding="utf8")
    svg = svg[svg.index("<svg ") :]
    s = (ROOT / "assets" / "editor.html").read_text(encoding="utf8")
    j = json.dumps(cfg, ensure_ascii=False).replace("<", r"\u003c").replace("&", r"\u0026")
    (dest / "edit.html").write_text(
        s.replace("<!--RECIPE-->", j).replace("<!--ART-->", svg), encoding="utf8"
    )


def apply_edits(a, batches):
    if not batches:
        return
    from compose import tone

    lines = dict(a.lines)
    for batch in batches:
        active = {k for e in a.items for k in (*e["path"], e["id"])}
        if set(batch) - active:
            raise ValueError("Edits refer to missing IDs: " + str(set(batch) - active))
        keep = []
        for e in a.items:
            edits = [batch[key] for key in (*e["path"], e["id"]) if key in batch]
            if any(d.get("hide") for d in edits):
                continue
            keep.append(e)
            for d in edits:
                dx, dy = float(d.get("x", 0)), float(d.get("y", 0))
                if "points" in e:
                    e["points"] = (np.array(e["points"]) + [dx, dy]).tolist()
                if "xy" in e:
                    e["xy"] = (np.array(e["xy"]) + [dx, dy]).tolist()
                if "color" in d and e["kind"] != "image":
                    c = a.color(d["color"])
                    if "tone" in e and not d.get("flat"):
                        e["fill"] = tone(c, e["tone"])
                        if e["stroke"] != "none":
                            e["stroke"] = mixed(
                                c, "white", 0.47 if e["path"][-1].endswith("-side") else 0.87
                            )
                        a.groups[e["path"][-2]]["color"] = c
                    else:
                        if e["fill"] != "none":
                            e["fill"] = c
                        if e.get("stroke", "none") != "none" and (
                            e["fill"] == "none" or e["id"].endswith("-base")
                        ):
                            e["stroke"] = c
                if e["kind"] == "text":
                    s = d.get("text", e["text"])
                    if not s.strip():
                        raise ValueError("Use hide to remove text.")
                    _, face, cmap = font(e["family"], e["weight"], e["italic"])
                    if any(ord(ch) not in cmap for ch in s):
                        raise ValueError("Use a matching family in the recipe for " + s)
                    x, y = e["xy"]
                    e["text"] = s
                    e["bbox"] = (
                        np.array(face.getbbox(s, anchor="ls")) * e["size"] / 512 + [x, y, x, y]
                    ).tolist()
        a.items = keep
        for name in list(lines):
            if name in batch:
                edit = batch[name]
                if edit.get("hide"):
                    lines.pop(name)
                else:
                    lines[name] = (np.array(lines[name]) + [edit.get("x", 0), edit.get("y", 0)]).tolist()
    a.lines = list(lines.items())
    boxes = defaultdict(list)
    for e in a.items:
        if "bbox" in e:
            boxes[e["path"][-1]].append(e["bbox"])
    a.text_boxes = [
        (name, [*np.min(lst, axis=0)[:2], *np.max(lst, axis=0)[2:]]) for name, lst in boxes.items()
    ]
    active = {k for e in a.items for k in e["path"]}
    a.groups = {k: v for k, v in a.groups.items() if k in active}
