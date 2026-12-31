# graphify
- **graphify** (`~/.claude/skills/graphify/SKILL.md`) - any input to knowledge graph. Trigger: `/graphify`
When the user types `/graphify`, use the installed graphify skill or instructions before doing anything else.

# Use these automatically, without being asked
- **Any Roblox/Luau/Studio work:** load `roblox-sauce` (Daniel's rulebook, it wins on style) and `roblox-dev-skill` (engine facts) before writing or reviewing Luau. Prefer the official `Roblox_Studio` MCP for generate_mesh/avatar/animation and screen_capture; keep `robloxstudio` for runtime eval and profiling. Never start a playtest unless told.
- **3D models:** Blender MCP plus the blender-* skills: blockout first, then detail and textures, then `blender-asset-qa` before calling it done.
- **Stuck, or want a second opinion on a big diff:** run `/codex:review`, or `/codex:rescue <task>` to hand work to Codex (it's logged in).
- **Web UI:** `frontend-design`. **Ideas or game pitches:** `success-formula`. **Video/reel links:** `reel-study`.
- **Long jobs:** use `/goal <done condition>` instead of babysitting.
- **New third-party skill or plugin:** scan it with SkillSpector first (see memory `skill-security-scanning`).
- **Local uncensored model:** `ollama run gemma4-e4b-heretic` (fast) or `gemma4-12b-heretic` (smarter); Ollama starts with Windows.
- **Research notes from 2026-11-20:** `Documents\claude-setup-research\`.
- **Before designing or building a game feature** (tutorial, shop, event, power, camera, city, analytics, launch): read `research/video_lessons/README.md` in the claude-brain-backup repo, then only the topic file it points to. Rules from Daniel and `roblox-sauce` win over it.
