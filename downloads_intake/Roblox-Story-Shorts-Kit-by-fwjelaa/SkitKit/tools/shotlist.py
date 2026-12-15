"""words.json -> proposed shot timing, cut on phrases the way the reference channel does.

    python tools/shotlist.py films/<id>/words.json

Rules measured from the references (research/BREAKDOWN.md):
  - one shot per phrase, median 4 words (break on , . ? ! and new script lines; clauses over 5 words / 1.45 s split evenly)
  - each cut lands 3 frames (0.05 s) before the phrase's first word
  - first shot starts at 0, last shot runs 0.3 s past the final word (loop tail)
Prints a table and writes shots.json (t0, t1, text) for Claude to turn into film.luau shots.
"""
import json
import sys
from pathlib import Path

LEAD = 0.05
MAX_WORDS = 5
MAX_DUR = 1.45
MIN_WORDS = 2


def clauses(words):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        if w["w"][-1:] in ",.?!;:" or nxt is None or nxt.get("line") != w.get("line"):
            out.append(cur)
            cur = []
    return out


def plan(words, duration):
    # split every clause into the fewest near-equal chunks that respect the word and time caps,
    # so a 5-word sentence becomes 3 + 2, never 4 + 1
    groups = []
    for c in clauses(words):
        k = max(1, -(-len(c) // MAX_WORDS))
        while True:
            size = -(-len(c) // k)
            chunks = [c[i:i + size] for i in range(0, len(c), size)]
            if all(ch[-1]["t1"] - ch[0]["t0"] <= MAX_DUR for ch in chunks) or size <= MIN_WORDS:
                break
            k += 1
        groups += chunks
    shots = []
    for i, g in enumerate(groups):
        t0 = 0.0 if i == 0 else round(max(0.0, g[0]["t0"] - LEAD), 3)
        shots.append({"t0": t0, "text": " ".join(w["w"] for w in g), "words": [(w["w"], w["t0"]) for w in g]})
    for a, b in zip(shots, shots[1:]):
        a["t1"] = b["t0"]
    shots[-1]["t1"] = round(max(words[-1]["t1"] + 0.3, duration), 3)
    return shots


def main(path):
    path = Path(path)
    data = json.loads(path.read_text())
    shots = plan(data["words"], data["duration"])
    for s in shots:
        s["dur"] = round(s["t1"] - s["t0"], 3)
    (path.parent / "shots.json").write_text(json.dumps(shots, indent=1))
    durs = [s["dur"] for s in shots]
    print(f"{len(shots)} shots, mean {sum(durs) / len(durs):.2f}s, film {shots[-1]['t1']:.2f}s")
    for i, s in enumerate(shots):
        print(f"{i:02d} {s['t0']:6.2f}-{s['t1']:6.2f} ({s['dur']:.2f})  {s['text']}")


if __name__ == "__main__":
    main(sys.argv[1])
