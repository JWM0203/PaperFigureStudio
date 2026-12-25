"""Native PowerPoint groups. Keep every face and cell even if it is occluded."""

from itertools import groupby

from art import font
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Pt


def rgb(c):
    return RGBColor.from_string(c.lstrip("#").upper())


def presentation(a, file):
    deck = Presentation()
    scale = min(9_000_000 / a.w, 6_650_000 / a.h)
    # The format minimum is 1 inch. Add central whitespace for extreme aspect ratios.
    deck.slide_width = max(914400, round(a.w * scale))
    deck.slide_height = max(914400, round(a.h * scale))
    dx = (deck.slide_width - a.w * scale) / 2
    dy = (deck.slide_height - a.h * scale) / 2

    def length(v):
        return round(v * scale)

    def point(x, y):
        return round(x * scale + dx), round(y * scale + dy)

    slide = deck.slides.add_slide(deck.slide_layouts[6])
    shapes = slide.shapes
    shapes.turbo_add_enabled = True
    faces = {"Lexend": "Calibri", "Roboto Serif": "Cambria", **a.cfg.get("office_fonts", {})}

    def item(e):
        typ = e["kind"]
        if typ == "image":
            shape = shapes.add_picture(e["file"], *point(*e["xy"]), length(e["w"]), length(e["h"]))
        elif typ == "text":
            runs = e.get("runs", [e])
            x = e["xy"][0]
            ref = max(runs, key=lambda p: p["size"])
            y = ref["xy"][1]
            size = ref["size"]
            advance = sum(
                font(q["family"], q["weight"], q["italic"])[1].getlength(q["text"]) * q["size"] / 512
                for q in runs
            )
            width = advance + size * 0.47
            shape = shapes.add_textbox(
                *point(x - (width - advance) / 2, y - size * 0.97), length(width), length(size * 1.27)
            )
            tf = shape.text_frame
            tf.word_wrap = False
            tf.auto_size = MSO_AUTO_SIZE.NONE
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            p.space_before = p.space_after = Pt(0)
            for q in runs:
                r = p.add_run()
                r.text = q["text"]
                r.font.name = faces.get(q["family"], q["family"])
                r.font.size = length(size * 1.03)
                r.font.bold = q["weight"] >= 600
                r.font.italic = q["italic"]
                r.font.color.rgb = rgb(q["fill"])
                if q["size"] < size * 0.92:
                    r._r.get_or_add_rPr().set("baseline", "-22500" if q["xy"][1] > y else "30000")
        else:
            if typ == "circle":
                x, y = e["xy"]
                r = e["r"]
                shape = shapes.add_shape(
                    MSO_SHAPE.OVAL, *point(x - r, y - r), length(2 * r), length(2 * r)
                )
            else:
                pts = [point(x, y) for x, y in e["points"]]
                ff = shapes.build_freeform(*pts[0])
                ff.add_line_segments(pts[1:], close=typ == "polygon")
                shape = ff.convert_to_shape()
            # Remove theme effects from all drawing shapes.
            for style in shape._element.xpath("./p:style"):
                shape._element.remove(style)
            if e["fill"] == "none":
                shape.fill.background()
            else:
                shape.fill.solid()
                shape.fill.fore_color.rgb = rgb(e["fill"])
            if e["stroke"] == "none":
                shape.line.fill.background()
            else:
                shape.line.color.rgb = rgb(e["stroke"])
                shape.line.width = length(e["lw"])
                if e.get("dash"):
                    shape.line.dash_style = MSO_LINE_DASH_STYLE.DASH
        shape.name = e["id"]
        return shape

    def level(elements, i):
        result = []
        for key, chunk in groupby(elements, lambda el: el["path"][i] if len(el["path"]) > i else None):
            if key is None:
                chunk = list(chunk)
                if len(chunk) > 1 and all(el["kind"] == "text" for el in chunk):
                    result.append(item(dict(chunk[0], runs=chunk)))
                else:
                    result.extend(item(el) for el in chunk)
                continue
            members = level(chunk, i + 1)
            if len(members) == 1 and members[0].has_text_frame and members[0].text:
                obj = members[0]
            else:
                obj = shapes.add_group_shape(members)
                shapes.turbo_add_enabled = True
            obj.name = key
            result.append(obj)
        return result

    level(a.items, 0)
    # Freeforms and text boxes use different ID allocators in python-pptx.
    # Nothing in this fresh slide refers to shape IDs (all paths are freeforms).
    # Assign stable, noncolliding IDs in final document order.
    for i, node in enumerate(slide._element.xpath(".//p:cNvPr"), 1):
        node.set("id", str(i))
    deck.core_properties.title = a.cfg["title"]
    deck.core_properties.subject = a.cfg["source"][:245]
    deck.core_properties.author = "Paper Figure Studio"
    deck.save(file)
    from xml.etree import ElementTree as ET
    from zipfile import ZipFile

    with ZipFile(file) as z:
        root = ET.fromstring(z.read("ppt/slides/slide1.xml"))
        ids = [e.attrib["id"] for e in root.findall(".//{*}cNvPr")]
        if len(ids) != len(set(ids)):
            raise RuntimeError("Duplicate PowerPoint shape IDs.")
    print("Native slide objects including groups:", len(ids) - 1)
