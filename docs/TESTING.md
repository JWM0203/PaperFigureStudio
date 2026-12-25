# Release checks · v1.0.0

　　本次在 Windows 上用 Python 3.13 测试。数值检查针对示例定义，不能替代论文作者对方法和数据的确认。下列命令应在技能目录中执行，输出保存在外部目录。

| Check | Observed on the release workstation |
|---|---|
| CPU self-test | Checked row normalization and weighted output, embedding, SVG hierarchy, native slide shapes, a hidden layer, a cell recolor and a deliberately invalid picture. |
| Layout defaults | The four built-in recipes have no automatic panel letters or section headings. Optional justifications are honored. |
| Offline edits | Opened the stack in Chromium, selected layer six, changed its color, hid it, undid the hide and changed pitch from 21 to 14 pt. Rebuilt the downloaded JSON with the CLI. The result has 12 layers and 1,824 cells. |
| Gallery | Built 11 examples with strict checks and native PPTX. The coating uses two embedded physical panels. The other ten are vector diagrams. |
| Device | NVIDIA GeForce RTX 5070 Ti Laptop GPU, Mitsuba 3.10.0, Dr.Jit 1.6.0 and the CUDA RGB backend. Verified actual ray-traced foreground pixels and readback before the material builds. |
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
python scripts/studio.py build coating --out ../checks/coating --pptx --strict
~~~

The editorial checks flag candidates. They cannot validate physical measurements, the scientific interpretation or compliance with a venue. Results on other devices, font environments and slide applications can differ. The demo uses captured editor states with animated pointers and a separately rendered camera move. A single build produces a still illustration.

[Home](../README.md) · [中文说明](../README.zh-CN.md)
