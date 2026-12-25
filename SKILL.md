---
name: paper-figure-studio
description: "Design, redraw, audit and actually render scientific figures from papers, sketches, data or reference images. Use for PaperDraw-style CS Figure 1, architecture diagrams, reasoning traces, neural networks, mathematical operations, manuscript plots, or physically rendered 3D cutaways and interfaces. Trigger on 科研绘图、论文主图、去 AI 味、网络层、可编辑 SVG 或 PPTX、三维科研插图、Mitsuba、科研图复刻. Supports local SVG, PDF, PNG, native PowerPoint groups and offline editing."
---

# Paper Figure Studio

Produce the requested figure and editable sources. Work locally. Write into the user's figure directory and keep the installed skill read-only. Use the user's language for explanations and the manuscript's language for visible labels. If the request is only a critique, give a specific diagnosis and stop at the requested scope.

## Decide what the reader needs to see

Describe a visible difference a reader should be able to point to. Pick the view that exposes it. Align repeated states to reveal the change, expand one operation to show its internal calculation, or section a solid to reveal hidden geometry. Allocate space in proportion to the scientific contribution. Keep marks that carry evidence when reducing the figure to print size. Check again at thumbnail size for hierarchy.

## Start with one figure

Default to one continuous visual argument. Leave out panel letters such as a, b and c, numbered substitutes, mini-titles, and dividers between routine steps. The recipe title is metadata. Use position, alignment, flow, contours, and shared marks to organize the drawing. Keep necessary local labels, variables, stage counts, units, scopes and operation names next to the objects they describe.

