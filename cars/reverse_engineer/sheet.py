# contact sheet: sheet.py out.png cols w h label=path ...
import sys
from PIL import Image, ImageDraw, ImageFont
out, cols, w, h = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
items = [x.split("=", 1) for x in sys.argv[5:]]
rows = (len(items) + cols - 1) // cols; S = Image.new("RGB", (cols * w, rows * h), (30, 30, 30))
f = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
for i, (lab, p) in enumerate(items):
    im = Image.open(p).convert("RGB"); im.thumbnail((w, h)); S.paste(im, ((i % cols) * w, (i // cols) * h))
    ImageDraw.Draw(S).text(((i % cols) * w + 6, (i // cols) * h + 4), lab, fill=(220, 30, 30), font=f)
S.save(out)
