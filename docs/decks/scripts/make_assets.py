#!/usr/bin/env python3
"""Theme assets for the Marp decks, from aightech-brand tokens.

Writes docs/decks/theme/assets/:
  graticule-{dark,light}.png     cover graticule, 24 px cells, <= 5 % alpha, faded edges
  burst-footer-{dark,light}.svg  short EMG burst for the footer band
  burst-cover-{dark,light}.svg   the cover divider: burst on a flat baseline, copper pad at its start
  cleverhand-*.svg, lockup-*.svg copies of the marks (never edited here)

Burst geometry is the one in aightech-brand/templates/deck/build/prep.py, so the
decks match the PowerPoint template.
"""
import json
import math
import shutil
from pathlib import Path

import numpy as np
from PIL import Image

BRAND_DIR = Path.home() / "dev/aightech-brand"
OUT = Path(__file__).resolve().parents[1] / "theme/assets"
W, H, CELL = 1920, 1080, 24
MAG = [0.18, -0.42, 0.7, -0.55, 1.0, -0.8, 0.62, -0.95, 0.45, -0.6, 0.3, -0.35, 0.15]


def burst(length, amp, start, width):
    pts = [(0, 0), (start, 0)]
    n = len(MAG)
    for i, m in enumerate(MAG):
        t = (i + 0.5) / n
        pts.append((start + width * t, amp * m * math.sin(math.pi * t) ** 0.6))
    return pts + [(start + width, 0), (length, 0)]


def burst_svg(path, signal, copper, length, amp, start, width, stroke, pad_r=0):
    pad = max(stroke * 2, pad_r)
    w, h = length + 2 * pad, 2 * amp + 2 * pad
    d = " ".join(f"{'M' if i == 0 else 'L'}{x + pad:.1f},{amp + pad - y:.1f}"
                 for i, (x, y) in enumerate(burst(length, amp, start, width)))
    dot = (f'<circle cx="{pad:.1f}" cy="{amp + pad:.1f}" r="{pad_r}" fill="{copper}"/>'
           if pad_r else "")
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" '
        f'width="{w:.0f}" height="{h:.0f}"><path d="{d}" fill="none" stroke="{signal}" '
        f'stroke-width="{stroke}" stroke-linejoin="round" stroke-linecap="round"/>{dot}</svg>\n')


def graticule(path, colour, alpha_max=0.05):
    rgb = tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))
    a = np.zeros((H, W), dtype=np.float32)
    a[::CELL, :] = 1.0
    a[:, ::CELL] = 1.0
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    fade = np.clip(1.25 - r, 0, 1) ** 1.2
    img = np.zeros((H, W, 4), dtype=np.uint8)
    img[..., :3] = rgb
    img[..., 3] = (a * fade * alpha_max * 255).astype(np.uint8)
    Image.fromarray(img, "RGBA").save(path, optimize=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    brand = json.loads((BRAND_DIR / "brand.json").read_text())
    for theme in ("dark", "light"):
        c = brand["color"][theme]
        graticule(OUT / f"graticule-{theme}.png", c["text"])
        burst_svg(OUT / f"burst-footer-{theme}.svg", c["signal"], c["copper"],
                  length=220, amp=11, start=60, width=120, stroke=1.5)
        burst_svg(OUT / f"burst-cover-{theme}.svg", c["signal"], c["copper"],
                  length=1728, amp=36, start=96, width=300, stroke=1.5, pad_r=5)
        for src in (f"cleverhand/cleverhand-{theme}.svg",
                    f"lockup/cleverhand-lockup-signed-{theme}.svg",
                    f"lockup/cleverhand-lockup-{theme}.svg",
                    f"lockup/lockup-{theme}.svg",
                    f"lockup/wordmark-alexis-devillard-{theme}.svg",
                    f"mark/mark-helix-{theme}.svg"):
            shutil.copy(BRAND_DIR / src, OUT / Path(src).name)
    print("assets ->", OUT)


if __name__ == "__main__":
    main()
