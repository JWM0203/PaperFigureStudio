"""Run noninteractive, CPU-only semantic and export regression tests."""

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from review import inspect_pdf, inspect_svg, review_structure
from section import geometry, hemisphere
from studio import generate, load_recipe


def check(dest):
    for name in ("network", "neighbors", "coating", "attention", "shell"):
        scan = review_structure(load_recipe(name))
        assert not scan["panel_candidates"] and not scan["heading_candidates"], (name, scan)
    views = load_recipe("shell")["scenes"]
    r, axis, centers = geometry(views["section"])
    exploded_r, direction, spread = geometry(views["pieces"])
    assert np.allclose(r, exploded_r) and np.allclose(centers, 0)
    assert np.all(np.diff(spread @ direction) > 0)
    assert np.allclose([r[1] - r[0], r[3] - r[2]], [0.152, 0.146])
    for inner, outer in (r[1:3], r[3:5]):
        v, f, n = hemisphere(centers[0], axis, inner, outer, 48)
        assert np.isfinite(v).all() and np.allclose(np.linalg.norm(n, axis=1), 1)
        a, b, c = v[f].transpose(1, 0, 2)
        assert np.all((np.cross(b - a, c - a) * n[f[:, 0]]).sum(axis=1) > 0)
    for bad in ({"radii": [1, 2, 2, 4, 5]}, {"axis": [0, 0, 0]}, {"offsets": [-1, 2]}):
        try:
            geometry({**views["section"], **bad})
        except ValueError:
            continue
        raise AssertionError(bad)
    print("PASS: section gaps, offsets, mesh normals and invalid geometry")
    probe = {
        "elements": [
            {"kind": "label", "role": "math", "text": "b", "id": "coefficient"},
            {"kind": "label", "text": "A", "id": "sample"},
            {"kind": "label", "role": "heading", "text": "(a)", "id": "panel-a"},
            {"kind": "label", "role": "heading", "text": "Condition", "id": "caption"},
        ]
    }
    review = review_structure(probe)
    assert review["panel_candidates"] == ["panel-a"] and review["heading_candidates"] == ["caption"]
    assert len(review["review"]) == 2
    probe["panel_reason"] = "Independent experiments referenced in the manuscript"
    assert len(review_structure(probe)["review"]) == 1
    probe["heading_reason"] = "The two conditions require explicit names"
    assert not review_structure(probe)["review"] and len(probe["elements"]) == 4
    print("PASS: continuous defaults, intentional panel locators, local labels and math")
    opt = argparse.Namespace(
        dpi=150, draft=True, reuse=False, bake=False, no_editor=False, pptx=True, strict=True
    )
    recipe = load_recipe("attention")
    els = {e["id"]: e for e in recipe["elements"]}
    scores = np.tril(np.asarray(els["scores"]["labels"], dtype=float))
    weights = scores / scores.sum(1, keepdims=True)
    assert np.allclose(
        weights, np.asarray([[float(q or 0) for q in row] for row in els["attention"]["labels"]])
    )
    assert np.allclose(
        weights @ np.asarray(els["values"]["labels"]), np.asarray(els["outputs"]["labels"], float)
    )
    generate(recipe, dest / "attention", opt)
    network = load_recipe("network")
    r = generate(network, dest / "network", opt)
    assert (
        r["editable_cells"] == 1488
        and r["raster_images"] == 0
        and r["gradients"] == 0
        and r["text_runs"] > 10
    )
    assert not inspect_pdf(dest / "network" / "figure.pdf", 5.8)["issues"]
    with ZipFile(dest / "network" / "editable.pptx") as z:
        slide = ET.fromstring(z.read("ppt/slides/slide1.xml"))
        assert not slide.findall(".//{*}pic") and len(slide.findall(".//{*}sp")) > 1488
        assert any(q.get("name") == "encoder-L03" for q in slide.findall(".//{*}cNvPr"))
    opt.pptx = False
    slab = next(e for e in network["elements"] if e["id"] == "encoder")
    mask = np.zeros(slab["grid"][:2], dtype=bool)
    mask[0, 1] = True
    slab["front_mask"] = mask.tolist()
    network["edits"] = [
        {"encoder-L01": {"hide": True}, "encoder-L02-front-r02c02": {"flat": True, "color": "#ba3916"}}
    ]
    r = generate(network, dest / "edit", opt)
    assert r["editable_cells"] == 1372
    dom = ET.parse(dest / "edit" / "figure.svg")
    assert dom.find('.//*[@id="encoder-L02-front-r02c02"]').get("fill") == "#ba3916"
    assert dom.find('.//*[@id="encoder-L01"]') is None
    assert dom.find('.//*[@id="encoder-L01-front-mask-01-02"]') is None
    assert dom.find('.//*[@id="encoder-L02"]//*[@id="encoder-L02-front-mask-01-02"]') is not None
    assert dom.find('.//*[@id="encoder-L02-front-r12c08"]') is not None
    bad = dest / "negative.svg"
    bad.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="100pt" viewBox="0 0 100 50"><rect x="0" y="0" width="98" height="48" rx="24"/><rect x="8" y="8" width="75" height="24" rx="12"/><text x="20" y="12" font-size="4">t</text></svg>',
        encoding="utf8",
    )
    audit = inspect_svg(bad)
    assert audit["nested"][0]["type"] == "pill-in-pill" and audit["min_pt"] == 4 and len(audit["issues"]) >= 2
    print(
        "PASS: arithmetic, editable vectors, Office groups, embedded PDF fonts, hidden geometry, negative control"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    p = argparse.ArgumentParser()
    p.add_argument("out", type=Path)
    check(p.parse_args().out.resolve())
