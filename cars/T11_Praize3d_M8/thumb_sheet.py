"""Contact sheet of every image in a folder (Pillow, data only). Usage: thumb_sheet.py DIR OUT.jpg [COLS]"""
import sys, os
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 8
fs = sorted(f for f in os.listdir(d) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')))
W, H = 240, 170
rows = (len(fs) + cols - 1) // cols
sheet = Image.new('RGB', (cols * W, rows * H), (30, 30, 30))
dr = ImageDraw.Draw(sheet)
for k, f in enumerate(fs):
    try:
        im = Image.open(os.path.join(d, f)); im.load(); sz = im.size
        im = im.convert('RGB'); im.thumbnail((W - 4, H - 22))
    except Exception as e:
        im = None; sz = ('bad',)
    x, y = (k % cols) * W, (k // cols) * H
    if im: sheet.paste(im, (x + 2, y + 18))
    dr.text((x + 3, y + 2), f"{f[:14]} {sz[0]}x{sz[1] if len(sz)>1 else ''}", fill=(255, 220, 0))
sheet.save(out, quality=88); print(out, len(fs))
