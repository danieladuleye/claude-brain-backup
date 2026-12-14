STUDIED 2026-12-14
# Jujutsu Shenanigans Skill Builder: `Particle Emitter` properties, flipbooks, and emission shapes
18:11 (1091.2s) long, 30 fps. Comprehensive breakdown of every property inside Jujutsu Shenanigans (`JJ's`) custom in-game `Particle Emitter` skill builder node.

## What the frames show
- **0:00–2:55 (Emitter UI & spawn box):** inspects the `JJ's Particle Emitter` node (`0:00.0`, `0:36.0`), showing `Projectile Tag`, `Last Hit` (`-1` attaches to caster), `Part Size` (must be set to `0` if you want clean acceleration/curve control rather than wide box spawn spread), and `Lock To Part` (`2:19.5`).
- **3:31–6:40 (Emission timing, curves & sizing):** compares `Emit Count` bursts vs `Rate + Duration` continuous spawning (`3:31.5–4:48.0`), and demonstrates `Color`, `Size`, `Transparency`, and `Squash` curves (`5:24.0–6:40.5`).
- **7:21–10:12 (Motion, ZOffset & orientation):** tunes `Lifetime`, `Speed`, `Rotation`, `RotSpeed` (`7:21.0–7:52.5`), `Acceleration` and `Drag` (`8:28.5`), `LightEmission` / `LightInfluence` / `ZOffset` (`9:00.0`), and `Orientation` modes (`FacingCamera`, `WorldUp`, `VelocityParallel`, `VelocityPerpendicular`, `9:36.0–10:12.0`).
- **10:43–17:33 (Flipbooks & `Emitter Shape`):** shows flipbook playback modes (`Loop`, `OneShot`, `PingPong`, `Random`) with the debugging trick `EmitCount = 1, Lifetime = 10, Speed = 0` (`11:15.0`, `14:42.0–15:49.5`) so you can inspect every frame of a sprite sheet clearly, then covers `Shape` (`Cylinder`, `Disc`, `Sphere`, `17:01.5`).

## Technique (my words)
1. **Debug flipbooks at `EmitCount = 1, Lifetime = 10, Speed = 0`:** freezes a single particle in place long enough to inspect frame order, UV padding, and orientation without particles flying off-screen.
2. **Zero out `Part Size` (`0, 0, 0`) before tuning `Acceleration` / `VelocityParallel`:** avoids random bounding-box offsets masking directional particle flow.
3. **Pick `Orientation` per VFX role:** `VelocityParallel` / `VelocityPerpendicular` for directional slashes/sparks, `FacingCamera` for glow/smoke blobs.

## What I take / fix
- **Flipbook inspection preset (`EmitCount=1, Speed=0, Lifetime=10`)** is a great fast debugging workflow for Roblox `ParticleEmitter` flipbooks in Studio too.
- Note how clean skill-builder authoring exposes `Rate/Duration` vs `EmitCount` explicitly — mirror that separation in VFX helper modules.
