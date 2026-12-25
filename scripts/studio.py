"""Local command line entry point. Never writes to the skill folder."""

import sys

sys.dont_write_bytecode = True
import argparse
import json
import os
import shutil
from pathlib import Path

import yaml
from art import FONTS, ROOT, save_json
from compose import compile_recipe

RECIPES = ROOT / "assets" / "recipes"


def generate(cfg, dest, options):
    dest = Path(dest).resolve()
    if dest.is_relative_to(ROOT):
        raise ValueError("Choose an output directory outside the installed skill.")
    if options.dpi is not None and not 36 <= options.dpi <= 2400:
        raise ValueError("Choose an explicit DPI from 36 to 2400.")
    dest.mkdir(parents=True, exist_ok=True)
    # Store a fully specified, reloadable version, including overrides.
    a = compile_recipe(cfg, dest, options.draft, options.reuse, options.bake)
    save_json(dest / "source.json", cfg)
    report = a.finish(dest, options.dpi or (180 if options.draft else 600))
    if not options.no_editor:
        from editor import make_editor

        make_editor(dest, cfg)
    if options.pptx:
        from slides import presentation

        presentation(a, dest / "editable.pptx")
    if options.strict and report["issues"]:
        raise SystemExit(2)
    return report


def load_recipe(name):
    path = Path(name)
    if not path.is_file():
        path = RECIPES / (name + ".yml")
    if not path.is_file():
        raise ValueError("Unknown recipe. Run studio.py list.")
    text = path.read_text(encoding="utf-8-sig")
    return json.loads(text) if path.suffix.lower() == ".json" else yaml.safe_load(text)


def direct(args):
    n = args.layers
    frozen = args.frozen
    if not 0 <= frozen <= n or n < 1:
        raise ValueError("Require 0 <= frozen <= layers and at least one layer")
    layers = [
        {"name": label, "color": c, "count": k}
        for k, c, label in [(frozen, "neutral", "frozen"), (n - frozen, args.color, "adapted")]
        if k
    ]
    w, d, h = args.size
    import math

    az, el = map(math.radians, args.angles)
    if not 0 < az < math.pi / 2:
        raise ValueError("Check azimuth")
    height = h + (w * math.tan(az) + d / math.tan(az)) * math.sin(el) + 14
    width = w + d + (n - 1) * args.pitch + 14
    return {
        "title": "Editable network layers",
        "canvas": [width, height],
        "seed": args.seed,
        "source": "Schematic network. Cell tones are illustrative, not recorded activations.",
        "elements": [
            {
                "id": "encoder",
                "kind": "stack",
                "at": [7, height / 2],
                "size": [w, d, h],
                "grid": [args.rows, args.cols, args.slices],
                "pitch": args.pitch,
                "layers": layers,
                "angles": args.angles,
            }
        ],
    }


def main():
    p = argparse.ArgumentParser(description="Paper Figure Studio")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    d = sub.add_parser("doctor")
    d.add_argument(
        "--gpu", type=Path, metavar="OUT", help="Require a real path trace and write evidence here"
    )
    cp = sub.add_parser("init")
    cp.add_argument("recipe")
    cp.add_argument("file", type=Path)
    make = sub.add_parser("build")
    make.add_argument("recipe", help="Built-in name or YAML/JSON path")
    short = sub.add_parser("stack")
    for q in (make, short):
        q.add_argument("--out", required=True, type=Path)
        q.add_argument("--dpi", type=int)
        q.add_argument("--reuse", action="store_true", help="Reuse matching physical scene caches")
        q.add_argument("--draft", action="store_true")
        q.add_argument("--strict", action="store_true")
        q.add_argument("--no-editor", action="store_true")
        q.add_argument("--pptx", action="store_true")
        q.add_argument(
            "--bake",
            action="store_true",
            help="Trace 3D stacks and store per-cell colours in editable vectors.",
        )
    for k, v in [("layers", 12), ("frozen", 4), ("rows", 16), ("cols", 8), ("slices", 1), ("seed", 17)]:
        short.add_argument("--" + k, type=int, default=v)
    short.add_argument(
        "--size", type=float, nargs=3, default=[52, 6, 105], metavar=("WIDTH", "DEPTH", "HEIGHT")
    )
    short.add_argument("--pitch", type=float, default=20)
    short.add_argument("--angles", type=float, nargs=2, default=[43, 15], metavar=("AZ", "EL"))
    short.add_argument("--color", default="#245884")
    options = p.parse_args()
    if options.cmd == "list":
        for file in sorted(RECIPES.glob("*.yml")):
            print(file.stem, "-", load_recipe(file)["title"])
    elif options.cmd == "doctor":
        import hashlib
        import importlib.metadata as md
        import platform

        print("Python", platform.python_version())
        for dep in (
            "numpy",
            "matplotlib",
            "Pillow",
            "PyMuPDF",
            "PyYAML",
            "scipy",
            "python-pptx",
            "shapely",
        ):
            try:
                print(dep, md.version(dep))
            except md.PackageNotFoundError:
                print(dep, "not installed")
        print(
            "Tectonic", os.environ.get("TECTONIC") or shutil.which("tectonic") or "optional, unavailable"
        )
        digests = json.loads((FONTS / "origin.json").read_text(encoding="utf8"))["sha256"]
        for name, value in digests.items():
            if hashlib.sha256((FONTS.parent / name).read_bytes()).hexdigest() != value:
                raise RuntimeError(f"Font checksum mismatch: {name}")
        print(len(digests), "font and license hashes OK")
        if options.gpu:
            from gpu import probe

            probe(options.gpu)
    elif options.cmd == "init":
        if options.recipe not in [f.stem for f in RECIPES.glob("*.yml")]:
            raise ValueError("Select a built-in recipe using studio.py list.")
        template = RECIPES / (options.recipe + ".yml")
        if options.file.exists():
            raise FileExistsError(options.file)
        options.file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(template, options.file)
    else:
        cfg = direct(options) if options.cmd == "stack" else load_recipe(options.recipe)
        generate(cfg, options.out, options)


if __name__ == "__main__":
    main()
