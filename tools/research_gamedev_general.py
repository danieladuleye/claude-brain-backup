"""Background general game-dev video harvester & progressive GitHub pusher.

Targets GDC talks, GMTK, Sakurai, indie marketing (Chris Zukowski, etc.),
game feel / juice, 3D & 2D animation principles, VFX, lighting/shaders,
sound design, monetization/live-ops, and AI-assisted game dev workflows.
Writes to `research/gamedev_general_2026-12-29/` and pushes every 15 videos.
"""
import json
import os
import re
import subprocess
import time
import urllib.request

REPO = r"C:\Users\Eriol\claude-brain-backup"
OUT_DIR = os.path.join(REPO, "research", "gamedev_general_2026-12-29")
SUB_DIR = os.path.join(OUT_DIR, "_cache_subs")
LOG_FILE = os.path.join(OUT_DIR, "progress.log")
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_MODEL = "gemma4-e4b-heretic"

PILLARS = [
    ("01_game_design_loops_gdc.md", "Core Loops, Systems Design & Retention (GDC / GMTK / Sakurai)", [
        "ytsearch12:gdc talk game design core loop retention",
        "ytsearch10:game maker's toolkit core loop level design",
        "ytsearch8:masahiro sakurai on creating games game feel",
    ]),
    ("02_indie_marketing_hooks.md", "Indie Game Marketing, Hooks, Thumbnails & Launch Strategy", [
        "ytsearch12:chris zukowski indie game marketing steam capsules",
        "ytsearch12:indie game tiktok youtube shorts marketing devlog",
    ]),
    ("03_monetization_liveops_f2p.md", "F2P Monetization, Economy Design & Live-Ops Psychology", [
        "ytsearch12:gdc talk free to play monetization economy live ops",
    ]),
    ("04_game_feel_juice_vfx.md", "Game Feel, Juice, Hitstop, Camera Shake & VFX Principles", [
        "ytsearch12:game feel juice hitstop camera shake gdc tutorial",
        "ytsearch10:stylized vfx game dev particles flipbook tutorial",
    ]),
    ("05_animation_3d_2d_principles.md", "3D & 2D Animation Principles, Timing, Smears & Weight", [
        "ytsearch12:game animation 12 principles combat weight timing gdc",
        "ytsearch8:2d animation smear frames game dev tutorial",
    ]),
    ("06_lighting_art_direction.md", "Lighting, Color Theory, Environment Art & Readability", [
        "ytsearch12:game environment lighting color theory readability gdc",
    ]),
    ("07_audio_sound_design.md", "Game Audio, Sound Design, Mixing & Adaptive Music", [
        "ytsearch12:gdc talk game audio sound design mixing foley",
    ]),
    ("08_ai_gamedev_workflows.md", "AI Coding Agents, Procedural Pipelines & Solo Dev Velocity", [
        "ytsearch12:ai coding agents game development claude code workflow 2026",
    ]),
]


def log(msg):
    os.makedirs(OUT_DIR, exist_ok=True)
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def search_videos():
    catalog, seen = [], set()
    for fname, title, queries in PILLARS:
        for q in queries:
            r = run([
                "yt-dlp", "--js-runtimes", "node", "--flat-playlist", "--no-warnings",
                "--print", "%(id)s\t%(duration)s\t%(channel)s\t%(title)s", q
            ])
            for row in r.stdout.splitlines():
                parts = row.split("\t")
                if len(parts) < 4:
                    continue
                vid, dur_s, chan, vtitle = parts[0].strip(), parts[1].strip(), parts[2].strip(), parts[3].strip()
                if not vid or vid in seen:
                    continue
                try:
                    dur = float(dur_s) if dur_s and dur_s != "NA" else 0
                except ValueError:
                    dur = 0
                if dur < 60 or dur > 5400:
                    continue
                seen.add(vid)
                catalog.append({
                    "id": vid, "duration": int(dur), "channel": chan,
                    "title": vtitle, "pillar_file": fname, "pillar_title": title,
                    "url": f"https://www.youtube.com/watch?v={vid}",
                })
    return catalog


