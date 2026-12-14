STUDIED 2026-12-14
# Agentic Feedback Effects — Data-Driven Game Feel Plugin (Unreal Engine 5.7)

## What the frames show
- **00:46.4–02:19.3**: Solves scattered game-feel spaghetti (camera shakes in camera manager, post-process volumes everywhere, audio/VFX hardcoded per actor) via one centralized Data Asset (`Feedback Effects Config`) keyed by **Gameplay Tags** (`Damage`, `Fire`, `Frost`, `Wet`, `Dust`) driving camera shake, hitstop, Niagara VFX, post-process overlays, audio, and haptics from one place.
- **03:05.7–14:42.0**: Walks through triggering tag events on the **PlayerController** (`5.7 Game Animation Sample` test room `03:52.1–06:57.8`): drives screen-space materials directly on the **player camera** instead of heavy world Post Process Volumes (`04:38.5–09:17.0` blood splatter scaling from passed `Magnitude`, `10:49.9` looping low-health pulse), **Hit Stop** (`11:36.3` instant `0.3s` freeze + `12:22.7` smoother gradual recovery/bounce curve back to `1.0`), **Impact Frames** (5-frame red flash + context-positioned Niagara burst at `15:28.4`), and lingering elemental weather/burn/frost curves (`13:09.1`).
- **16:14.8–22:26.2**: **Event Triggers & Dynamic Context Scaling** — binds C++/GAS attribute thresholds (`Health < 100` pulsing automatically at `16:14.8–17:47.7`), Blueprint tag add/remove triggers for Fire/Frost/Wet (`18:34.1–20:53.3`), and `PopulateContext` overrides dividing effect intensity cleanly by player resistance (`21:39.8`).

## Technique (my words)
Instead of scattering feedback calls across combat scripts, weapons, and UI, route every game-feel cue through a single **Tag -> Feedback Config** dispatcher taking `{Magnitude, ContextTransform, Resistance/Params}`. Keeping screen flashes/vignettes camera-local, allowing gradual curve recovery on hitstop (`0 -> curve -> 1.0`), and binding persistent status/low-HP pulses directly to attribute thresholds makes all juice modular, tuneable in one config, and multiplayer-safe.

## What I take / fix
- Consolidate Roblox client feedback (`CameraShake`, `Highlight` flash, `ColorCorrection/Blur`, `Sound`, `HitVFX`, `Controller Haptic`) into one unified `FeedbackService.Play(tag, {magnitude, origin, target})` module keyed by event tags rather than duplicating VFX/camera calls inside every weapon script.
- Drive status/low-HP vignettes reactively from humanoid/attribute listeners (`HealthChanged` below threshold -> smooth looping pulse) instead of polling in combat loops.
- Experiment with **eased hitstop recovery curves** (brief snap freeze easing smoothly back to `1.0` speed) on heavy finishers instead of only binary `0 -> 1` snaps.
