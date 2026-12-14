STUDIED 2026-12-14
# Production Roblox VFX architecture: Animation Events, server raycast impacts, and Aura Rig Templates
9:24 long, 30 fps. Complete game-ready VFX architecture covering `ParticleEmitter` tuning, `KeyframeReached`/Animation Events, client+server impact replication, and modular transformation rigs.

## What the frames show
- **0:18–2:30 (particle properties that matter):** summarizes `Attachment` anchoring, `Lifetime`, `Speed`, `SpreadAngle`, `Acceleration`, `Size` & `Squash` NumberSequences, `Transparency`, and notes **`LightEmission < 0` gives dark cartoon outline effects** (`2:10.5`). Emphasizes using **`:Emit(count)`** bursts instead of leaving `Enabled = true` for combat hits.
- **3:27–5:24 (Animation Events + Server Raycast Impacts):**
  - adds a `"Shoot"` **Animation Event** on the exact muzzle frame (`3:27`), hooks `track:GetMarkerReachedSignal("Shoot")` on client to fire muzzle particles + `PlaybackSpeed` pitch-randomized sound (`math.random(120, 150)/100`) instantaneously;
  - fires a RemoteEvent with target position to the server; server casts **`workspace:Raycast(origin, direction, raycastParams)`** (`4:43.5–5:01.5`, excluding character), spawns the impact VFX + sound at `result.Position` (falling back to client target if missed), delays `task.wait()` briefly before `:Emit()`, and cleans up via `Debris:AddItem(impactPart, 3)` (`5:24.0`). Also removes leg keyframes from the shoot animation so legs walk cleanly underneath.
- **5:42–9:04 (Modular Transformation / Aura Rig Template):**
  - builds a stripped dummy **template rig in `ReplicatedStorage`** (`6:00–7:34.5`) storing categorized VFX (`Attachments`, `ParticleEmitters`, `Beams`, `Burst` vs looped `Aura` folders, `Sounds` on `HumanoidRootPart`);
  - server `ApplyEffects(character)` clones every matching limb attachment/beam/emitter onto the spawning player;
  - separate **ground aura tracker** (`7:57–8:28.5`) creates an invisible anchored/floating part stored in `groundVFX[player]` (prevents duplicates!) that follows `root.Position` with a downward raycast/offset;
  - toggling transformation enables looped aura emitters + sound while pulsing `:Emit()` on one-shot burst folders (`8:10.5`).

## Technique (my words)
1. **Split combat VFX responsiveness vs visibility:** play local muzzle/hand burst on `GetMarkerReachedSignal` immediately for zero input lag, and let the server raycast + spawn hit impacts + `Debris:AddItem` for all players.
2. **Rig-template cloning (`ApplyEffects`) for transformations/auras:** author all attachments/beams/particles visually on a dummy in `ReplicatedStorage`, then mirror them onto real characters on `CharacterAdded` instead of positioning 30 attachments in code.
3. **Keep ground rings in a dedicated per-player tracked part (`groundVFX[player]`)** so jumping/rotating doesn't tilt ground magic circles sideways.

## What I take / fix
- **`LightEmission < 0` for dark ink/smoke outlines** + **pitch-randomized sounds (`math.random(100,120)/100`)** + **`Debris:AddItem`** cleanup.
- **Authoring auras on a `ReplicatedStorage` dummy template and cloning by limb name** is the cleanest way to manage multi-part Roblox character VFX.
