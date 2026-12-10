---
name: animation-study-library
description: Antigravity built a 221-video hand-drawn animation + 94-video Roblox rig animation study library on D:\Assets\05 Guides and Research\Animation Study\; Creative Studio vault at Documents\Assets\Creative Studio; KritaPilot installed and wired.
metadata:
  node_type: memory
  type: reference
  modified: 2026-12-05T04:08:40.995Z
  originSessionId: e392b986-a88f-4781-92a7-e35ea23a36a7
---

Antigravity (2026-12-03) built a full animation study library:

**Hand-drawn / anime (221 videos, 6 tiers):**
- Foundations (38): Alan Becker 12 Principles, Toniko Pantoja timing, Richard Williams breakdowns
- Body mechanics (43): walk/run cycles, overlap, cloth, weight
- Anime pipeline (42): genga/douga, 2s/3s, cleanup, cel shading, compositing, Sakuga masters
- Smears & 2D FX (28): impact frames, explosions, smoke, fire, water
- Krita/Blender GP/OpenToonz execution (37): actual tool tutorials
- Acting, lip sync, storyboarding (33): dialogue animation, full courses

**Roblox rig animation (94 videos, 4 tiers):**
- Studio Animation Editor, Moon Animator 2, Eclipse Animator, Motor6D, custom rigs
- Blender → Roblox R6/R15/skinned mesh, Mixamo, pet/creature rigs
- IKControl, procedural motion, combat/sword, viewmodel FPS, 2D flipbook VFX
- Game feel: hitstop, screen shake, hit marks (Sakurai's breakdowns)

**Tools:** Daniel has Moon Animator 2, Eclipse Animator, and Studio's built-in animator.

**Locations:**
- Study library: `D:\Assets\05 Guides and Research\Animation Study\`
- Background study queue: `run_study_queue.py` (315 videos total)
- Creative Studio vault: `C:\Users\Eriol\Documents\Assets\Creative Studio\`
- Roblox vault note: `Roblox Rig & Animation Study Library.md` in Roblox Sauce
- Sakugabooru fetcher: `fetch_sakuga_refs.py` (frame-by-frame reference clips)
- KritaPilot: `C:\Users\Eriol\Tools\kritapilot-venv\Scripts\kritapilot.exe`, MCP wired as `krita`

**Progress (2026-12-04):** 73/315 videos fully studied (contact sheets + summaries), 56 more have transcripts only (YouTube blocking video downloads). Fixed with updated yt-dlp 2026.11.23 + Opera cookies + EJS challenge solver. Queue running.

**yt-dlp fix recipe:** YouTube blocks unauthenticated downloads. Use `python -m yt_dlp` (not the standalone binary — pip version is newer), `--js-runtimes node --remote-components ejs:github`, `--cookies cookies.txt` (exported from Opera via `--cookies-from-browser opera`). If cookies expire, re-export or log into YouTube in Opera.

**Why:** Daniel wants to learn hand-drawn animation + Roblox rig animation for his games.
**How to apply:** use these references when animating anything; study the Sakurai game-feel breakdowns before implementing combat VFX.

Related: [[roblox-building-doctrine]], [[blender-skills-library]], [[custom-materials-and-blockouts]]
