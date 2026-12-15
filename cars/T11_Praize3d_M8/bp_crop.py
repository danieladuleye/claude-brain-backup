"""Crop a region of an image, upscale, draw a labelled pixel grid (in ORIGINAL crop coords).
Usage: bp_crop.py IN OUT x0 y0 x1 y1 [scale] [grid]"""
import sys
from PIL import Image, ImageDraw
a = sys.argv
im = Image.open(a[1]).convert('RGB')
x0, y0, x1, y1 = map(int, a[3:7]); s = float(a[7]) if len(a) > 7 else 2; g = int(a[8]) if len(a) > 8 else 20
c = im.crop((x0, y0, x1, y1)).resize((int((x1-x0)*s), int((y1-y0)*s)), Image.LANCZOS)
d = ImageDraw.Draw(c)
for x in range((x0 // g + 1) * g, x1, g):
    X = (x - x0) * s; major = x % (g*5) == 0
    d.line([(X, 0), (X, c.height)], fill=(255, 0, 0) if major else (255, 170, 170), width=1)
    if major: d.text((X + 2, 2), str(x), fill=(200, 0, 0))
for y in range((y0 // g + 1) * g, y1, g):
    Y = (y - y0) * s; major = y % (g*5) == 0
    d.line([(0, Y), (c.width, Y)], fill=(0, 0, 255) if major else (170, 170, 255), width=1)
    if major: d.text((2, Y + 2), str(y), fill=(0, 0, 200))
c.save(a[2]); print(a[2], c.size)
