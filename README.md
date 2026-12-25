<div align="center">

# Paper Figure Studio

**An open-source skill for drawing mechanisms, neural architectures and 3D cutaways.**

[![Release](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)

**English** · [简体中文](README.zh-CN.md) · [Explore a cutaway](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/Silicon-section.html) · [12 examples](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/PaperFigureStudio-examples-v1.1.0.zip) · [Get the skill](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/paper-figure-studio-v1.1.0.zip)

[![Watch shell assembly, particle shadows, spatial sampling and attention in 36 seconds](docs/media/hero-en.png)](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/PaperFigureStudio-1.1.0-en.mp4)

[English film · 36 s](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/PaperFigureStudio-1.1.0-en.mp4) · [中文演示](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/PaperFigureStudio-1.1.0-zh-CN.mp4)

</div>

## How do you show two voids inside one particle?

An exploded view names the parts but changes their spacing. Close the shells, face the cut plane and trace one radius. The two gaps now appear on either side of the silica shell. The strip below the section carries the same sequence from center to surface.

![A silicon core and two shells separated for inspection, then assembled in a frontal section](docs/media/shell.png)

The [shell recipe](assets/recipes/shell.yml) constructs the walls, openings and cut edges with NumPy. Mitsuba 3 traces two orthographic views of the same five radii under area lights. The structure follows [Yang et al., Fig. 1a](https://doi.org/10.1038/srep10908). Radii, colors and display offsets are illustrative.

[Download the single-file figure](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/Silicon-section.html) and open it in a desktop browser. The gallery also includes the scene parameters and trace records.

## Choose the view by the question

This [agent skill](SKILL.md) and local Python CLI support 2D diagrams, projected feature tensors and physically rendered materials. Start with the one relationship a reader needs to see. Keep the context fixed around it. Check that the relationship survives at column width.

### What changes when the window shifts?

![An outlined window crosses four regions while the original grid stays fixed](docs/media/swin.png)

Keep the original regions in place and shift the outline two cells in each direction. The new window draws from all four regions. This simplified grid accompanies the architecture in [Liu et al., Swin Transformer](https://arxiv.org/abs/2103.14030).

### From a head to the computation

![Eight heads with one singled out for a worked calculation](docs/media/multihead.png)

One highlighted head connects the architecture to a small causal-attention calculation. The six-token inputs are synthetic. The architecture follows [Vaswani et al., Fig. 2](https://arxiv.org/abs/1706.03762).

### A feedback loop with an actual change of action

![A first failed trial, memory of the desk lamp and a successful second trial](docs/media/reflexion.png)

The second trial returns to the correct desk. The drawing condenses the ALFWorld example in [Shinn et al., Figs. 2a and 5](https://arxiv.org/abs/2303.11366). The scene is schematic. No performance estimate is implied.

### A physically rendered coating

![A particle bed with dark grains, a buried interface and an independently built detail](docs/media/coating.png)

The main bed contains 432 spheres and seven faceted grains. A second scene models the interface. The release includes coordinates, meshes and rendering parameters. Rendered panels are raster images. Labels, arrows and callouts remain separate vectors. The dimensions and colors are illustrative.

The film also features [Mip-NeRF sampling](https://arxiv.org/abs/2103.13415) and [inverse opal cavities](https://doi.org/10.1021/acsami.4c10831) as additional studies outside the download.

[Browse all twelve examples and their sources](docs/GALLERY.md)

## Use with an agent

Unpack the [skill ZIP](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/paper-figure-studio-v1.1.0.zip) under the project’s skills folder so that the entry point is `.agents/skills/paper-figure-studio/SKILL.md`. Keep the folder name. Install the dependencies below in the interpreter your agent uses. The engine also runs directly from a clone.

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

The design notes credit [PaperDraw](https://github.com/xzx34/PaperDraw) and two scientific-redrawing posts. See [sources and font origins](references/sources.md). Project code and original recipes are under the [MIT license](LICENSE). The included [Lexend](assets/fonts/Lexend-OFL.txt) and [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) files retain their SIL Open Font Licenses. Referenced papers and third-party materials retain their own terms.
