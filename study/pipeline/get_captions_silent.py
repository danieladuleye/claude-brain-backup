# captions for the clips marked SILENT (their downloads had no audio). captions only, no login.
# on success: writes transcript.txt and removes the SILENT notes so study_pipeline redoes them
import os, re, glob, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
IDX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "visual", "index.tsv")

def vtt_to_text(p):
    out, last = [], None
    for line in open(p, encoding="utf-8", errors="ignore"):
        line = line.strip()
        if not line or "-->" in line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")): continue
        line = re.sub(r"<[^>]+>", "", line)
        if line != last: out.append(line); last = line
    return " ".join(out)

ok = miss = 0
for row in open(IDX, encoding="utf-8"):
    d = row.split("\t")[1]
    vid = os.path.basename(d)
    if not ID.match(vid): miss += 1; continue
    subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "--no-warnings", "--skip-download", "--write-subs", "--write-auto-subs",
                    "--sub-langs", ".*-orig,en.*", "--sub-format", "vtt", "-P", d, "-o", "%(id)s.%(ext)s",
                    f"https://www.youtube.com/watch?v={vid}"], timeout=180)
    vtts = sorted(glob.glob(os.path.join(d, "*.vtt")), key=lambda p: (0 if ".en" in p else 1, p))
    text = vtt_to_text(vtts[0]) if vtts else ""
    if len(text.split()) >= 40:
        open(os.path.join(d, "transcript.txt"), "w", encoding="utf-8").write(text)
        os.remove(os.path.join(d, "notes_ai.md"))
        ok += 1; print("ok  ", vid, flush=True)
    else:
        miss += 1; print("none", vid, flush=True)
    time.sleep(1)
print("captions:", ok, "none:", miss)
