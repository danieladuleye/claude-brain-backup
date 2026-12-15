# Forensic Reverse-Engineering Study: `Car1` (594 Faces, Single-Atlas Roblox Coupe)

- **Source:** `D:\Assets\04 Asset Library\Cars Reverse Engineer\cars reverse engineer.obj` (group `Car1`)
- **Texture:** `D:\Assets\04 Asset Library\Cars Reverse Engineer\Car1_diff.png` (`256x256` 4-quadrant projection atlas)
- **Stats:** `663 vertices`, `594 faces`, `1 material (Car1Mtl)`, `1 mesh object`
- **Raw Roblox Stud Dimensions:** `Width = 9.41 studs`, `Length = 20.05 studs`, `Height = 6.57 studs` (`~2.63m x 5.61m x 1.84m` at `0.28m/stud`)

## Key Pro Game-Dev Lessons Extracted
1. **4-Quadrant Projection Atlas (`256x256`):**
   - **Left column:** Full side elevation (door seam, handle, keyhole, black side molding, lower sill gradient, wheel-well shadow).
   - **Center column:** Full rear elevation (red/white taillights, license plate `RCR-113`, two-tone rear bumper).
   - **Top-right quadrant:** Single circular BBS-style multi-spoke wheel + tire mapped directly onto simple 12-sided flat-capped wheel cylinders (zero spoke geometry overhead!).
   - **Bottom-right quadrant:** Mirrored half front elevation (slatted grille + emblem, multi-lens headlights, amber bumper turn signal).
   - **Flat solid-color regions:** Pure black glass windows, silver-grey roof & hood.
2. **Ultra-Clean 594-Face Silhouette:**
   - Every polygon serves the **macro silhouette** (sloped hood, crisp greenhouse with thick C-pillar + triangular quarter window, flat trunk deck, slight front/rear bumper lip, tiny extruded side mirrors).
   - Zero wasted polygons on recessed door handles, 3D lug nuts, or 3D grille bars — all micro-detail lives in the single `Car1_diff.png` atlas, making it ideal for **high-FPS Roblox traffic / Simulator / City games** (can spawn 50+ cars with almost zero draw-call or triangle cost!).
3. **Inspection Renders:**
   - `C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\car_reverse_engineer\car1_study\car1_forensic_4views.png`
