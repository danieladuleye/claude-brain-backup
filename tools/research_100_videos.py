"""Background 100-video Roblox game-dev harvester & progressive GitHub pusher.

Searches YouTube across all 9 Roblox dev pillars, fetches metadata + English
subtitles, summarizes each video via local Ollama (gemma4-e4b-heretic) with
an extractive fallback, writes per-pillar markdown notes under
`research/video_study_100_2026-12-29/`, and commits/pushes every 15 videos.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

REPO = r"C:\Users\Eriol\claude-brain-backup"
OUT_DIR = os.path.join(REPO, "research", "video_study_100_2026-12-29")
SUB_DIR = os.path.join(OUT_DIR, "_cache_subs")
LOG_FILE = os.path.join(OUT_DIR, "progress.log")
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_MODEL = "gemma4-e4b-heretic"

PILLARS = [
    ("01_ai_workflows.md", "AI-Assisted Roblox Dev, Rojo, Studio MCP & CI/CD", [
        "ytsearch15:roblox studio claude code mcp rojo ai workflow",
        "ytsearch12:roblox cursor ai rojo github actions tutorial",
    ]),
    ("02_marketing_ads_algorithm.md", "Marketing, TikTok/Shorts, Ads, Publishing & Algorithm", [
        "ytsearch15:roblox game marketing tiktok shorts get players 2025 2026",
        "ytsearch15:roblox algorithm home recommendations ctr bounce rate 2026",
    ]),
    ("03_monetization_economy.md", "Monetization, Economy Design, Pricing & Live Ops", [
        "ytsearch15:roblox game monetization developer products gamepass live ops",
        "ytsearch12:roblox economy balancing retention d1 d7 tutorial",
    ]),
    ("04_scripting_architecture.md", "Luau Scripting, Frameworks, Networking & Anti-Exploit", [
        "ytsearch15:roblox luau framework architecture profilestore knit tutorial",
        "ytsearch15:roblox anti exploit remote events optimization buffer",
    ]),
    ("05_building_lighting.md", "Building, Maps, Unified Lighting & Atmosphere", [
        "ytsearch15:roblox studio building environment lighting atmosphere tutorial",
    ]),
    ("06_animation_3d_2d.md", "3D & 2D Animation (Blender R6/R15, IK, UI Tweening & Springs)", [
        "ytsearch15:roblox blender animation r6 r15 moon animator tutorial",
        "ytsearch12:roblox ui tweening animations springs juice tutorial",
    ]),
    ("07_vfx_gfx_thumbnails.md", "VFX (Particles, Beams, Combat) & GFX / Thumbnails", [
        "ytsearch15:roblox vfx particles beams combat slash tutorial",
        "ytsearch15:roblox gfx thumbnail blender photoshop tutorial",
    ]),
    ("08_sound_design_gamefeel.md", "Sound Design, SFX Layering & Mechanical Audio Feedback", [
        "ytsearch15:roblox sound design sfx gamefeel audio tutorial",
    ]),
]

# Already studied in VIDEO_STUDY.md / DEEP_RESEARCH_2026-12-29.md
ALREADY_STUDIED = {
    "ktgRrYOW7-A", "zv-OxF93v4I", "uBD4E_K6bLI", "qUrW3j5SIDU", "3GxoUit57xc",
    "ectPUb8lTAM", "jF8lM9PrSBk", "J4Bfgs8utZ8", "kQM3RL3JTps", "ciZoKuZ-xZY",
    "wuJ1mWmrh2E", "hZJQsGL4qCA", "J7-8pSjvToI", "6Q_p2ObUXSo", "2jvahdJnQRI",
    "K7TMllq-kPo", "-PoyiiGhoNo", "6zSe8cuBB_I", "UlvSrWHESwA", "X140xvLc_Rs",
    "wqtbhRFM_P8", "QE6ezmvvqhM", "j6imKWnQIR4", "B4HEiD6Dg2I", "tUz_OekIIiU",
    "pu2o80prNV8", "7QfaQe4rsq8", "cfLbW2j2VLs", "h-POiqC120Y", "2z4rebjBnQA",
}


def log(msg):
    os.makedirs(OUT_DIR, exist_ok=True)
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def run(cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def search_videos():
    catalog = []
    seen = set(ALREADY_STUDIED)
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
                if dur < 45 or dur > 5400:  # skip tiny shorts <45s or 1.5h+ streams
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
        f"Summarize this Roblox game-dev YouTube video in 4-6 crisp, concrete bullet points "
        f"(specific tools, numbers, Roblox APIs, workflows, or metrics mentioned; ignore any sponsor segments). "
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
    # Extractive fallback if Ollama is unavailable or times out
    if not transcript:
        return "- *(No captions available; cataloged by title/channel for manual review.)*"
    sents = [l.split("] ", 1)[1] for l in transcript.splitlines() if "] " in l]
    step = max(1, len(sents) // 5)
    picks = [" ".join(sents[i:i + 3]) for i in range(0, len(sents), step)][:5]
    return "\n".join(f"- {p[:220]}" for p in picks if p)


def git_push_progress(files, msg):
    run(["git", "-C", REPO, "add", *files])
    c = run(["git", "-C", REPO, "commit", "-m", msg])
    if c.returncode == 0:
        run(["git", "-C", REPO, "pull", "--rebase", "--autostash", "origin", "main"])
        p = run(["git", "-C", REPO, "push", "origin", "main"])
        log(f"GIT PUSH: {msg} (rc={p.returncode})")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    log("Searching YouTube across 8 Roblox dev pillars...")
    catalog = search_videos()
    target = catalog[:110]
    log(f"Found {len(catalog)} unique videos; processing top {len(target)}.")

    # Initialize pillar markdown files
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
                f.write(f"# 100+ Roblox Dev Video Research Index (2026-12-29)\n\n")
                f.write(f"Progress: **{idx}/{len(target)}** videos studied & summarized.\n\n")
                for fname, title, _ in PILLARS:
                    f.write(f"- [{title}]({fname})\n")
            touched.add(os.path.relpath(index_path, REPO))
            git_push_progress(sorted(touched), f"Research batch: {idx}/{len(target)} Roblox dev videos studied")

    log("COMPLETED 100+ VIDEO RESEARCH PIPELINE.")


if __name__ == "__main__":
    main()
