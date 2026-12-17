import sys
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
try: m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=8)
except Exception: m = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = m.transcribe(src, vad_filter=True)
with open(out, "w", encoding="utf-8") as f:
    for s in segs:
        t = int(s.start); f.write(f"[{t//60:02d}:{t%60:02d}] {s.text.strip()}\n"); f.flush()
