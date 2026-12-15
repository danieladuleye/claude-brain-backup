"""Contact sheet of a film: one still per shot, captured from Studio through the recorder.

    python tools/stills.py times films/<id>          -> prints the Luau times table for K.record
    python tools/stills.py run films/<id> [--seconds 16]   (run in the background, THEN call in Studio:
        K.record("<id>", { times = {...}, hold = 3 }) )
    -> films/<id>/out/stills.png

Each still sits 60 % of the way into its shot (after the pose has snapped, before the cut).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def shot_times(film_dir, frac=0.6):
    # prefer the film module (the source of truth once Claude has written it), else the planner's shots
    film = ROOT / "studio" / "films" / f"{Path(film_dir).name}.luau"
    if film.exists():
        pairs = re.findall(r"t0\s*=\s*([\d.]+)\s*,\s*t1\s*=\s*([\d.]+)", film.read_text(encoding="utf-8"))
        if pairs:
            return [round(float(a) + frac * (float(b) - float(a)), 2) for a, b in pairs]
    shots = json.loads((Path(film_dir) / "shots.json").read_text())
    return [round(s["t0"] + frac * (s["t1"] - s["t0"]), 2) for s in shots]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["times", "run"])
    ap.add_argument("film_dir")
    ap.add_argument("--seconds", type=float, default=None)
    ap.add_argument("--times", default=None, help="comma list overriding the shot midpoints")
    a = ap.parse_args()
    fd = Path(a.film_dir)
    times = [float(x) for x in a.times.split(",")] if a.times else shot_times(fd)
    if a.mode == "times":
        print("{ " + ", ".join(f"{t:g}" for t in times) + " }")
        return
    out = fd / "out"
    out.mkdir(exist_ok=True)
    cap = out / "stills_cap.mkv"
    secs = a.seconds or (8 + len(times) * 0.5)
    rec = [sys.executable, str(ROOT / "tools" / "record.py")]
    subprocess.run(rec + ["capture", str(cap), "--seconds", str(secs)], check=True)
    labels = ",".join(f"{i:02d} {t:.2f}" for i, t in enumerate(times))
    subprocess.run(rec + ["decode", str(cap), str(out / "stills.png"), "--frames", str(len(times)), "--stills",
                          "--labels", labels], check=False, stderr=subprocess.DEVNULL)
    cap.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
