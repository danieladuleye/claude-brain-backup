# claude-brain-backup

Persistent knowledge base, Roblox game-design research, asset pipelines, and restore point for Daniel's AI-assisted Roblox development workflow.

## Repository Structure

| Directory | Contents |
|---|---|
| `research/` | Structured video studies, market scans, game-design teardowns, and live-ops playbooks |
| `vault/` | Mirror of the **Roblox Sauce** Obsidian vault (design rules, research inbox, reference notes) |
| `memory/` | Persistent AI memory & rule index (`MEMORY.md`) |
| `skills/` | Custom workflow & domain skills (synced alongside `claude-skills-backup`) |
| `study/` & `study_pipeline/` | Video-study scripts, R6 animation research, and Krita/Blender study notes |
| `figma_ui/` & `figma_vectors_1to1/` | Roblox UI style studies, Figma-to-Studio layout specs, and 1:1 vector assets |
| `blender_animals/`, `cars/`, `clothing/`, `structures/`, `ugc/`, `vfx/` | 3D modeling, rigging, PBR texturing, and asset QA pipelines |
| `tools/` | Sync, inspection, and pipeline helper scripts |
| `templates/luau/` | 19 drop-in strict Luau modules (`BufferNet`, `JuiceService`, `AudioGraphHelper`, `UnifiedLightingPreset`, `ComboAndTelegraph`, `DataStoreSessionLock`, `SpringModule`, `ProceduralIKFootPlant`, `ParallelActorWorker`, `ClientVFXPool`, `HitboxShapecast`, `PityAndLootTable`, `UIScaleButtonJuice`, `StateMachine`, `StyleSheetTheme`, `SocialInviteAndBoost`, `SecureTradeEscrow`, `HapticAndMobileZone`, `MatchmakingQueueMemory`) |
| `templates/project_setup/` | Ready-to-copy Roblox Studio-grade toolchain configs (`rokit.toml`, `selene.toml`, `.luaurc`, `stylua.toml`, `default.project.json`) |
| `HANDOFF.md` | Session handoff, verified inventory, 60-second kickoff checklist, and next-session priorities |
| `CLAUDE.md` | Global workspace rules and conventions |

## Recent Research Highlights

- **[`research/video_lessons/`](research/video_lessons/README.md)**: start here for how to do something. Lessons from videos read in full, merged by topic (first minutes, Home and launch, money, coming back, movement and camera, effects, city building, measuring), with links to the minute and what was checked. Grows every week, see its `LOG.md`.
- **`research/video_study_2026-12-28/MASTER_PLAYBOOK_2027.md`** — Unified 2027 execution playbook synthesizing all 190+ studied videos, 2026+ Roblox platform shifts (Server Authority, Audio API, Regional Pricing, PTR/Bounce), Steam Next Fest benchmarks, and `@gognaa` 20 mechanics.
- **`research/video_study_2026-12-28/INDIE_ENGINE_AND_LAUNCH_2027.md`** — Godot 4 vs. Unity 6 vs. UE5 decision matrix, Steam Next Fest wishlist/demo benchmarks, and trailer first-5-seconds rules.
- **`research/video_study_2026-12-28/SHADER_VFX_ANIMATION_2027.md`** — Single-hit Game Feel timeline (Trauma `T^2`, Hitstop, Squash & Stretch), GPU shader primitives (Hit Flash, Fresnel, Dissolve), Roblox 5-layer VFX, and audio layering.
- **`research/video_study_2026-12-28/ECS_AND_GAME_LOOPS_2027.md`** — `ProfileStore` + `Jecs` ECS hydration/serialization architecture and 2026–2027 breakout game-loop teardowns (*99 Nights*, *Steal a Brainrot*, *Dead Rails*, *Grow a Garden*).
- **`research/craft_and_loops_2026-12-29/`** — 117-video deep craft & game-loop study (8 pillars: Parallel Luau/ECS, Building/Sightlines, Animation/IK, VFX/Shaders, Blender Trim Sheets/UVs, Game Loops, Player Psychology/Onboarding, Breakout Case Studies).
- **`research/video_study_2026-12-28/OPTIMIZATION_AND_COMBAT_2027.md`** — MicroProfiler X-Ray mode, `StreamingEnabled` (`Atomic`/`SLIM`), draw-call budgets, and `Shapecast` melee lag-compensation guide.
- **`research/video_study_2026-12-28/STYLING_LIVEOPS_EDITABLE_2027.md`** — Roblox `StyleSheet`/`StyleQuery` UI styling, GDC Battle Pass XP pacing (60–80% rule), and `EditableImage:WritePixelsBuffer` pattern.
- **`research/video_study_2026-12-28/AI_PROC_SOCIAL_2027.md`** — Hybrid Boss AI (FSM/BT + Utility scoring), two-layer procedural dungeons (Room Graph + WFC), and `SocialService` co-op virality.
- **`research/specialty_craft_2026-12-29/`** — 69-video specialty craft study (Combat/Hitboxes, Progression/Pity, UI/UX Juice, Terrain/Biomes, Battle Pass/LiveOps, MicroProfiler/Draw Calls).
- **`research/wave4_deep_craft_2026-12-29/`** — 87-video Wave 4 craft study (Blender Sculpting/Baking, Godot 4/Unity 6/UE5 Architecture, 2D Animation/Aseprite, Economy Sinks/Inflation, Co-op Horror Tension, High-CTR Thumbnails/Capsules). **Total harvested across all 5 research archives: 517+ deduplicated videos.**
- **`research/video_study_2026-12-28/ECONOMY_HORROR_PACKAGING_2027.md`** — Wave 4 synthesis covering economy faucets/sinks, co-op horror proximity/noise tension, and high-CTR thumbnail/capsule composition.
- **`research/video_study_2026-12-28/OPEN_SOURCE_STACK_AND_SYNERGY_2027.md`** — Open-source Luau stack (`Blink`, `ProfileStore`, `Jecs`, `Vide`, `Trove`, `ZonePlus`, `TopbarPlus`, `Cmdr`), CC0 asset sources, and *Balatro*/*Hades*/*Vampire Survivors* synergy loop math.
- **`research/wave5_mastery_2026-12-29/`** — 117-video Wave 5 mastery study (Camera Systems, Physics/Vehicles/Ragdolls, Netcode/Anti-Cheat, UGC/Avatar Rigging, Weather/Post-Processing, Matchmaking/MemoryStore, Roguelike Synergies, TikTok/Shorts Virality). **Total harvested across all 6 research archives: 634 deduplicated videos.**
- **`research/wave6_masterclass_2026-12-29/`** — Wave 6 masterclass study (Boss Design, Inventory/Crafting/Trading, SFX Foley/Synthesis, Environmental Storytelling, Studio Plugins/Lune, Co-op Revive/Roles, Steam Algo/Festivals, Mobile Thumbzones/Haptics).

