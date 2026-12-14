STUDIED 2026-12-14
# R6 rifle animation in Moon Animator: `Edit Rig` joints vs welds, muzzle flash, and `PointLight` keys
12:55 long, 30 fps. Step-by-step Moon Animator tutorial rigging a Colt M4A1 from a gun kit onto an R6 character, animating recoil/firing, and keying muzzle flash particles + lighting.

## What the frames show
- **0:00–1:34 (Kit extraction & invisible `Handle`):** grabs a Colt M4A1 from a gun-kit wall (`0:58.5`), adds an invisible (`Transparency = 1`) `Part` named `Handle` sized at the pistol grip (`1:34.5`), and parents it inside the weapon model.
- **2:28–3:18 (Selective naming & `Edit Rig`):** instead of renaming every cosmetic `Part`, renames only the animated sub-parts (`Bolt`, `ChargingHandle`, `Mag`, `Grip`), then opens `Edit Rig` (`3:18.0`) to join movable parts to `Handle` (`Create Joints`) while gluing static receiver/barrel parts (`Create Welds`).
- **5:06–7:30 (Standalone vs character-attached gun rigging):** tests standalone gun animation via `Model.PrimaryPart = Handle` (`5:06.0`), then clears `PrimaryPart` (`X`), aligns the rifle so the R6 hand/finger sits cleanly on the trigger (`6:54.0`), parents the gun model inside the R6 rig, and uses `Edit Rig` to joint `Right Arm -> Handle` (`7:21.0–7:30.0`).
- **7:57–11:55 (Fire animation + keyed VFX/lighting):** animates firing in Moon Animator (`7:57.0–8:19.5`), adds a toolbox `Flash` particle part welded to `Handle` at the barrel tip (`8:46.5`, `9:36.0`), keys `ParticleEmitter.Enabled` with `EasingStyle = None` (`10:43.5`), and adds a `PointLight` track (`11:55.5`) toggled on/off with `None` easing under `Future` lighting (`12:22.5`).

## Technique (my words)
1. **Joint only what moves, weld everything else to `Handle`:** keeps the Moon Animator track list clean instead of exposing 40 identical `Part` rows.
2. **Clear `Model.PrimaryPart` before parenting a weapon inside a character rig:** leaves `Handle` free to joint directly under `Right Arm` so both arm motion moves the rifle and `Handle` can still be counter-posed independently.
3. **Key `ParticleEmitter.Enabled` and `PointLight.Enabled` with `None` (stepped) easing:** prevents interpolated fade delay on a 1–2 frame muzzle flash.

## What I take / fix
- Always align trigger/grip pose before parenting and jointing the weapon to `Right Arm`.
- For in-engine Roblox firing VFX, prefer Lua `ParticleEmitter:Emit()` + timed `PointLight` rather than baking VFX into Moon Animator files unless recording cutscenes.
