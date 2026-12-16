---
tags: [pro-tips, game-feel, juice, level-design, scripting, roblox-architecture]
status: findings
date: 2026-12-15
---
# Game feel, level design and scripting architecture: pro rules

## Game feel / juice
Sources:
- "Juice it or lose it" (Jonasson & Purho, 2012)
- Vlambeer's "Art of Screenshake" (GDC 2013)
- [GameAnalytics: squeezing more juice](https://www.gameanalytics.com/blog/squeezing-more-juice-out-of-your-game-design)
- [Practical juicing](https://medium.com/@dvdfu/practical-juicing-for-game-devs-efe9b06c246b)
- [6 mistakes that drain juice](https://gamedeveloper.com/design/6-mistakes-that-ll-drain-the-juice-out-of-your-game)
- [itch: juicy with simple effects](https://itch.io/blog/1059831/making-a-game-feel-juicy-with-simple-effects)

Checklist per player action (attack, pickup, buy, level-up). Each one gets:
- **Instant response** on the input frame: animation start, sound transient, UI press. Latency kills feel more than anything else.
- **Wind-up → fast strike → controlled recovery.** Vary the speed within the move.
- **Hit stop** of 3–5 frames (about 0.05–0.08 s) on strong hits.
- **Screen shake** of 0.1–0.3 s, small amplitude, decaying. Use noise, not a random jump every frame. Scale it by hit strength and **distance**, and give players a setting to turn it off.
- **Squash and stretch** on jumps and landings, and on UI buttons when pressed.
- **Particles at the contact point**, matched to the surface.
- **Sound layered and varied** (see `05_ui_gfx_sound.md`).
- **Easing everywhere:** nothing moves linearly. Use out-back for pop-ins and out-quad for settles.
- **Numbers and rewards pop:** scale punch, colour flash, count-up tweens, coins flying to the counter.
- **Restraint:** juice until the action communicates enough and fits the game. Too much shake overwhelms. Juice the **important** actions most; this is hierarchy again.
- **Juice tiers** (from `gamedev-skills/game-feel`, engine-neutral). Shake uses **trauma**: offset = max × trauma², with trauma decaying about 1.2/s.

  | Tier | Trauma | Hit stop | Particles | Extra | Events |
  |---|---|---|---|---|---|
  | small | 0.10–0.20 | none | 0–4 | tick SFX | footstep, coin, UI hover |
  | medium | 0.30–0.50 | 0.04–0.06 s | 6–12 | flash | normal hit, landing, pickup |
  | large | 0.70–1.00 | 0.10–0.15 s | 20–40 | flash, zoom, number | crit, boss, death, explosion |
- **Test twice:**
  - Repeat the action while its effect is still active.
  - Change scenes mid-effect.
  - Check that time scale, camera and sprite return to their original values.
  - Give a late input during a freeze and check it registers when play resumes.
- **One owner for game speed.** Overlapping hit stops keep the slowest speed until the last deadline. A hit during slow motion must never speed the game up. In multiplayer, use local visual feedback instead of slowing the simulation.
- Accessibility: provide reduce-shake and reduce-flash options, and keep a readable outcome with them on.
- Roblox mapping: hit stop is `AnimationTrack:AdjustSpeed(0)` on both rigs for a few frames, client-side. Shake is a camera offset via `RenderStepped` or a spring. Pops use TweenService with Back easing. Hit flash uses a Highlight.

## Level design
Sources:
- [David Shaver blockmesh tips](https://80.lv/articles/blockmesh-tips-from-david-shaver/)
- [Unity: guiding players without telling them](https://unity.com/blog/level-design-basics)
- [Level design first blocks: theory](https://gamedeveloper.com/design/level-design-first-blocks-part-2-level-design-theory)
- [CryEngine level design tips](https://cryengine.com/news/view/game-dev-tips-level-design)
- [Flow in level design](https://medium.com/@wolfzzyy/understanding-flow-in-level-design-d1dbbbb7a9b9)

Rules:
- **Metrics first.** Know walk and run speed, jump height and distance, and weapon ranges. Then design with them: a 60 m hall at 6 m/s takes 10 s. Is that what you want? Roblox defaults: WalkSpeed 16 studs/s, JumpPower 50 (about 7.2 studs high).
- **Sketch, then blockout** in grey primitives on the metric grid. Place **landmarks** and the **critical path** first, and test it before any art.
- **Landmarks:** one big, unique, visible-from-anywhere shape per area, for orientation.
- **Leading lines:** pipes, hedges, floor and wall material changes, light. They focus attention but don't guarantee it.
- **Pinch and reveal:** narrow the path, then open onto a vista or the objective (the "weenie").
- **Framing:** the objective is framed by architecture where the player enters.
- **Light and colour lead:** lit areas and a contrasting accent colour pull players; dark means not here.
- **Gating:** a key or condition opens an area. In Roblox simulators: zone price gates and rebirth gates.
- **Flow:** watch where players actually go. Blockers, dead ends and confusion are design bugs. "There is no substitute for playtesting."
- Roblox: spawn → first goal in 5 s; the shop is visible from spawn; the next zone gate is visible from the current zone.

## Scripting architecture (Roblox, verified sources)
Sources:
- [Roblox onboarding for developers](https://create.roblox.com/docs/onboarding/developers)
- [Data store best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)
- [ProfileStore](https://devforum.roblox.com/t/profilestore/3190543)
- [Senior engineer: server from scratch](https://devforum.roblox.com/t/how-to-script-a-game-server-from-scratch-from-a-senior-engineer-tutorial/4741682)
- Our `roblox-dev-skill`, `roblox-networking`, `roblox-datastores` and Daniel's `roblox-sauce`. **Those win on style.**

Rules:
- **Server authority.** The server owns state; clients send intent only. Validate every remote: type, range, rate, ownership, cooldown. Check the newer **Server Authority** feature (client prediction) in `get_best_practices` before building custom anti-cheat.
- **Server-only code lives in ServerScriptService or ServerStorage.** Anything in ReplicatedStorage is readable by exploiters.
- **One data path:** ProfileStore (session locking, auto-save). Load once on join, keep it server-side, save on leave and BindToClose. Use user IDs in keys (for RTBF). Never call DataStoreService ad hoc from feature code.
- **Modules plus single entry scripts:** service and controller modules, one Script and one LocalScript bootstrap. Event-driven, no polling loops.
- **Networking:** a few typed remotes with a shared contract module. Batch updates, and consider a buffer-based packet library for heavy traffic.
- Per Roblox docs: object pooling and GC avoidance are mostly unnecessary, because instance creation is fast. Profile before optimising (MicroProfiler, `rbx-perf-profiling`).
- Use engine systems before custom ones: Input Action System, Audio API, AnimationConstraint joints, Character Controller, Server Authority.

## How 30-year veterans work (cross-discipline habits)
1. **Reference before creation:** photos, footage, top games in the niche.
2. **Blockout, grey-box, stepped:** big shapes and timing before any detail, in every discipline.
3. **Measure:** metrics in level design, values in painting, LUFS in audio, frames in animation, tris and texel density in modelling.
4. **Test in context:** effects in the scene, UI on a phone, sound in the mix, levels with players.
5. **Hierarchy and restraint:** decide what matters most and make everything else quieter.
6. **Iterate fast, cut ruthlessly:** rough pass in game early, polish last.
7. **Reusable systems:** master materials, kits, presets, modules.
