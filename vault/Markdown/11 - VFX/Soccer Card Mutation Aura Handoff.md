# Soccer Card Mutation Aura Handoff

**Status:** Project-specific research handoff. The current V8 aura is a rejected experiment, not approved production work.  
**Reviewed:** 2026-10-08  
**Source handoff:** `C:\Users\Eriol\OneDrive\Desktop\roblox_vfx_research_handoff.md`

## Visual target

Build one coherent, cartoony energy envelope around the complete pack silhouette. It must read from normal gameplay distance while preserving the front and back pack art. Coverage of all six faces is a geometry requirement, but it is not the art direction by itself.

Use two to four purposeful layers:

1. A quiet continuous envelope or perimeter flow that establishes the silhouette.
2. Sparse surface wisps or motes that follow the pack instead of becoming a cloud.
3. A low-frequency mutation-specific accent such as a gold glint, ice shard, crimson pulse, or controlled spectrum ripple.
4. Optional restrained glow; never cover the authored pack face.

## What failed

- Opaque SurfaceGui gradients hid the pack art.
- High-rate box-surface emitters technically covered six faces but looked like particle spam.
- Thick straight beams made a cage instead of energy.
- Large positive `Squash` produced tall streaks.
- Left/right attachment clusters did not read as an envelope.
- A successful asset upload did not prove that a texture or flipbook looked good in play.

## Implementation contract

- Normal packs have no aura.
- Gold reads warm amber with fine glints.
- Blizzard reads cyan/white and crystalline.
- Rainbow is one controlled travelling spectrum, not scattered colors.
- Blood Moon reads deep crimson with fewer, heavier wisps.
- Effects are client-only presentation and never edit `Tool.Grip`, welds, hold animations, pack art, rewards, or authoritative pack state.
- Conveyor, equipped, and placed packs share one renderer with context-aware orientation. Placed packs lie flat, so local axes must be derived from the part CFrame.
- Clean up on mutation change, purchase, opening, unequip, removal, and rejoin. Use distance LOD and the low-effects setting.

## Production workflow

Prototype one mutation on upright, held-like, and flat test packs before touching every live pack. Review front, back, side, and overhead screenshots at gameplay zoom. Expand to other mutations only after the first visual language works. Stress-test overlapping packs and confirm the base effect still reads if flipbook animation is disabled.

## Project paths

- `ServerStorage.GameAssets.PackTemplate`
- `ReplicatedStorage.CardShop.Assets.PackMutationAuraPresets`
- `StarterPlayer.StarterPlayerScripts.Cards.PackMutationAuraController`
- `ReplicatedStorage.CardShop.Configs.PackConfig`

## Original texture references already uploaded

- Chromatic wisp flipbook: `114865119901695`
- Prismatic arcs flipbook: `71657558396167`
- Perimeter flipbook: `87748639201026`
- Star glimmer: `132219342496565`
- Ice shard: `105166278163811`
- Energy-stream beam: `103668131899911`

These are references, not automatically approved final art.

## Primary references

- [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)
- [Particle emitters and flipbooks](https://create.roblox.com/docs/effects/particle-emitters)
- [Beams](https://create.roblox.com/docs/effects/beams)
- [Performance design](https://create.roblox.com/docs/performance-optimization/design)

Related: [[Readable VFX Recipe]]
