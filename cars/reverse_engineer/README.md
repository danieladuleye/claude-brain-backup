# Reverse engineering the Studio-imported cars (started 2026-12-15)

**Source:** Daniel's Studio export `D:\Assets\04 Asset Library\Cars Reverse Engineer\cars reverse engineer.obj`. It holds 2205 Studio parts and 1.74 M faces. Antigravity imported it whole into `car_1to1.blend` as one object.

**Split:**
- `split_obj.py` clusters the parts by bounding-box contact into 23 cars, written as `split\car_00..22.obj`. Each file is recentred, with the ground at y = 0, in studs.
- `render_cars.py` renders 4 views per car. The export points colour-only materials at one shared texture, so the script drops any image used by more than 2 materials and keeps the Kd colour.
- `car_stats.py` writes `construction.json`: parts, triangles by kind, and the biggest parts.

**Rule:** we study construction only (proportions, part split, triangle budgets, how wheels, glass and lights are made). Their meshes, textures, badges and brand names never go into anything we ship.

| car | what it is | parts | tris |
|---|---|---|---|
| 00 | mid-engine hypercar with a big rear wing | 150 | 287k |
| 01 | F1 car (white/red livery) | 161 | 251k |
| 02 | F1 car (navy/red livery) | 98 | 200k |
| 03 | hot hatch with a modelled engine bay | 577 | 132k |
| 04 | F1 car (orange) | 77 | 121k |
| 05 | sports coupe | 52 | 105k |
| 06 | GT coupe | 50 | 102k |
| 07 | 90s hatchback | 187 | 74k |
| 08 | sport sedan / hatch | 161 | 67k |
| 09 | GT-R type coupe | 45 | 66k |
| 10 | S15 type drift coupe (BBS-style wheels) | 164 | 63k |
| 11 | S13 type drift coupe with interior | 43 | 50k |
| 12 | R34 type coupe, carbon hood, big wing | 94 | 47k |
| 13 | 4-door sedan | 41 | 39k |
| 14 | angular V12 hypercar | 52 | 36k |
| 15 | wedge supercar | 30 | 26k |
| 16 | desert buggy, tube frame, spare wheel | 30 | 22k |
| 17 | coupe | 96 | 15k |
| 18 | sedan | 57 | 15k |
| 19 | old weathered sedan, textured | 3 | 12k |
| 20 | police cruiser, black and white, textured | 5 | 5.2k |
| 21 | sports coupe (glass shell) | 25 | 5k |
| 22 | low-poly sedan `Car1`, textured | 1 | 594 |

## Findings (2026-12-15)

**Short version.** None of these cars rely on clever topology. Every mesh is all triangles (quad fraction 0.0 on every part measured). They read as cars for five reasons:
1. Correct proportions (table below).
2. A part split by **colour role**: one mesh per paint panel group, one per trim colour, one per light colour, glass per window.
3. Near-black see-through glass.
4. Dark tyres filling the arches.
5. Low-poly panels that are still the right shape.

### Evidence

| claim | label | evidence |
|---|---|---|
| All meshes are triangles, with no quads | seen | `topology.json`: quadfrac 0.0 on all parts of cars 12, 18, 20, 21, 22 |
| Bodies are low-poly. car_18 paint is about 2.4k tris (roof+hood 704, bumpers 1266, 4 doors 464) | seen | `part_lists.txt` |
| Parts are split by colour role: `Trimblack`, `Trimgrey`, `Trimsilver`, `Lightwhite`, `Lightred`, `Lightdark`, `Glass`, per-door `*doorglass` | seen | `part_lists.txt` (car_18) |
| Doors are separate panels with a door interior behind them. The gaps you see are real gaps between meshes, not grooves | seen | car_18 `Lfdoor`/`Lfdoorint` |
| Glass is near-black with opacity 0.4 (`d 0.4`) | seen | MTL `Windshieldfl1Mtl` Kd 0.0026, d 0.4 |
| Wheels are one mesh per wheel: tyre 192–260 tris plus a rim. Higher-detail cars (BBS / CR-Kai) spend about 1.3k tris on a rim | seen | `topology.json` car_21 and car_12 |
| Low-end cars are a single textured mesh (car_22 `Car1`, 594 tris; car_20 police, 5 parts, 5.2k tris, all detail in the texture) | seen | `construction.json` |
| Many are ports of real cars and game rips (brand badges, liveries, "BrideLowMax" seats) | inferred | part names and badges in the renders. We study them, never reuse them |

### Proportions (road cars; `proportions.json`, `props2.py`)

| measure | typical | note |
|---|---|---|
| wheel diameter / length | 0.14–0.16 | |
| wheel diameter / height | 0.47–0.60 | larger than real-car feel, a toy-ish stance |
| wheelbase / length | 0.55–0.62 | |
| overhangs / length | 0.19–0.25 front, 0.19–0.21 rear | |
| height / length | 0.25–0.31 (sedans 0.29–0.35) | |
| beltline (glass starts) / height | about 0.80–0.85 | thin greenhouse |
| tyre width / diameter | 0.36–0.56 | |

### Tools
- `split_obj.py`: Studio OBJ export to one OBJ per car.
- `render_cars.py`: 4 views per car. Fixes the shared-texture stripes by using Kd.
- `car_stats.py`: triangles grouped by part kind.
- `props2.py`: proportions table.
- `wire.py`: per-part islands, open edges and wireframe renders.
- `trace_car.py`: study-only section trace. It ray-casts rings into a quad mesh and colours zones from the hit face. The side silhouette matches. Weak points: nose and tail (rays graze the surface) and colour zones (they come out stair-stepped; `snap` makes it worse). **Not a modelling route.** It is only for reading sections.

### What this changes in how we build
- Build the body **as panels by colour role**, not as one blob with painted zones:
  - a hood+roof+quarters paint shell
  - bumpers as separate pieces
  - doors as separate panels, a small real gap apart, with a dark door interior behind them so the gap reads
  - glass as separate near-black pieces set slightly inside the window openings
  - trim and lights as one mesh per colour
- Keep the body low-poly and faceted, at about 2–3k tris of paint. Our subsurf-and-crease 'Cuda was 8k tris and still looked lumpy. Shape matters, polygon count doesn't.
- Hit the proportion bands above before any detail.
