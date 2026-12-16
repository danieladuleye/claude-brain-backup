---
tags: [pro-tips, vfx, realtime-vfx, roblox-vfx]
status: findings
date: 2026-12-15
---
# Real-time VFX: pro workflow (Riot, Battlefield, Spellsouls veterans + Roblox docs)

Sources:
- [80.lv VFX staples: shape, colour, motion](https://80.lv/articles/vfx-staples-shape-color-and-motion/) (Stefan Jevremović)
- [80.lv real-time VFX production tips](https://80.lv/articles/real-time-vfx-production-tips/) (Andreas Glad, Battlefield)
- [80.lv animation and colours](https://80.lv/articles/vfx-production-tips-animation-and-colors)
- [Riot ArtEdu VFX](https://www.riotgames.com/en/artedu/visual-effects)
- [Roblox particle emitters](https://create.roblox.com/docs/building-and-visuals/lighting-and-effects/particle-emitters)
- Daniel's tip: `vfx/TIPS.md` (layered textures)

## Structure of every effect
- **Three phases:**
  - **Anticipation:** fade-in or charge. Tunable from 0.5 to 2 s on spells; keep it tiny on player attacks.
  - **Climax:** the most elements, the highest contrast and saturation.
  - **Dissipation:** low contrast, low opacity, **kept short**.
- **Three levers: shape, colour, motion.** Know which one carries each effect.
- **Audit each element.** How important is it? How much attention should it pull? When does it appear and disappear? How does it blend? Does it only add noise? Cut the noise.
- **Gameplay first.** The effect must show state, area and timing accurately. Clarity beats spectacle in fast games. Every effect should read as belonging to its source while the whole game stays one style.
- Design for the game's real camera, and make sure the effect reads from every angle players can see it from.

## Workflow
1. Talk to design first and confirm the priority.
2. **Sketch it on paper:** elements, colours, timing.
3. **Block it in game fast** with rough timing, so design can test it early.
4. Iterate, and polish only once it works in game.
- Split a spell into about 3 parts (start, loop, end) driven by trigger events, so its duration can change without rebuilding it.
- Time it to the character animation's key poses, reusing textures and meshes. A good effect can be done in hours.
- Build reusable setups: master materials, a texture library and an emitter preset library.

## Colour
- Take palettes from **photo reference** of the real element (ice, fire).
- Colour carries meaning: blue is cold, red is fire or blood, yellow is health or nature, purple is arcane, green is poison.
- Contrasting colours make effects read cleaner.
- A hot core runs toward white, shifting hue outward, with dark-edged smoke for contrast.

## Textures and shaders (matches the "layered textures" tip)
- **One greyscale texture with a job per channel**: R for colour or shape, G for emission, B for alpha. Greyscale can be tinted anywhere.
  - Roblox: greyscale plus a `Color` ColorSequence. For greyscale textures with no alpha, set `LightEmission = 1` to hide the dark areas.
- **Fake particles with scrolling textures on meshes.** Use particle systems only when needed. Roblox: Beams with `TextureSpeed`, a scrolling Decal or Texture on a MeshPart.
- **Fake motion with a flow map or UV distortion** on a single frame instead of many frames.
- **Pre-render simulations** such as smoke into **flipbooks**.
  - Roblox flipbooks must be square power-of-two sizes (8–1024 px). Set `FlipbookLayout`, `FlipbookMode` and `FlipbookFramerate`.
- Keep flipbooks small: only as many frames as the duration needs. Check whether a lower resolution loses anything, and drop to it if not.

## Grounding and game feel
- **Judge the effect in the full scene** with real lighting and camera, never on black.
- Add **camera shake, a ground decal, debris and a light flash** at impact. **Limit shake by distance and frequency.** One shipped bug shook the screen for every distant explosion.
- Zoom contrast (in, then out) adds punch to explosions.

## Performance
- Budget per effect: rare, big moves can cost more; spammable or long-lasting ones must be cheap.
- **Overdraw** is the main killer: keep transparent layers few and small on screen.
- About **2 ms** total frame budget for effects. Bake or fake the rest.
- Roblox: cap `Rate`, short `Lifetime`, and use `ParticleEmitter:Emit(n)` bursts rather than constant emitters. Disable effects at distance.

## Roblox tool map
| Need | Roblox object |
|---|---|
| Bursts, smoke, sparks | ParticleEmitter (+ flipbook) |
| Static ray or laser between 2 points | Beam (Attachment0/1, `CurveSize` for arcs, `Segments`) |
| Moving streak (sword swing) | Trail |
| Glow | PointLight/SpotLight flash, Highlight, `LightEmission` |
| Shockwave or slash shapes | MeshPart with a scrolling texture, tweened size and transparency |

## Automatic checks
- Lifetime of each phase (anticipation, climax, dissipation) against targets.
- Alpha of the last frame ≈ 0 for one-shots; first and last frames match for loops.
- Particle count × size on screen as an overdraw proxy.
- Screenshot in scene at game camera distance, scored by the critic rubric (readability, source identity, noise).
