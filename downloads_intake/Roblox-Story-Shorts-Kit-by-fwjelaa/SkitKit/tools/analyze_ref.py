"""Shot + motion analysis for a vertical reference Short.

Reads the clip as tiny grayscale frames, finds hard cuts (diff spikes),
and measures per-shot motion so we can tell pose holds from continuous moves.
Writes research/<name>_shots.json and prints a table.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

W, H = 72, 128
CAPTION_BAND = (0.08, 0.22)  # word captions live here; masked so they don't read as cuts


def frames(path):
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={W}:{H},format=gray",
           "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
    return arr


def main(path, fps=60.0):
    path = Path(path)
    f = frames(path)
    mask = np.ones((H, W), bool)
    mask[int(H * CAPTION_BAND[0]):int(H * CAPTION_BAND[1]), :] = False
    d = np.abs(np.diff(f, axis=0))[:, mask].mean(axis=1)  # d[i] = change from frame i to i+1
    med = np.median(d)
    cuts = [0]
    for i, v in enumerate(d):
        local = d[max(0, i - 6):i + 7]
        if v > 18 and v > 3.0 * np.median(local) and (i + 1 - cuts[-1]) > 8:
            cuts.append(i + 1)
    cuts.append(len(f))
    shots = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        seg = d[a:b - 1] if b - 1 > a else np.array([0.0])
        still = float((seg < 0.6).mean()) if len(seg) else 1.0
        shots.append({
            "start": round(a / fps, 3), "end": round(b / fps, 3), "dur": round((b - a) / fps, 3),
            "frames": int(b - a), "motion_mean": round(float(seg.mean()), 2),
            "motion_peak": round(float(seg.max()), 2), "still_frac": round(still, 2),
        })
    out = path.parent.parent / "research" / f"{path.stem}_shots.json"
    out.write_text(json.dumps({"clip": path.name, "fps": fps, "frames": len(f),
                               "median_diff": round(float(med), 3), "shots": shots,
                               "diff": [round(float(x), 2) for x in d]}, indent=1))
    durs = [s["dur"] for s in shots]
    print(f"{path.name}: {len(shots)} shots, mean {np.mean(durs):.2f}s, median {np.median(durs):.2f}s, "
          f"min {min(durs):.2f}s, max {max(durs):.2f}s")
    for i, s in enumerate(shots):
        print(f"  {i:02d} {s['start']:6.2f}-{s['end']:6.2f} ({s['dur']:.2f}s) motion {s['motion_mean']:5.2f} "
              f"peak {s['motion_peak']:6.2f} still {s['still_frac']:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
