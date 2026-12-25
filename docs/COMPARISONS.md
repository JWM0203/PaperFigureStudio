# 七组原图与重绘 · Seven figures redrawn

[中文演示，36 秒](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-zh-CN.mp4) · [English video, 36 s](https://github.com/JWM0203/PaperFigureStudio/releases/download/v1.1.1/PaperFigureStudio-1.1.1-en.mp4) · [Credits and terms](#credits) · [12 downloadable studies](GALLERY.md)

　　每一组左边是论文原图节选，右边是依据论文重新画的示意图。时间对应中英文视频。点开图片可放大，文末列出原文链接与许可。

The left column reproduces selected paper figures. The right column shows a new schematic interpretation. Times match both videos. Open any image for a closer look.

## 00:00 · Swin Transformer

![Architecture and shifted windows in Swin-T, compared with a network drawn as feature stacks above two aligned grids](media/compare/swin.png)

　　让网格保持原位，平移橙色窗口。框内出现四种颜色，读者就能看出这次注意力计算跨过了哪些旧边界。上排的块数按 Swin-T 标注。下排用简化的 8 × 8 网格演示平移。

Keep the grid in place and shift the outline across four regions. The stack depths are 2, 2, 6 and 2. The 8 × 8 grid illustrates the operation at a smaller scale. [Liu et al., Figs. 3a and 2](https://arxiv.org/abs/2103.14030v2) · [Redraw](media/swin.png)

## 00:06 · 双空腔硅颗粒 · Silicon particle

![The final two preparation stages beside an exploded view and a frontal section through both voids](media/compare/silicon.png)

　　左图只取刻蚀前后的两个阶段。重绘时先拆开辨认材料，再用相同的半径画正剖面。青色二氧化硅层内外各有一处空腔。半径、颜色和拆解距离只作示意。

The excerpt shows the last two stages of Fig. 1a. The exploded view identifies the materials. The assembled section shows a void on each side of the silica shell. Dimensions and display offsets are illustrative. [Yang et al., Fig. 1a](https://doi.org/10.1038/srep10908) · [Redraw](media/shell.png) · [Recipe](../assets/recipes/shell.yml)

## 00:11 · PagedAttention

![One request with logical blocks 0, 1 and 2 mapped to physical blocks 7, 1 and 3](media/compare/paged.png)

　　输入词和新生成的词用两种颜色区分。读到 brought 时，可以沿橙线核对它从逻辑块 2 映射到物理块 3。词序、地址和占用量都沿用论文示例。

The two newly generated tokens share one accent color. Follow *brought* to physical block 3. Token order, addresses and occupancy follow the paper's worked example. [Kwon et al., Fig. 6](https://arxiv.org/abs/2309.06180v1) · [Redraw](media/paged.png)

## 00:16 · Reflexion

![Agent feedback diagram and a two-trial illustration of the desk lamp task](media/compare/reflexion.png)

　　图 2a 的回路和图 5 的动作记录来自同一篇论文。重绘保留两次尝试，把台灯所在的位置写到记忆回路上。桌面场景为示意，行动记录经过精简。

Align two attempts at the same task. The return arrow carries the remembered lamp location into the next attempt. The desk scenes condense the trajectory in Fig. 5. [Shinn et al., Figs. 2a and 5](https://arxiv.org/abs/2303.11366v4) · [Redraw](media/reflexion.png)

## 00:21 · CAMEL

![A role-playing framework and a two-column sequence of instructions and replies](media/compare/camel.png)

　　角色固定在两列，时间向下推进，指令和回复沿相反方向传递。只保留前两轮交流，列间距离不表示耗时。

Read downward through two exchanges. The participants stay in their columns while arrows alternate direction. The dialogue is condensed and the code fragments are illustrative. [Li et al., Fig. 1 and Eqs. 1–4](https://arxiv.org/abs/2303.17760v2) · [Redraw](media/camel.png)

## 00:26 · 反蛋白石 · Inverse opal

![A polymer sphere template and the cavities left after template removal, shown with a cut through the front row](media/compare/opal.png)

　　前后两幅重绘使用同一组球心。固定视角，切开前排孔壁，露出连通孔腔的小窗。模型使用理想排列，孔窗经过放大。

The two views share the same sphere centers. A cut through the front row reveals openings into neighboring pores. The idealized packing and enlarged openings illustrate the geometry. [Hedrich et al., Fig. 1a, ii–iii](https://doi.org/10.1021/acsami.4c10831)

<a id="wall"></a>

## 00:31 · 孔壁沉积 · Coating both sides of a pore wall

![Deposition on the two faces of a shell and a section exposing two orange bands](media/compare/wall.png)

　　把原图里的孔壁单独拿出来画，固定切口朝向。原始孔壁、双面沉积、继续覆盖三步并排看，末图中的两条橙带分别对应两侧的氧化铁层。颜色和膜厚只作示意。

The cut plane stays fixed across the bare wall, the coated wall and the final overlayer. Two orange bands trace the iron oxide on opposite faces. Layer thicknesses are exaggerated. [Hedrich et al., Fig. 1b](https://doi.org/10.1021/acsami.4c10831)

## Credits

　　下列论文的图版按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 引用。首页、图集及视频对原图做了节选、缩放与并排排版，视频另加动态圈注。右栏重绘调整了构图、视角、颜色和标注，部分案例合并了同一篇论文内的多个图示。原图保留上述许可，项目代码的许可另见 [MIT](../LICENSE)。<br>
　　离线图集收录前五组的重绘。两组反蛋白石案例只用于展示绘图方法。所有三维视图均为结构示意，不能用来推算实测尺寸或材料性能。

Paper figures are excerpted under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The README covers, plates and videos crop, resize and juxtapose those excerpts. The videos add temporary highlights. Paper Figure Studio redrew the right-hand illustrations with changed layouts, colors, viewpoints and annotations as described above. The source figures retain their CC BY 4.0 terms. The [MIT license](../LICENSE) applies separately to project code. No author endorsement is implied.

The first five redraws are in the [offline gallery](GALLERY.md). The two inverse opal comparisons are additional demonstrations. Renderings convey structure only. They provide no measured dimensions or performance data.

- Z. Liu et al. (2021). [Swin Transformer: Hierarchical Vision Transformer using Shifted Windows](https://arxiv.org/abs/2103.14030v2). Figs. 3a and 2.
- L. Y. Yang et al. (2015). [Dual yolk-shell structure of carbon and silica-coated silicon for high-performance lithium-ion batteries](https://doi.org/10.1038/srep10908). *Scientific Reports* 5, 10908. [Fig. 1a](https://www.nature.com/articles/srep10908/figures/1), final two steps.
- W. Kwon et al. (2023). [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180v1). Fig. 6.
- N. Shinn et al. (2023). [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366v4). Fig. 2a, with a condensed interpretation of Fig. 5.
- G. Li et al. (2023). [CAMEL: Communicative Agents for “Mind” Exploration of Large Language Model Society](https://arxiv.org/abs/2303.17760v2). Fig. 1, with notation from Eqs. 1–4.
- C. Hedrich et al. (2024). [Enhanced Photocatalytic Properties and Photoinduced Crystallization of TiO₂–Fe₂O₃ Inverse Opals Fabricated by Atomic Layer Deposition](https://doi.org/10.1021/acsami.4c10831). *ACS Applied Materials & Interfaces*. Fig. 1a (ii–iii) and Fig. 1b.

[English](../README.md) · [简体中文](../README.zh-CN.md) · [Design notes](../references/design.md)
