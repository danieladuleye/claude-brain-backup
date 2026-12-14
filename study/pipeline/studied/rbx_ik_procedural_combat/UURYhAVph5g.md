STUDIED 2026-12-14
# R6 sword swing tool setup: Moon Animator `Quint` easing, `CanCollide`, and `Activated` script
11:29 (688.9s) long, 60 fps. End-to-end Roblox Studio beginner tutorial animating an R6 sword swing in Moon Animator, exporting it to Roblox, and wiring a `Tool` script (`Equipped` + `Activated` + cooldown).

## What the frames show
- **0:00–1:48 (Rigging & `Export Rig`):** inserts an R6 dummy and sword on a baseplate (`0:49.5–0:54.0`), builds the character/sword animation in Moon Animator (`1:21.0–1:48.0`), setting `AnimationPriority = Action`.
- **2:10–4:34 (Swing timing & easing):** blocks windup and slash keyframes (`2:10.5–3:22.5`) using `Quint` easing on load/swing transitions, checks follow-through (`3:45.0–4:07.5`), and exports via `Export Rig -> AnimSaves -> Save to Roblox` (`4:34.5`).
- **4:57–7:48 (`Tool` assembly & `Main` script):** creates a `Tool` with `Handle` (making blade/grip work as `Handle` with `CanCollide = false` so the player isn't blocked or flung picking it up), adds `Animations` (`Swing1`) and `Scripts` (`Main`) folders (`5:19.0`), and writes a Local/Tool script (`5:42.0–7:48.0`) loading `Swing1` onto `Humanoid` on `Tool.Equipped` and guarding `Tool.Activated` with a `0.7s` cooldown debounce.
- **8:10–10:43 (Playtest fix):** tests play mode (`9:13.5–9:58.5`), hits pickup/collision issues when sword parts collide, fixes `CanCollide = false` (`8:10.5–8:33.0`), and verifies smooth swing playback (`10:21.0–10:43.5`).

## Technique (my words)
1. **Set `AnimationPriority = Action` before publishing melee swings:** prevents default R6 idle/walk tracks from blending over the sword arm.
2. **Use `Quint` easing for snappy melee windup/strike curves:** keeps sword swings punchy without linear robotic motion.
3. **Disable `CanCollide` on `Tool` sub-parts / `Handle`:** prevents the character from tripping on or failing to pick up their own weapon mesh.

## What I take / fix
- Always load animations via `Animator:LoadAnimation()` (modern replacement for deprecated `Humanoid:LoadAnimation()`), and keep hit detection server-validated rather than trusting tool `Touched` alone.
- Keep `0.7s` (or weapon-tuned) swing cooldowns enforced server-side alongside client input feedback.
