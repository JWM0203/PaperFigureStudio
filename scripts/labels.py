"""Real XeLaTeX labels, reconstructed as selectable Matplotlib text runs.
Only the *generated type specimen* is read by PyMuPDF, never a source PDF.
The same TeX baselines are used by the vector and raster backends.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "assets" / "fonts"
HEADER = r"""\documentclass[10pt]{article}
\usepackage{fontspec}
\setmainfont{RobotoSerif}[Path=./,Extension=.ttf,UprightFont=*-Regular,ItalicFont=*-Italic,BoldFont=*-Bold,BoldItalicFont=*-BoldItalic]
\pagestyle{empty}
\setlength{\textwidth}{760pt}
\setlength{\paperwidth}{1040pt}
\setlength{\textheight}{275pt}
\setlength{\paperheight}{500pt}
\newcommand{\sub}[1]{\textsubscript{#1}}
\newcommand{\supx}[1]{\textsuperscript{#1}}
\newcommand{\var}[1]{\textit{#1}}
\begin{document}
"""


def make_tex(strings):
    return (
        HEADER
        + "\n".join(r"\noindent\hbox{" + s + r"}\par\clearpage" for s in strings)
        + "\n\\end{document}\n"
    )


def read_pages(strings, pdf):
    data = {}
    with pymupdf.open(pdf) as book:
        assert len(strings) == len(book), (len(strings), len(book))
        for s, pg in zip(strings, book):
            spans = []
            for b in pg.get_text("rawdict", flags=pymupdf.TEXT_PRESERVE_WHITESPACE)["blocks"]:
                for line in b.get("lines", []):
                    for span in line["spans"]:
                        glyphs = span["chars"]
                        # PDF space inference can put a leading synthetic space
                        # on the PREVIOUS subscript's baseline. Use the actual
                        # first typeset glyph for origin and keep word spacing.
                        while glyphs and glyphs[0]["c"].isspace():
                            glyphs = glyphs[1:]
                        if not glyphs:
                            continue
                        spans.append(
                            dict(span, origin=glyphs[0]["origin"], text="".join(c["c"] for c in glyphs))
                        )
            x0, y0 = spans[0]["origin"]
            em = max(t["size"] for t in spans)
            width = (max(t["bbox"][2] for t in spans) - x0) / em
            runs = []
            for t in spans:
                x, y = t["origin"]
                if "RobotoSerif" not in t["font"].replace(" ", ""):
                    raise ValueError("Unexpected glyph face: " + t["font"])
                text = t["text"].replace("\xa0", " ")
                if "�" in text:
                    raise RuntimeError(s)
                runs.append(
                    {
                        "text": text,
                        "x": (x - x0) / em,
                        "y": (y - y0) / em,
                        "em": t["size"] / em,
                        "italic": "Italic" in t["font"],
                        "bold": "Bold" in t["font"],
                    }
                )
            data[s] = {"width": width, "runs": runs}
    return data


def compile_labels(labels, folder, force=False):
    import re

    for s in labels:
        cleaned = re.sub(r"\\(?:var|sub|supx|textit|textbf)(?=\{)", "", s)
        if any(t in cleaned for t in ("\\", "%", "$", "&", "#", "_", "^", "~", "\n", "\r")):
            raise ValueError("Use plain Unicode and the supported braced label macros only.")
        level = 0
        for char in cleaned:
            level += (char == "{") - (char == "}")
            if level < 0:
                raise ValueError("Unbalanced TeX label")
        if level:
            raise ValueError("Unbalanced TeX label")
    folder = Path(folder)
    folder.mkdir(exist_ok=True, parents=True)
    strings = list(dict.fromkeys(labels))
    src = make_tex(strings)
    digest = hashlib.sha256(src.encode()).hexdigest()
    out = folder / "labels.json"
    if out.exists() and not force:
        history = json.loads(out.read_text(encoding="utf8"))
        if history.get("format") == 2 and history["tex_sha256"] == digest:
            return history["layouts"]
    (folder / "labels.tex").write_text(src, encoding="utf8")
    exe = os.environ.get("TECTONIC") or shutil.which("tectonic")
    if not exe:
        raise RuntimeError("Tectonic required to recompile labels. See references/recipes.md.")
    # Tectonic may prefer ASCII paths on some Windows installations.
    with tempfile.TemporaryDirectory(prefix="paper_tex_") as temp:
        temp = Path(temp)
        for file in FONTS.glob("RobotoSerif*.ttf"):
            shutil.copyfile(file, temp / file.name)
        shutil.copyfile(folder / "labels.tex", temp / "labels.tex")
        proc = subprocess.run(
            [exe, "labels.tex"], cwd=temp, check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
        )
        log = proc.stdout.decode("utf-8", "replace")
        (folder / "build.log").write_text(log, encoding="utf-8")
        if proc.returncode or "Missing character" in log:
            raise RuntimeError(log[-2000:])
        shutil.copyfile(temp / "labels.pdf", folder / "labels.pdf")
    data = read_pages(strings, folder / "labels.pdf")
    out.write_text(
        json.dumps({"format": 2, "tex_sha256": digest, "layouts": data}, ensure_ascii=False, indent=2),
        encoding="utf8",
    )
    print("XeLaTeX compiled", len(data), "distinct labels", flush=True)
    return data
