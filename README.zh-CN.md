<div align="center">

# Paper Figure Studio · 科研绘图工作室

**开源科研绘图 Skill，用 Codex 画网络架构图、实验图表和三维剖面图。**

[![最新版本](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)
<a href="https://www.xiaohongshu.com/discovery/item/6b2f86e4000000000f02b93c?source=webshare&xhsshare=pc_web&xsec_token=ABMx2OSXOjbcbJrN-_3-wYbSUsxgkejmIECejR-mYnGpU=&xsec_source=pc_share"><img src="https://img.shields.io/badge/小红书-12组重绘-ff2442?style=flat-square&logo=xiaohongshu&logoColor=white" alt="小红书｜12组科研图重绘对照"></a>

[English](README.md) · **简体中文** · [安装](#安装) · [查看双空腔剖面](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/Silicon-section.html) · [可复用示例](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-examples-v1.1.2.zip) · [下载技能](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/paper-figure-studio-v1.1.2.zip)

</div>

　　把论文方法、手绘草稿、参考图或实验数据发给 Codex，告诉它读者最该看懂什么。[Paper Figure Studio](SKILL.md) 可以按论文栏宽排版，导出投稿用的 PDF、SVG、高清 PNG 和组会用的 PPTX。例如，论文的创新点是新增的网络分支，可以附上方法段落，再这样提要求。
> 　　请用 `$paper-figure-studio` 画论文主图。主干网络用灰色，只突出我新增的分支。把张量尺寸标在对应层旁边，在箭头上写清楚传递的内容。用英文标注，整张图横跨两栏，给我 PDF 和 PPTX。

<div align="center">

<a href="https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-1.1.2-zh-CN.mp4"><img src="docs/media/compare/cover-zh-CN.png" width="530" alt="12 组科研图重绘对照，点击下载 60 秒中文视频"></a>

**[中文视频，60 秒](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-1.1.2-zh-CN.mp4)** · [English video](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-1.1.2-en.mp4) · [逐张看 12 组对照](docs/COMPARISONS.zh-CN.md) · [下载中文高清图包](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-comparisons-zh-CN-v1.1.2.zip)

</div>

<details>
<summary>展开看 60 秒静音预览，按图文顺序播放全部 12 组</summary>

<p align="center"><img src="docs/media/compare/preview-zh-CN.webp" width="432" alt="12 组论文插图与重绘的中文视频预览"></p>

　　[下载中文有声版](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-1.1.2-zh-CN.mp4)　·　[查看时间点与图源](docs/COMPARISONS.zh-CN.md#credits)

</details>

## 能画哪些图

| 图的类型 | Skill 能帮你处理的细节 | 示例与用法 |
| --- | --- | --- |
| 网络架构与注意力 | 用层叠的特征图表示网络深度，把张量尺寸、分支和合并位置标清楚。需要解释计算时，可以展开一个注意力头。 | [Swin Transformer](docs/media/swin.png) · [多头注意力](docs/media/multihead.png) |
| 语言模型与智能体 | 将词元与显存地址对齐，或者把对话、动作和反馈放在同一条时间线上。 | [PagedAttention](docs/media/paged.png) · [CAMEL](docs/media/camel.png) |
| 实验曲线与区间图 | 按提供的数据绘制散点、曲线和区间，保留单位、对数坐标和上下限标记。另存绘图数值和来源，方便核对。 | [数据与坐标设置](references/recipes.md#plots) |
| 三维结构与材料界面 | 用 NumPy 建立颗粒与壳层，用 Mitsuba 3 计算遮挡和接触阴影。同一个模型可以出拆解图和剖面图，也可以单独建模放大局部界面。 | [双空腔硅颗粒](docs/media/shell.png) · [复合涂层](docs/media/coating.png) |

　　常规矢量图和 PPTX 导出用 CPU 就能完成。三维物理渲染需要兼容的 NVIDIA 显卡。打开随图生成的 `edit.html`，可以离线调整标注、位置和配色，保存源文件后再次出图。
## 12 组原图与重绘
　　标签贴近对应的层和数据，箭头标清传递的内容。遇到藏在内部的结构，再用剖面或局部放大。下面的对照图与小红书笔记、视频顺序一致。点击任一张可放大查看。

<p align="center">
<a href="docs/media/compare/zh-CN/01-attention.png"><img src="docs/media/compare/zh-CN/01-attention.png" width="32%" alt="01 · 多头注意力 · 展开一个注意力头，展示矩阵计算"></a>
<a href="docs/media/compare/zh-CN/02-silicon.png"><img src="docs/media/compare/zh-CN/02-silicon.png" width="32%" alt="02 · 双空腔硅负极 · 对照拆解图和正剖面，辨认两处空腔"></a>
<a href="docs/media/compare/zh-CN/03-swin.png"><img src="docs/media/compare/zh-CN/03-swin.png" width="32%" alt="03 · 移动窗口 · 固定网格，比较窗口移动前后的分区"></a>
<br>
<a href="docs/media/compare/zh-CN/04-opal.png"><img src="docs/media/compare/zh-CN/04-opal.png" width="32%" alt="04 · 反蛋白石 · 球形模板和连通孔腔的剖面"></a>
<a href="docs/media/compare/zh-CN/05-reflexion.png"><img src="docs/media/compare/zh-CN/05-reflexion.png" width="32%" alt="05 · 智能体记忆 · 对齐两轮行动，标出台灯位置如何影响下一次尝试"></a>
<a href="docs/media/compare/zh-CN/06-paged.png"><img src="docs/media/compare/zh-CN/06-paged.png" width="32%" alt="06 · 显存映射 · 把单词与逻辑块和物理块对应起来"></a>
<br>
<a href="docs/media/compare/zh-CN/07-wall.png"><img src="docs/media/compare/zh-CN/07-wall.png" width="32%" alt="07 · 孔壁双面沉积 · 同一孔壁内外两面沉积前后的截面"></a>
<a href="docs/media/compare/zh-CN/08-mip.png"><img src="docs/media/compare/zh-CN/08-mip.png" width="32%" alt="08 · 锥台采样 · 对齐视线，比较点采样与锥台采样"></a>
<a href="docs/media/compare/zh-CN/09-camel.png"><img src="docs/media/compare/zh-CN/09-camel.png" width="32%" alt="09 · 双智能体对话 · 两条时间线上的指令、回复与历史记录"></a>
<br>
<a href="docs/media/compare/zh-CN/10-cell.png"><img src="docs/media/compare/zh-CN/10-cell.png" width="32%" alt="10 · 全固态锂电池 · 电极层序、颗粒堆积与正极晶粒"></a>
<a href="docs/media/compare/zh-CN/11-interface.png"><img src="docs/media/compare/zh-CN/11-interface.png" width="32%" alt="11 · 锂金属界面 · 单独建模的锂金属界面和两层薄膜"></a>
<a href="docs/media/compare/zh-CN/12-transformer.png"><img src="docs/media/compare/zh-CN/12-transformer.png" width="32%" alt="12 · 交叉注意力 · 沿着编码器输出找到解码器的交叉注意力层"></a>
</p>

　　[逐张看高清对照](docs/COMPARISONS.zh-CN.md)　·　[图源与说明](docs/COMPARISONS.zh-CN.md#credits)　·　[下载中文图包](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/PaperFigureStudio-comparisons-zh-CN-v1.1.2.zip)　·　[绘图原则](references/design.md)<br>
　　图包包含封面、12 张对比图和图源说明。想动手改图，可以另下[离线示例包](docs/GALLERY.md)。示例包包含源文件和编辑器，选图与这套对照图有所不同。

## 安装
　　把[技能压缩包](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/paper-figure-studio-v1.1.2.zip)解压到项目的 `.agents/skills/` 下。检查入口是 `.agents/skills/paper-figure-studio/SKILL.md`，避免重复嵌套同名目录。给 Codex 使用的 Python 环境安装下方依赖。也可以直接克隆仓库后从命令行运行。<br>
　　要试一张三维图，可以先[下载离线剖面](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.2/Silicon-section.html)，用浏览器打开查看。查看已渲染好的示例无需安装渲染环境。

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
　　版式与字体选择参考了 [PaperDraw](https://github.com/xzx34/PaperDraw) 和两篇科研图重绘笔记，详见[来源与致谢](references/sources.md)。项目代码与原创配方采用 [MIT 许可](LICENSE)。[Lexend](assets/fonts/Lexend-OFL.txt) 和 [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) 保留各自的 SIL 开放字体许可。首页、图包与视频中的原图保留各自的许可，详见[图源和改绘说明](docs/COMPARISONS.zh-CN.md#credits)。第 10、11 组使用同一张固态电池参考图，原始论文出处尚未确认。
