# Release checks · v1.1.1

　　本次更新了文档和演示视频。技能包、示例包和离线剖面与 1.1.0 版逐字节相同。下表保留原版本在 Windows 与 Python 3.13 下的测试结果。数值检查针对示例定义，不能替代论文作者对方法和数据的确认。下列命令应在技能目录中执行，输出保存在外部目录。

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

The editorial checks flag candidates. They cannot validate physical measurements, the scientific interpretation or compliance with a venue. Results on other devices, font environments and slide applications can differ. The v1.1.1 update changes documentation and media. The skill ZIP, examples ZIP and standalone section are byte-for-byte identical to v1.1.0. The table records the checks on that build.

## Comparison videos

Both 36-second videos run at 1920 × 1080 and 60 fps. We decoded all 2,160 frames of each H.264 file, checked the AAC stereo track at 48 kHz, and reviewed frames from all seven comparisons. The silent WebP previews contain 288 frames each. The [case notes](COMPARISONS.md) distinguish source excerpts, schematic assumptions and additional inverse opal studies. The command-line recipes deliver still illustrations.

[Home](../README.md) · [中文说明](../README.zh-CN.md)
