# Recipe and editing reference

## Reproduce and adapt

Use a fresh output directory per accepted version. Only reuse a directory for a deliberate rebuild. The tool writes known filenames into it. Run `studio.py list`, then `studio.py init attention method.yml` to copy a template. UTF-8 JSON and YAML are accepted. Quote hex colors and text that looks numeric in YAML. Use JSON for scientific notation such as `1e-5` or write `1.0e-5` in YAML. Examples are in [assets/recipes](../assets/recipes/).

```yaml
title: Feature extraction and pooling
source: Illustrative geometry. Substitute dimensions and labels from the manuscript.
canvas: [252, 108]
min_pt: 5.8
seed: 31
palette: {cold: "#174b72", warm: "#a1462b"}
fonts: {body: Lexend, heading: Roboto Serif, math: Roboto Serif}
elements:
  - {kind: stack, id: stem, at: [12, 53], size: [25, 4, 46], grid: [8, 4, 1], pitch: 11, layers: [{name: fixed, count: 2, color: neutral}, {name: trained, count: 4, color: cold}]}
  - {kind: stack, id: map, at: [144, 53], size: [21, 20, 40], grid: [8, 4, 5], color: cold}
  - {kind: arrow, id: forward, points: ["stem:E", "map:W"]}
  - {kind: label, id: depth, at: [52, 13], text: 6 blocks, size: 8}
  - {kind: label, id: symbol, at: [164, 12], text: "F_{6}", role: math, italic: true, size: 9}
  - {kind: label, id: operation, at: [120, 44], text: Project, size: 7.5}
  - {kind: matrix, id: embedding, at: [226, 32], size: [10, 42], values: [[0.2], [0.5], [0.9], [0.3], [0.8], [0.4]], color: warm}
  - {kind: arrow, id: readout, points: ["map:E", "embedding:W"], color: warm}
  - {kind: label, id: pool, at: [206, 44], text: Pool, size: 7.5}
```

The example illustrates projection and pooling. Add a detached residual route only if the method calls for it. Canvas and coordinates are points, from top left, y down. Millimeters to points use `mm × 72 / 25.4`. A recipe's `source` is embedded in the output. Do not put private paths, signed links, credentials or unsupported claims there.

Keep `title` as metadata. The default recipes use local labels. For an intentional multi-panel figure, add just the necessary labels explicitly and record `panel_reason` if useful, for instance “The manuscript compares Fig. 3a and 3b on separate axes”. A short title is a separate choice. Reserve `role: heading` for a necessary heading and use `heading_reason` to document its purpose. Review `structure` in the build report. This advisory does not change the artwork or block genuine panels.

## Drawing vocabulary

Each item has a unique ASCII `id` (start with a letter) and a `kind`. Paint order is list order. Use `ink`, `quiet`, `faint`, `paper`, `cold`, `warm`, `neutral`, `pale`, `dark`, custom palette keys, or quoted RGB hex colors. Change colors globally through `palette`. Keep decorative marks out of the graph.

- **stack** — `at: [left, verticalCenter]`, `size: [frontWidth, projectedDepth, projectedHeight]`, `grid: [rows, columns, depthSlices]`. All three grid counts are positive integers. Use `angles: [azimuth, elevation]` in degrees, e.g. `[43, 15]`. Set `pitch` between successive layers. Width is `frontWidth + projectedDepth + (n−1) × pitch`. Reduce pitch for dense overlap, increase to show individual panels. `layers` contains consecutive series of `name, count, color`, or use a single `color`. `rule` controls fine grid lines. `texture: 0` removes procedural tone variation. Optional `front` is a row-major array matching the front grid, with tones from −1 (dark) through 0 (base) to 1 (white). For measured values prefer a calibrated matrix and specify the mapping. Never call a lit face or seeded pattern a measured activation.
- **matrix** — `at` is the top left. Supply `size: [width, height]`, `values` in rows. Each cell can hold a color string, a unit intensity (0 white to 1 base color), or null for a hole. `gap` defaults to 1 pt. Use `labels` of the same shape, `font_size`, `color` and optional `stroke, rule`. One row gives a strip, one column a descriptor. A mask, selected membership and a normalized probability require distinct semantics.
- **graph** — `nodes: [[x, y, optionalColor], ...]` and `links: [[indexA, indexB], ...]`. Indices start at zero. Set `radius`, `rule` and `stroke`. Use separate arrows to indicate direction.
- **line / arrow** — `points` is a sequence of coordinates or previously built object ports. Use `name:N`, `S`, `W`, `E`, `C` or corners such as `NE`. Cardinal ports have 1.6 pt clearance. Add elbow coordinates for routing. Options include `color`, `width`, `dash: [3, 2]`, `head: 4` and `start: true` for two arrowheads. Direct the final segment precisely. Lines are editable after export, without a live link to their endpoints.
- **label** — `at` is an optical center. Set `align` to left, center or right. Set `role` to heading, body or math, with `size`, `weight` (400, 600 or 700), `italic`, `family` and `color`. Use `Li_{6}PS_{5}Cl` and `10^{−3}` for editable script runs. Use separate labels for separate lines. For CJK use `fonts.cjk` with an installed family. If mixed scripts exceed two families, review the report and select compatible roles.
- **tex** — Tectonic/XeLaTeX typesets a restricted set of labels using the bundled Roboto Serif. Supply single-quoted YAML such as `text: 'Li\sub{3}N, \var{E}\sub{a}'`. Supported macros are `\sub`, `\supx`, `\var`, `\textit` and `\textbf`. The compiler maps TeX baselines back to independently editable glyph runs. It rejects arbitrary commands and raw math syntax. For complex formulae, typeset a trusted project-local LaTeX snippet separately, preserve its source and disclose any outlined symbols.
- **circle / polygon** — use `at, radius` or `points`, then `fill, stroke, lw`. Supply null for no paint. Use a plus junction for addition and brackets for ranges. Avoid decorative buttons.
- **physical** — see [physical.md](physical.md). An embedded RGBA capture stays separate from each annotation.

