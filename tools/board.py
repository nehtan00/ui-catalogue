#!/usr/bin/env python3
"""Tile reference images into one numbered contact sheet (one image to look at / send).

  board.py OUT.png IMG [IMG ...] [--labels "1. Headspace paywall" "2. ..."] [--cell 360]

Numbers on the sheet match the order given, so the board text can refer to #1, #2...
"""
import argparse, math
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("images", nargs="+")
ap.add_argument("--labels", nargs="*"); ap.add_argument("--cell", type=int, default=360)
ap.add_argument("--cols", type=int, default=0)
a = ap.parse_args()

cell, pad, cap = a.cell, 16, 34
n = len(a.images)
cols = a.cols or (n if n <= 3 else 3 if n <= 9 else 4)
rows = math.ceil(n / cols)
# cells are portrait-friendly for phone screens; landscape shots letterbox inside
cw, ch = cell, int(cell * 1.6)
W, H = cols * (cw + pad) + pad, rows * (ch + cap + pad) + pad
sheet = Image.new("RGB", (W, H), (245, 244, 240))
draw = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
except OSError:
    font = ImageFont.load_default()
for i, path in enumerate(a.images):
    r, c = divmod(i, cols)
    x, y = pad + c * (cw + pad), pad + r * (ch + cap + pad)
    im = Image.open(path).convert("RGB")
    im.thumbnail((cw, ch))
    draw.rectangle([x, y, x + cw, y + ch], fill=(230, 228, 222))
    sheet.paste(im, (x + (cw - im.width) // 2, y + (ch - im.height) // 2))
    label = a.labels[i] if a.labels and i < len(a.labels) else f"{i + 1}"
    if not label.startswith(f"{i + 1}"): label = f"{i + 1}. {label}"
    while draw.textlength(label, font=font) > cw and len(label) > 4: label = label[:-2] + "…" if not label.endswith("…") else label[:-2] + "…"
    draw.text((x, y + ch + 8), label, fill=(40, 40, 38), font=font)
sheet.save(a.out)
print(a.out, f"{W}x{H}")
