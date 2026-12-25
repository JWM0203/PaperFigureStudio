<div align="center">

# Paper Figure Studio · 科研绘图工作室

**开源科研绘图 Skill，画清网络结构、智能体的行动和材料内部的空间关系。**

[![最新版本](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)

[English](README.md) · **简体中文** · [查看双空腔剖面](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/Silicon-section.html) · [下载 12 个示例](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-examples-v1.1.1.zip) · [下载技能](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/paper-figure-studio-v1.1.1.zip)

[![对照论文原图和 Skill 重绘的 Swin 网络与双空腔硅颗粒，点击打开 36 秒中文视频](docs/media/compare/cover-zh-CN.png)](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4)

**[中文视频，36 秒](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4)** · [English video](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4) · [七组高清对照与论文出处](docs/COMPARISONS.md)

</div>

<details>
<summary>在本页看完七组对照，展开播放 36 秒静音预览</summary>

![四组计算机与三组材料插图，每组先对照原图和重绘，再看关键局部](docs/media/compare/preview-zh-CN.webp)

　　[下载有声高清版](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4)　·　[逐张看大图](docs/COMPARISONS.md)
</details>

## 先想清楚，读者第一眼要看见什么？
　　把论文方法、参考图或手绘草稿交给 [Paper Figure Studio](SKILL.md)，再告诉它读者看完图要能回答的一个问题。这个问题决定了画面里什么该固定，哪里该放大，标注该落在哪儿。<br>
　　**窗口移了，哪些区域能互相看见？**　上图的 [Swin Transformer](https://arxiv.org/abs/2103.14030v2) 保留四个阶段和各自的块数。下面的小网格保持不动，只让橙框沿两个方向各移两格。框里的四种颜色，正好对应原来的四个窗口。[放大看网络图](docs/media/swin.png)。<br>
　　**硅颗粒里的两处空腔在哪儿？**　把[硅颗粒](https://doi.org/10.1038/srep10908)拆开，能认出每层材料，间距却变了。合起来再切一刀，沿一条半径就能读出硅核、空腔、二氧化硅、空腔和碳壳。两幅图共用[一组几何参数](assets/recipes/shell.yml)，用 NumPy 建模、Mitsuba 3 渲染，尺寸只作示意。[下载剖面图离线查看](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/Silicon-section.html)。
## 跟着一个词，找到它在显存里的位置
![PagedAttention 原图和重绘，生成的两个词用橙色标出，连接逻辑块和物理块](docs/media/compare/paged.png)

　　在右图找到 **brought**，顺着橙线从逻辑块 2 走到物理块 3。起点和终点都保留这个词，读者可以直接对照 [Kwon 等的图 6](https://arxiv.org/abs/2309.06180v1) 核查地址。[放大看显存映射](docs/media/paged.png)。
## 一条记忆，怎样改变下一次行动？
![Reflexion 原图和重绘，台灯和杯子的位置揭示两次行动的差别](docs/media/compare/reflexion.png)

　　第一次，智能体拿着杯子离开了有灯的桌子。它记住“台灯在一号桌”，第二次就直接去了一号桌。把这句话写在回路上，便能把 [Shinn 等的图 2a](https://arxiv.org/abs/2303.11366v4) 和图 5 的具体任务联系起来。[放大看两轮行动](docs/media/reflexion.png)。
## 切开第一排，露出孔腔间的小窗
![反蛋白石原图和重绘，球形模板和切开的孔腔使用相同的球心](docs/media/compare/opal.png)

　　蓝色模板球和右侧的孔腔共用一组球心。固定视角，切开第一排孔壁，才看得见相邻孔腔之间的小窗。再[单独放大一个孔壁](docs/COMPARISONS.md#wall)，就能分辨两侧的沉积层。结构参考 [Hedrich 等的图 1](https://doi.org/10.1021/acsami.4c10831)，孔窗和膜厚为便于观察做了放大。<br>
　　[看全部七组对照，包括 CAMEL 双角色对话](docs/COMPARISONS.md)　·　[浏览 12 个离线示例](docs/GALLERY.md)　·　[绘图原则](references/design.md)<br>
　　左栏节选自六篇论文，右栏为依据论文重新绘制的示意图。[图源与改绘说明](docs/COMPARISONS.md#credits)逐项列出原图、改动和 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。四个计算机案例和硅颗粒剖面可在示例包里复用，两组反蛋白石图为额外演示。
## 在项目里安装技能
　　把[技能压缩包](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/paper-figure-studio-v1.1.1.zip)解压到项目的 `.agents/skills/` 下。检查入口是 `.agents/skills/paper-figure-studio/SKILL.md`，避免重复嵌套同名目录。给智能体使用的 Python 环境安装下方依赖。也可以直接克隆仓库后从命令行运行。
　　拿到论文方法或自己的草图后，可以这样提要求。
> 　　请用 $paper-figure-studio 画出我的双分支模型。先读方法与图注，保留张量尺寸。用一种强调色标出辅助分支，维度贴在对应层旁边。整张图沿主路连续展开，只有需要独立引用的视图才分图。给我 SVG、PDF、可编辑 PPTX、离线编辑器和源文件，并标明哪些量是示意。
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
　　版式与字体选择参考了 [PaperDraw](https://github.com/xzx34/PaperDraw) 和两篇科研图重绘笔记，详见[来源与致谢](references/sources.md)。项目代码与原创配方采用 [MIT 许可](LICENSE)。[Lexend](assets/fonts/Lexend-OFL.txt) 和 [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) 保留各自的 SIL 开放字体许可。首页和两支视频引用的图版见[图源和许可](docs/COMPARISONS.md#credits)，其他第三方材料保留各自许可。
