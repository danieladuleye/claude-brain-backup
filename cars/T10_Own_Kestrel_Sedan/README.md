# T10 Kestrel: our own drivable sedan with an interior (2026-12-15)

> **REJECTED by Daniel (2026-12-15), not used.** The panel gaps were drawn as black grooves on one boolean solid instead of being real separate panels, and the body shape came out irregular. See `../reverse_engineer/trace_car18/README.md` for how the lot cars are really built.

This is the first car built from the Studio-lot reverse engineering (`cars/reverse_engineer/`). It is our own design: no lot meshes, textures, badges or names are reused. It is one joined body split by colour role, as the lot cars are, with a full interior and parts that are ready to drive.

![vs lot](renders/kestrel_vs_lot.png)

## How it's built (`build_kestrel.py`, headless Blender 5.3)
1. **Body:** a lower body lofted from proportion curves (side profile, plan width, crown), unioned with a lofted fastback greenhouse.
2. **One EXACT boolean difference** with a collection of cutters, each carrying the material its cut faces should get:
   - wheel arches: black liners
   - cabin hollow, 0.3 inside the skin, plus a footwell: interior grey
   - four side windows, the windshield and the backlight: black reveals
   - head, tail and indicator light recesses
   - grille, intakes, diffuser, plate recess
   - 0.05-wide groove cutters for the panel gaps (doors, sill, bumpers, hood, cowl, trunk): black, so the gaps are real gaps
3. **Glass and lenses:** each cutter volume intersected with the outer surface inset by 0.06 and minus the surface inset by 0.12, so they sit just inside their openings.
4. **Separate by material** into Body_Paint, Body_TrimBlack and Body_InteriorShell, then add the trim parts: belt mouldings, B-pillar appliques, mirrors, handles, grille slats, splitter, skirts, spoiler, exhausts, plate.
5. **Wheels:** our own 5 twin-spoke design. Tyre and rim are separate, with the **origin at the hub**. Brake discs and calipers stay on the body.
6. **Interior** (left-hand drive):
   - dash with cluster hood, gauges, screen, centre stack
   - console, armrest, shifter, pedals
   - door armrests and stripes
   - two bolstered front seats with headrests on posts
   - rear bench with headrests
   - rear-view mirror
   - **SteeringWheel** as its own part with its origin at the hub (tilted column)
   - **DriverSeatMount** plate where the VehicleSeat goes

## Numbers (`report.json`)

| measure | Kestrel | lot band |
|---|---|---|
| wheel diameter / length | 0.144 | 0.14–0.16 |
| wheelbase / length | 0.575 | 0.55–0.62 |
| overhangs / length | 0.22 / 0.21 | 0.19–0.25 / 0.19–0.21 |
| height / length | 0.27 | 0.25–0.31 |
| tyre width / diameter | 0.43 | 0.36–0.56 |
| tris | 13.7k over 117 parts (paint shell about 2k) | lot road cars 15–100k |

Size is 18.9 × 8.2 × 5.0 studs. Cabin floor is at 0.95 and the roof inside is at about 4.85. The front cushion top is 1.64, which leaves headroom for a seated R15.

## QA (`qa5.json`, blender-asset-qa, game profile, on the export copy)
**pass: true.** No z-fighting, no floating parts, and the car rests at z = 0. Accepted warnings:
- n-gons on the flat boolean faces (the FBX export triangulates them)
- 100% UV overlap: intended, since every part samples one flat swatch of the palette
- a few hidden back-to-back faces behind the lenses and glass (a handful of tris)

Fixed along the way:
- missing windshield and side glass (the skin-solid boolean failed)
- glass coplanar with the window reveals
- twin spokes sharing a face
- belt moulding coplanar with the sill
- floating plate, skirts, pedals and headrests

## Roblox export (`export_kestrel.py` → `export/`)
- `Kestrel.fbx` uses the tested call from `roblox-blender-export`. The nose is turned to Blender -Y, which is Roblox front. Each object becomes one MeshPart.
- `T_Kestrel_Palette.png` holds 17 colour swatches, and each part's UVs sit inside its swatch.
- `meta.json` lists every part with its role, the Studio properties to set (glass Transparency 0.4, lights Neon, chrome and rims Metal), tris, and the pivots of the wheels and steering wheel.
- To make it drivable in Studio:
  - weld everything to Body_Paint except the four wheel pairs (weld tyre to rim, then hinge the rim) and the SteeringWheel (hinge it at its pivot)
  - put a VehicleSeat on DriverSeatMount

  **Not yet tested in Studio**, so the import scale and orientation still need a check there.

## Honest gaps against the lot's car_17
The silhouette, stance, glass and panel gaps now read like a lot car. Still behind:
- the body sides are smooth slabs with no character line or sculpted shoulders
- the interior is blocky: the seats are boxes, not shaped
- the headlights are simple shapes
- the doors don't open (each door would need to be its own panel with an interior card)

## Files
- `build_kestrel.py`: the build
- `render_kestrel.py`: the same light as the lot renders, plus roof-off, cabin and through-window shots
- `export_kestrel.py`: the Roblox export
- `renders/`: comparison sheet and views
