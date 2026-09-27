#!/usr/bin/env python3
"""Prepare deck images.

1. img/kicad/*.png: crop the transparent margin left by kicad-cli (keep 24 px), cap at
   1000 px and quantize to 256 colours; slides show them at 560 px at most.
2. Blender renders and photos from the hardware repo, GUI screenshot and scope
   captures from the software repos -> img/render/, max 1600 px.
   Renders on pure black get that background cut out (flood fill from the border),
   so they sit on the Ink page without a visible rectangle.
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

DECKS = Path(__file__).resolve().parents[1]
HW_IMG = DECKS.parents[1] / "hardware/CleverHand-hardware/docs/img"
SW = DECKS.parents[1] / "software"
MAX = 1600
KICAD_MAX = 1000

# source name -> (output name, cut black background?)
RENDERS = {
    "bracelet_one.png": ("bracelet-top.png", True),
    "bracelet.png": ("bracelet.png", True),
    "v3_1.png": ("v3-node-1.png", True),
    "v3_2.png": ("v3-node-2.png", True),
    "v3_3.png": ("v3-node-3.png", True),
    "pannel.jpg": ("panel-photo.jpg", False),
}

# screenshots and scope captures from the software repos, copied as they are
SOFT = {
    "tools/Cleverhand-configGUI/docs/gui.png": "config-gui.png",
    "firmware/hc32l110_clvhd/initialisation/MOD3.JPG": "scope-enumeration.jpg",
    "firmware/hc32l110_clvhd/sample/timing_diagram.png": "timing-enumeration.png",
}


def crop_alpha(im, margin=24):
    box = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    if not box:
        return im
    l, t, r, b = box
    return im.crop((max(l - margin, 0), max(t - margin, 0),
                    min(r + margin, im.width), min(b + margin, im.height)))


def cut_black(im, thresh=10):
    rgb = im.convert("RGB")
    dark = rgb.convert("L").point(lambda v: 255 if v <= thresh else 0)
    mask = Image.new("L", im.size, 0)
    mask.paste(dark)
    # flood from the four corners: only background connected to the edge goes
    for xy in ((0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)):
        if mask.getpixel(xy) == 255:
            ImageDraw.floodfill(mask, xy, 128)
    bg = mask.point(lambda v: 255 if v == 128 else 0).filter(ImageFilter.GaussianBlur(1.2))
    out = rgb.convert("RGBA")
    out.putalpha(ImageChops.invert(bg))
    return crop_alpha(out)


def main():
    for p in sorted((DECKS / "img/kicad").glob("*.png")):
        im = Image.open(p)
        if im.mode == "P":
            continue  # already processed
        im = crop_alpha(im.convert("RGBA"))
        im.thumbnail((KICAD_MAX, KICAD_MAX), Image.LANCZOS)
        im.quantize(256, method=Image.Quantize.FASTOCTREE).save(p, optimize=True)

    out_dir = DECKS / "img/render"
    out_dir.mkdir(parents=True, exist_ok=True)
    for src, (dst, cut) in RENDERS.items():
        f = HW_IMG / src
        if not f.exists():
            print("missing", f)
            continue
        im = Image.open(f)
        im = cut_black(im) if cut else im.convert("RGB")
        im.thumbnail((MAX, MAX), Image.LANCZOS)
        if dst.endswith(".jpg"):
            im.convert("RGB").save(out_dir / dst, quality=85, optimize=True)
        elif im.mode == "RGBA":
            im.quantize(256, method=Image.Quantize.FASTOCTREE).save(out_dir / dst, optimize=True)
        else:
            im.save(out_dir / dst, optimize=True)
        print(dst, im.size)

    for src, dst in SOFT.items():
        f = SW / src
        if not f.exists():
            print("missing", f)
            continue
        im = Image.open(f).convert("RGB")
        im.thumbnail((MAX, MAX), Image.LANCZOS)
        im.save(out_dir / dst, **({"quality": 88} if dst.endswith(".jpg") else {"optimize": True}))
        print(dst, im.size)


if __name__ == "__main__":
    main()
