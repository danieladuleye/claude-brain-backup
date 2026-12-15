"""One row per shot, N frames across, so a shot's motion reads left to right.

Usage: python shot_sheets.py refs/clip.mp4 [frames_per_shot] [shots_per_sheet]
Needs research/<clip>_shots.json from analyze_ref.py.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

FW, FH = 160, 284


def decode(path):
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={FW}:{FH}", "-pix_fmt", "rgb24",
           "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, FH, FW, 3)


def main(path, per_shot=6, per_sheet=8):
    path = Path(path)
    root = path.parent.parent
    meta = json.loads((root / "research" / f"{path.stem}_shots.json").read_text())
    fps = meta["fps"]
    vid = decode(path)
    shots = meta["shots"]
    outdir = root / "research" / "shots" / path.stem
    outdir.mkdir(parents=True, exist_ok=True)
    for sheet_i in range(0, len(shots), per_sheet):
        chunk = shots[sheet_i:sheet_i + per_sheet]
        img = Image.new("RGB", (FW * per_shot, FH * len(chunk)), "black")
        dr = ImageDraw.Draw(img)
        for r, s in enumerate(chunk):
            a = int(round(s["start"] * fps))
            b = min(int(round(s["end"] * fps)) - 1, len(vid) - 1)
            idx = np.linspace(a, b, per_shot).round().astype(int)
            for c, fi in enumerate(idx):
                img.paste(Image.fromarray(vid[fi]), (c * FW, r * FH))
                label = f"S{sheet_i + r:02d} {fi / fps:5.2f}s" if c == 0 else f"+{(fi - a) / fps:.2f}"
                dr.rectangle([c * FW, r * FH + FH - 16, c * FW + 92, r * FH + FH], fill="black")
                dr.text((c * FW + 3, r * FH + FH - 14), label, fill="yellow")
        img.save(outdir / f"sheet_{sheet_i // per_sheet:02d}.png")
    print(outdir, len(shots), "shots")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], *(int(x) for x in a[1:]))
