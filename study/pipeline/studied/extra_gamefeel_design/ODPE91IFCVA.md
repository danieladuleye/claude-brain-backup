STUDIED 2026-12-14
# Hit Stop vs Hit Stun in Unreal Engine Blueprints (Custom Time Dilation & Mesh Shake)

## What the frames show
- **00:24.5–00:49.1**: Contrasts **hitstop** (freezes *both* attacker and defender briefly to emphasize impact and let players' eyes catch up) across *Street Fighter*, *Guilty Gear*, *Monster Hunter*, and *Soulcalibur* vs **hitstun** (locks only the victim out of blocking/acting to enable combos).
- **00:57.3–01:54.5**: Test-room beat-'em-up showing `StartHitStop(Duration)` and `EndHitStop()` Blueprint functions (`01:13.6–01:38.2`): sets **`Custom Time Dilation = 0`** on *both* attacker and target (leaving world/background running normally) and schedules `EndHitStop` (`Custom Time Dilation = 1`) via **`Set Timer by Function Name`** (`01:46.3–02:10.9` tuning per-attack hitstop explicitly inside Data Assets rather than deriving solely from raw damage).
- **02:19.1–03:57.2**: Credits Sakurai's column warning that ultra-long hitstop leaves attackers vulnerable in 3+ player brawls (`02:27.2–02:35.4` *Smash* examples), and solves **victim vibration during hitstop (`02:51.8–03:16.3`)**: because `Custom Time Dilation = 0` freezes skeletal/flipbook playback *without* stopping actor Tick, a Flip-Flop timer offsets **only the visual mesh/sprite left-right** without shifting the collision capsule!

## Technique (my words)
Clean multiplayer/brawler hitstop freezes **only the two colliding actors** (`Custom Time Dilation = 0` or paused `AnimationTrack:AdjustSpeed(0)` + velocity freeze) rather than stalling the global clock, while storing explicit frame counts (`Light = 3f`, `Heavy = 7f`, `Finisher = 12f`) per move in data tables. During that freeze, vibrate *only* the visual rig/mesh by a few studs/pixels and keep the authoritative hitbox stationary so hit detection never teleports or desyncs.

## What I take / fix
- Always keep authoritative Roblox `HumanoidRootPart`/hitboxes still during hitstop vibration — rattle only the visual character model / `Motor6D.C0` / client clone left-and-right on `RenderStepped`.
- Tune hitstop durations explicitly per move in a combat table instead of a blunt linear damage formula, and keep durations snappy in FFA/multiplayer modes so attackers aren't glued in place too long.
- Never confuse attacker+victim **hitstop** (impact readability) with victim-only **hitstun** (combo advantage window).
