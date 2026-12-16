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
