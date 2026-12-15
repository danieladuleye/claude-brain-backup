# Study Notes: How I Create This Anime Style House In BLENDER (`LOi4IBagelQ`)

- **Video URL:** https://www.youtube.com/watch?v=LOi4IBagelQ
- **Duration:** 4m 51s (489k+ views)
- **Style Focus:** Stylized Anime Japanese Streetfront / Corner Shop Architecture (Cycles/EEVEE lookdev, layered detail, crevice AO shading)

## Step-by-Step Construction Workflow

1. **Reference & Human-Scale Anchoring**
   - Gather concept art / street reference first to lock in proportions, color blocking, and prop density.
   - Keep the default cube / drop in a human scale reference (~1.7–1.8m) so doorway heights (~2.1–2.3m), floor heights (~3.0–3.3m), and awning clearances read naturally.
   - **Lock the hero camera early** (street-level perspective) and model/judge silhouette and proportion directly through the camera frame.

2. **Primary Massing & Floor Separation**
   - Block out the main multi-story building volume with clear horizontal floor-divider slabs/cornices between stories.
   - Duplicate top faces and extrude/scale to establish roof eaves and overhang structure; use a **Mirror modifier** where symmetrical to save modeling time.

3. **Modular Secondary Architecture (Solidify + Array + Bevel)**
   - Model a single repeating unit (e.g., roof tile ridge, awning slat, corrugated shutter rib) and stack **Solidify** + **Array** modifiers for crisp geometric rhythm.
   - Model custom recessed doors, window frames, shutters, and storefront bays rather than flat textured planes.
   - **Critical rule:** Add a **Bevel modifier** (small width, 1–2 segments) to all architectural edges, doors, and window frames — razor-sharp 90° edges look CG/fake and fail to catch sunlit anime rim highlights.

4. **Hero Street Props & Silhouette Storytelling**
   - Break up flat walls with protruding props: utility poles, hanging vertical signboards, wall-mounted AC condenser units, wooden shop benches, awnings, and **draped overhead cables** (sagging catenary curves).
   - Ground the building on a beveled sidewalk curb / street plane so shadows anchor the base.

5. **Anime Daylight Lighting Setup**
   - Use Blender's **Sky Texture** (Nishita) in World Properties rather than a flat grey background.
   - Lower **Color Management Exposure** and adjust contrast so sunlit cream/warm walls don't blow out while shadows stay cool and readable.
   - Rotate the **Sun Elevation & Azimuth** until strong diagonal architectural shadows carve across the facade and street.

6. **Stylized Materials & Anime Crevice AO**
   - Unwrap modular walls with **Cube Projection** or **Smart UV Project** for consistent texel scale.
   - **Key Anime Shader Trick:** Add an **Ambient Occlusion** node -> **ColorRamp** (tighten contrast) -> multiply/mix into the Principled BSDF Base Color (or Mix Shader). This darkens every balcony underside, window recess, pilaster corner, and AC bracket crease — giving that crisp hand-painted anime background look!
   - Layer subtle stucco/plaster normal/bump relief (moderate strength so it doesn't look noisy or photoreal-grungy) and optional light atmospheric depth.

## Takeaways Applied to Our Corner Ramen Shop Build
- Early street-level wide-angle camera (~28–30mm) matching the heroic upward perspective of `media_1797276864762_7acc1c22.jpg`.
- True geometric depth on every window recess, pilaster, cantilevered balcony, corrugated shutter, and AC unit — with subtle bevels on structural edges.
- Baked **Ambient Occlusion -> ColorRamp -> Multiply** in all plaster, concrete, and wood shaders so corners, balconies, and recesses pop with anime clarity.
- Crisp Nishita/Sun daylight lighting with warm sunlit cream walls and cool teal/slate shadows.
