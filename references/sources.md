# Reference and reuse record

These are sources of design decisions. The code and recipes in this skill are project-specific implementations. The local rendering workflows grew from the author's solid-state cell and editable network studies. No source screenshot, private data table, account token, third-party figure or completed paper is required for a new project.

## PaperDraw

Reviewed [xzx34/PaperDraw](https://github.com/xzx34/PaperDraw/tree/a35dad39ad33a7f6e1b14fcfeea69d45e2c4a09d) at revision `a35dad39ad33a7f6e1b14fcfeea69d45e2c4a09d`. Use the linked sources to distinguish that project's editorial taste from submission requirements.

- [Standards](https://github.com/xzx34/PaperDraw/blob/a35dad39ad33a7f6e1b14fcfeea69d45e2c4a09d/STANDARDS.md) informed whole-paper consistency, information density, legibility at final size and refinement after choosing a design.
- [First figure](https://github.com/xzx34/PaperDraw/blob/a35dad39ad33a7f6e1b14fcfeea69d45e2c4a09d/kinds/first-figure/guide.md) informed two-dimensional alignment, a small number of color roles, careful type hierarchy and intentional icon use.
- [Explanatory](https://github.com/xzx34/PaperDraw/blob/a35dad39ad33a7f6e1b14fcfeea69d45e2c4a09d/kinds/explanatory/guide.md) and [experiment](https://github.com/xzx34/PaperDraw/blob/a35dad39ad33a7f6e1b14fcfeea69d45e2c4a09d/kinds/experiment/guide.md) informed visual explanation and traceability of observations.
- [Font directory](https://github.com/xzx34/PaperDraw/tree/a35dad39ad33a7f6e1b14fcfeea69d45e2c4a09d/fonts) supplied static Lexend and Roboto Serif files. Their respective copyrights and SIL Open Font License 1.1 files are in [assets/fonts](../assets/fonts/), with file digests in `origin.json`. The two fonts retain their own licenses. No third-party repository code or reference artwork is bundled.

## Notes on two redraws

- [荷塘听雨，《一眼 AI 味的论文图，我重画了一遍》](https://www.xiaohongshu.com/discovery/item/6b2a002c0000000028023868) and the supplied comment by 慢半拍实验室 informed the scene test, distinct particle silhouettes, direction checks, removing nested frames and placing labels at their marks. The physical workflow here uses original procedural geometry.
- [荷塘听雨，《流程图 AI 味重？看看我的手绘 skill》](https://www.xiaohongshu.com/discovery/item/6b2e4f780000000028023ad3) informed the thumbnail test, drawing transformations as real structures and explaining the role of each color. The attached diagram demonstrates a visual goal. Its appearance alone cannot establish the exact authoring stack.

This implementation adds intact hidden geometry, per-cell editable shading, an offline editor, source replay, native presentation objects, print checks and independent camera registration. No agent delegation or remote generation service is required.
