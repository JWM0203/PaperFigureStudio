"""Directly labelled interval and XY panels with explicit numeric provenance."""

import math


def chart(a, e):
    name = e["id"]
    x, y = e["at"]
    w, h = e["size"]
    bottom = y + h
    if not e.get("source"):
        raise ValueError("Each data panel needs a source. Do not synthesize results.")
    a.provenance[name] = {
        "source": e["source"],
        "kind": e["kind"],
        "data": e.get("rows", e.get("series")),
    }

    def scale(domain, log=False):
        def v(x):
            if not math.isfinite(x) or (log and x <= 0):
                raise ValueError("Invalid value or log domain in " + name)
            return math.log10(x) if log else x

        lo, hi = map(v, domain)
        if lo >= hi:
            raise ValueError("Specify ascending axis limits")

        def norm(q):
            if not lo <= v(q) <= hi:
                raise ValueError("Value outside domain in " + name)
            return (v(q) - lo) / (hi - lo)

        return norm

    xx = scale(e["xlim"], e.get("logx", False))
    X = lambda q: x + w * xx(q)
    a.arrow(name + "-x-axis", [[x, bottom], [x + w, bottom]], width=0.65, head=0)

    def tick(q):
        return q if isinstance(q, list) else (q, f"{q:g}")

    for i, p in enumerate(e["xticks"]):
        v, s = tick(p)
        u = X(v)
        a.arrow(name + "-xt-" + str(i), [[u, bottom], [u, bottom + 3]], width=0.55, head=0)
        a.text(name + "-xl-" + str(i), u, bottom + 9, s, size=7.7, color="quiet")
    a.text(name + "-axis-label", x + w / 2, bottom + 23, e["xlabel"], size=8.4)
    if e["kind"] == "intervals":
        rows = e["rows"]
        row = h / len(rows)
        for i, d in enumerate(rows):
            k = f"{name}-row-{i + 1}"
            v = y + (i + 0.5) * row
            lo, hi = d["lo"], d["hi"]
            if not lo < hi:
                raise ValueError("Expected a nonempty interval in " + k)
            l, r = X(lo), X(hi)
            a.group(k, role="interval")
            thick = min(10, row * 0.47)
            a.box(k, k + "-bar", l, v - thick / 2, r - l, thick, fill=d.get("color", "cold"))
            a.text(k + "-label", x - e.get("inset", 6), v, d["name"], size=8.4, align="right", parent=k)
            if d.get("show_lo", True):
                a.text(
                    k + "-lo", l - 3, v, d.get("lo_text", f"{lo:g}"), size=7.65, align="right", parent=k
                )
            a.text(k + "-hi", r + 3, v, d.get("hi_text", f"{hi:g}"), size=7.65, align="left", parent=k)
    else:
        yy = scale(e["ylim"], e.get("logy", False))
        Y = lambda v: y + h * (1 - yy(v))
        a.arrow(name + "-y-axis", [[x, bottom], [x, y]], width=0.65, head=0)
        for i, p in enumerate(e["yticks"]):
            v, s = tick(p)
            u = Y(v)
            a.arrow(name + "-yt-" + str(i), [[x - 3, u], [x, u]], width=0.55, head=0)
            a.text(name + "-yl-" + str(i), x - 6, u, s, size=8.1, color="quiet", align="right")
        for i, series in enumerate(e["series"]):
            k = f"{name}-curve-{i + 1}"
            c = series["color"]
            xy = [[X(u), Y(v)] for u, v in series["points"]]
            if series.get("join", False):
                a.arrow(
                    k + "-trace",
                    xy,
                    head=0,
                    color=c,
                    width=series.get("width", 1.1),
                    dash=series.get("dash"),
                )
            a.group(k, role="data")
            for j, (u, v) in enumerate(xy):
                if series.get("marker") == "square":
                    a.box(
                        k,
                        k + "-pt-" + str(j),
                        u - 1.9,
                        v - 1.9,
                        3.8,
                        3.8,
                        fill="paper",
                        stroke=c,
                        lw=0.83,
                    )
                else:
                    a.dot(k, k + "-pt-" + str(j), u, v, 2.25, fill=c, stroke="paper", lw=0.55)
            a.text(
                k + "-label",
                *series["label_at"],
                series["name"],
                color=c,
                size=8.4,
                align=series.get("align", "left"),
                parent=k,
            )
    return [x, y, x + w, y + h]
