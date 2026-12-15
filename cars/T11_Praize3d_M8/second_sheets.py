# Every-second study sheets for a tutorial episode.
# Input: frames extracted at 1 fps (s_00001.jpg = 0:00). Every second is compared with the last kept frame;
# seconds where the screen did not change are merged into that frame and its label shows the time range,
# so each distinct second is read once. Sheets are 4x3 tiles, read in order next to the transcript.
# Run: py -3.14 -I second_sheets.py FRAMES_DIR OUT_DIR [THRESH]
import sys, os, glob, json
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageStat
src, out = sys.argv[1], sys.argv[2]; TH = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35
os.makedirs(out, exist_ok=True)
fs = sorted(glob.glob(os.path.join(src, "s_*.jpg")))
def small(p): return Image.open(p).convert("L").resize((240, 135))
groups = []; last = None
for i, p in enumerate(fs):
    s = small(p)
    if last is None or ImageStat.Stat(ImageChops.difference(s, last)).mean[0] > TH or i - groups[-1]["start"] >= 10:
        groups.append({"start": i, "end": i, "frame": os.path.basename(p)}); last = s
    else:
        groups[-1]["end"] = i
json.dump(groups, open(os.path.join(out, "groups.json"), "w"), indent=0)
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
mmss = lambda t: f"{t // 60:02d}:{t % 60:02d}"
TW, TH2, C, R = 480, 270, 4, 3
for k in range(0, len(groups), C * R):
    sheet = Image.new("RGB", (TW * C, TH2 * R), (20, 20, 20)); d = ImageDraw.Draw(sheet)
    for j, g in enumerate(groups[k:k + C * R]):
        im = Image.open(os.path.join(src, g["frame"])).resize((TW, TH2)); x, y = (j % C) * TW, (j // C) * TH2
        sheet.paste(im, (x, y))
        lab = mmss(g["start"]) + ("" if g["end"] == g["start"] else f"-{mmss(g['end'])}")
        d.rectangle([x, y, x + 12 * len(lab) + 10, y + 28], fill=(0, 0, 0)); d.text((x + 5, y + 2), lab, font=font, fill=(255, 230, 0))
    sheet.save(os.path.join(out, f"sheet_{k // (C * R) + 1:03d}.jpg"), quality=88)
print("SECONDS", len(fs), "DISTINCT", len(groups), "SHEETS", (len(groups) + C * R - 1) // (C * R))
