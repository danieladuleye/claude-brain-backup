---
tags: [building, parts, joints, trim, verified]
status: Verified in Studio 2026-12-04 (Rodeo barn booth). Geometry checks by script; visual checks by Edit-mode screenshots.
---

# Part trim and mitre joints

## Trim sits in one skin, at one width
Inset the core walls by a skin depth (0.25). Every trim member goes in that skin, so its outer face is flush with the corner boards. A corner is two boards, so both faces show the same width. Every trim member is one width (0.5 here). Mixed widths and trim proud of the corners were Daniel's corrections.

## Bends in a sloped band are mitred
For a band of width `w` following a profile (a gambrel or gable roof, or the fascia over it):
- Each segment is an exact rectangle from bend point to bend point, offset outward by `w/2`.
- Each bend gets two right-angle WedgeParts. Each has its right angle at `bend + n*w`, one leg of length `w` along `-n`, and one of length `w*tan(bend/2)` along the segment. Their outer tips coincide on the bisector (measured mismatch 0.0000 studs).
- Nothing overlaps and no faces share a plane. Stretching rectangles by `t*tan(bend/2)` instead leaves notches on the outer corner whenever the band is wider than `t`.

## Facts measured
- An unrotated WedgePart's tall side is its local +Z (top rises from -Z to +Z).
- Coplanar same-facing overlaps can be found by script: for each pair of box parts, compare face normals and plane offsets, then the projected overlap. Same-colour joins in one plane, such as a brace end tucked into a rail or an X crossing, render cleanly and can be left.
- Under Tackle Soccer Stars' lighting (cool tint, Saturation 1), a neutral charcoal roof reads as navy. A warm charcoal `74,66,62` reads as grey.

Related: [[Tackle Soccer Stars UI Study]]
