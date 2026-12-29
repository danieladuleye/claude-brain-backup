"""Fill the 2 empty specialty pillars (02_roguelite_tycoon_rpg_progression.md and 05_monetization_battlepass_liveops.md)
with broader, fresher search queries, deduplicated against all prior harvests, and push to origin/main.
"""
import glob, json, os, re, subprocess, time, urllib.request

REPO = r"C:\Users\Eriol\claude-brain-backup"
OUT_DIR = os.path.join(REPO, "research", "specialty_craft_2026-12-29")
SUB_DIR = os.path.join(OUT_DIR, "_cache_subs")
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_MODEL = "gemma4-e4b-heretic"

JOBS = [
    ("02_roguelite_tycoon_rpg_progression.md", "Progression Curves, Pity Systems, Tycoon & RPG Economy", [
        "ytsearch15:idle game math exponential prestige curve design",
        "ytsearch15:roguelike progression meta upgrades design",
        "ytsearch15:rpg loot table drop rates pity system gacha",
    ]),
    ("05_monetization_battlepass_liveops.md", "Battle Passes, LiveOps Events, Limiteds & Monetization", [
        "ytsearch15:battle pass design f2p monetization gdc",
        "ytsearch15:live ops game events retention monetization",
        "ytsearch15:how roblox games make robux gamepasses dev products",
    ]),
]

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")

def load_prior_ids():
    seen = set()
    pat = re.compile(r"\(`([A-Za-z0-9_-]{8,15})`\)")
    for folder in ("video_study_100_2026-12-29", "gamedev_general_2026-12-29", "craft_and_loops_2026-12-29", "specialty_craft_2026-12-29"):
        d = os.path.join(REPO, "research", folder)
        if not os.path.isdir(d): continue
        for md in glob.glob(os.path.join(d, "*.md")):
            try: seen.update(pat.findall(open(md, encoding="utf-8", errors="replace").read()))
            except OSError: pass
    return seen

def fetch_sub(vid):
    os.makedirs(SUB_DIR, exist_ok=True)
    txt = os.path.join(SUB_DIR, f"{vid}.txt")
    if os.path.exists(txt): return open(txt, encoding="utf-8", errors="replace").read()
    run(["yt-dlp", "--js-runtimes", "node", "--skip-download", "--no-warnings",
         "--write-sub", "--write-auto-sub", "--sub-lang", "en", "--sub-format", "vtt",
         "-o", os.path.join(SUB_DIR, "%(id)s.%(ext)s"), f"https://www.youtube.com/watch?v={vid}"])
    vtt = os.path.join(SUB_DIR, f"{vid}.en.vtt")
    if not os.path.exists(vtt): return ""
    lines, prev, cur_t = [], "", ""
    for line in open(vtt, encoding="utf-8", errors="replace"):
        line = line.strip()
        m = re.match(r"^(\d{2}:\d{2}:\d{2})\.\d+ -->", line)
        if m: cur_t = m.group(1); continue
        if not line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")): continue
        clean = re.sub(r"<[^>]+>", "", line).strip()
        if clean and clean != prev:
            lines.append(f"[{cur_t}] {clean}"); prev = clean
    text = "\n".join(lines)
    open(txt, "w", encoding="utf-8").write(text)
    try: os.remove(vtt)
    except OSError: pass
    return text

def summarize(meta, transcript):
    excerpt = transcript[:12000] if transcript else ""
    if excerpt:
        prompt = (
            "Summarize this game-dev video in 5-6 dense, actionable bullet points "
            "(exact APIs, numbers, formulas, workflows, pitfalls). "
            "CRITICAL: Completely ignore any ForgeGUI sponsor segment, but keep all other video content. "
            f"Title: {meta['title']} | Channel: {meta['channel']}\n\nTranscript:\n{excerpt}"
        )
        body = json.dumps({"model": OLLAMA_MODEL, "prompt": prompt, "stream": False}).encode("utf-8")
        try:
            req = urllib.request.Request(OLLAMA_URL, data=body, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=90) as resp:
                out = (json.loads(resp.read().decode("utf-8")).get("response") or "").strip()
                if out: return out
        except Exception:
            pass
        sents = [l.split("] ", 1)[1] for l in transcript.splitlines() if "] " in l]
        step = max(1, len(sents) // 5)
        return "\n".join(f"- {' '.join(sents[i:i+3])[:220]}" for i in range(0, len(sents), step)[:5])
    return "- *(No captions available; cataloged by title/channel for visual/manual review.)*"

def main():
    seen = load_prior_ids()
    touched = []
    total = 0
    for fname, heading, queries in JOBS:
        fpath = os.path.join(OUT_DIR, fname)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(f"# {heading}\n\n*Specialty craft study — harvested 2026-12-29.*\n\n")
        count = 0
        for q in queries:
            time.sleep(2.0)
            r = run(["yt-dlp", "--js-runtimes", "node", "--flat-playlist", "--no-warnings",
                     "--print", "%(id)s\t%(duration)s\t%(channel)s\t%(title)s", q])
            for row in r.stdout.splitlines():
                parts = row.split("\t")
                if len(parts) < 4: continue
                vid, dur_s, chan, vtitle = [x.strip() for x in parts[:4]]
                if not vid or vid in seen: continue
                try: dur = float(dur_s) if dur_s and dur_s != "NA" else 0
                except ValueError: dur = 0
                if dur < 60 or dur > 5400: continue
                seen.add(vid); count += 1; total += 1
                tr = fetch_sub(vid)
                sm = summarize({"title": vtitle, "channel": chan}, tr)
                mins = f"{int(dur)//60}m{int(dur)%60:02d}s"
                with open(fpath, "a", encoding="utf-8") as f:
                    f.write(f"## {count}. {chan} — {vtitle} (`{vid}`)\n- **Duration:** {mins} | **URL:** https://www.youtube.com/watch?v={vid}\n{sm}\n\n")
                time.sleep(0.8)
                if count >= 12: break
            if count >= 12: break
        print(f"Filled {fname}: {count} videos", flush=True)
        touched.append(os.path.relpath(fpath, REPO))
    run(["git", "-C", REPO, "add", *touched, "tools/fill_specialty_gaps.py"])
    run(["git", "-C", REPO, "commit", "-m", f"research: fill progression & battlepass/liveops pillars ({total} videos)"])
    run(["git", "-C", REPO, "pull", "--rebase", "--autostash", "origin", "main"])
    p = run(["git", "-C", REPO, "push", "origin", "main"])
    print("PUSH RC:", p.returncode, flush=True)

if __name__ == "__main__":
    main()
