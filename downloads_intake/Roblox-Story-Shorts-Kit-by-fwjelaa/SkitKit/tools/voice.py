"""Script -> narration (edge-tts neural voices) + word timings, in one step.

    python tools/voice.py films/<id>/script.txt

script.txt: one spoken chunk per line. `#` lines are comments; the first `# voices:` line maps names to
voices, e.g.
    # voices: narrator=en-US-AnaNeural rate=+22% pitch=+0Hz | newkid=en-US-AndrewNeural rate=+18% pitch=+18Hz
Lines starting with `name:` use that voice; everything else is the narrator.

Writes films/<id>/voice.wav (48 kHz mono) and films/<id>/words.json:
    {"duration": s, "words": [{"w", "t0", "t1", "line"}], "lines": [{"text", "voice", "t0", "t1"}]}
Silence around each chunk is trimmed and chunks are butted together with a short gap, because the
reference channel talks fast (4.4 to 5 words a second) with almost no pauses.

Note: edge-tts sends the script text to Microsoft's online TTS service.
For his own voice-over, use tools/align.py instead.
"""
import asyncio
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import edge_tts

SR = 48000
GAP = 0.09        # seconds between chunks
LEAD = 0.03       # keep this much before the first word of a chunk
TAIL = 0.07       # and this much after the last word


def parse(path):
    voices = {"narrator": {"voice": "en-US-AnaNeural", "rate": "+22%", "pitch": "+0Hz"}}
    lines = []
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("#"):
            m = re.match(r"#\s*voices:\s*(.*)", s)
            if m:
                for part in m.group(1).split("|"):
                    toks = part.split()
                    name, voice = toks[0].split("=")
                    v = {"voice": voice, "rate": "+0%", "pitch": "+0Hz"}
                    for t in toks[1:]:
                        k, val = t.split("=")
                        v[k] = val
                    voices[name.strip()] = v
            continue
        m = re.match(r"^([a-zA-Z_]+):\s*(.+)$", s)
        if m and m.group(1) in voices:
            lines.append((m.group(1), m.group(2)))
        else:
            lines.append(("narrator", s))
    return voices, lines


async def synth(text, v):
    com = edge_tts.Communicate(text, v["voice"], rate=v["rate"], pitch=v["pitch"], boundary="WordBoundary")
    audio = bytearray()
    words = []
    async for ch in com.stream():
        if ch["type"] == "audio":
            audio.extend(ch["data"])
        elif ch["type"] == "WordBoundary":
            t0 = ch["offset"] / 1e7
            words.append({"w": ch["text"], "t0": t0, "t1": t0 + ch["duration"] / 1e7})
    return bytes(audio), words


def restore_punctuation(words, text):
    # edge-tts reports bare words; map them back onto the script tokens so captions and the shot
    # planner see "misses." and "bro," again
    toks = text.split()
    norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
    ti = 0
    prev = None
    for w in words:
        n = norm(w["w"])
        for j in range(ti, min(ti + 3, len(toks))):
            t = norm(toks[j])
            if n and t and (t.startswith(n) or n.startswith(t)):
                if prev is not None and j > ti:  # tokens the TTS merged ("3 AM") ride on the previous word
                    prev["w"] += " " + " ".join(toks[ti:j])
                w["w"] = toks[j]
                ti = j + 1
                prev = w
                break
    if prev is not None and ti < len(toks):
        prev["w"] += " " + " ".join(toks[ti:])


def mp3_to_pcm(data):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                       input=data, capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32)


def main(script):
    script = Path(script)
    voices, lines = parse(script)
    out_words, out_lines, chunks = [], [], []
    t = 0.0
    for li, (who, text) in enumerate(lines):
        audio, words = asyncio.run(synth(text, voices[who]))
        pcm = mp3_to_pcm(audio)
        if not words:
            raise SystemExit(f"no word timings for line {li}: {text}")
        restore_punctuation(words, text)
        a = max(0.0, words[0]["t0"] - LEAD)
        b = min(len(pcm) / SR, words[-1]["t1"] + TAIL)
        seg = pcm[int(a * SR):int(b * SR)]
        chunks.append(seg)
        chunks.append(np.zeros(int(GAP * SR), np.float32))
        for w in words:
            out_words.append({"w": w["w"], "t0": round(t + w["t0"] - a, 3), "t1": round(t + w["t1"] - a, 3), "line": li})
        out_lines.append({"text": text, "voice": who, "t0": round(t, 3), "t1": round(t + len(seg) / SR, 3)})
        t += len(seg) / SR + GAP
    pcm = np.concatenate(chunks[:-1])
    peak = float(np.abs(pcm).max()) or 1.0
    pcm = (pcm / peak * 0.89 * 32767).astype(np.int16)
    wav = script.parent / "voice.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-i", "-", str(wav)],
                   input=pcm.tobytes(), check=True)
    dur = len(pcm) / SR
    (script.parent / "words.json").write_text(json.dumps({"duration": round(dur, 3), "words": out_words,
                                                          "lines": out_lines}, indent=1))
    n = len(out_words)
    print(f"{wav}: {dur:.2f}s, {n} words, {n / dur:.2f} words/s")


if __name__ == "__main__":
    main(sys.argv[1])
