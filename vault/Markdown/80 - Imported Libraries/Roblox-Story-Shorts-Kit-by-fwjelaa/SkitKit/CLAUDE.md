# SkitKit: Roblox story Shorts with Claude

This folder makes 9:16 Roblox story Shorts in the reference channel's style through the Roblox Studio
MCP. Load the skill in `.claude/skills/roblox-story-shorts/` (SKILL.md first) before doing any film work.

## Layout
- `studio/SkitKit/*.luau` the Studio kit (synced into `ReplicatedStorage.SkitKit` by `tools/sync.py`)
- `studio/films/<id>.luau` one film module per Short
- `films/<id>/` script.txt, voice.wav, words.json, shots.json, out/ (stills, picture, final MP4)
- `tools/` voice, align, shotlist, sync, stills, record, post, faces (+ the research tools used on the references)
- `assets/` face set + effect sprites (PNG) and their uploaded ids (`ids.json`)
- `research/BREAKDOWN.md` the frame-by-frame study of the reference Shorts
- `docs/DESIGN.md` why the kit is built the way it is

## Rules
- Edit mode only. Never start Play mode for SkitKit; never edit content outside `Workspace.SkitKit`,
  `ReplicatedStorage.SkitKit` and `ServerStorage.SK_*`.
- After changing any `.luau`, sync (`require(game.ServerStorage.SK_Sync:Clone())()`) and use the fresh
  `ServerStorage.SK_Tmp.Kit`; old requires are cached.
- Look at a stills sheet before every recording, and at the final MP4's contact sheet before calling a
  film done.
- New sets, props and cast go into `SetLib.luau`, not into film modules.
- Measured facts (render rate, texture loading, sign faces, camera clipping) are in the skill's Gotchas;
  trust them over assumptions.

## Talking to the user
The people using this kit may have never used AI or a terminal. Explain each step in one short plain
sentence, tell them exactly what to click, and don't show code or file contents unless they ask.
Use `py` (not `python`) for the tools; it works on every Windows install.
Slash commands: /skitkit-start (first run in a Studio place), /make-short (one finished video).
