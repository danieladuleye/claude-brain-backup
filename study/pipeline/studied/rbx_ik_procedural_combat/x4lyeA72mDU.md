STUDIED 2026-12-14
# Modular Roblox sword system: `WeldConstraint` blade rig, `WeaponTemplates`, and client hit VFX
4:52 (292.0s) long, 60 fps. Walkthrough customizing a template-driven Roblox sword combat kit with a custom Blender sword, `WeaponTemplates` config, combo animations, and modular `HitVFX`.

## What the frames show
- **0:00–1:39 (Custom Blender sword `Tool` & `WeaponTemplates`):** imports a Blender-made blade (`0:18.0`), adds an invisible `Handle` at the grip (`0:36.0`, `CanCollide = false`, `Anchored = false`), links every sword part with `WeldConstraint` (`Part0 = child part, Part1 = Handle`, `0:49.5`), drops the `Slashing` script inside the `Tool`, and registers the weapon name/stats inside `ReplicatedStorage -> WeaponTemplates` (`1:25.5`) so hits and damage resolve.
- **1:48–3:27 (R6/R15 rig switch, combo anims & cooldowns):** switches `Avatar Settings` to R6 (`1:48.0–1:57.0`), animates sword swings at `Action` priority (`2:06.0–2:37.5`, shown at `5x Speed`), pastes published animation IDs into `Slashing` (`2:46.5–2:55.5`), and adds a longer final-hit cooldown in the combo array (`3:04.5`).
- **3:36–4:48 (Server damage + `Replicator` particle authoring):** explains server flow (`WeaponTemplates` lookup -> swing sound -> frontal target hitbox -> damage + knockback -> `FireAllClients` VFX, `3:36.0–4:07.5`), then customizes `HitVFX` (`4:25.5–4:34.5`) by temporarily setting `Enabled = true` to tune emitters, flipping `Enabled = false` and setting the `EmitCount` attribute, and moving the attachment back into `Replicator` (`4:48.0`).

## Technique (my words)
1. **Separate weapon data (`WeaponTemplates`) from the tool script:** lets you add new swords (damage, cooldowns, knockback, range) by cloning the tool + adding a table entry instead of duplicating combat logic.
2. **Toggle `ParticleEmitter.Enabled = true` only while authoring in Workspace, then turn `Enabled = false` + set `EmitCount` attribute before archiving into `Replicator`:** makes tuning one-shot hit sparks effortless without running Playtests for every tweak.

## What I take / fix
- **Data-driven `WeaponTemplates` + `WeldConstraint` (`Part0 = subPart, Part1 = Handle`) + `EmitCount` attribute pattern** is clean, modular Roblox Studio structure.
- Enforce weapon swing cooldowns and frontal hitbox distance checks against `WeaponTemplates[toolName]` on the server (`DamageHandler`), never letting the client choose damage or weapon stats.