## Plots

Each `intervals` or `xy` panel additionally requires its own `source` and exports the numeric rows to `data-sources.json`. Give `at`, `size`, `xlim`, `xticks`, and `xlabel` including units. Supply the source table alongside the generated JSON. Ticks may be numbers or `[value, "formatted label"]`. Check the label against the number.

- `intervals` uses `rows` of `{name, lo, hi, color}`. Optional `show_lo`, `lo_text` and `hi_text` handle limits. For a right-censored interval, use the visible edge as `hi` and preserve the ≥ mark in `hi_text`. Describe the bound in `source`. Leave space at the left for names and at the right for values.
- `xy` uses `ylim`, `yticks`, optional `logx/logy` and `series` of `{name, points, color, label_at}`. Each point is a raw `[x,y]` pair. Log values must be positive. Add `marker: square`, `align: right` or `dash` as needed. `join: true` connects the given order. This does not fit a model. Add the y quantity and units as a visible label. Never reorder or drop inconvenient observations.
- For uncertainty, statistical tests, heatmap scales or specialized plots that exceed these primitives, write a project-local driver. Keep the source table untouched. Use the shared `Art` methods in `scripts/art.py`, or Matplotlib with `svg.fonttype = "none"`, `pdf.fonttype = 42` and explicit print dimensions. Never replace numerical evidence with a decorative reconstruction.

## Editing, replay and limits

On a `stack`, use an optional boolean array `front_mask` with the same shape as `front`. True draws a slash for a disallowed pair. Set `mask_color` and `mask_width` on the stack if needed. Each slash belongs to its face and moves with the head. Set the array on a layer series to override the stack-wide mask. Never infer masking from a pale weight alone.

`figure.svg` contains groups named by stack, layer, face and grid location. For example `encoder-L03-front-r04c02` is row 4, column 2 of the third slab. Occluded cells remain selectable after ungrouping or hiding a neighbor. The PNG preview is rasterized from the actual PDF. `--pptx` builds native freeform shapes, text and groups using python-pptx. Large grids increase slide size and editing cost. For true 3D, the physical plate is one image per scene in every layout format.

Open `edit.html` locally. Click a text run, connector or slab. Alt-click a cell. Move with arrow keys, use the side panel to edit, and save SVG plus JSON. Hidden objects are removed on export. The editor changes geometry without changing model semantics or updating numerical values. Review downstream labels and routes after changing counts or spacing. In a data plot, edit values in the source table rather than moving a mark. Use `studio.py build edited.json --out next --strict --pptx`. The saved `edits` target stable IDs. Keep them when revising colors or labels. Reconcile or drop stale overrides when replacing geometry.

`--draft` uses reduced physical samples and 180 dpi. Final PNG defaults to 600 dpi, overridable with `--dpi`. `--no-editor` skips HTML. `--strict` exits 2 on reported issues after writing inspection artifacts. `review.py` can flag nested SVG rectangles, pills, effects and small visible type. It estimates simple transforms and inline styles. It cannot infer semantic grouping from arbitrary paths, linked stylesheets or outlined text. Inspect the actual figure even if automated checks pass.
