STUDIED 2026-12-10
# VFX in a skeletal 2D animation tool: sequences on meshes, reuse and layering (a game animator)
14:04 long, 60 fps. Tool screen recordings of game effects (crystal, energy trails, fire, lightning, ground breaks).

## What the frames show (every ~26 s)
- **0:00–0:50:** a gallery of game characters and effects; a blue crystal shard.
- **1:20–3:00:**
  - **sequences flowing in perspective over surfaces**: a cyan energy trail image sequence on a **linked mesh deformed into a curve**;
  - copies follow the same deformation by copying transforms;
  - meshes are bound to bones so the bones bend the trail.
- **3:00–4:20:** effects attached to bones on hands or antennae, so they follow dynamic motion and keep animating.
- **4:30–6:00:**
  - an orange **tornado** effect: the sequence on bones, the parent scaled, the children rotated in local space;
  - **copies offset by one frame, with different colours and decreasing alpha**, which gives depth.
- **6:00–7:30:** ground-break impacts: **two images combined to fake multiple debris blocks**, vs bones animating separate chunks.
- **7:30–9:00:**
  - lightning: **a self-drawn main bolt plus a secondary effect** for power;
  - an **impact sprite reused across projects**;
  - **duplicated bolts offset in time** to play overlapping.
- **9:00–11:00:**
  - a cyan ice or water spike shooting up;
  - a yellow beam with a crescent;
  - a magenta orb.
- **11:30–14:00:** sprite sheet sources (a web store of VFX packs), black sequence frames, export settings.

## Technique (my words)
1. **Put image sequences on deformable meshes or bones** so one effect can bend along any path, follow a limb, or sit in perspective on the ground.
2. **Layer copies offset by 1 frame, with varied colour and fading alpha.** Cheap depth and richness.
3. **Fake complexity:** two images combined can read as many debris pieces.
4. **Reuse modular effects** (impact, bolt, flash) across projects. Keep separate the elements you'll reuse; bake together the ones used only once.
5. **Don't be afraid to draw** your own effect frames, even with basic skills.

## What I take (Roblox)
- **The Beam with a flipbook-like texture** is the Roblox analogue of "a sequence on a mesh following a curve".
- **Duplicate emitters with a 1-frame offset, a varied colour and lower transparency** for depth.
- Build a reusable library: impact flash, bolt, ring, dust.
