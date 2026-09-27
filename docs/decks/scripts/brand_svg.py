#!/usr/bin/env python3
"""Plot a KiCad board as a brand-coloured copper drawing.

    brand_svg.py BOARD.kicad_pcb OUT_PREFIX

Writes OUT_PREFIX-dark.svg and OUT_PREFIX-light.svg:
front copper in Copper, back copper in muted, board outline in text colour,
drill holes in the page background. Colours come from aightech-brand/brand.json
(tokens only, no hex typed here).
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

BRAND = Path.home() / "dev/aightech-brand/brand.json"


def tokens():
    data = json.loads(BRAND.read_text())
    out = {}
    for mode in ("dark", "light"):
        c = data["color"][mode] if "color" in data else data[mode]
        out[mode] = c
    return out


def pick(c, *keys):
    for k in keys:
        v = c.get(k)
        if isinstance(v, dict):
            v = v.get("hex") or v.get("value")
        if v:
            return v
    raise KeyError(keys)


def body(svg_text):
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg_text, re.S).group(1)
    inner = re.sub(r"<title>.*?</title>|<desc>.*?</desc>", "", inner, flags=re.S)
    return inner


def main(pcb, prefix):
    pcb = Path(pcb)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            ["kicad-cli", "pcb", "export", "svg", str(pcb), "-o", tmp,
             "--layers", "F.Cu,B.Cu,Edge.Cuts", "--mode-multi", "--black-and-white",
             "--page-size-mode", "2", "--exclude-drawing-sheet"],
            check=True, capture_output=True)
        files = {p.stem.rsplit("-", 1)[-1]: p.read_text() for p in Path(tmp).glob("*.svg")}
    head = re.search(r"<svg[^>]*>", files["Front"], re.S).group(0)
    vb = re.search(r'viewBox="([^"]+)"', head).group(1)
    x, y, w, h = (float(v) for v in vb.split())
    pad = max(w, h) * 0.04
    vb = f"{x - pad:.4f} {y - pad:.4f} {w + 2 * pad:.4f} {h + 2 * pad:.4f}"

    for mode, c in tokens().items():
        bg, text, muted, copper = (pick(c, "bg"), pick(c, "text"),
                                   pick(c, "muted"), pick(c, "copper"))
        layers = [("Back", muted, 0.3), ("Front", copper, 1.0), ("Edge_Cuts", text, 1.0)]
        parts = []
        for name, colour, op in layers:
            g = body(files[name]).replace("#000000", colour).replace("#FFFFFF", bg)
            parts.append(f'<g opacity="{op}">{g}</g>')
        out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" '
               f'width="{(w + 2 * pad) * 40:.0f}" height="{(h + 2 * pad) * 40:.0f}">'
               + "".join(parts) + "</svg>\n")
        Path(f"{prefix}-{mode}.svg").write_text(out)


if __name__ == "__main__":
    main(*sys.argv[1:3])
