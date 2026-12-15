# car_18 traced 1:1 and taken apart (2026-12-15)

This is a study only. The trace is never shipped or exported, and nothing from it (mesh, texture, badge) goes into our cars.

![original vs trace](original_vs_trace.png)

**Trace:** 57 parts, each rebuilt as its own object (`../trace_parts.py`). Every part keeps its exact outline and creases as fixed edges. It is filled by a constrained Delaunay triangulation laid on the reference, and any triangle that sags more than 0.01 studs off the reference is refined.
- 15,258 tris against the original's 14,384
- average distance from the original's surface to ours: 0.0005 studs
- every view matches, including the door gaps, grille, light clusters and tyre tread
- known flaw: one hidden spot on the right door card is 0.23 off. It sits inside the door and can't be seen.

![teardown](teardown.png)

## How a lot car is really built (measured with `../construction.py` → `construction.json`)

| Thing | How car_18 does it | Number |
|---|---|---|
| Body | **separate single-sided sheets**, one per colour role. `Roofhood` is a single sheet covering roof, hood, fenders and quarters, with the window openings as holes. | 704 tris |
| Doors | **each door is its own sheet** (`Lfdoor` …) with one outline loop and no lip, almost flat (flatness 0.92) | 128 front / 104 rear tris |
| Door gaps | **real gaps**: the door outline stops 0.033–0.036 studs short of the neighbouring panel, with nothing in between. What you see through the gap is the dark door card behind. | median 0.035 |
| Door thickness | a separate **door card** (`Lfdoorint`) 0.25 behind the skin, with lips 0.27 deep wrapping out to the skin edge. That makes the door look thick when it opens or when you look into the gap. | 327 tris |
| Door glass | separate per door, so it moves with the door. Windshield and backlight are one `Glass` sheet. | 43 / 100 tris |
| Fixed seams (body to bumper) | touching (0.001), with no gap. Only opening panels get gaps. | |
| Bumpers | separate sheets that wrap under the car with lips about 0.33 deep | 536 / 730 tris |
| Lights | clusters of many small **separate pieces** sitting in the recess (`Lightwhite` has 24 islands), not a flat coloured shape | 722 tris |
| Grille | a framed sheet with real openings, plus a silver trim piece | 130 + 88 |
| Wheels | tyre (tread is an overlay texture) + flat face disc with a lip + **separate spoke piece** that carries the detail | 260 + 160 + 906 |
| Mirrors and handles | their own small pieces (mirror is 14 tris) | |
| Left and right | the right side is an exact mirror of the left | 0.0014 |
| Interior | one mesh: dash, seats, console | 1,528 |
| Chassis | hidden boxes and cylinders (torsion bars, mounts, steering rack) for the drive rig | 12–96 each |

## Why our Kestrel looked bad next to this (rejected by Daniel 2026-12-15)
1. **Lines drawn, not panels.** Kestrel was one boolean solid with black 0.05 grooves cut in. A lot car has separate sheets with a real 0.035 gap and a door card behind.
2. **Shape invented, not traced.** Kestrel's body came from guessed proportion tables, so it went lumpy and irregular. The lot body is one designed sheet whose creases sit exactly on the feature lines.
3. **Details as recesses.** Kestrel's lights, handles, mirrors and grille were cut holes or boxes. Lot details are their own small modelled pieces (24-piece headlight, framed grille, mirror on a stalk).
4. **Wheels.** Kestrel had a flat disc with painted-looking spokes and red brick calipers. The lot car has a separate 906-tri spoke piece over the face disc.
5. **Flat planks** (splitter, skirts, spoiler) bolted on instead of shaped bumper sheets with lips.

## Rules for the next car (from this)
- Model the **outer skin first, as one surface**. Then cut it along the panel lines into separate objects: body, hood, doors, trunk, bumpers. Pull each opening panel back by about 0.018 per side to get a 0.035 gap.
- Give every opening panel a **card behind it** (0.25 deep, with a lip to the skin) and its own glass.
- Lights, grille, mirrors, handles and spokes are **their own small pieces**, never recesses with a colour.
- Mirror the left half to get the right.
- Budget is about 14k tris: body sheet about 700, doors 100–130 each, bumpers 500–700, light clusters about 700, each wheel about 1.3k, interior about 1.5k.

## AI 3D tools Daniel linked (checked 2026-12-15)
None of them output separate car parts: Modly (Hunyuan3D/TripoSG, local, MIT), the TRELLIS.2/Pixal3D ComfyUI flow, the NVIDIA blueprint and Meshy all return **one mesh**. The only part-aware generator found is PartCrafter (wgsxm/PartCrafter, not yet checked). Use them for a blockout or silhouette reference at most; panels still have to be modelled.
