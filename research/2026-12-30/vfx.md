# Real-time VFX (2026-12-30)

## Principles (engine-agnostic)
- Read in three beats: anticipation (charge) -> impact (bright, big, short) -> dissipation (slow fade, smoke, embers).
- Shape language: sharp = danger/energy, round = magic/friendly. Value contrast > color; a white-hot core with saturated edge.
- Timing: impact flash 1-3 frames; main burst 0.1-0.3 s; linger 0.5-2 s. Ease-out scale (fast start, slow end).
- Layer: core flash + shockwave ring + sparks + smoke + ground decal + light + camera shake + SFX.
- Budget: few big textured particles beat many tiny ones; overdraw is the cost on mobile.

## Roblox toolkit
- ParticleEmitter: Rate for continuous, :Emit(n) for bursts (set Rate 0). Use Size/Transparency NumberSequences (pop in, fade out), Squash for stretch, Drag, Acceleration, SpreadAngle, LockedToPart, LightEmission (1 = additive glow), ZOffset to fight clipping.
- Flipbooks: FlipbookLayout Grid2x2/4x4/8x8/Custom, FlipbookMode Loop/OneShot/PingPong/Random, FlipbookFramerate max 30. Sheet 1024² 8x8 = 64 frames.
- Beam: two Attachments, CurveSize0/1 for arcs, TextureSpeed for flow, Segments up for curves; great for lasers, slashes, lightning.
- Trail: Attachment0/1 on weapon edge; Lifetime 0.1-0.3 for swings; WidthScale tapering.
- Extras: Highlight, PointLight flash (tween brightness), Attachment-driven meshes with tweened size/transparency for shockwaves, Neon material, Bloom.
- Sync with animation via KeyframeMarkers; pool and reuse emitters; cap ~ hundreds of active particles on mobile.

## Shader-style tricks (where shaders unavailable)
- Scrolling textures on Beams/Decals (TextureSpeed / tween OffsetStudsU) for flow.
- Fake dissolve: flipbook of an erosion mask.
- Fresnel/rim: Highlight or slightly larger inverted mesh.
- Unity/Unreal: erosion/alpha-threshold over lifetime, UV distortion with noise, vertex color driving parameters, soft particles (depth fade), flowmaps.

## Links
- https://create.roblox.com/docs/building-and-visuals/lighting-and-effects/particle-emitters - official ParticleEmitter + flipbook reference.
- https://create.roblox.com/docs/tutorials/curriculums/artist - Roblox "Intro to VFX art" curriculum (laser, explosion).
- https://create.roblox.com/docs/en-us/tutorials/use-case-tutorials/vfx/use-particles-for-explosions - burst explosion tutorial.
- https://create.roblox.com/docs/tutorials/core/building/create-basic-visual-effects - beams/particles basics.
- https://www.realtimevfx.com/ - RealtimeVFX community, breakdowns and sketch challenges.
- https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@latest - Unity VFX Graph docs.
- https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-visual-effects-in-niagara-for-unreal-engine - Unreal Niagara docs.
- https://www.packtpub.com/product/the-ultimate-roblox-game-building-cookbook/9781805121596 - cookbook with flipbook explosion recipe.
