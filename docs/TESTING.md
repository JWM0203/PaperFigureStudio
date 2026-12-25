# Release checks · v1.1.0

　　本次在 Windows 上用 Python 3.13 测试。数值检查针对示例定义，不能替代论文作者对方法和数据的确认。下列命令应在技能目录中执行，输出保存在外部目录。

| Check | Observed on the release workstation |
|---|---|
| CPU self-test | Checked row normalization and weighted output, embedding, SVG hierarchy, native slide shapes, a hidden layer, a cell recolor and a deliberately invalid picture. |
| Layout defaults | The five built-in recipes have no automatic panel letters or section headings. Optional justifications are honored. |
| Offline edits | Opened the stack in Chromium, selected layer six, changed its color, hid it, undid the hide and changed pitch from 21 to 14 pt. Rebuilt the downloaded JSON with the CLI. The result has 12 layers and 1,824 cells. |
| Gallery | Twelve strict builds with native PPTX. The shell and coating each use two physical images. The other ten use vectors. |
| Device | NVIDIA GeForce RTX 5070 Ti Laptop GPU, Mitsuba 3.10.0, Dr.Jit 1.6.0 and the CUDA RGB backend. Verified actual ray-traced foreground pixels and readback before the material builds. |
| Cutaway | Tested shell radii, separated centers, both void widths, mesh normals and rejection of invalid input. Rendered a 2,376 × 1,728 exploded view and a 1,536 × 1,536 section at 144 samples per pixel. |
| Geometry | The main scene has 432 spheres and 7 irregular grains. Check the gap bounds and camera matrix in `coating/scenes/bed/trace.json`. The independent detail contains 32 spheres. |

~~~bash
python scripts/studio.py doctor
python -B scripts/selftest.py ../checks/core
python scripts/studio.py build attention --out ../checks/attention --pptx --strict
python scripts/review.py ../checks/attention/figure.svg --min-pt 5.8 --strict
~~~

The GPU checks are optional for users of the vector workflow.

~~~bash
python scripts/studio.py doctor --gpu ../checks/probe
python scripts/studio.py build shell --out ../checks/shell --pptx --strict
python scripts/studio.py build coating --out ../checks/coating --pptx --strict
~~~

The editorial checks flag candidates. They cannot validate physical measurements, the scientific interpretation or compliance with a venue. Results on other devices, font environments and slide applications can differ. The 36-second film uses a separate animation pass with 181 traced shell views and 241 particle views. The command-line recipes deliver still illustrations. Mip-NeRF and the inverse opal are additional film studies outside the twelve downloadable examples.

[Home](../README.md) · [中文说明](../README.zh-CN.md)
