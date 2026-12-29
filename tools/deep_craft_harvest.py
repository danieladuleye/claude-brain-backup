"""Deep craft & game-loop video harvester (8 pillars x 15 videos = 120+ videos).
Deduplicates against prior harvests, summarizes transcripts via local Ollama (ignoring ForgeGUI sponsors),
and commits/pushes progressively every 2 pillars to origin/main.
"""
import glob
import json
import os
import re
import subprocess
import time
import urllib.request

REPO = r"C:\Users\Eriol\claude-brain-backup"
OUT_DIR = os.path.join(REPO, "research", "craft_and_loops_2026-12-29")
SUB_DIR = os.path.join(OUT_DIR, "_cache_subs")
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_MODEL = "gemma4-e4b-heretic"

PILLARS = [
    ("01_advanced_luau_ecs_parallel.md", "Advanced Luau, ECS, Parallel Actors & Server Authority", [
        "ytsearch12:roblox parallel luau actors task.desynchronize tutorial",
        "ytsearch12:roblox ecs jecs matter architecture tutorial",
        "ytsearch10:roblox server authority rollback netcode tutorial",
    ]),
    ("02_building_level_design_sightlines.md", "Building, Level Design, Sightlines & Modular Kits", [
        "ytsearch12:roblox building modular kit environment art tutorial",
        "ytsearch12:level design sightlines landmarks flow gdc",
        "ytsearch10:roblox pbr materialvariant surfaceappearance building",
    ]),
    ("03_animation_ik_procedural_combat.md", "Animation, IKControl, Combat Timing & Blender R6/R15", [
        "ytsearch12:roblox combat animation blender moon animator tutorial",
        "ytsearch12:roblox ikcontrol procedural animation foot placement",
        "ytsearch10:game animation anticipation smear frames impact gdc",
    ]),
    ("04_vfx_flipbooks_beams_shaders.md", "VFX Flipbooks, Beams, Trails & Shaders", [
        "ytsearch12:roblox vfx flipbook particleemitter curve tutorial",
        "ytsearch12:roblox anime combat vfx beams trails tutorial",
        "ytsearch10:stylized vfx shader dissolve fresnel unity godot",
    ]),
    ("05_blender_modeling_trimsheets_uv.md", "Blender Modeling, Trim Sheets, Retopology & UVs", [
        "ytsearch12:blender trim sheet stylized environment modeling tutorial",
        "ytsearch12:blender to roblox mesh low poly retopology uv baking",
        "ytsearch10:blender hard surface modeling game asset workflow",
    ]),
    ("06_game_loops_core_meta_return.md", "Core, Meta & Return Game Loops", [
        "ytsearch12:game loop design core meta progression gdc",
        "ytsearch12:roblox game loop simulator tycoon roguelite design",
        "ytsearch10:extraction roguelite game loop design breakdown",
    ]),
    ("07_player_psychology_retention_onboarding.md", "Player Psychology, Onboarding (0-60s) & Retention", [
        "ytsearch12:game onboarding first 60 seconds retention gdc",
        "ytsearch12:player psychology variable reward flow state game design",
        "ytsearch10:roblox d1 d7 retention improve session length",
    ]),
    ("08_case_studies_breakout_games.md", "Breakout Roblox & Indie Game Postmortems", [
        "ytsearch12:roblox game postmortem how it blew up ccu",
        "ytsearch12:indie game postmortem steam success breakdown gdc",
        "ytsearch10:why this roblox game is addictive analysis",
    ]),
]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def load_prior_ids():
    seen = set()
    pattern = re.compile(r"\(`([A-Za-z0-9_-]{8,15})`\)")
    for folder in ("video_study_100_2026-12-29", "gamedev_general_2026-12-29", "craft_and_loops_2026-12-29"):
        d = os.path.join(REPO, "research", folder)
        if not os.path.isdir(d):
            continue
        for md in glob.glob(os.path.join(d, "*.md")):
            try:
                text = open(md, encoding="utf-8", errors="replace").read()
                seen.update(pattern.findall(text))
            except OSError:
                pass
    return seen


