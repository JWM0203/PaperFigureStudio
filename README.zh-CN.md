<div align="center">

# Paper Figure Studio · 科研绘图工作室

**开源科研绘图 Skill，用 Codex 画网络架构图、实验图表和三维剖面图。**

[![最新版本](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)

[English](README.md) · **简体中文** · [安装](#安装) · [查看双空腔剖面](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/Silicon-section.html) · [下载 12 个示例](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-examples-v1.1.1.zip) · [下载技能](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/paper-figure-studio-v1.1.1.zip)

</div>

　　把论文方法、手绘草稿、参考图或实验数据发给 Codex，告诉它读者最该看懂什么。[Paper Figure Studio](SKILL.md) 可以按论文栏宽排版，导出投稿用的 PDF、SVG、高清 PNG 和组会用的 PPTX。例如，论文的创新点是新增的网络分支，可以附上方法段落，再这样提要求。
> 　　请用 `$paper-figure-studio` 画论文主图。主干网络用灰色，只突出我新增的分支。把张量尺寸标在对应层旁边，在箭头上写清楚传递的内容。用英文标注，整张图横跨两栏，给我 PDF 和 PPTX。

<div align="center">

[![对照论文原图和 Skill 重绘的 Swin 网络与双空腔硅颗粒，点击打开 36 秒中文视频](docs/media/compare/cover-zh-CN.png)](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4)

**[中文视频，36 秒](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4)** · [English video](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4) · [七组高清对照与论文出处](docs/COMPARISONS.md)

</div>

<details>
<summary>在本页看完七组对照，展开播放 36 秒静音预览</summary>

![四组计算机与三组材料插图，每组先对照原图和重绘，再看关键局部](docs/media/compare/preview-zh-CN.webp)

　　[下载有声高清版](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4)　·　[逐张看大图](docs/COMPARISONS.md)
</details>

## 能画哪些图

| 图的类型 | Skill 能帮你处理的细节 | 示例与用法 |
| --- | --- | --- |
| 网络架构与注意力 | 用层叠的特征图表示网络深度，把张量尺寸、分支和合并位置标清楚。需要解释计算时，可以展开一个注意力头。 | [Swin Transformer](docs/media/swin.png) · [多头注意力](docs/media/multihead.png) |
| 语言模型与智能体 | 将词元与显存地址对齐，或者把对话、动作和反馈放在同一条时间线上。 | [PagedAttention](docs/media/paged.png) · [CAMEL](docs/media/camel.png) |
| 实验曲线与区间图 | 按提供的数据绘制散点、曲线和区间，保留单位、对数坐标和上下限标记。另存绘图数值和来源，方便核对。 | [数据与坐标设置](references/recipes.md#plots) |
| 三维结构与材料界面 | 用 NumPy 建立颗粒与壳层，用 Mitsuba 3 计算遮挡和接触阴影。同一个模型可以出拆解图和剖面图，也可以单独建模放大局部界面。 | [双空腔硅颗粒](docs/media/shell.png) · [复合涂层](docs/media/coating.png) |

　　常规矢量图和 PPTX 导出用 CPU 就能完成。三维物理渲染需要兼容的 NVIDIA 显卡。打开随图生成的 `edit.html`，可以离线调整标注、位置和配色，保存源文件后再次出图。
## 原图与重绘
　　同一条计算路径尽量连续画完，标签靠近它解释的对象。分支用线条和位置区分，少套几层框。只有需要分别引用的视图才加分图编号。下面三组对照展示了这些取舍在论文图里的效果。

![PagedAttention 原图和重绘，生成的两个词用橙色标出，连接逻辑块和物理块](docs/media/compare/paged.png)

　　**在图里核对显存映射。**　从单词 *brought* 到逻辑块 2、再到物理块 3，读者可以沿同一条橙线核对地址。[论文图 6](https://arxiv.org/abs/2309.06180v1)　·　[放大看重绘](docs/media/paged.png)

![Reflexion 原图和重绘，台灯和杯子的位置揭示两次行动的差别](docs/media/compare/reflexion.png)

　　**比较智能体的两次行动。**　两轮尝试对齐排列，反馈箭头上标出灯的位置。读者可以直接比较智能体下一步去了哪里。[论文图 2a 和图 5](https://arxiv.org/abs/2303.11366v4)　·　[放大看重绘](docs/media/reflexion.png)

![反蛋白石原图和重绘，球形模板和切开的孔腔使用相同的球心](docs/media/compare/opal.png)

　　**看清表面下面的结构。**　剖面露出相邻孔腔之间的开口，[局部放大图](docs/COMPARISONS.md#wall)显示孔壁两侧的沉积层。孔窗和膜厚为便于观察做了放大。[论文图 1](https://doi.org/10.1021/acsami.4c10831)　·　[三维建模说明](references/physical.md)<br>
　　[查看全部 7 组对照](docs/COMPARISONS.md)　·　[图源与许可](docs/COMPARISONS.md#credits)　·　[浏览 12 个可复用示例](docs/GALLERY.md)　·　[绘图原则](references/design.md)<br>
　　对照图选自六篇论文，包含封面中的 [Swin Transformer](https://arxiv.org/abs/2103.14030v2) 和[双空腔硅颗粒](https://doi.org/10.1038/srep10908)。[硅颗粒模型](assets/recipes/shell.yml)的尺寸只作示意。两组反蛋白石对照是视频里的额外演示，未收录在示例包中。
## 安装
　　把[技能压缩包](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/paper-figure-studio-v1.1.1.zip)解压到项目的 `.agents/skills/` 下。检查入口是 `.agents/skills/paper-figure-studio/SKILL.md`，避免重复嵌套同名目录。给 Codex 使用的 Python 环境安装下方依赖。也可以直接克隆仓库后从命令行运行。<br>
　　要试一张三维图，可以先[下载离线剖面](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/Silicon-section.html)，用浏览器打开查看。查看已渲染好的示例无需安装渲染环境。

## 用命令行出图
　　建议使用独立的 Python 3.11 或更高版本环境。以下命令从技能或仓库根目录运行，输出目录放在技能目录以外。
~~~bash
python -m pip install -r scripts/requirements.txt
python scripts/studio.py doctor
python scripts/studio.py list
python scripts/studio.py build network --out ../figures/first --strict --pptx
python scripts/studio.py init network ../figures/method.yml
python scripts/studio.py build ../figures/method.yml --out ../figures/revision --pptx --strict
~~~
　　只需要一组独立网络层时，可以从参数开始。第二行假设已把编辑器保存的文件放到指定位置。
~~~bash
python scripts/studio.py stack --layers 12 --frozen 4 --rows 16 --cols 8 --pitch 21 --color "#175980" --out ../figures/layers --pptx --strict
python scripts/studio.py build ../figures/edited.json --out ../figures/replayed --pptx --strict
python -B scripts/selftest.py ../figures/smoke
~~~
### 需要真实光照时
　　常规矢量绘图和 PowerPoint 导出可以只用 CPU。重新渲染材料场景或给网络层计算光照，需要兼容的 NVIDIA 显卡和驱动。先运行小场景，检查设备记录和实际回读的图像。
~~~bash
python -m pip install -r scripts/requirements-gpu.txt
python scripts/studio.py doctor --gpu ../figures/probe
python scripts/studio.py build shell --out ../figures/shell --pptx --strict
python scripts/studio.py build coating --out ../figures/coating --pptx --strict
~~~
　　改变半径后，须同步调整对应引线和径向色带。详见[球壳建模与检查方法](references/physical.md)。
## 改图与交稿
- **源文件**　改结构、层数或数据时，修改复制出来的 YAML 或 JSON。默认输出包括 `source.json`、`edit.html`、SVG、嵌字 PDF、PNG、预览和 `audit.json`。加 `--pptx` 可生成原生分组的幻灯片。在 PowerPoint 中改图不会写回 JSON。
- **字体**　技能附带 Lexend 和 Roboto Serif。中文模板默认用微软雅黑，部分论文案例指定 Times New Roman。缺字体时请在配方副本中修改 `fonts.cjk` 或 `fonts.math`。桌面软件可能替换字体，请按实际版宽核对 PDF。
- **检查**　手动移动图层不会自动改道连线。提交前核对箭头端点、变量名、测量值和文稿引用。自动检查只能提示排版问题，稿件要求以目标会议或期刊为准。
- **本地运行**　离线编辑器和绘图核心不需要模型账号。自行接入的智能体有各自的数据处理方式。可选的 TeX 排版可能联网取得缺少的资源。使用他人的配方和脚本前请先检查内容。
　　[绘图原则](references/design.md)　·　[参数手册](references/recipes.md)　·　[三维建模](references/physical.md)　·　[验收记录](docs/TESTING.md)
## 致谢与许可
　　版式与字体选择参考了 [PaperDraw](https://github.com/xzx34/PaperDraw) 和两篇科研图重绘笔记，详见[来源与致谢](references/sources.md)。项目代码与原创配方采用 [MIT 许可](LICENSE)。[Lexend](assets/fonts/Lexend-OFL.txt) 和 [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) 保留各自的 SIL 开放字体许可。首页和两支视频的论文图版按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 使用，详见[图源和改绘说明](docs/COMPARISONS.md#credits)，其他第三方材料保留各自许可。