def fetch_sub_text(vid):
    os.makedirs(SUB_DIR, exist_ok=True)
    txt_path = os.path.join(SUB_DIR, f"{vid}.txt")
    if os.path.exists(txt_path):
        return open(txt_path, encoding="utf-8").read()
    run([
        "yt-dlp", "--js-runtimes", "node", "--skip-download", "--no-warnings",
        "--write-sub", "--write-auto-sub", "--sub-lang", "en", "--sub-format", "vtt",
        "-o", os.path.join(SUB_DIR, "%(id)s.%(ext)s"),
        f"https://www.youtube.com/watch?v={vid}",
    ])
    vtt_path = os.path.join(SUB_DIR, f"{vid}.en.vtt")
    if not os.path.exists(vtt_path):
        return ""
    lines, prev, cur_t = [], "", ""
    for line in open(vtt_path, encoding="utf-8", errors="replace"):
        line = line.strip()
        m = re.match(r"^(\d{2}:\d{2}:\d{2})\.\d+ -->", line)
        if m:
            cur_t = m.group(1)
            continue
        if not line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
            continue
        clean = re.sub(r"<[^>]+>", "", line).strip()
        if clean and clean != prev:
            lines.append(f"[{cur_t}] {clean}")
            prev = clean
    text = "\n".join(lines)
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)
    try:
        os.remove(vtt_path)
    except OSError:
        pass
    return text


def summarize_with_ollama(meta, transcript):
    excerpt = transcript[:12000] if transcript else "(No captions available)"
    prompt = (
        f"Summarize this game development video in 4-6 crisp, concrete bullet points "
        f"(actionable rules, numbers, design patterns, tools, or techniques; ignore sponsors). "
        f"Title: {meta['title']} | Channel: {meta['channel']} | Duration: {meta['duration']}s\n\n"
        f"Transcript:\n{excerpt}"
    )
    body = json.dumps({"model": OLLAMA_MODEL, "prompt": prompt, "stream": False}).encode("utf-8")
    req = urllib.request.Request(OLLAMA_URL, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            out = (data.get("response") or "").strip()
            if out:
                return out
    except Exception:
        pass
    if not transcript:
        return "- *(No captions available; cataloged by title/channel for manual review.)*"
    sents = [l.split("] ", 1)[1] for l in transcript.splitlines() if "] " in l]
    step = max(1, len(sents) // 5)
    picks = [" ".join(sents[i:i + 3]) for i in range(0, len(sents), step)][:5]
    return "\n".join(f"- {p[:220]}" for p in picks if p)


def git_push_progress(files, msg):
    for attempt in range(3):
        run(["git", "-C", REPO, "add", *files])
        run(["git", "-C", REPO, "commit", "-m", msg])
        run(["git", "-C", REPO, "pull", "--rebase", "--autostash", "origin", "main"])
        p = run(["git", "-C", REPO, "push", "origin", "main"])
        if p.returncode == 0:
            log(f"GIT PUSH OK: {msg}")
            return
        time.sleep(3)
    log(f"GIT PUSH RETRIES EXHAUSTED: {msg}")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    log("Searching YouTube for general game-dev masterclasses...")
    catalog = search_videos()
    target = catalog[:80]
    log(f"Found {len(catalog)} unique videos; processing top {len(target)}.")

    touched = set()
    for fname, title, _ in PILLARS:
        fpath = os.path.join(OUT_DIR, fname)
        if not os.path.exists(fpath):
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(f"# {title}\n\n")
        touched.add(os.path.relpath(fpath, REPO))

    for idx, meta in enumerate(target, 1):
        transcript = fetch_sub_text(meta["id"])
        summary = summarize_with_ollama(meta, transcript)
        fpath = os.path.join(OUT_DIR, meta["pillar_file"])
        mins = f"{meta['duration'] // 60}m{meta['duration'] % 60:02d}s"
        block = (
            f"## {idx}. {meta['channel']} — {meta['title']} (`{meta['id']}`)\n"
            f"- **Duration:** {mins} | **URL:** {meta['url']}\n"
            f"{summary}\n\n"
        )
        with open(fpath, "a", encoding="utf-8") as f:
            f.write(block)
        log(f"[{idx}/{len(target)}] {meta['id']} ({meta['pillar_file']}) - {'subs' if transcript else 'meta-only'}")
        time.sleep(1.5)

        if idx % 15 == 0 or idx == len(target):
            index_path = os.path.join(OUT_DIR, "INDEX.md")
            with open(index_path, "w", encoding="utf-8") as f:
                f.write("# General Game Dev Video Research Index (2026-12-29)\n\n")
                f.write(f"Progress: **{idx}/{len(target)}** videos studied & summarized.\n\n")
                for fname, title, _ in PILLARS:
                    f.write(f"- [{title}]({fname})\n")
            touched.add(os.path.relpath(index_path, REPO))
            git_push_progress(sorted(touched), f"General gamedev batch: {idx}/{len(target)} videos studied")

    log("COMPLETED GENERAL GAMEDEV RESEARCH PIPELINE.")


if __name__ == "__main__":
    main()
