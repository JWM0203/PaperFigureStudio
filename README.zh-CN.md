<div align="center">

# Paper Figure Studio · 科研绘图工作室

**论文里的网络图，每一层都能改。**

[![最新版本](https://img.shields.io/github/v/release/JWM0203/PaperFigureStudio?style=flat-square&color=0966a7)](https://github.com/JWM0203/PaperFigureStudio/releases/latest)
[![Python](https://img.shields.io/badge/Python-3.11%2B-12688e?style=flat-square)](scripts/requirements.txt)
[![MIT](https://img.shields.io/badge/Code-MIT-158175?style=flat-square)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/JWM0203/PaperFigureStudio?style=flat-square&logo=github&color=1b4560)](https://github.com/JWM0203/PaperFigureStudio/stargazers)

[English](README.md) · **简体中文** · [先试改一张图](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.0.0/Edit-a-layer.html) · [下载 11 个示例](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.0.0/PaperFigureStudio-examples-v1.0.0.zip) · [下载技能](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.0.0/paper-figure-studio-v1.0.0.zip)

[![观看 36 秒中文演示，查看单层改色、隐藏、调整间距和三维环绕渲染](docs/media/hero-zh-CN.png)](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.0.0/PaperFigureStudio-1.0.0-zh-CN.mp4)

[中文演示，36 秒](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.0.0/PaperFigureStudio-1.0.0-zh-CN.mp4) · [English demo](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.0.0/PaperFigureStudio-1.0.0-en.mp4)

</div>

## 先改一下第六层
　　下载 [Edit-a-layer.html](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.0.0/Edit-a-layer.html)，在电脑浏览器里打开。这份文件自带网络图和编辑器，离线可用，试用无需安装 Python。
1. 单击第六层，把蓝色换成橙色。勾选「隐藏所选对象」，看后面的网格是否完整。
2. 点「撤销」，拖动「层间距」。按住 Alt 单击可以选到单个格子。
3. 分别点「导出分层 SVG」和「保存可复现源文件」。之后用 JSON 重建 PDF、PNG 和可编辑 PPTX。
## 从问题出发选画法
　　这套工具既能作为[科研绘图技能](SKILL.md)交给智能体，也能用 Python 直接运行。网络层用轴测投影绘制，正面、顶面、侧面和网格可分别编辑。材料场景先建立独立三维几何，再交给 Mitsuba 3 计算光照和遮挡。
### 浅层分支在哪里汇合
![双分支网络，浅层特征经过投影和池化后与主路相加](docs/media/network.png)
　　这个示例有 12 个独立网络层、1,488 个可编辑网格。灰色和蓝色区分冻结与适配，浅层分支在末端进入加权融合。格子深浅是示意纹理。
### 一个注意力头内部做了什么
![橙色注意力头和下方矩阵运算一一对应](docs/media/multihead.png)
　　选出八个头中的一个，在下方展开掩码、归一化与加权求和。架构依据 [Vaswani 等的图 2](https://arxiv.org/abs/1706.03762)，六个词元的矩阵为教学算例。
### 一条记忆如何改变下一步
![智能体第一次失败后记住台灯在哪张桌子，第二次改变行动](docs/media/reflexion.png)
　　这条反馈线传递的是「灯在 1 号桌」。图中选取了 [Shinn 等图 2a 和图 5](https://arxiv.org/abs/2303.11366) 的任务步骤，省略中间搜索，保留两次尝试的关键差异。桌面为示意，未添加成功率。
### 颗粒和界面的阴影从哪里来
![复合涂层及独立建立的局部界面](docs/media/coating.png)
　　主体由 432 颗球形颗粒和 7 颗不规则晶粒组成。右侧局部单独建模。示例包含坐标、网格和场景参数。光照与遮挡保留在渲染位图里，文字、引线和箭头可以单独编辑。几何与颜色用于说明结构，未使用实验数据。
　　[浏览全部 11 个示例及论文出处](docs/GALLERY.md)
## 在项目里安装技能
　　把[技能压缩包](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.0.0/paper-figure-studio-v1.0.0.zip)解压到项目的 `.agents/skills/` 下。检查入口是 `.agents/skills/paper-figure-studio/SKILL.md`，避免重复嵌套同名目录。给智能体使用的 Python 环境安装下方依赖。也可以直接克隆仓库后从命令行运行。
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
python scripts/studio.py build coating --out ../figures/coating --pptx --strict
~~~
## 改图与交稿
- **源文件**　改结构、层数或数据时，修改复制出来的 YAML 或 JSON。默认输出包括 `source.json`、`edit.html`、SVG、嵌字 PDF、PNG、预览和 `audit.json`。加 `--pptx` 可生成原生分组的幻灯片。在 PowerPoint 中改图不会写回 JSON。
- **字体**　技能附带 Lexend 和 Roboto Serif。中文模板默认用微软雅黑，部分论文案例指定 Times New Roman。缺字体时请在配方副本中修改 `fonts.cjk` 或 `fonts.math`。桌面软件可能替换字体，请按实际版宽核对 PDF。
- **检查**　手动移动图层不会自动改道连线。提交前核对箭头端点、变量名、测量值和文稿引用。自动检查只能提示排版问题，稿件要求以目标会议或期刊为准。
- **本地运行**　离线编辑器和绘图核心不需要模型账号。自行接入的智能体有各自的数据处理方式。可选的 TeX 排版可能联网取得缺少的资源。使用他人的配方和脚本前请先检查内容。
　　[绘图原则](references/design.md)　·　[参数手册](references/recipes.md)　·　[三维建模](references/physical.md)　·　[验收记录](docs/TESTING.md)
## 致谢与许可
　　版式与字体选择参考了 [PaperDraw](https://github.com/xzx34/PaperDraw) 和两篇科研图重绘笔记，详见[来源与致谢](references/sources.md)。项目代码与原创配方采用 [MIT 许可](LICENSE)。[Lexend](assets/fonts/Lexend-OFL.txt) 和 [Roboto Serif](assets/fonts/RobotoSerif-OFL.txt) 保留各自的 SIL 开放字体许可。引用的论文及第三方材料归各自权利人所有。
