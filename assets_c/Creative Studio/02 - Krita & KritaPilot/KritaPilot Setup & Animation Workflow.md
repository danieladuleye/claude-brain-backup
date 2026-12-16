---
tags: [krita, kritapilot, mcp, animation, setup]
status: Installed & wired 2026-12-03
---

# KritaPilot Setup & Animation Workflow

- **Venv & binary:** `C:\Users\Eriol\Tools\kritapilot-venv\Scripts\kritapilot.exe` (`1.0.20`)
- **Krita plugin:** `C:\Users\Eriol\AppData\Roaming\krita\pykrita\kritapilot_plugin` (enabled in `C:\Users\Eriol\AppData\Local\kritarc`)
- **MCP config:** wired as `krita` in `C:\Users\Eriol\.claude.json` and `C:\Users\Eriol\.gemini\config\mcp_config.json`.
- **First launch:** Start Krita once so the plugin writes `C:\Users\Eriol\.kritapilot\token` and starts the loopback bridge on `127.0.0.1:5679`. Run `kritapilot doctor` to confirm all green checks.

## Frame-by-Frame KritaPilot Loop
1. `animation_set(fps=12, start=0, end=23)` — animate on 2s at 24fps or 1s at 12fps; duplicate/hold keyframes for 3s pauses.
2. `keyframe(frame=N, kind="blank", layer="Rough_Genga")` — draw key poses first, then breakdowns, then inbetweens.
3. `krita_action("toggle_onion_skin")` — check previous/next frame spacing.
4. `animation_contact_sheet()` + `canvas_snapshot()` — visually audit arcs, volume, and silhouette.
5. `render_video("exercise.mp4")` — export H.264/GIF via Krita's bundled ffmpeg.
