---
tags: [roblox, vfx, fire, particles, simulation, field-tested]
---

# Fire That Looks and Spreads Right

Found 2026-11-14 on the Ruin Christmas weapon place, after two rejected fire looks: flat cel-shaded flames, and Codex's single sticker sprite per burn point. Checked on real Studio screenshots in Edit mode. Not yet playtested, and not checked on a phone.

**Reference:** Roblox "Put Out the Fire" (walkthrough frames from HorrorJackStar's 4K video, studied 2026-11-14).
- A part that catches burns over its whole surface: walls become sheets of flame, a porch post burns along its full height, a roof is carpeted in flames.
- Burnt areas go dark.
- Fire creeps along edges into whatever they touch.

## Look

- **One particle is one flame tongue with a life.** A 4x4 flipbook played OneShot over the particle's lifetime: born round at the base, stretches up, the tip tears off and rises, then it thins out. Bake the colour into the texture: white-hot core, then yellow, orange, and a red rim. The emitter `Color` is near-white. A spatial gradient inside each sprite is what reads as fire; tinting a grey sprite over its lifetime doesn't.
- **Light it from within.** Flames at `LightEmission` 0.65 to 0.85, `LightInfluence` 0 and `Brightness` 1.7 to 2.1. Add a soft additive glow sprite at the base (`LightEmission` 1), embers with `Brightness` 3, and a thin grey smoke flipbook with `LightInfluence` 0.8 at about 0.6 transparency.
- **Upright flames:** `FacingCameraWorldUp`, rotation ±14 degrees, gentle upward acceleration, drag about 1.2.
- **Floors slice billboards.** A flame sprite whose centre is at floor level loses its bottom half to a hard horizontal line. Push it toward the camera with `ZOffset` (about 0.55 x size).
- **Whole-part burning:** put the emitters in the BasePart itself, with `Shape` Box, `ShapeStyle` **Volume**, `ShapePartial` 0.15 and `ShapeInOut` Outward. **Box + Surface only emits from the one face `EmissionDirection` points out of** (verified: a post burned only at its tip). Volume with a thin shell covers every face and the full length. Scale `Rate` by surface area times burn intensity, with a min and a max.
- **Generating the textures:** numpy is enough. Use fbm value noise for a sideways warp, a teardrop profile, ridged turbulence eating the edges, and a tear band (with a wavy cut line) that opens partway through the life. The script is `Presents Game\fire_v3.py`.

## Spread

- **Model it per part, not per point:**
  - States: Idle, then Burning, then Burnt. Intensity grows over about 3 seconds, holds, and dies as the fuel runs out.
  - Fuel scales with size (`7 + volume^(1/3) * 2.2` seconds).
  - The part chars toward dark as its fuel burns.
- **Heat transfer from a burning part to its neighbours:**
  - Use the box gap, not the centre distance, so a long plank catches by its end.
  - Up to 4 studs past the part's surface.
  - x1.9 to anything above (fire climbs), a third to anything below, x1.8 when touching.
  - A ray must reach the neighbour without hitting a solid, non-flammable part, so no fire through walls.
- **Cooling makes it finite.** A warm part loses 0.3 heat a second, so weak heat at range never ignites anything. Only close, above or touching parts catch. Measured on a crate row: the touching and stacked crates caught within about 3 seconds, the one across a 1.5-stud gap after about 3, and the one behind a wall never caught.
- **Dispose of every burning thing through one function.** It decrements the light budget, disables the emitters, keeps the smoke going a moment longer, then destroys them. The old point system leaked the light count whenever a burning part was destroyed elsewhere.
- **`RunService.Heartbeat` fires in Edit mode** (61 a second, measured). Require a parented clone of the module in the plugin VM, call `Start()` and `Heat()`, and screenshot the spread with no playtest.

Related: [[First-Person Melee Viewmodel Poses]]
