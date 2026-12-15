"""Word timings for any voice-over (his own recording, ElevenLabs, anything) with faster-whisper.

    python tools/align.py films/<id>/voice.wav [--script films/<id>/script.txt] [--out words.json]

Writes words.json next to the audio (same shape as tools/voice.py). With --script, the recognised
words are replaced by the script's words where the counts line up, so captions keep the script's
spelling ("3 AM" stays "3 AM").
Runs on the CPU (int8); about 10 s per minute of audio on a Ryzen 7.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

from faster_whisper import WhisperModel


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def script_words(path):
    words = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        s = re.sub(r"^[a-zA-Z_]+:\s*", "", s)
        words += s.split()
    return words


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--script")
    ap.add_argument("--out")
    ap.add_argument("--model", default="small.en")
    a = ap.parse_args()
    audio = Path(a.audio)
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    segs, _ = model.transcribe(str(audio), word_timestamps=True, vad_filter=False)
    words = []
    for s in segs:
        for w in s.words:
            words.append({"w": w.word.strip(), "t0": round(w.start, 3), "t1": round(w.end, 3), "line": 0})
    if a.script:
        sw = script_words(a.script)
        if len(sw) == len(words):
            for w, s in zip(words, sw):
                w["w"] = s
        else:
            print(f"note: script has {len(sw)} words, audio has {len(words)}; keeping recognised words")
    out = Path(a.out) if a.out else audio.parent / "words.json"
    dur = duration(audio)
    out.write_text(json.dumps({"duration": round(dur, 3), "words": words, "lines": []}, indent=1))
    print(f"{out}: {len(words)} words over {dur:.2f}s ({len(words) / dur:.2f} words/s)")
    print(" ".join(w["w"] for w in words))


if __name__ == "__main__":
    main()
