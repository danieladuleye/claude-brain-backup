STUDIED 2026-12-14
# Full Roblox katana combat system: `toolnone` fix, 3-hit combo, `Region3` hitbox, and client VFX
26:50 (1610.0s) long, 30 fps. Complete Studio build from empty baseplate to 3-hit katana combo with idle/hit animations, server damage, client-replicated VFX, knockback, and SFX.

## What the frames show
- **0:00–6:22 (Katana `Tool` grip & `Animate` `toolnone` removal):** sets up a katana `Tool` (`RequiresHandle = false`, `Handle` unanchored/`CanCollide = false`), tunes `GripPos`/`GripRight` (`-90` rotation) by testing in Play mode (`2:42.0–3:36.0`), and copies the default `Animate` script into `StarterCharacterScripts` to delete `toolnone` (`4:34.5–6:22.5`) so Roblox stops raising the right arm stiffly on equip.
- **7:21–12:00 (Idle + `M1`/`M2`/`M3` animations & `SwordHandler`):** poses behind-the-back katana `Idle` (`Idle` priority, looped, `7:21.0`) and 3 slash animations (`Action` priority, `9:13.5–11:46.5`), wiring `SwordHandler` (`UserInputService.InputBegan` guarding `gameProcessedEvent` + `canUse`, `0.3s` debounce, `combo` counter 0->1->2 resetting via `task.delay(0.5, ...)`).
- **13:25–20:00 (Server `DamageHandler` + `ClientReplicator` VFX):** fires `remotes.server` on swing (`14:15.0`), delays `0.15s` on server to sync with the visual slash, checks `Region3` (`9x9x9`) around `HumanoidRootPart` excluding attacker (`15:09.0–15:58.5`), then fires `ClientReplicator:FireAllClients(targetChar, "Slash")` (`18:31.5–19:21.0`) so each client clones the `HitVFX` attachment (`Enabled = false`, emits each child `ParticleEmitter` using its `EmitCount` attribute, cleans up after `2s`).
- **21:00–26:06 (Knockback, forward lunge, victim hit-stun & SFX):** adds `BodyVelocity` pushback (`10` normal, `40` on `"LastHit"`, plus `+7` attacker forward lunge, `21:49.5–22:39.0`), creates a snappy victim `Hit` stagger animation cleaned up via `Debris:AddItem(..., 1)` (`23:33.0`), and adds `Swing` + `Slash` `Sound`s (`25:12.0–26:06.0`).

## Technique (my words)
1. **Delete `toolnone` from a `StarterCharacterScripts` `Animate` copy (or override with an `Idle` priority track):** removes Roblox's default stiff arm-raise whenever holding a melee weapon `Tool`.
2. **Never spawn combat particles on the server — replicate hit events via `FireAllClients` to a client `Replicator`:** saves server memory/bandwidth while letting every player see `EmitCount` bursts immediately (`Enabled = false` on the template attachment).
3. **Sync server hitbox delay (`~0.15s`) to swing windup + add attacker micro-lunge (`+7` studs/s) and heavier combo-ender knockback (`40` vs `10`):** gives M1 combos sticky forward momentum and clear finisher feedback.

## What I take / fix
- **Upgrade legacy APIs shown in this tutorial:** replace deprecated `Region3` with `Workspace:GetPartBoundsInBox()`, `BodyVelocity` with `LinearVelocity` (+ `Attachment`), and `Humanoid:LoadAnimation()` with `Animator:LoadAnimation()`.
- **Server-validate attack cooldown/range** instead of trusting bare client `remotes.server:FireServer()` calls (an exploiter could spam that remote without swinging or across the map).
