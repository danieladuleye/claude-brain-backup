# Handoff for Claude — *Start Your Own Country!* (2026-12-21)

## Current Roblox Studio State (`New game idea`, PlaceId `95166932374498`, Team Create **Version 95**)
- **Old plot/game systems deleted** per Daniel's instruction so we start cleanly from the ground up.
- **Preserved & Verified:**
  - `Lighting` (exact Tackle Lighting)
  - `ServerStorage` (all Daniel's reference packs untouched)
  - `Workspace.Map.Water` — infinite pooled 3-part stylized cartoon swimmable ocean (`ModelStreamingMode.Persistent`, `2016×2016` tile-locked, caustic `rbxassetid://6126332496`, zero seams, `JUMP_OUT_SPEED = 72` + forward vault boost)
  - `StarterPlayerScripts.Controllers.WaterController` + `ReplicatedStorage.Modules.WaterVfxTextures` (zero-401 6-layer splash/wake VFX + Polar Coordinates `EditableImage` generator)
  - `ReplicatedStorage.Modules.{ButtonAnimator, Sfx, Motion, Format}` + `StarterPlayerScripts.Controllers.ButtonController` + `ReplicatedStorage.TutorialKit`
- **Built & Playtest-Verified (Placeholder v1 Foundation):**
  - `Workspace.Baseplate` (`112×4×112` miniature meadow baseplate + `BaseplateTrim` sand skirt + flush `SpawnLocation`)
  - `ReplicatedStorage.BuildAssets` (10 template models: auto-connecting `Road`, `Cottage`, `Townhouse`, `Farm`, `Bakery`, `Bank`, `WaterTower`, `Park`, `PineTree`, `Streetlamp`) + `ReplicatedStorage.Modules.BuildCatalog`
  - `ServerScriptService.BuildService` + `ReplicatedStorage.BuildRemotes` (server-authoritative bounds/overlap validation + auto-connecting road N/S/E/W arms)
  - `ReplicatedStorage.Modules.BuildJuice` (non-uniform Pixar squash-and-stretch drop-in, perimeter cartoon cloud-dust burst `InkSmoke` + `RadialRing` + `DiamondSpark`, pentatonic combo audio)
  - `StarterPlayerScripts.Controllers.BuildController` (spring-lerped ghost preview, Auto-Face Road, drag-paint roads/trees, Move/Copy/Delete/Undo, 3D `ViewportFrame` cards, animated Baseplate grid)

## Local Reference Footage & Assets on Disk
- **720p MP4 Gameplay Clips + 50 Milestone Screenshots:** `C:\Users\Eriol\Documents\Reference_Gameplay_Study\`
  - `BuildAnIsland_Fresh/` (6 MP4 clips + 10 screens — fresh alt Second-0 tutorial through Sawmill plateau & Magic Rain)
  - `MiniCityTycoon_Fresh/` (7 MP4 clips + 35 screens — fresh alt Save/Map, Gem Wheel, 3-step Road→House→Workplace tutorial, Level 2, BloxSocial feed, 5×5 plot fly-over buy, Tornado, Giant↔Tiny scale, Vehicles, Shop/Sandbox Mode)
- **On external `D:` drive (when mounted):**
  - `D:\Assets\05 Guides and Research\Reference_Gameplay_Study\BuildAnIsland\clips\` (4 mid/late-game Build An Island clips)
  - `D:\Assets\04 Asset Library\VFX\WaterSplashGen\` (`gen_water_vfx.cpp` C++17 Polar Coordinates generator + 4 crisp 1024×1024 transparent water VFX PNGs)

## Next-Session Priorities (Locked by Daniel)
1. **Replay & deeply test *Mini City Tycoon*** (Claude to play/record full footage for any late-game mechanics we didn't reach, including snow weather, driving, sprinting, scale toggle, visiting other players' plots, higher-level buildings/bridges/trains).
2. **True Miniature Scale:** Shrink all template buildings, roads, and grid footprints so buildings are genuinely smaller than the player avatar (toy-town miniature scale).
3. **Max Out the Build System:** Curved & S-curve roads, elevation layers/bridges, stackable/free-grid/collision/paint toggles, even juicier feel.
4. **Full Console + Mobile Compatibility:** Add full Gamepad/Console bindings (`ButtonA`/`R2` place, `ButtonR1`/`X` rotate, `ButtonB` cancel, thumbstick/reticle aiming) + dedicated mobile tap-confirm polish.
5. **Island Expansion System:** Decide starter island size/organic layout and build expandable plot system with cinematic 3D fly-over preview.
6. **Full UI Redesign:** Clean *Mini City Tycoon*-grade responsive HUD & Build Dock.

## Docs in This Folder
- [`START_YOUR_OWN_COUNTRY_V1_GDD.md`](./START_YOUR_OWN_COUNTRY_V1_GDD.md) — Finalized Release v1 Game Design Document
- [`HANDS_ON_PLAYTEST_BIBLE.md`](./HANDS_ON_PLAYTEST_BIBLE.md) — Illustrated teardown of *Build An Island!* & *Mini City Tycoon*
- [`PLAYTEST_FIELD_NOTES.md`](./PLAYTEST_FIELD_NOTES.md) — Raw timestamped playtest logs
- [`screens/`](./screens/) — 9 key reference screenshots embedded in the Playtest Bible
