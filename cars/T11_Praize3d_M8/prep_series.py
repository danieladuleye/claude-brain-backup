# Download the Praize3d low-poly BMW M8 series (exterior + interior) and transcribe every episode.
# Videos are study data only. Run: py -3.14 -I prep_series.py OUT_DIR
import os, sys, json, glob, subprocess
OUT = sys.argv[1]
EPS = [  # order to follow (from Daniel's 26-tutorial list: IJFd6qSwhHQ is the series start)
    ("01_ext1_roof_hood_bumper", "IJFd6qSwhHQ"), ("02_ext2", "v5R1aojUYgw"), ("03_ext3", "V5-_XHuXL9k"),
    ("04_ext4", "R1FlBHf2D4U"), ("05_ext5", "-oQyJtx3W7s"), ("06_ext6", "yI8KR_PyeJA"),
    ("07_taillight", "dnEzI7i2Mw4"), ("08_rim", "vms-YGDJUE8"),
    ("09_int1", "joFpkPcL8Pk"), ("10_int2", "Pex3VNtB71Q"), ("11_int3", "nc0H2hdWixg"), ("12_int4", "4Ol0DC19MK4"),
    ("13_int5", "ovhhbDV2IPc"), ("14_int6", "BXEDtl2imyI"), ("15_seat", "r4HtV1HJC1s"),
]
HOME = os.path.expanduser("~")
FF = (glob.glob(os.path.join(HOME, ".vscode", "extensions", "kilocode.kilo-code-*", "bin", "ffmpeg.exe")) or ["ffmpeg"])[-1]
which = lambda: [n for n, _ in EPS]
for name, vid in EPS:                                   # 1) all downloads first (fast)
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    if not os.path.exists(os.path.join(d, "v.mp4")):
        subprocess.run(["yt-dlp", "-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]", "--merge-output-format", "mp4",
                        "-o", os.path.join(d, "v.%(ext)s"), "--write-info-json", "--no-playlist", f"https://www.youtube.com/watch?v={vid}"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("DL", name, os.path.exists(os.path.join(d, "v.mp4")), flush=True)
from faster_whisper import WhisperModel                 # 2) transcripts in order (slow, CPU)
model = WhisperModel("small.en", device="cpu", compute_type="int8")
for name, vid in EPS:
    d = os.path.join(OUT, name); t = os.path.join(d, "transcript.txt")
    if os.path.exists(t) or not os.path.exists(os.path.join(d, "v.mp4")): continue
    wav = os.path.join(d, "a.wav")
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", os.path.join(d, "v.mp4"), "-ac", "1", "-ar", "16000", wav])
    segs, info = model.transcribe(wav, vad_filter=True, beam_size=1, word_timestamps=False)
    with open(t + ".part", "w", encoding="utf-8") as f:
        for s in segs:
            m, sec = divmod(s.start, 60); f.write(f"[{int(m):02d}:{sec:04.1f}] {s.text.strip()}\n"); f.flush()
    os.replace(t + ".part", t); os.remove(wav)
    print("TX", name, flush=True)
print("ALL DONE", flush=True)
