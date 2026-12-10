# free local study pass over every video in the index: whisper (GPU) -> transcript.txt, local gemma -> notes_ai.md.
# resume-safe (skips videos that already have notes_ai.md), runs at low priority, no network except localhost ollama.
import os, sys, json, subprocess, tempfile, time, urllib.request
LIBS = [r"C:\Users\Eriol\Videos\Brainrot Modelling Tutorials", r"C:\Users\Eriol\Videos\Blender Roblox Modeling Study",
        r"D:\Assets\05 Guides and Research\Animation Study"]
VID = (".mp4", ".webm", ".mkv", ".mov")
FFMPEG = r"C:\Users\Eriol\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin\ffmpeg.exe"
MODEL = "gemma4-e4b-heretic"          # fits next to whisper-small on the 8GB GPU
LOG = os.path.join(os.path.dirname(__file__), "progress.log")
PROMPT = """You are extracting a study sheet from a tutorial transcript about {topic}.
Video title: {title}
Write ONLY concrete, reusable knowledge as short bullet points under these headings (skip a heading if empty):
## Techniques (exact steps, tools, settings, numbers, shortcuts)
## Principles (why it works; rules of thumb)
## Mistakes to avoid
## Workflow order
No filler, no intro, no opinions about the video. Transcript:
{text}"""

def log(*a):
    line = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(line, flush=True); open(LOG, "a", encoding="utf-8").write(line + "\n")

def ollama(prompt):
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=json.dumps(
        {"model": MODEL, "prompt": prompt, "stream": False, "options": {"num_ctx": 16384, "temperature": 0.2}}).encode(),
        headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=1800).read())["response"].strip()

def title_of(d, vid):
    for f in os.listdir(d):
        if f.endswith(".info.json"):
            try: return json.load(open(os.path.join(d, f), encoding="utf-8")).get("title", vid)
            except Exception: pass
    return vid

def main():
    from faster_whisper import WhisperModel
    wm = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
    todo = []
    for root in LIBS:
        if not os.path.isdir(root): continue
        for dp, dn, fn in os.walk(root):
            for f in fn:
                if f.lower().endswith(VID): todo.append((root, dp, f))
    log("videos:", len(todo))
    for i, (root, dp, f) in enumerate(todo, 1):
        notes = os.path.join(dp, "notes_ai.md")
        if os.path.exists(notes): continue
        vid = os.path.splitext(f)[0]; title = title_of(dp, vid); tpath = os.path.join(dp, "transcript.txt")
        topic = "Roblox/Blender 3D modelling" if "Animation Study" not in root else "2D/3D animation and drawing"
        try:
            if not os.path.exists(tpath):
                probe = subprocess.run([FFMPEG.replace("ffmpeg.exe", "ffprobe.exe"), "-v", "error", "-select_streams", "a",
                                        "-show_entries", "stream=codec_type", "-of", "csv=p=0", os.path.join(dp, f)], capture_output=True, text=True)
                if not probe.stdout.strip():                       # no audio track (or unreadable file): visual review only
                    open(notes, "w", encoding="utf-8").write(f"SILENT (no audio track) - needs visual review\n# {title}\n")
                    log(f"[{i}/{len(todo)}] no audio:", title[:60]); continue
                wav = os.path.join(tempfile.gettempdir(), "study_audio.wav")
                subprocess.run([FFMPEG, "-y", "-v", "error", "-i", os.path.join(dp, f), "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
                segs, info = wm.transcribe(wav, vad_filter=True, beam_size=1)
                text = " ".join(s.text.strip() for s in segs)
                open(tpath, "w", encoding="utf-8").write(text); os.remove(wav)
            text = open(tpath, encoding="utf-8").read()
            words = text.split()
            if len(words) < 40:
                open(notes, "w", encoding="utf-8").write(f"SILENT (no usable speech, {len(words)} words) - needs visual review\n# {title}\n")
                log(f"[{i}/{len(todo)}] silent:", title[:60]); continue
            chunks = [" ".join(words[k:k + 6000]) for k in range(0, len(words), 6000)]
            parts = [ollama(PROMPT.format(topic=topic, title=title, text=c)) for c in chunks]
            body = parts[0] if len(parts) == 1 else ollama("Merge these study-sheet parts into one, removing duplicates, same headings:\n\n" + "\n\n---\n\n".join(parts))
            open(notes, "w", encoding="utf-8").write(f"AI-NOTES (local {MODEL}, from transcript; not yet reviewed by Claude)\n# {title}\n\n{body}\n")
            log(f"[{i}/{len(todo)}] notes:", title[:60], f"({len(words)} words)")
        except Exception as e:
            log(f"[{i}/{len(todo)}] FAILED:", title[:60], repr(e)[:200])
    log("DONE")

if __name__ == "__main__":
    main()