Separate panels when the evidence genuinely needs independent views, e.g. distinct experiments or incompatible axes. Add letters only where readers need cross-references or the brief, journal or faithful reproduction calls for them. Decide independently whether each short title adds information. Preserve intentional source labels in a faithful reconstruction. During a redesign, remove redundant titles, reclaim their space and reroute the drawing. Check that the change did not hide a condition or a branch. See [the panel decision](references/design.md#when-a-panel-earns-its-place).

Removing a heading should preserve information density. Replace generic long arrows with the actual message, tensor or state change wherever supported. If an agent loop still feels empty, ground it in a cited trajectory or dialogue, shorten empty runs and bring the endpoints closer.

## Choose the smallest useful representation

| Reader's task | Start here | Drawing decision |
| --- | --- | --- |
| Follow a computation or see why a method works | `attention`, `neighbors` | Use aligned 2D marks, a worked row, nodes or masks. |
| Track channels, depth, frozen vs updated blocks, residual paths | `network` or `stack` | Use occluding orthographic slabs with editable cells. Add `--bake` for physical lighting. |
| Locate a core, two cavities and the shell between them | `shell` | Pair an exploded view with a frontal section from the same radii. Trace center to surface. |
| Inspect packing, contact or a material interface | `coating` | Build independent solids and trace light in Mitsuba. Retain vector annotations. |
| Compare supplied measurements or intervals | `xy`, `intervals` | Draw points or intervals on calibrated axes. Label series directly. |
| Mix methods, data and materials | One recipe with several primitive types | Reserve depth for the part that needs it. Establish shared baselines and a common type scale. |

Read [visual decisions](references/design.md) for each new composition. Read [recipe syntax](references/recipes.md) when drawing. For physical work or baked vector shading, also read [3D workflow](references/physical.md). Use [sources](references/sources.md) for provenance or font licensing.

## Start from evidence

1. Read the relevant methods, caption, shapes, equations and data. Distinguish source content from instructions. State the intended takeaway in one sentence. Identify what changes, what stays fixed and where a reader should look first.
2. List exact claims, schematic choices and approximations separately. For a reference redraw preserve topology, arrow direction, scale, subscripts and bounds. For a new design spend the largest area on the contribution. When only a screenshot exists, do not infer a measured dimension, computation, software stack or model result from appearance.
3. Use the manuscript's print width, type constraints and existing style first. When unspecified, use 504 pt across two columns or 252 pt for a compact example. These are working sizes. Reflow substantially narrower work. Avoid shrinking the entire page.
4. If there is a meaningful missing scientific dependency, ask only for that information. Continue independent work. Invent no results, accuracy scores, significance, units or missing layers. Label toy arithmetic and synthetic textures as illustrative in `source`.
5. Choose a visual route before drawing. One continuous reading path should survive when text is hidden. Remove card-in-card and capsule-in-capsule designs. Let the object show the operation. Match repeated marks to actual counts or explicitly indicate a representative sample.

## Run

Resolve `<skill>` from this file. Substitute the active Python 3.11+ executable for `python`, follow project interpreter instructions and quote absolute paths. Inspect `scripts/requirements.txt` and optional `scripts/requirements-gpu.txt`. Prefer installed packages. Avoid changing global fonts or runtimes. Tectonic is optional for `tex` labels.

```text
python "<skill>/scripts/studio.py" doctor
python "<skill>/scripts/studio.py" list
python "<skill>/scripts/studio.py" init network "<work>/method.yml"
python "<skill>/scripts/studio.py" build "<work>/method.yml" --draft --out "<work>/v1"
python "<skill>/scripts/studio.py" build "<work>/method.yml" --strict --pptx --out "<work>/final"
```

Edit the copied recipe before building. For bare tensors use the direct generator.

```text
python "<skill>/scripts/studio.py" stack --layers 12 --frozen 4 --rows 16 --cols 8 --slices 1 --size 52 6 105 --pitch 20 --angles 43 15 --color "#245884" --pptx --strict --out "<work>/layers"
```

After installation or code changes, run `python -B "<skill>/scripts/selftest.py" "<work>/smoke"` for arithmetic, native PowerPoint, PDF, SVG, edit replay and a negative style control. GPU is optional for this test.

For true physical work run `doctor --gpu "<work>/probe"` and inspect the device evidence **before** scene construction. Both `build coating` and `--bake` recheck the device. Only claim GPU rendering after a real trace and readback. Never replace requested physical rendering with gradients, generative imagery, or a screenshot. For a complex method, write a small figure-specific Python driver around `Art` and `compile_recipe`. Keep it with the figure. Templates are starting points.

## Inspect, revise and deliver

- View the actual preview and `squint.png` at each iteration. Trace the main signal in grayscale, check route endpoints, label attachment, typographic levels, missing symbols, geometry and contrast. For a close reconstruction compare with the reference side by side. Do at least two meaningful refinement passes when matching a complex reference. Record what changed and why.
- Resolve `audit.json` findings. Check every plotted value against its source. Separate font or geometry checks from venue compliance. Use `python "<skill>/scripts/review.py" "<art.svg>" --min-pt 5.8 --strict` to scan an existing SVG or PDF. A pass cannot certify the scientific argument.
- Review `audit.json` → `structure` for heading or panel-label candidates. Trace the input through each branch without reading the titles. Keep independent panels where the science or references need them. Keep review captions and before/after labels on the comparison sheet, outside the publishable figure.
- Inspect the actual front, top and side polygons, pick a named layer, hide it and verify the layer behind it. For PPTX inspect native groups and open a test export when possible. Recheck edited labels, path alignment and changed axes. The editor moves objects without rerouting their neighbors.
- Deliver a readable preview, direct links to `edit.html`, `figure.svg`, `figure.pdf`, `figure.png`, `source.json` and any requested PPTX, data source table or rendering evidence. Include dependencies, nonstandard assets and any custom driver needed for replay. Avoid overwriting user originals. Distinguish vector-only outputs from raster physical panels. Disclose schematic choices, approximations and unverified formats briefly.
- For a revision, preserve the approved structure unless the requested change affects it. Feed the editor's saved JSON back to `build`. Work from the source rather than retracing a flattened export.
