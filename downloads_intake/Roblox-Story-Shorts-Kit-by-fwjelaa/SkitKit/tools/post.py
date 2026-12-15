"""Finishing pass: picture + voice + cartoon SFX + one-word captions -> final 1080x1920 Short.

    python tools/post.py films/<id>            (uses out/picture.mp4, voice.wav, words.json, film.luau cues)
    python tools/post.py films/<id> --no-captions

Captions match the reference channel: one word at a time, all caps, white Fredoka One with a thick black
outline, centred about 15 % from the top, each word held until the next one starts.
SFX are synthesized here (no sample library needed) and placed at the film's `cues`:
    cues = { { t = 5.1, sfx = "whoosh" }, { t = 8.7, sfx = "impact", gain = -6 } }
Kinds: whoosh, pop, impact, sparkle, boing, crash, zip, slurp, dun, thud, ding.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
RNG = np.random.default_rng(7)


# ------------------------------------------------------------------ sfx synthesis
def env(n, attack=0.005, release=None):
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    if release:
        a *= np.exp(-t / release)
    return a


def sweep(f0, f1, n, curve="exp"):
    if curve == "exp":
        f = f0 * (f1 / f0) ** np.linspace(0, 1, n)
    else:
        f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def bandpass_noise(n, f0, f1, q=3.0):
    # time-varying 2-pole resonator over white noise
    x = RNG.standard_normal(n)
    y = np.zeros(n)
    fs = f0 * (f1 / f0) ** np.linspace(0, 1, n)
    y1 = y2 = 0.0
    for i in range(n):
        w = 2 * np.pi * fs[i] / SR
        r = 1 - w / (2 * q)
        y0 = x[i] * (1 - r) + 2 * r * np.cos(w) * y1 - r * r * y2
        y[i] = y0
        y2, y1 = y1, y0
    return y / (np.abs(y).max() + 1e-9)


def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def sfx(kind):
    if kind == "whoosh":
        n = int(0.5 * SR)
        s = bandpass_noise(n, 350, 2600, 2.5) * np.sin(np.linspace(0, np.pi, n)) ** 1.5
    elif kind == "zip":
        n = int(0.28 * SR)
        s = (0.6 * sweep(300, 2400, n) + 0.4 * bandpass_noise(n, 800, 5000, 2)) * np.sin(np.linspace(0, np.pi, n))
    elif kind == "pop":
        n = int(0.14 * SR)
        s = sweep(950, 280, n) * env(n, 0.002, 0.04)
    elif kind == "impact":
        n = int(0.55 * SR)
        thump = sweep(110, 42, n) * env(n, 0.002, 0.16)
        crack = lowpass(RNG.standard_normal(n), 2500) * env(n, 0.001, 0.05) * 3
        s = thump + crack
    elif kind == "thud":
        n = int(0.35 * SR)
        s = sweep(90, 50, n) * env(n, 0.002, 0.09)
    elif kind == "crash":
        n = int(0.7 * SR)
        s = (RNG.standard_normal(n) - lowpass(RNG.standard_normal(n), 1800)) * env(n, 0.001, 0.18)
    elif kind == "sparkle":
        n = int(0.7 * SR)
        s = np.zeros(n)
        for k, f in enumerate([2637, 3322, 3951, 5274]):
            d = int(k * 0.06 * SR)
            m = n - d
            s[d:] += np.sin(2 * np.pi * f * np.arange(m) / SR) * env(m, 0.002, 0.12) * 0.5
    elif kind == "ding":
        n = int(0.9 * SR)
        t = np.arange(n) / SR
        s = (np.sin(2 * np.pi * 1760 * t) + 0.4 * np.sin(2 * np.pi * 3520 * t)) * env(n, 0.002, 0.3)
    elif kind == "boing":
        n = int(0.6 * SR)
        t = np.arange(n) / SR
        f = 260 + 120 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 4)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.25)
    elif kind == "slurp":
        n = int(0.7 * SR)
        t = np.arange(n) / SR
        s = bandpass_noise(n, 500, 1600, 6) * (0.55 + 0.45 * np.sin(2 * np.pi * 17 * t)) * np.sin(np.linspace(0, np.pi, n))
    elif kind == "dun":
        n = int(1.1 * SR)
        t = np.arange(n) / SR
        saw = lambda f: 2 * ((t * f) % 1) - 1
        s = lowpass(saw(55) + 0.7 * saw(110) + 0.3 * saw(82.4), 900) * env(n, 0.01, 0.45)
    else:
        raise SystemExit(f"unknown sfx '{kind}'")
    return (s / (np.abs(s).max() + 1e-9)).astype(np.float32)


# ------------------------------------------------------------------ io helpers
def read_audio(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def media_duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def cues_from_film(path):
    if not path.exists():
        return []
    src = path.read_text(encoding="utf-8")
    out = []
    for m in re.finditer(r'\{\s*t\s*=\s*([\d.]+)\s*,\s*sfx\s*=\s*"(\w+)"(?:\s*,\s*gain\s*=\s*(-?[\d.]+))?\s*\}', src):
        out.append((float(m.group(1)), m.group(2), float(m.group(3)) if m.group(3) else -9.0))
    return out


def ass_time(t):
    t = max(0.0, t)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def captions(words, total, path):
    lines = [
        "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
        "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
        "MarginR, MarginV, Encoding",
        "Style: Word,Fredoka One,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,7.5,0,8,60,60,246,1",
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    for i, w in enumerate(words):
        text = re.sub(r"[^\w' ]", "", w["w"]).upper().strip()
        if not text:
            continue
        t0 = 0.0 if i == 0 else w["t0"]
        nxt = words[i + 1]["t0"] if i + 1 < len(words) else total
        t1 = nxt if nxt - w["t1"] < 0.7 else w["t1"] + 0.25  # long pause: let the word go
        lines.append(f"Dialogue: 0,{ass_time(t0)},{ass_time(t1)},Word,,0,0,0,,{text}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film_dir")
    ap.add_argument("--picture", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--no-captions", action="store_true")
    a = ap.parse_args()
    fd = Path(a.film_dir).resolve()
    fid = fd.name
    out_dir = fd / "out"
    out_dir.mkdir(exist_ok=True)
    picture = Path(a.picture) if a.picture else out_dir / "picture.mp4"
    final = Path(a.out) if a.out else out_dir / f"{fid}_final.mp4"
    words = json.loads((fd / "words.json").read_text())["words"]
    total = media_duration(picture)

    voice = read_audio(fd / "voice.wav")
    mix = np.zeros(int(total * SR) + SR, np.float32)
    mix[:len(voice)] += voice * 0.95
    cue_list = cues_from_film(ROOT / "studio" / "films" / f"{fid}.luau")
    for t, kind, gain in cue_list:
        s = sfx(kind) * (10 ** (gain / 20))
        i = int(t * SR)
        j = min(len(mix), i + len(s))
        mix[i:j] += s[:j - i]
    mix = mix[:int(total * SR)]
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)  # soft limiter
    wav = out_dir / "mix.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-i", "-",
                    "-c:a", "pcm_s16le", str(wav)], input=mix.astype(np.float32).tobytes(), check=True)

    vf = "null"
    if not a.no_captions:
        ass = out_dir / "captions.ass"
        captions(words, total, ass)
        rel_ass = ass.relative_to(ROOT).as_posix()
        vf = f"subtitles={rel_ass}:fontsdir=tools/fonts"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(picture), "-i", str(wav), "-vf", vf,
           "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "60",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(final)]
    subprocess.run(cmd, check=True, cwd=ROOT)
    print(f"{final}  ({total:.2f}s, {len(cue_list)} sfx cues)")


if __name__ == "__main__":
    main()
