# captions only (no video/audio), no login. saves <id>.<lang>.vtt next to each video, then transcript.txt
import os, re, glob, subprocess, sys
ROOTS = [r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials", r"C:\Users\Eriol\Videos\Blender Roblox Modeling Study"]
ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
def vtt_to_text(p):
    out, last = [], None
    for line in open(p, encoding="utf-8", errors="ignore"):
        line = line.strip()
        if not line or "-->" in line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")): continue
        line = re.sub(r"<[^>]+>", "", line)
        if line != last: out.append(line); last = line
    return " ".join(out)
ok = miss = 0
for root in ROOTS:
    for d in sorted({os.path.dirname(v) for v in glob.glob(os.path.join(root, "**", "*.mp4"), recursive=True)}):
        vid = os.path.basename(d)
        if not (os.path.isdir(d) and ID.match(vid)): continue
        if os.path.exists(os.path.join(d, "transcript.txt")): ok += 1; continue
        subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "--skip-download", "--write-subs", "--write-auto-subs",
                        "--sub-langs", ".*-orig,en.*,es.*,pt.*", "--sub-format", "vtt", "-o", os.path.join(d, "%(id)s.%(ext)s"),
                        f"https://www.youtube.com/watch?v={vid}"], timeout=180)
        vtts = sorted(glob.glob(os.path.join(d, "*.vtt")), key=lambda p: (0 if ".en" in p else 1, p))
        if vtts:
            open(os.path.join(d, "transcript.txt"), "w", encoding="utf-8").write(vtt_to_text(vtts[0])); ok += 1
            print("ok ", vid, os.path.basename(vtts[0]), flush=True)
        else:
            miss += 1; print("NONE", vid, flush=True)
print("captions:", ok, "missing:", miss)
