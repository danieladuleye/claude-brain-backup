---
tags: [roblox, vfx, tips]
status: tip-from-daniel
date: 2026-12-15
---
# Roblox VFX tips

## Draw effects as layered textures, not 3D effects (Daniel, 2026-12-15)
How to make Roblox VFX in one shot:
- Avoid 3D effects (mesh-heavy VFX). Build effects mostly from **textures**.
- Have Claude **draw the effect in layers**, with each layer as its own texture. Typical layers are core, glow, streaks or sparks, smoke and shockwave ring.
- In Studio, put each layer on its own ParticleEmitter, Beam or Trail (or a flipbook), then stack them with different timings and sizes.

How to apply it:
- Paint or generate each layer as a separate transparent PNG in Krita or PhotoCraft. Keep it white or greyscale where you can, so Roblox `Color`/`ColorSequence` can tint it.
- Use flipbook sheets (`FlipbookLayout` on ParticleEmitter) for animated layers. Use `LightEmission` for additive glow layers.
- Stack the layers in this order: the flash/core pops first, then streaks, then smoke lingers.
- Check the result at real game camera distance.

Related: `roblox-vfx` skill.

## Polar Coordinates VFX Pipeline & Verified Studio Findings (2026-12-21)
- **5-Step Polar Coordinates Trick (rings, swirls, shockwaves, water ripples):**
  1. Paint 2–4 overlapping horizontal white ribbons with varying brush pressure on a square canvas.
  2. Apply strong 0° horizontal motion blur (wrapping seamlessly across U).
  3. Wrap Rectangular → Polar coordinates so streaks form silky concentric rings.
  4. Apply subtle organic Liquify/Twirl displacement warp to break perfection.
  5. Crush levels for pure white core + clean alpha falloff.
  - Standalone C++17 generator + 4 rendered 1024×1024 RGBA PNGs live in `vfx/water_polar_vfx_gen/` (`gen_water_vfx.cpp`, `water_ring_polar.png`, `water_splash_burst_polar.png`, `water_foam_crown_4x4.png`, `water_droplet_teardrop.png`).
  - Live runtime Luau version works via `AssetService:CreateEditableImage` + `ParticleEmitter.TextureContent = Content.fromObject(ei)` (requires enabling **EditableImage** in Experience Settings → Security; always keep strong references so GC doesn't collect active images and fall back cleanly if disabled).
- **Tackle Lighting Bloom Trap:** Tackle Lighting uses `BloomEffect(Threshold = 1.05)` + `ColorCorrection(Saturation = 1)`. White particles with `LightEmission >= 0.4` blow out into a glowing white orb. Keep foam/cloud-dust at **`LightEmission = 0..0.15`** and **`LightInfluence = 0.1..0.25`** so cel-shaded silhouettes stay razor sharp in bright daylight.
- **Visually Verified Zero-401 True-Alpha `VFX.rbxl` Textures (tested on blue backing swatches, 2026-12-21):**
  - `RadialRing` (`11058965417`) — feathered radial splash/shock ring (alpha)
  - `WispRing` (`18765326355`) — silky concentric ripple swirl (alpha)
  - `InkSmoke` (`11822996479`) — 4×4 hard-edged cel-shaded cartoon foam/cloud dust puffs (alpha)
  - `StylizedSmoke` (`16867354344`) — 4×4 stylized soft-cartoon puffs (alpha)
  - `Streaks` (`16867530947`) — **correction:** actually a **4×4 flipbook** of rising vertical liquid wisps (set `FlipbookLayout = Grid4x4`, `OneShot`), NOT a single image!
  - `ImpactShards` (`16892268625`) — crisp radial burst star (alpha)
  - `ImpactRing` (`115257157082446`) — 4×4 animated expanding ring (alpha)
  - `DiamondSpark` (`16879828729`) & `ShardSpark` (`16879808635`) — sharp `VelocityParallel` droplets/sparks (alpha)
  - `Dot` (`16878181512`), `WindSwirl` (`7216847656`), `BeamFlow` (`12781828706`), `SoftDisc` (`1084982817`)
  - **Always verify visually in slow-mo (`TimeScale = 0.12`) AND check console output:** any 401 texture silently falls back to Roblox's blurry default white blob.
