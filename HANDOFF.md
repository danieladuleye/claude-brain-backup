# Session Handoff — 2026-12-29 / 2027 Readiness

## 1. Current State (Verified & Pushed to `danieladuleye/claude-brain-backup`)
- **Video Knowledge Base:** **634 deduplicated videos** across 6 research archives (`video_study_100_2026-12-29/`, `gamedev_general_2026-12-29/`, `craft_and_loops_2026-12-29/`, `specialty_craft_2026-12-29/`, `wave4_deep_craft_2026-12-29/`, `wave5_mastery_2026-12-29/`) + 36 earlier deep-study videos.
  - **Active Background Job:** `tools/wave6_masterclass_harvest.py` is currently mining **~120 more videos** into `research/wave6_masterclass_2026-12-29/` (Boss Design, Inventory/Trading, SFX Foley, Environmental Storytelling, Studio Plugins/Lune, Co-op Revive, Steam Algo/Festivals, Mobile Controls/Haptics) and pushing every 2 pillars to `origin main`.
- **Synthesized 2027 Playbooks (`research/video_study_2026-12-28/`):**
  - `MASTER_PLAYBOOK_2027.md` — Full-stack Roblox + Indie execution guide
  - `GOGNAA_20_MECHANICS_2026-12-29.md` — 20 addictive loop mechanics + *4 Keys to Fun*
  - `INDIE_ENGINE_AND_LAUNCH_2027.md` — Godot 4 / Unity 6 / UE5 / Roblox + Steam Next Fest & trailer hooks
  - `SHADER_VFX_ANIMATION_2027.md` — Hitstop, Trauma `T^2`, Squash & Stretch, Fresnel/Dissolve, 5-layer VFX
  - `ECS_AND_GAME_LOOPS_2027.md` — `ProfileStore` + `Jecs` ECS + *99 Nights* / *Brainrot* / *Dead Rails* / *Grow a Garden* loops
  - `OPTIMIZATION_AND_COMBAT_2027.md` — MicroProfiler X-Ray, `StreamingEnabled` (`Atomic`/`SLIM`), `Shapecast` combat
  - `STYLING_LIVEOPS_EDITABLE_2027.md` — `StyleSheet`/`StyleQuery`, Battle Pass 60–80% XP rule, `EditableImage`
  - `AI_PROC_SOCIAL_2027.md` — Hybrid Boss AI (BT/FSM + Utility), Room Graph + WFC dungeons, `SocialService`
  - `ECONOMY_HORROR_PACKAGING_2027.md` — Faucets/sinks, co-op horror proximity/noise tension, 3-element CTR thumbnails
  - `OPEN_SOURCE_STACK_AND_SYNERGY_2027.md` — `Blink`, `ProfileStore`, `Jecs`, `Vide`, `Trove`, `ZonePlus`, `TopbarPlus`, `Cmdr` + CC0 assets + *Balatro*/*Hades*/*Vampire Survivors* synergy math
- **19 Drop-In `--!strict` Luau Templates (`templates/luau/`):**
  `BufferNet`, `DataStoreSessionLock`, `ParallelActorWorker`, `HitboxShapecast`, `PityAndLootTable`, `SocialInviteAndBoost`, `StateMachine`, `ComboAndTelegraph`, `JuiceService`, `SpringModule`, `ProceduralIKFootPlant`, `ClientVFXPool`, `AudioGraphHelper`, `UnifiedLightingPreset`, `UIScaleButtonJuice`, `StyleSheetTheme`, `SecureTradeEscrow`, `HapticAndMobileZone`, `MatchmakingQueueMemory`.
- **Studio-Grade Project Setup (`templates/project_setup/`):**
  `rokit.toml`, `selene.toml`, `.luaurc`, `stylua.toml`, `default.project.json`.
- **Local Skills Upgraded & Synced (`C:\Users\Eriol\.agents\skills` + `C:\Users\Eriol\.claude\skills`):**
  - Upgraded: `gamedev-veteran`, `roblox-liveops`, `success-formula`, `roblox-networking`, `game-psychology`, `roblox-build-and-model`, `roblox-build-polished-structures`, `roblox-simulator-economy`, `roblox-vfx`, `roblox-luau`, `roblox-ui`, `roblox-blender-modelling`, `roblox-clean-room-study`, `roblox-physics`, `roblox-thumbnail`, `level-design`, `blender-r6-animation`.
  - Synced 15 general game-dev skills from `.claude\skills` -> `.agents\skills`.
- **GitHub Account (`danieladuleye`):** Public profile README live (`danieladuleye/danieladuleye`) and all 33 repositories have clean descriptions/topics.

---

## 2. How to Start a New Game Today (60-Second Kickoff)
1. **Pick & Validate the Wedge:** Run `roblox-clean-room-study` on 1–2 top references in your target genre; define the 10-second hook and 1 decisive differentiator (`MASTER_PLAYBOOK_2027.md`).
2. **Scaffold the Repo:** Copy `templates/project_setup/*` into a new project folder (`rokit install`, `wally install`, `rojo serve`), and drop needed modules from `templates/luau/`.
3. **Build the 1-Week Vertical Slice First:** Implement the core 30-second loop + `JuiceService` + `AudioGraphHelper` + `UnifiedLightingPreset` + `BufferNet` before scaling content.
4. **Validate Early Signals:** Test thumbnail CTR (`>= 0.5%`), PTR, Bounce Rate, and 5-min/30-min/D1 retention before spending heavily on Ads Manager (`Maximize Plays` `< $0.01` CPP -> `Earnings` 30-day ROAS).

---

## 3. Recommended Next Actions for Next Session
1. Check `research/wave6_masterclass_2026-12-29/` to confirm all 8 Wave 6 pillars finished and pushed cleanly (`git pull origin main`).
2. Pick a concrete game project (or active repo like `my-boxing-empire` / `rule-a-country` / a fresh vertical slice) and apply the new `templates/luau/` + `UnifiedLightingPreset` + `JuiceService` + `BufferNet` modules directly in code.
3. Note: Keep `C:\Users\Eriol\.claude\skills` local git untouched (it has pre-existing unrelated staged/untracked work); all research/templates live cleanly in `C:\Users\Eriol\claude-brain-backup`.
