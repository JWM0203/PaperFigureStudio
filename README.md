<div align="center">

# Paper Figure Studio

**An open-source Codex skill for network diagrams, data plots and physically rendered 3D cutaways.**

[![Release](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)
<a href="https://www.xiaohongshu.com/discovery/item/6b2f86e4000000000f02b93c?source=webshare&xhsshare=pc_web&xsec_token=ABMx2OSXOjbcbJrN-_3-wYbSUsxgkejmIECejR-mYnGpU=&xsec_source=pc_share"><img src="https://img.shields.io/badge/小红书-12组重绘-ff2442?style=flat-square&logo=xiaohongshu&logoColor=white" alt="小红书｜12组科研图重绘对照"></a>

**English** · [简体中文](README.zh-CN.md) · [Install](#install) · [Explore a cutaway](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/Silicon-section.html) · [Reusable examples](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-examples-v1.1.2.zip) · [Get the skill](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/paper-figure-studio-v1.1.2.zip)

</div>

Give Codex a methods section, a sketch, a reference figure or a data table. Tell it what readers should notice first. [Paper Figure Studio](SKILL.md) lays out the figure at your target column width and exports PDF, SVG, high-resolution PNG and PowerPoint slides.

For a paper that introduces a new branch, attach the methods section and try this prompt.

> Use `$paper-figure-studio` to draw the main figure. Show the backbone in gray and highlight only the new branch. Put tensor shapes beside their layers and label each arrow with what it carries. Use English labels, span both columns and export PDF and PPTX.

<div align="center">

<a href="https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-1.1.2-en.mp4"><img src="docs/media/compare/cover-en.png" width="530" alt="12 figures, redrawn. Download the 60-second English video."></a>

**[English video · 60 s](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-1.1.2-en.mp4)** · [中文视频](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-1.1.2-zh-CN.mp4) · [All 12 comparisons](docs/COMPARISONS.md) · [Download the HD images](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-comparisons-en-v1.1.2.zip)

</div>

<details>
<summary>Play the 60-second silent preview of all 12 comparisons</summary>

<p align="center"><img src="docs/media/compare/preview-en.webp" width="432" alt="Video preview of twelve original figures alongside their redraws"></p>

[Download the English video with audio](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-1.1.2-en.mp4) · [Timestamps and sources](docs/COMPARISONS.md#credits)

</details>

## What you can draw

| Figure | What the skill does | Examples and guides |
| --- | --- | --- |
| Network architectures and attention | Shows depth with stacks of feature maps, marks branch points and merges, and expands a single attention head to explain the calculation. | [Swin Transformer](docs/media/swin.png) · [Multi-head attention](docs/media/multihead.png) |
| Language models and agents | Aligns tokens with memory addresses or puts dialogue, actions and feedback on a shared timeline. | [PagedAttention](docs/media/paged.png) · [CAMEL](docs/media/camel.png) |
| Experimental data | Plots your points, curves and intervals with units, log scales and bound markers. Saves the plotted values and their sources for review. | [Plot inputs and axes](references/recipes.md#plots) |
| 3D structures and interfaces | Builds particles and shells in NumPy and traces contact shadows and occlusion in Mitsuba 3. One model can supply both an exploded view and a cross-section. A separate model can resolve a small interface. | [Silicon particle](docs/media/shell.png) · [Composite coating](docs/media/coating.png) |

Vector figures and PPTX export run on CPU. Physical rendering requires a compatible NVIDIA GPU. Open the generated `edit.html` offline to adjust labels, positions and colors, then save the source for the next export.

## 12 original figures and redraws

Labels sit beside the layers or data they explain. Arrows name what they carry. Sections and enlarged views reveal hidden structures. These comparisons follow the same order as the Xiaohongshu post and both videos. Select any image to enlarge it.

<p align="center">
<a href="docs/media/compare/en/01-attention.png"><img src="docs/media/compare/en/01-attention.png" width="32%" alt="01 · Multi-head attention · One attention head expanded into its matrix operations"></a>
<a href="docs/media/compare/en/02-silicon.png"><img src="docs/media/compare/en/02-silicon.png" width="32%" alt="02 · Silicon anode · A silicon particle shown in an exploded view and a section through both voids"></a>
<a href="docs/media/compare/en/03-swin.png"><img src="docs/media/compare/en/03-swin.png" width="32%" alt="03 · Swin Transformer · Fixed regions before and after a window shift"></a>
<br>
<a href="docs/media/compare/en/04-opal.png"><img src="docs/media/compare/en/04-opal.png" width="32%" alt="04 · Inverse opal · Template spheres and a section through the connected pores"></a>
<a href="docs/media/compare/en/05-reflexion.png"><img src="docs/media/compare/en/05-reflexion.png" width="32%" alt="05 · Reflexion · Two attempts aligned to show how the lamp location guides the next action"></a>
<a href="docs/media/compare/en/06-paged.png"><img src="docs/media/compare/en/06-paged.png" width="32%" alt="06 · PagedAttention · A generated word linked to its logical block and physical memory slot"></a>
<br>
<a href="docs/media/compare/en/07-wall.png"><img src="docs/media/compare/en/07-wall.png" width="32%" alt="07 · Pore wall coating · Coatings on both sides of a pore wall seen in the same section"></a>
<a href="docs/media/compare/en/08-mip.png"><img src="docs/media/compare/en/08-mip.png" width="32%" alt="08 · Mip-NeRF · Point samples and conical frustums on aligned rays"></a>
<a href="docs/media/compare/en/09-camel.png"><img src="docs/media/compare/en/09-camel.png" width="32%" alt="09 · CAMEL · Instructions, replies and history along two timelines"></a>
<br>
<a href="docs/media/compare/en/10-cell.png"><img src="docs/media/compare/en/10-cell.png" width="32%" alt="10 · Solid-state cell · Electrode order, electrolyte particles and cathode grains"></a>
<a href="docs/media/compare/en/11-interface.png"><img src="docs/media/compare/en/11-interface.png" width="32%" alt="11 · Lithium metal interface · A separate model of the two thin layers at the lithium surface"></a>
<a href="docs/media/compare/en/12-transformer.png"><img src="docs/media/compare/en/12-transformer.png" width="32%" alt="12 · Cross-attention · The path from the encoder output to cross-attention in the decoder"></a>
</p>

[Full-size comparisons](docs/COMPARISONS.md) · [Sources and notes](docs/COMPARISONS.md#credits) · [Download the English images](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-comparisons-en-v1.1.2.zip) · [Drawing principles](references/design.md)

The image pack contains the cover, 12 comparison plates and credits. To work with source files, use the separate [offline examples](docs/GALLERY.md). That collection includes the editor and a different selection of figures.

## Install

Unpack the [skill ZIP](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/paper-figure-studio-v1.1.2.zip) under the project’s `.agents/skills/` folder. Check that the entry point is `.agents/skills/paper-figure-studio/SKILL.md`. Install the dependencies below in the Python environment Codex uses. You can also run the CLI directly from a clone.

To try an existing 3D figure, [download the offline cutaway](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/Silicon-section.html) and open it in your browser. You can inspect the rendered example without installing the renderer.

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

The design notes credit [PaperDraw](https://github.com/xzx34/PaperDraw) and two scientific-redrawing posts. See [sources and font origins](references/sources.md). Project code and original recipes are under the [MIT license](LICENSE). The included [Lexend](assets/fonts/Lexend-OFL.txt) and [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) files retain their SIL Open Font Licenses. The original figures in the gallery, image packs and videos retain their own terms. See the [sources and adaptation notes](docs/COMPARISONS.md#credits). Comparisons 10 and 11 use one supplied battery reference whose original publication is unconfirmed.
