# 示例图集 · Gallery

　　[12 组原图与重绘](COMPARISONS.zh-CN.md)按小红书图文和视频顺序展示。下方 12 个可复用示例另含源文件，选图与对照图集有所不同。<br>
　　[下载完整离线示例包](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-examples-v1.1.2.zip)，解压后打开 `index.html`。每一张都包含独立编辑页、SVG、PPTX、PDF、PNG、重放用 JSON 和检查结果。先看每一幅图要回答的问题，再选一个例子复用。<br>
　　图中的文字、形状和材料为独立绘制的示意内容。下表列出论文依据和简化范围。资料包不包含论文截图或原文。

The [12 comparisons](COMPARISONS.md) follow the post and both videos. The 12 projects below are a separate collection with source files. Download the [offline gallery](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-examples-v1.1.2.zip), extract the ZIP and open `index.html`. Each folder contains a self-contained editor, a layered SVG, native PowerPoint, PDF, PNG, a recipe and an audit report. The examples below are independent schematic drawings.

| Example | What to try | Source and scope |
|---|---|---|
| [shell](media/shell.png) | Find both voids in the assembled section. Match them to the five spans on the radius. | [Yang et al., Scientific Reports 2015, Fig. 1a](https://doi.org/10.1038/srep10908). Schematic dimensions and cut geometry. |
| [stack](media/stack.png) | Distinguish the frozen blocks from those being adapted. | Projected slabs. Texture is schematic. |
| [network](media/network.png) | Trace the two branches to the sum. | Original schematic. Texture has no measured meaning. |
| [attention](media/attention.png) | Recompute the fourth row. | Toy values, row normalization and weighted sum. |
| [neighbors](media/neighbors.png) | Find the target and the three neighbors. | Illustrative neighborhood. Chinese labels require a suitable font. |
| [coating](media/coating.png) | Compare the surface with the independent interface model. | Procedural geometry with documented seeds. No measured dimensions or performance data. |
| [multihead](media/multihead.png) | Follow the highlighted head down to the mask. | [Vaswani et al., NeurIPS 2017, Fig. 2](https://arxiv.org/abs/1706.03762). The reduced example uses synthetic inputs. |
| [paged](media/paged.png) | Trace the logical block indices to their physical slots. | [Kwon et al., SOSP 2023, Fig. 6](https://arxiv.org/abs/2309.06180). Worked example with the given order and addresses. |
| [reflexion](media/reflexion.png) | Follow the lamp location from memory to the next trial. | [Shinn et al., NeurIPS 2023, Figs. 2a and 5](https://arxiv.org/abs/2303.11366). Selected steps with schematic desk scenes. |
| [camel](media/camel.png) | Compare two instructions to the growing history. | [Li et al., NeurIPS 2023, Fig. 1 and Eqs. 1–4](https://arxiv.org/abs/2303.17760). Paraphrased exchanges, no services executed. |
| [swin](media/swin.png) | Find the four regions in the shifted window. | [Liu et al., ICCV 2021, Figs. 2 and 3a](https://arxiv.org/abs/2103.14030). Representative grids and Swin-T block counts. |
| [transformer](media/transformer.png) | Move a masked head and its slashes together. | [Vaswani et al., NeurIPS 2017, Fig. 1](https://arxiv.org/abs/1706.03762). The masks describe visibility, not learned weights. Additional [PaperDraw reference](https://github.com/xzx34/PaperDraw). |

![A silicon core, two cavities and the shells seen in section](media/shell.png)

![Shifted windows and patch merging](media/swin.png)

![Paged memory address mapping](media/paged.png)

![CAMEL history update and two exchanges](media/camel.png)

![Encoder and decoder attention patterns on the heads](media/transformer.png)

## Rebuild a study

Run the following from the skill root. Substitute the actual extracted gallery path. The CLI must write outside the skill folder. The downloadable HTML editors already contain their drawings. Generating the physical panels again requires the GPU route. Some studies use Times New Roman for math. Use an installed substitute in a copy of the JSON if needed and recheck the layout.

~~~bash
python scripts/studio.py build ../PaperFigureStudio-examples/reflexion/source.json --out ../new/reflexion --pptx --strict
~~~

[English](../README.md) · [简体中文](../README.zh-CN.md) · [Checks](TESTING.md)
