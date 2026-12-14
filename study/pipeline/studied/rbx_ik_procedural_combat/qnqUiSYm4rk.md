STUDIED 2026-12-14
# 2D UI particles in Roblox with `Emitter2D`: converting 3D emitters, `VFXHelp2D`, and emission shapes
9:39 (579.4s) long, 30 fps. Tutorial installing `Emitter2D`, converting 3D `ParticleEmitter`s (including flipbooks) into ScreenGui elements, and triggering click bursts from Luau.

## What the frames show
- **0:18–2:42 (`Emitter2D` install & 3D-to-2D conversion):** enables `Emitter2D` + `VFX Studio` (`0:18.0`), clicks `Install Client` (`0:36.0`), builds a stationary 3D star sparkle (`Speed = 0.001, Lifetime = 1, Rate = 1, RotSpeed = 90`, `1:03.0–1:39.0`), converts it into a 2D particle UI object, parents it inside a transparent `shinepos` corner frame on a `Button` (`2:01.5–2:42.0`), and sets `ZIndex` (Button `0`, particle `1`).
- **3:00–5:19 (Click-burst flipbook + `VFXHelp2D` script):** authors a 3D debris flipbook (`Lifetime = 3, Rate = 0, Speed = 10, Spread = 360/-360, Emit = 50`, fade-out `Transparency`, `3:22.5–3:40.5`), converts to 2D (`Cubes`), wires `2DVFXEmitter` + `VFXHelp2D` (`VFXHelp2D.Emit2D(textButton, "Cubes", 50)`, `4:39.0–5:01.5`) noting `EmitCount` attributes do not carry over on conversion, and tunes `MasterScale` + min/max speed (`5:19.5`).
- **6:00–9:09 (`EmissionShape`, borders & `AutoScale Lite`):** compares `Point`, `Oval`, and `Rectangle` shapes plus `Volume` (inside) vs `Surface` (perimeter-only) style (`6:00.0–6:58.5`), creates a button border aura using `Rate = 30, Speed = 0, Rectangle, Surface, ZIndex = -1` (`7:21.0`), applies a square flipbook squash border (`7:39.0–8:15.0`), and uses `AutoScale Lite` (`8:51.0–9:09.0`) across phone/tablet viewports.

## Technique (my words)
1. **Author particle timing in 3D `ParticleEmitter` first, then click `Convert` for `Emitter2D`:** lets you preview flipbooks, curves, and rotation before moving into `ScreenGui` — just remember to re-pass `EmitCount` manually in `Emit2D(...)`.
2. **Use `Rectangle` + `Surface` + `Speed = 0` + `ZIndex = -1` for instant UI button border auras:** emits glow/sparkle sprites cleanly along the frame perimeter behind the button without custom shaders.
3. **Scale `MasterScale` dynamically if supporting vastly different screen resolutions:** `AutoScale Lite` positions the emitter frame, but raw particle pixel scale doesn't auto-resize with UI `Scale`.

## What I take / fix
- **`Emitter2D` + `Rectangle/Surface/ZIndex=-1`** is an easy upgrade for gacha pulls, reward popups, and hover/click button juice in Roblox UI.
- Remember `EmitCount` doesn't survive 3D->2D conversion — always supply burst counts explicitly in `VFXHelp2D.Emit2D()`.
