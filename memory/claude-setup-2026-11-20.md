---
name: claude-setup-2026-11-20
description: "What was installed overnight 2026-11-20 (plugins, Ollama local models, official Roblox MCP) and where the four research reports live."
metadata:
  node_type: memory
  type: project
  originSessionId: 587a4378-9db7-4f26-b645-04e76e849aad
  modified: 2026-11-21T22:48:31.991Z
---

Set up 2026-11-20 while Daniel slept ("do everything urself").

- Claude Code CLI updated 2.1.92 → 2.1.330 (the old one couldn't parse the official marketplace). Codex CLI 0.171.0, logged in with ChatGPT.
- Plugins (user scope): codex@openai-codex, frontend-design, hookify, claude-md-management, session-report. ralph-loop was installed then removed (built-in `/goal` replaces it). Skipped on evidence: RTK, caveman, claude-mem, claude-code-router, everything-claude-code, bulk agent packs.
- Official Roblox Studio MCP added as `Roblox_Studio` (`cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`), alongside robloxstudio + studiosync. Daniel must toggle "Enable Studio as MCP server" in Studio Assistant. Don't also install Roblox's agent plugin, or every tool gets registered twice.
- Ollama with OLLAMA_MODELS=D:\Ollama\models. Ollama's own HF pull stalls on this wifi, so download GGUFs with curl to D:\Ollama\gguf and run `ollama create` instead. Models registered and tested 2026-11-21: gemma4-e4b-heretic (100% GPU, ~80 tok/s) and gemma4-12b-heretic (70/30 GPU/CPU, ~13.5 tok/s). The first load from D: takes 3–4 min. The 8 GB VRAM / 16 GB RAM budget rules out 27B+ models.
- **Night shift paused until 2026-11-25** (Daniel was low on weekly usage). A date guard at the top of its prompt makes runs exit immediately before then. He wants a test run "next week".
- **Night shift** scheduled task (`night-shift`, daily 2am, Bypass mode), created 2026-11-21. It works the top unchecked goal in vault `Markdown\90 - Research Inbox\NIGHT SHIFT - Goals.md` (then every night: all-out chart research into vault `91 - Chart Tracker` and `92 - Game Library` with clips and player feedback, plus one self-training craft per weekday into `Research Libraries\Self-Training`, with headless Blender 5.3 practice in `C:\Users\Eriol\night-shift-practice`) and writes `<date> - Night Shift Report.md` to the same folder. Hard rules: no publish, upload, push, delete, playtest or installs; Studio and Blender only if the goal allows it. Global CLAUDE.md now has an "automatically use" routing section.
- roblox-dev-skill (MSayib) installed 2026-11-21: SKILL.md and references only, SkillSpector-scanned clean.
- Reports: `Documents\claude-setup-research\` (SETUP-AND-TIPS.md, research\roblox-ai-workflow.md, youtube-sauce.md, money-no-capital.md, claude-power-setup.md).
- MEMORY.md is ~19 KB, and Claude Code only loads the first 25 KB / 200 lines. Trim it before it gets cut off.
- The channel is "Manhwa Larper", id UCT_3tFO1NMcRaFTvW2X1RGA, on Daniel's 2nd Google account. The Chrome extension's profile isn't signed into that account. See [[non-roblox-projects]].
