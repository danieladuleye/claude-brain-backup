"""Word-level transcript of a reference Short (narration drives every cut in this format)."""
import json
import sys
from pathlib import Path

from faster_whisper import WhisperModel


def main(paths):
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    for p in map(Path, paths):
        segs, _ = model.transcribe(str(p), word_timestamps=True, vad_filter=False)
        words = []
        text = []
        for s in segs:
            text.append(s.text.strip())
            for w in s.words:
                words.append({"w": w.word.strip(), "t0": round(w.start, 3), "t1": round(w.end, 3)})
        out = p.parent.parent / "research" / f"{p.stem}_words.json"
        out.write_text(json.dumps({"clip": p.name, "text": " ".join(text), "words": words}, indent=1))
        wps = len(words) / max(1e-6, words[-1]["t1"] - words[0]["t0"]) if words else 0
        print(f"== {p.name}: {len(words)} words, {wps:.2f} words/s")
        print(" ".join(text))


if __name__ == "__main__":
    main(sys.argv[1:])
