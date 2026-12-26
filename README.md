<div align="center">

# Paper Figure Studio

**An open-source Codex skill for network diagrams, data plots and physically rendered 3D cutaways.**

[![Release](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)

**English** · [简体中文](README.zh-CN.md) · [Install](#install) · [Explore a cutaway](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/Silicon-section.html) · [12 examples](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-examples-v1.1.1.zip) · [Get the skill](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/paper-figure-studio-v1.1.1.zip)

</div>

Give Codex a methods section, a sketch, a reference figure or a data table. Tell it what readers should notice first. [Paper Figure Studio](SKILL.md) lays out the figure at your target column width and exports PDF, SVG, high-resolution PNG and PowerPoint slides.

For a paper that introduces a new branch, attach the methods section and try this prompt.

> Use `$paper-figure-studio` to draw the main figure. Show the backbone in gray and highlight only the new branch. Put tensor shapes beside their layers and label each arrow with what it carries. Use English labels, span both columns and export PDF and PPTX.

<div align="center">

[![Compare the paper figures with a Swin-T redraw and two views of a silicon particle. Open the 36-second English video.](docs/media/compare/cover-en.png)](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4)

**[English video · 36 s](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4)** · [中文视频](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4) · [All seven comparisons and credits](docs/COMPARISONS.md)

</div>

<details>
<summary>Play a silent preview here · seven figures in 36 seconds</summary>

![Animated comparison of four computer science and three materials illustrations, each followed by a close-up](docs/media/compare/preview-en.webp)

[Download the 1080p video with audio](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4) · [Read the stills at your own pace](docs/COMPARISONS.md)

</details>

## What you can draw

| Figure | What the skill does | Examples and guides |
| --- | --- | --- |
| Network architectures and attention | Shows depth with stacks of feature maps, marks branch points and merges, and expands a single attention head to explain the calculation. | [Swin Transformer](docs/media/swin.png) · [Multi-head attention](docs/media/multihead.png) |
| Language models and agents | Aligns tokens with memory addresses or puts dialogue, actions and feedback on a shared timeline. | [PagedAttention](docs/media/paged.png) · [CAMEL](docs/media/camel.png) |
| Experimental data | Plots your points, curves and intervals with units, log scales and bound markers. Saves the plotted values and their sources for review. | [Plot inputs and axes](references/recipes.md#plots) |
| 3D structures and interfaces | Builds particles and shells in NumPy and traces contact shadows and occlusion in Mitsuba 3. One model can supply both an exploded view and a cross-section. A separate model can resolve a small interface. | [Silicon particle](docs/media/shell.png) · [Composite coating](docs/media/coating.png) |

Vector figures and PPTX export run on CPU. Physical rendering requires a compatible NVIDIA GPU. Open the generated `edit.html` offline to adjust labels, positions and colors, then save the source for the next export.

## Original figures and redraws

The skill keeps a continuous computation in one drawing. Labels sit beside the objects they explain. Alignment and arrows separate branches without nested boxes. Panel letters are reserved for views that need individual references.

![PagedAttention block translation in the paper and in a redraw with the two generated tokens in orange](docs/media/compare/paged.png)

**Check a memory address.** One orange line connects *brought* to logical block 2 and physical block 3. [Kwon et al., Fig. 6](https://arxiv.org/abs/2309.06180v1) · [Full-size redraw](docs/media/paged.png)

![Reflexion feedback diagram beside two aligned attempts to inspect a mug under a desk lamp](docs/media/compare/reflexion.png)

**See how memory changes a decision.** The two attempts line up. The return arrow records the lamp location, so readers can see how that memory guides the next action. [Shinn et al., Figs. 2a and 5](https://arxiv.org/abs/2303.11366v4) · [Full-size redraw](docs/media/reflexion.png)

![An array of template spheres and a front cut through the interconnected pores of the inverse opal](docs/media/compare/opal.png)

**Look beneath a surface.** The section exposes openings between neighboring pores. A [separate detail](docs/COMPARISONS.md#wall) shows the coating on both sides of a pore wall. Openings and film thicknesses are exaggerated for clarity. [Hedrich et al., Fig. 1](https://doi.org/10.1021/acsami.4c10831) · [3D modeling notes](references/physical.md)

[All seven comparisons](docs/COMPARISONS.md) · [Figure credits](docs/COMPARISONS.md#credits) · [12 reusable examples](docs/GALLERY.md) · [Drawing principles](references/design.md)

The comparisons draw on six papers, including the [Swin Transformer](https://arxiv.org/abs/2103.14030v2) and [silicon particle](https://doi.org/10.1038/srep10908) on the cover. The [silicon model](assets/recipes/shell.yml) uses schematic dimensions. The two inverse opal views are extra demonstrations in the videos and comparison gallery.

## Install

Unpack the [skill ZIP](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/paper-figure-studio-v1.1.1.zip) under the project’s `.agents/skills/` folder. Check that the entry point is `.agents/skills/paper-figure-studio/SKILL.md`. Install the dependencies below in the Python environment Codex uses. You can also run the CLI directly from a clone.

To try an existing 3D figure, [download the offline cutaway](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/Silicon-section.html) and open it in your browser. You can inspect the rendered example without installing the renderer.

## Run the CLI

Use Python 3.11 or later in an isolated environment. The commands assume you are at the repository or skill root. Write results **outside** that folder.

~~~bash
python -m pip install -r scripts/requirements.txt
python scripts/studio.py doctor
python scripts/studio.py list
python scripts/studio.py build network --out ../figures/first --strict --pptx
python scripts/studio.py init network ../figures/method.yml
python scripts/studio.py build ../figures/method.yml --out ../figures/revision --pptx --strict
~~~

For a standalone stack or an edited JSON file, use the same renderer.

~~~bash
python scripts/studio.py stack --layers 12 --frozen 4 --rows 16 --cols 8 --pitch 21 --color "#175980" --out ../figures/layers --pptx --strict
python scripts/studio.py build ../figures/edited.json --out ../figures/replayed --pptx --strict
python -B scripts/selftest.py ../figures/smoke
~~~

### Optional GPU route

The core diagram templates and native slide export run on CPU. For physical recipes and optional per-cell light baking, use a compatible NVIDIA GPU and driver. Run the actual CUDA trace before building. Inspect the device report and probe image.

~~~bash
python -m pip install -r scripts/requirements-gpu.txt
python scripts/studio.py doctor --gpu ../figures/probe
python scripts/studio.py build shell --out ../figures/shell --pptx --strict
python scripts/studio.py build coating --out ../figures/coating --pptx --strict
~~~

If you change the radii, update the leaders and radial strip to match. See the [geometry notes](references/physical.md).

## Editing and limits

- **Source and output.** Edit a copied YAML or JSON recipe for structural changes. A build writes `source.json`, `edit.html`, `figure.svg`, `figure.pdf`, `figure.png`, small previews and `audit.json`. Add `--pptx` for `editable.pptx`. An Office edit does not change the JSON.
- **Typography.** The package includes Lexend and Roboto Serif. The Chinese template defaults to Microsoft YaHei. Some gallery studies specify Times New Roman. Install a matching font or set `fonts.cjk` and `fonts.math` in a copy. Check the embedded PDF at final size. Some editors substitute typefaces.
- **Review.** Moving a layer does not reroute arrows. Recheck connections, variable names, labels and any measured values after edits. The layout checks are advisory. Use the target venue’s specifications.
- **Local operation.** The renderer and downloaded editor need no account or hosted model. An agent you choose has its own data-handling settings. Optional TeX typesetting can fetch missing resources. Inspect recipes and scripts from others before running them.

[Design decisions](references/design.md) · [Recipe format](references/recipes.md) · [Physical rendering](references/physical.md) · [Checks](docs/TESTING.md) · [Acknowledgments](references/sources.md)

## Credits and license

The design notes credit [PaperDraw](https://github.com/xzx34/PaperDraw) and two scientific-redrawing posts. See [sources and font origins](references/sources.md). Project code and original recipes are under the [MIT license](LICENSE). The included [Lexend](assets/fonts/Lexend-OFL.txt) and [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) files retain their SIL Open Font Licenses. For the paper figures shown here and in both videos, see the [figure credits](docs/COMPARISONS.md#credits) and [CC BY 4.0 terms](https://creativecommons.org/licenses/by/4.0/). Other third-party materials retain their own terms.
