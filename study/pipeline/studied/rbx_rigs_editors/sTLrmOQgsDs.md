STUDIED 2026-12-14
# Rigging & animating a non-humanoid cannon with AnimationController in Roblox Studio
5:22 long, 30 fps. Clean walkthrough for static-base mechanical props (a cannon) using RigEdit welds + Motor6D joints + `AnimationController` + `ClickDetector`.

## What the frames show
- **0:00–0:54 (prep):** ensures every sub-part in the `Cannon` model has a **unique name** (`back`, `front`, `hole`, `primary`, `base`) and sets the root Model's `PrimaryPart` to the flat ground-touching `base` part so animations don't tilt oddly.
- **1:03–1:57 (RigEdit: `Create Welds` vs `Create Joints`):**
  - connects stationary stand parts with **`Create Welds`** so they stay rigid and cannot be selected/animated by mistake;
  - connects movable parts (`base -> barrel`, `barrel -> recoil back`) with **`Create Joints`** (`Motor6D`) and welds the static muzzle `hole` to the barrel (`Create Welds`).
- **2:05–3:36 (`AnimationController` + Studio Animation Editor):** inserts an **`AnimationController`** inside the top-level Model (no `Humanoid` needed for props!). Opens Studio's Animation Editor — only the `Motor6D`-jointed barrel/back parts are selectable — keys a 2-beat firing recoil (`tilt up -> kick back -> settle`), sets **`AnimationPriority = Action`**, and publishes to Roblox/Group.
- **3:58–5:06 (Luau trigger script):** inserts an `Animation` instance with the published ID and wires a `ClickDetector`:
  ```lua
  local cd = script.Parent.Main.Primary.ClickDetector
  local animationController = script.Parent.AnimationController
  local anim = script.Parent.Animation
  local track = animationController:LoadAnimation(anim)
  cd.MouseClick:Connect(function() track:Play() end)
  ```
  Notes adding a debounce/cooldown in production so spam-clicking doesn't restart mid-recoil.

## Technique (my words)
1. **Use `AnimationController` (or `AnimationController` + `Animator`) instead of `Humanoid` for mechanical props** (cannons, chests, doors, traps) — avoids Humanoid physics/nameplate overhead.
2. **Weld static parts (`Create Welds`), joint only moving parts (`Create Joints`):** keeps the Animation Editor track list clean and prevents accidental movement of the base.
3. **Ground-flush `PrimaryPart`:** always pick the flat floor-contacting base piece as `PrimaryPart`.

## What I take / fix
- **Welds for rigid sub-parts + `Motor6D` only on articulated parts + `AnimationController`** is the clean Studio recipe for animated traps, cannons, and reward chests.
- Note: in modern Roblox Luau, call `Animator:LoadAnimation(anim)` on an `Animator` child inside `AnimationController` (deprecated `AnimationController:LoadAnimation` still works in older demos, prefer `Animator`).
