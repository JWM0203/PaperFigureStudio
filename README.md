<div align="center">

# Paper Figure Studio

**An open-source skill for drawing neural networks, agent behavior and 3D material structures.**

[![Release](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)

**English** · [简体中文](README.zh-CN.md) · [Explore a cutaway](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/Silicon-section.html) · [12 examples](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-examples-v1.1.1.zip) · [Get the skill](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/paper-figure-studio-v1.1.1.zip)

[![Compare the paper figures with a Swin-T redraw and two views of a silicon particle. Open the 36-second English video.](docs/media/compare/cover-en.png)](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4)

**[English video · 36 s](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4)** · [中文视频](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4) · [All seven comparisons and credits](docs/COMPARISONS.md)

</div>

<details>
<summary>Play a silent preview here · seven figures in 36 seconds</summary>

![Animated comparison of four computer science and three materials illustrations, each followed by a close-up](docs/media/compare/preview-en.webp)

[Download the 1080p video with audio](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4) · [Read the stills at your own pace](docs/COMPARISONS.md)

</details>

## What should the reader notice first?

Give [Paper Figure Studio](SKILL.md) a methods section, a reference figure or a sketch. Start with a question a reader should be able to answer from the drawing. That question determines what to keep fixed, what to enlarge and where to put labels.

**Which regions can interact?** In [Swin Transformer](https://arxiv.org/abs/2103.14030v2), keep the grid fixed and slide the outline two cells along each axis. Four colors meet inside the new window. The row above preserves the four stages and their block counts. [Inspect the redraw](docs/media/swin.png).

**Where are the two gaps?** Pulling a [silicon particle](https://doi.org/10.1038/srep10908) apart identifies the materials but changes the distances. A second view puts the shells back together. Follow one radius through the core, gap, silica, gap and carbon. The [recipe](assets/recipes/shell.yml) uses the same geometry for both views, with NumPy and Mitsuba 3. [Download the offline cutaway](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/Silicon-section.html). All dimensions are schematic.

## Follow one word through memory

![PagedAttention block translation in the paper and in a redraw with the two generated tokens in orange](docs/media/compare/paged.png)

Find **brought** on the left of the redraw. Follow the orange line from logical block 2 to physical block 3. Keeping the word visible at both ends lets the reader check the address against [Kwon et al., Fig. 6](https://arxiv.org/abs/2309.06180v1). [Full-size redraw](docs/media/paged.png).

## Show the decision that changed

![Reflexion feedback diagram beside two aligned attempts to inspect a mug under a desk lamp](docs/media/compare/reflexion.png)

The agent first takes the mug away from the lamp. It remembers *where the lamp is* and goes straight to that desk on the next attempt. Putting the memory on the return arrow connects the loop in [Shinn et al., Fig. 2a](https://arxiv.org/abs/2303.11366v4) to the example in Fig. 5. [Full-size redraw](docs/media/reflexion.png).

## Cut where the connection is hidden

![An array of template spheres and a front cut through the interconnected pores of the inverse opal](docs/media/compare/opal.png)

The blue spheres and the cavities share their centers. Cutting the front row opens a sight line to the small windows between neighboring pores. [Compare the coating on both sides of one wall](docs/COMPARISONS.md#wall). The geometry illustrates [Hedrich et al., Fig. 1](https://doi.org/10.1021/acsami.4c10831). The openings and coating thicknesses are exaggerated for visibility.

[See all seven pairs, including the CAMEL dialogue](docs/COMPARISONS.md) · [Browse 12 downloadable studies](docs/GALLERY.md) · [Drawing principles](references/design.md)

The comparisons use selected excerpts from six papers and independent schematic redraws. The [source notes](docs/COMPARISONS.md#credits) identify the figures, changes and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) terms. The gallery includes the four computing studies and the silicon cutaway. The two inverse opal views are additional demonstrations.

## Use with an agent

Unpack the [skill ZIP](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/paper-figure-studio-v1.1.1.zip) under the project’s skills folder so that the entry point is `.agents/skills/paper-figure-studio/SKILL.md`. Keep the folder name. Install the dependencies below in the interpreter your agent uses. The engine also runs directly from a clone.

> Use $paper-figure-studio to show how my two branches merge. Read the attached methods and caption. Preserve tensor dimensions. Highlight the auxiliary branch, put dimensions beside their layers and keep this as one continuous figure. Give me SVG, PDF, PPTX, an offline editor and the recipe. Tell me which values are illustrative.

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

The design notes credit [PaperDraw](https://github.com/xzx34/PaperDraw) and two scientific-redrawing posts. See [sources and font origins](references/sources.md). Project code and original recipes are under the [MIT license](LICENSE). The included [Lexend](assets/fonts/Lexend-OFL.txt) and [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) files retain their SIL Open Font Licenses. For the paper figures shown here and in both videos, see the [figure credits and CC BY 4.0 terms](docs/COMPARISONS.md#credits). Other third-party materials retain their own terms.
