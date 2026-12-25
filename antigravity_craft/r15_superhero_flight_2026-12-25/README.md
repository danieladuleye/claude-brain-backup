# R15 Superhero Flight System, 10-Clip Animation Set & 3D Learnings (2026-12-25)

Built in Roblox Studio (`Place1`) by Antigravity after auditing `claude-brain-backup` (fwjelaa 131-note animation vault, `vfx/TIPS.md`, `anims_v4.py`, scorers) and iterating visually pose-by-pose.

## Contents
- [ANIMATION_MASTERY_AND_FLIGHT_DOSSIER.md](ANIMATION_MASTERY_AND_FLIGHT_DOSSIER.md) — Full audit of Claude's animation/VFX uploads, bottom-up 3D & R15/R6 joint/weld/weight handbook, 10-clip real `Animator` A/B parity QA table, and architecture.
- [R15_JOINT_AND_ANATOMY_LEARNINGS.md](R15_JOINT_AND_ANATOMY_LEARNINGS.md) — Distilled engineering lessons, exact measured R15 attachment math, and every pitfall hit & fixed during iteration.
- [REFERENCES_AND_SOURCES.md](REFERENCES_AND_SOURCES.md) — Complete index of internal vault paths, 3D animation books/GDC talks, Roblox docs, verified zero-401 VFX texture IDs, and reproducible Studio QA protocols for future AIs.
- `scripts/` — All 7 production `--!strict` Luau scripts (exact synced copy from `Place1`, 7/7 compile-verified):
  - `ReplicatedStorage/FlightSystem/`: `FlightConfig.luau`, `KeyframePlayer.luau`, `FlightCameraFX.luau`, `FlightVFXPresets.luau`, `FlightVFXKit.luau` (+ `FlightRemote` RemoteEvent)
  - `ServerScriptService/`: `FlightServer.luau`
  - `StarterPlayer/StarterPlayerScripts/`: `FlightController.luau`
- `animations/build_10_flight_animations.luau` — Standalone Studio generator that builds all 10 `KeyframeSequence` clips into `ReplicatedStorage.FlightSystem.Animations` (`FlyTakeoff`, `FlyHover`, `FlyForward`, `FlyBoostStart`, `FlyBoostLoop`, `FlyBankLeft`, `FlyBankRight`, `FlyAirBrake`, `FlyDive`, `SuperheroLanding`).
- `renders/` — Visually inspected Studio verification shots from front, side, and rear-gameplay angles.

## Controls
- `F` or Double-Tap `Space`: Toggle flight (`Takeoff` burst -> `Hover`)
- `WASD`: 3D camera-relative directional flight (`Cruise`, automatic `BankLeft`/`BankRight`, `Dive`)
- `Space` / `E` & `Ctrl` / `Q`: Ascend / Descend (hard reverse triggers `FlyAirBrake`)
- Hold `LeftShift`: Supersonic Boost (3-frame coil -> Mach sonic boom -> `98°+` FOV zoom + speed-scaled slipstream + ghost afterimages)
- `C` (or steep dive into flat ground): 3-Point Superhero Landing slam + crater + Yutapon debris + trauma shake
