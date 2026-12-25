<div align="center">

# Paper Figure Studio · 科研绘图工作室

**用一张图讲清论文里的计算、反馈与三维结构。**

[![最新版本](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)

[English](README.md) · **简体中文** · [查看双空腔剖面](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/Silicon-section.html) · [下载 12 个示例](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/PaperFigureStudio-examples-v1.1.0.zip) · [下载技能](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/paper-figure-studio-v1.1.0.zip)

[![观看 36 秒中文演示，从双空腔剖面到网络计算和智能体反馈](docs/media/hero-zh-CN.png)](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/PaperFigureStudio-1.1.0-zh-CN.mp4)

[中文演示，36 秒](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/PaperFigureStudio-1.1.0-zh-CN.mp4) · [English demo](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/PaperFigureStudio-1.1.0-en.mp4)

</div>

## 一颗硅球，怎样画清两处空腔？
　　从外面看，读者只能看到碳壳。把外壳、二氧化硅壳和硅核沿同一根轴拆开，能交代组成。要确认两处空腔的位置，就得把它们放回去，再正对切面看。下图右侧的色带把从球心到表面的顺序摊开，两段浅色对应两处空腔。
![双空腔硅负极，拆解视图与同心剖面共用五个半径](docs/media/shell.png)
　　这张图由内置的 [shell 配方](assets/recipes/shell.yml) 生成。NumPy 构建带厚度的球壳、内壁与切口，Mitsuba 3 用正交相机和柔光源追踪光线。两个视角共用五个半径，各自渲染。结构依据 [Yang 等的图 1a](https://doi.org/10.1038/srep10908)，半径、配色和拆解距离均为示意。
　　[下载单图](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/Silicon-section.html)后用桌面浏览器打开，即可离线查看。示例包还提供建模参数和渲染记录。
## 先找出图里最重要的变化
　　[这套技能](SKILL.md)先读论文方法、图注和数据，确定读者需要比较什么。画计算时沿着同一条路径展开，画反馈时对齐前后两次动作，画材料时用剖面露出被遮住的结构。缩成单栏后，最重要的关系仍应一眼可见。
### 窗口移动以后，哪些位置能相互关注？
![Swin 的层次结构和移位窗口，从四个相邻区域形成一个新窗口](docs/media/swin.png)
　　固定网格和原来的分区颜色，只移动窗口的边界。横竖各移两格，就能看出新窗口跨过了哪四块区域。图中采用 [Liu 等的 Swin Transformer](https://arxiv.org/abs/2103.14030) 结构，网格经过简化。
### 一个注意力头内部做了什么
![橙色注意力头和下方矩阵运算一一对应](docs/media/multihead.png)
　　选出八个头中的一个，在下方展开掩码、归一化与加权求和。架构依据 [Vaswani 等的图 2](https://arxiv.org/abs/1706.03762)，六个词元的矩阵为教学算例。
### 一条记忆如何改变下一步
![智能体第一次失败后记住台灯在哪张桌子，第二次改变行动](docs/media/reflexion.png)
　　这条反馈线传递的是「灯在 1 号桌」。图中选取了 [Shinn 等图 2a 和图 5](https://arxiv.org/abs/2303.11366) 的任务步骤，省略中间搜索，保留两次尝试的关键差异。桌面为示意，未添加成功率。
### 颗粒和界面的阴影从哪里来
![复合涂层及独立建立的局部界面](docs/media/coating.png)
　　主体由 432 颗球形颗粒和 7 颗不规则晶粒组成。右侧局部单独建模。示例包含坐标、网格和场景参数。光照与遮挡保留在渲染位图里，文字、引线和箭头可以单独编辑。几何与颜色用于说明结构，未使用实验数据。
　　演示视频另含 [Mip-NeRF 的锥台采样](https://arxiv.org/abs/2103.13415) 和[反蛋白石孔腔](https://doi.org/10.1021/acsami.4c10831)两个延伸案例。下方的 12 个示例以图集目录为准。
　　[浏览全部 12 个示例及论文出处](docs/GALLERY.md)
## 在项目里安装技能
　　把[技能压缩包](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.0/paper-figure-studio-v1.1.0.zip)解压到项目的 `.agents/skills/` 下。检查入口是 `.agents/skills/paper-figure-studio/SKILL.md`，避免重复嵌套同名目录。给智能体使用的 Python 环境安装下方依赖。也可以直接克隆仓库后从命令行运行。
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
　　版式与字体选择参考了 [PaperDraw](https://github.com/xzx34/PaperDraw) 和两篇科研图重绘笔记，详见[来源与致谢](references/sources.md)。项目代码与原创配方采用 [MIT 许可](LICENSE)。[Lexend](assets/fonts/Lexend-OFL.txt) 和 [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) 保留各自的 SIL 开放字体许可。引用的论文及第三方材料归各自权利人所有。