- **`research/video_study_2026-12-28/VIDEO_STUDY.md`** — Frame-by-frame & transcript teardown of 12 Roblox dev videos (idea selection, 5 Levels of Market Sophistication, PTR vs. bounce rate, 5 retention locks, 100/1K/10K CCU real payout dashboards, post-ad retention math, and 7 AI-game pitfalls).
- **`research/video_study_2026-12-28/DEEP_RESEARCH_2026-12-29.md`** — Full-stack reference covering VS Code + Rojo + Claude Code + CI/CD, game-agnostic Luau services, `buffer` remotes & anti-exploit, consumables monetization, Unified Lighting & Atmosphere, Blender R6/R15 animation, Cycles GFX + Mist/AO compositing, and mechanical audio design.
- **`research/video_study_2026-12-28/WEB_SAUCE_2026-12-29.md`** — Verified web benchmarks & platform rules (GameAnalytics P50/P90/P99 benchmarks, Creator Docs June 2026+ PTR/Bounce/D28/60m cap discovery algorithm, DevForum `buffer` & Luau optimization, Zukowski Steam wishlist/demo strategy).
- **`research/video_study_2026-12-28/RESOURCES_AND_REFS_2026-12-29.md`** — Curated, safe open-source libraries, CC0 asset packs (Kenney, PolyHaven, Quaternius, AmbientCG, Freesound/Sonniss), and Luau/Blender/Godot/Unity references.
- **`research/video_study_2026-12-28/GOGNAA_20_MECHANICS_2026-12-29.md`** — 20 addictive game-feel & loop mechanics from `@gognaa` mapped to Self-Determination Theory, *4 Keys to Fun*, build recipes, and Roblox policy guardrails.
- **`research/video_study_100_2026-12-29/`** — 110+ Roblox dev video studies organized across 8 pillars (scripting, building/lighting, UI/UX, animation, monetization, algorithm/marketing, VFX/GFX, sound/gamefeel).
- **`research/gamedev_general_2026-12-29/`** — 80+ general game-dev video studies across 8 pillars (game design, engines/architecture, shaders/VFX, 3D/2D animation, monetization/Steam, lighting/art, audio, AI workflows).
- **`research/live_ops_playbook_2026-12-26/`** — Live-ops cadence, events, and retention playbook.
- **`research/market_study_2026-12-25/`** — Genre saturation and market opportunity scans.
- **`research/game_design_learning_2026-12-19/`** — 53-video game design synthesis (`LEARNING.md`) and core rules.

## Syncing

Run `sync.ps1 "commit message"` to mirror local state, commit, and push, or `git add <specific-files>` for targeted research updates.
