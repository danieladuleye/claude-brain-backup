# Study Notes: Medieval Houses Modular Kit (`qD0x2tAn86c`) + ArtStation/Sketchfab Modular Kit Breakdown

- **Creator:** Vertex Horizons (`qD0x2tAn86c`, 8m 26s) + ArtStation / Sketchfab Modular Game Kit Reference
- **Video URL:** https://www.youtube.com/watch?v=qD0x2tAn86c
- **Style Focus:** Grid-Snapped Stylized Medieval Modular Building Kit (2.0m x 2.0m / 1.0m Snap Grid, Interchangeable Wall/Window/Door/Corner/Roof Modules + Assembled Showcase)

## Step-by-Step Construction Workflow

1. **Strict Grid-Snap Architecture (`2.0 m` Base Module)**
   - Every wall, window bay, doorway, corner pillar, floor deck, and roof module is built to exact `2.0 m` width (`X`), `2.0 m` height (`Z`), and `0.24 m` wall thickness (`Y`) with bottom-corner/bottom-center pivots so pieces snap cleanly with zero gaps or z-fighting.
   - Use shared **Trim Sheet / Packed Atlas Textures** (timber framing, stone base, warm plaster, terracotta roof tiles, striped fabric awning, glowing window glass) across all modules for minimal draw calls.

2. **Core Modular Kit Pieces (Lineup Breakdown)**
   - **Ground Stone Wall (`Wall_Stone_2m`):** Heavy beveled masonry wall with timber top plate.
   - **Plain Timber-Framed Wall (`Wall_Plaster_2m`):** Cream plaster panel framed by corner posts, sill/header beams, and diagonal brace.
   - **Window Wall (`Wall_Window_2m`):** Pierced frame with glowing paned window, cross mullions, and wooden shutters/awning.
   - **Doorway Wall (`Wall_Door_2m`):** Pierced doorway with recessed planked door, iron handle, and timber architrave.
   - **Corner Pillar (`Pillar_Corner`):** Heavy chamfered timber post (`0.26 m x 0.26 m`) that cleanly caps 90° wall intersections.
   - **Pitched Roof & Dormer Modules (`Roof_Straight_2m`, `Roof_Dormer_2m`, `Roof_Gable_2m`):** Overhanging shingled roof segments that tile seamlessly along X, including a gabled dormer window module.
   - **Porch & Stair Modules (`Deck_2m`, `Stairs_2m`, `Railing_2m`):** Planked walkway, steps, and balustrade.

3. **Portfolio Showcase Presentation (Dual View)**
   - Following ArtStation/Sketchfab best practices:
     1. **Foreground Left/Center:** An **Assembled 2-Story Medieval Corner Tavern/House** built *exclusively* by instancing/snapping the exact modular pieces on the `2.0 m` grid!
     2. **Foreground Right:** A clean **Kit Breakdown Lineup** displaying each individual module side-by-side on the ground grid so every snap piece can be inspected independently.
