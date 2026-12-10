# builds review pages for the silent clips: one row of frames per clip, 6 clips a page
import os, json, glob, cv2, numpy as np

ROOTS = [r"C:\Users\Eriol\Videos", r"D:\Assets\05 Guides and Research\Animation Study"]
OUT = r"C:\Users\Eriol\Videos\study_pipeline\visual"
FRAMES, W, H, PER = 6, 220, 124, 6
os.makedirs(OUT, exist_ok=True)

clips = []
for r in ROOTS:
    for n in glob.glob(os.path.join(r, "**", "notes_ai.md"), recursive=True):
        with open(n, encoding="utf-8", errors="ignore") as f:
            if "SILENT" not in f.readline():
                continue
        d = os.path.dirname(n)
        vids = [p for p in glob.glob(os.path.join(d, "*")) if p.lower().endswith((".mp4", ".webm", ".mkv", ".mov"))]
        if not vids:
            continue
        title = os.path.basename(d)
        info = glob.glob(os.path.join(d, "*.info.json"))
        if info:
            try:
                title = json.load(open(info[0], encoding="utf-8")).get("title", title)
            except Exception:
                pass
        clips.append((d, vids[0], title))

def row(path, label):
    cap = cv2.VideoCapture(path)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 1
    tiles = []
    for i in range(FRAMES):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(total * (i + 0.5) / FRAMES))
        ok, fr = cap.read()
        tiles.append(cv2.resize(fr, (W, H)) if ok else np.zeros((H, W, 3), np.uint8))
    cap.release()
    strip = np.hstack(tiles)
    bar = np.full((18, strip.shape[1], 3), 30, np.uint8)
    cv2.putText(bar, label[:110].encode("ascii", "ignore").decode(), (4, 13), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1)
    return np.vstack([bar, strip])

index = []
START = int(os.environ.get('START_PAGE', '1'))
for p in range(0, len(clips), PER):
    if p // PER + 1 < START:
        index += [f'{p+k+1}\t{d}\t{t}' for k, (d, v, t) in enumerate(clips[p:p + PER])]; continue
    rows = []
    for k, (d, v, t) in enumerate(clips[p:p + PER]):
        num = p + k + 1
        rows.append(row(v, f"#{num} {t}"))
        index.append(f"{num}\t{d}\t{t}")
    cv2.imwrite(os.path.join(OUT, f"page_{p // PER + 1:02d}.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])

open(os.path.join(OUT, "index.tsv"), "w", encoding="utf-8").write("\n".join(index))
print(len(clips), "clips,", (len(clips) + PER - 1) // PER, "pages")
