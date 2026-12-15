# 'Cuda v2: a joined body over the real blueprint (work in progress, 2026-12-15)

Daniel rejected v1 because its parts were separate floating panels.

## What v2 does
- Uses the real blueprint from the video, `ref/blueprint_side_front_rear.png` (the-blueprints.com). I measured it on metric grids (`ref/*_grid.png`).
- The body is ONE mesh made of 28 station rings × 14 columns, mirrored on X:
  - The greenhouse is the same columns lifted, as in the tutorial.
  - The arches are holes cut in the skin, with tubs at x 0.60.
  - The end caps are grid-filled and inset, giving the grille and tail recesses.
  - The bumpers are extruded from the body.
  - The windows are inset into the body.
  - Door, hood and trunk shut lines are bevelled grooves.
- It has 0 open edges and 0 non-manifold edges.
- Feature edges are creased and a Subsurf modifier is applied.
- Four agents tore the video down frame by frame. Three more built the parts in `parts/` (wheels, grille + headlights, tail lights), all mounted against exact surfaces.

## Still wrong compared with the tutorial's final
Comparison render: `compare.png` on D:.
- The overall look still reads as a slab.
- The studio lighting needs work.

Daniel said it is still trash. He then pivoted to reverse-engineering the Studio-imported car models.
