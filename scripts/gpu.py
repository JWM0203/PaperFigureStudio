"""Verify a real CUDA path trace before constructing any physical scene."""

import ctypes
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np


def runtime():
    default = (
        Path.home()
        / ".cache"
        / "paper-figure-studio"
        / f"py{sys.version_info.major}{sys.version_info.minor}"
    )
    cache = Path(os.environ.get("PAPER_FIGURE_DEPS", default))
    if cache.is_dir() and str(cache.resolve()) not in sys.path:
        sys.path.insert(0, str(cache.resolve()))
    import drjit as dr
    import mitsuba as mi

    return mi, dr


def probe(out):
    if not __debug__:
        raise RuntimeError("The physical workflow requires validation. Run Python without -O.")
    mi, dr = runtime()
    mi.set_variant("cuda_ad_rgb")
    assert mi.variant() == "cuda_ad_rgb" and dr.has_backend(dr.JitBackend.CUDA)
    assert dr.backend_v(mi.Float) == dr.JitBackend.CUDA
    dr.set_log_level(dr.LogLevel.Warn)
    start = time.perf_counter()
    T = mi.ScalarTransform4f
    sc = mi.load_dict(
        {
            "type": "scene",
            "integrator": {"type": "path", "max_depth": 4, "hide_emitters": True},
            "sensor": {
                "type": "orthographic",
                "to_world": T().look_at(origin=[0, -4, 1], target=[0, 0, 0], up=[0, 0, 1]),
                "film": {
                    "type": "hdrfilm",
                    "width": 128,
                    "height": 96,
                    "pixel_format": "rgba",
                    "rfilter": {"type": "box"},
                },
            },
            "object": {
                "type": "sphere",
                "radius": 0.6,
                "bsdf": {"type": "diffuse", "reflectance": {"type": "rgb", "value": [0.57, 0.42, 0.21]}},
            },
            "area": {
                "type": "rectangle",
                "to_world": T().look_at(origin=[-2, -3, 3], target=[0, 0, 0], up=[0, 0, 1]),
                "emitter": {"type": "area", "radiance": {"type": "rgb", "value": [12, 12, 12]}},
            },
        }
    )
    gpu = mi.render(sc, spp=24, seed=17)
    dr.eval(gpu)
    dr.sync_thread()
    x = np.array(gpu)
    assert x.shape == (96, 128, 4) and np.isfinite(x).all()
    sel = x[..., 3] > 0.9
    assert 0.15 < sel.mean() < 0.65 and x[sel, 0].std() > 0.01 and x[sel, 0].max() > 0.05
    dll = {}
    if platform.system() == "Windows":
        kernel = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel.GetModuleHandleW.restype = ctypes.c_void_p
        for n in ["nvcuda.dll", "nvoptix.dll"]:
            dll[n] = bool(kernel.GetModuleHandleW(ctypes.c_wchar_p(n)))
        assert all(dll.values()), dll
    info = {
        "time_s": round(time.perf_counter() - start, 3),
        "variant": mi.variant(),
        "cuda_array": str(dr.backend_v(mi.Float)),
        "cuda_driver_modules": dll,
        "gpu": subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=name,driver_version,memory.total,compute_cap",
                "--format=csv,noheader",
            ],
            text=True,
        ).strip()
        if __import__("shutil").which("nvidia-smi")
        else "unreported",
        "python": sys.version.split()[0],
        "numpy": np.__version__,
        "mitsuba": mi.__version__,
        "drjit": dr.__version__,
        "shape": x.shape,
        "spp": 24,
        "integrator": "path",
        "foreground_pixels": int(sel.sum()),
        "red_std": float(x[sel, 0].std()),
        "center_linear_rgba": x[48, 64].tolist(),
        "finite": True,
    }
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "gpu.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    from PIL import Image

    png = mi.Bitmap(gpu).convert(mi.Bitmap.PixelFormat.RGBA, mi.Struct.Type.UInt8, True)
    Image.fromarray(np.array(png)).save(out / "gpu_probe.png")
    print("GPU trace OK", info["gpu"], info["variant"], flush=True)
    return info