def fetch_sub(vid):
    os.makedirs(SUB_DIR, exist_ok=True)
    txt = os.path.join(SUB_DIR, f"{vid}.txt")
    if os.path.exists(txt):
        return open(txt, encoding="utf-8", errors="replace").read()
    run([
        "yt-dlp", "--js-runtimes", "node", "--skip-download", "--no-warnings",
        "--write-sub", "--write-auto-sub", "--sub-lang", "en", "--sub-format", "vtt",
        "-o", os.path.join(SUB_DIR, "%(id)s.%(ext)s"), f"https://www.youtube.com/watch?v={vid}",
    ])
    vtt = os.path.join(SUB_DIR, f"{vid}.en.vtt")
    if not os.path.exists(vtt):
        return ""
    lines, prev, cur_t = [], "", ""
    for line in open(vtt, encoding="utf-8", errors="replace"):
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
    open(txt, "w", encoding="utf-8").write(text)
    try:
        os.remove(vtt)
    except OSError:
        pass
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
                if out:
                    return out
        except Exception:
            pass
        sents = [l.split("] ", 1)[1] for l in transcript.splitlines() if "] " in l]
        step = max(1, len(sents) // 5)
        return "\n".join(f"- {' '.join(sents[i:i+3])[:220]}" for i in range(0, len(sents), step)[:5])
    return "- *(No captions available; cataloged by title/channel for visual/manual review.)*"


def push_batch(files, msg):
    if not files:
        return
    run(["git", "-C", REPO, "add", *files])
    run(["git", "-C", REPO, "commit", "-m", msg])
    run(["git", "-C", REPO, "pull", "--rebase", "--autostash", "origin", "main"])
    p = run(["git", "-C", REPO, "push", "origin", "main"])
    print(f"PUSH ({msg}) RC={p.returncode}", flush=True)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    seen = load_prior_ids()
    print(f"Loaded {len(seen)} prior video IDs for deduplication.", flush=True)
    batch_files = []
    total = 0

    for idx, (fname, heading, queries) in enumerate(PILLARS, 1):
        fpath = os.path.join(OUT_DIR, fname)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(f"# {heading}\n\n*Deep craft & loop study — harvested 2026-12-29.*\n\n")

        count = 0
        for q in queries:
            r = run([
                "yt-dlp", "--js-runtimes", "node", "--flat-playlist", "--no-warnings",
                "--print", "%(id)s\t%(duration)s\t%(channel)s\t%(title)s", q,
            ])
            for row in r.stdout.splitlines():
                parts = row.split("\t")
                if len(parts) < 4:
                    continue
                vid, dur_s, chan, vtitle = [x.strip() for x in parts[:4]]
                if not vid or vid in seen:
                    continue
                try:
                    dur = float(dur_s) if dur_s and dur_s != "NA" else 0
                except ValueError:
                    dur = 0
                if dur < 60 or dur > 5400:
                    continue
                seen.add(vid)
                count += 1
                total += 1
                tr = fetch_sub(vid)
                sm = summarize({"title": vtitle, "channel": chan}, tr)
                mins = f"{int(dur)//60}m{int(dur)%60:02d}s"
                with open(fpath, "a", encoding="utf-8") as f:
                    f.write(f"## {count}. {chan} — {vtitle} (`{vid}`)\n- **Duration:** {mins} | **URL:** https://www.youtube.com/watch?v={vid}\n{sm}\n\n")
                time.sleep(0.8)
                if count >= 15:
                    break
            if count >= 15:
                break

        print(f"Completed {fname}: {count} videos (total={total})", flush=True)
        batch_files.append(os.path.relpath(fpath, REPO))
        if idx % 2 == 0:
            push_batch(batch_files, f"research: craft & loops batch {idx//2} ({total} videos total)")
            batch_files = []

    if batch_files:
        push_batch(batch_files, f"research: craft & loops final batch ({total} videos total)")
    print(f"ALL DONE: {total} new videos harvested.", flush=True)


if __name__ == "__main__":
    main()
