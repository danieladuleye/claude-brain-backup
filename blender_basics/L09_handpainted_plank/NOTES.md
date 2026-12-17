# L09: Grant Abbitt, hand-painted wood plank (lIe5noBp2kU)
`build_plank.py` follows his steps:
- **Model:** scale (1, 3.877, 0.355), 2 loop cuts, loop rotated 3°, loop scaled 1.08, end scaled 1.15.
- **UVs:** his seams (one bottom long edge plus both end faces), apply scale, angle-based unwrap, pack.
- **Material:** a 2048² texture slot into Image Texture → Principled.
- **Painting by code, in his order:**
  1. fill #665521 (warmed to #7d6326 after comparing)
  2. 4 near-colour base bands
  3. #2e1600 tapered grain lines that flow around eye-shaped knots
  4. a lighter line beside every dark line
  5. a Screen pass on edges and corners
  6. a Multiply pass on the underside, ends and lower sides
  7. an 8 px seam bleed
- Pixels are painted from each one's 3D surface point (raster UV triangles → barycentric position), so strokes run continuously across seams with no hand alignment.

**Rounds:**
1. **Bullseye knots, barcode grain, green and flat.** Fix: eye knots with grain deflected around them, noise-spaced lines, warmer palette.
2. **Shade Smooth on a box smeared dark gradients; too dark.** Fix: smooth by angle at 40°, brighter base, stronger key light.
3. Reads as his plank.

**Still off:** his top has a stronger diagonal light-to-dark gradient and more saturated yellow-olive. A faint line runs across the middle of the top, not yet diagnosed (probably the 1.08 loop-scale facet). His grooves sit at the end, not along the whole length.

**Grade: B-.**

**Lessons:**
- **"Hand-painted" means the lighting is painted into the colour.** The value structure is: base → dark lines → a highlight beside every dark → Screen edges → Multiply undersides.
- **Painting from 3D position makes seams free.**
- **Never plain Shade Smooth on hard-edged props.** Use smooth by angle.
