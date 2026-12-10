---
tags: [3d-modeling, blender, hard-surface, weapon, pistol, glock, research, bpy]
date: 2026-11-18
status: research-complete
related: "[[Props Set 01 - Weapons, Tools, Reef (lessons 2026-11-18)]]"
---

# Pistol Modelling Research (Glock 17 Gen5)

Why this note exists: the Props Set 01 Glock (`Assets\03 Blender and 3D\Props Set 01\build_pistol.py`) is extruded side-profile polygons with Bevel, WeightedNormal and boolean cuts. Daniel judged it "not fully perfect". This note collects how professional weapon artists build this pistol, and polymer striker pistols in general, so it can be rebuilt properly.

Labels used here: **[official]** comes from Glock's own pages. **[measured]** is a third-party caliper measurement. **[artist]** is a published artist breakdown. **[estimate]** is my inference, and it needs checking against an orthographic reference before it is trusted.

---

## 0. The diagnosis in one paragraph

Professionals split this gun into **two different modelling problems**. The **slide** is machined steel: a side profile extruded to 25.5 mm, then chamfered, cut and bevelled, so profile extrusion is the right tool for it. The **frame** is injection-moulded polymer. Its cross-section is a rounded rectangle whose width *and* roundness change continuously from the dust cover through the trigger guard to the grip and the magwell. A single extruded profile can never produce that, so the result reads as a "flat cookie". The frame has to be lofted from cross-section stations (or built as a SubD cage), not extruded. The colinurbs `reference-modeling` skill names this failure exactly: "a pistol modeled as a rectangle 'slide' on a slab 'grip'; or that same outline swept at one constant width." Its prescription is the same split: keep machined parts on profile extrusion, and build polymer frames and grips from sections.

---

## 1. Numbered build recipe (pro order, adapted to bpy)

Sources for the order: Cummings (Glock 26), Tribuzio (Blender), CGMA weapon blog, the Beretta PX4 breakdown, the Rhino guide and colinurbs reference-modeling. They all say the same three things. Silhouette and proportion come first and take the most time. Big forms are settled before any detail. A broken form is rebuilt, not patched.

1. **Units and reference.** Work at 1 unit = 1 m with true dimensions (section 2). Put a calibrated side photo behind the model on the XZ plane, and add top and front views where you have them. Use orthographic views only; perspective photos are why models come out loose (colinurbs). Check the photo's aspect against 202 × 139 mm before tracing, because photos are often a few % off.
2. **Blockout of the masses at true size, all as separate objects.** Slide box (186 × 25.5 mm wide), frame upper/dust cover, grip (tilted), trigger guard ring, magazine floorplate. Gate it with numbers, not by eye: every span within 5 % of target (colinurbs `dim_gate`). Look at the silhouette from all angles. The first blockouts in CGMA's weapon blog were "too thick and seems too clunky", which is the classic error.
3. **Slide (machined, so use profile extrusion).**
   - Trace the side profile, extrude it to 25.5 mm, and centre it on Y = 0 with a Mirror modifier (clip and merge on).
   - Cross-section: flat top, flat vertical sides, and a **chamfer along both top long edges** with a small radius blend. Use a bevel weight on those two edge loops, with 1 segment plus a tiny secondary bevel, or 2 segments with a profile shape. **[estimate: chamfer about 2.5–3.5 mm on the face; measure it from a front-view photo]**
   - Gen5 nose: the front end is **bevelled or rounded on all four edges** (reviews: "more rounded front end", "beveled for easier reholstering"). Give the nose edges a larger multi-segment bevel weight than the body, 3–4 segments. **[estimate: about 3–5 mm]**
   - Rear face: near-vertical with a small edge radius.
   - **Bottom inside rails:** the slide is a U-channel. Leave a **visible 0.3–0.6 mm gap [estimate]** where it sits on the frame, rather than letting the two meshes touch.
4. **Slide cuts (booleans on the slide only, before bevels).** Use the ejection port, rear serrations, front serrations (FS), the sight dovetails or simple sight bases, and the extractor recess.
   - Serrations: one cutter box plus an **Array modifier** (count 7, constant offset 4.83 mm), used as a Boolean operand. Use the EXACT solver, and make the cutter overshoot the surface by 1 mm so there are no coplanar faces. Numbers are in section 3.
   - Ejection port: a box cutter on the **right side plus the top**. The **barrel hood** shows inside it as a separate flat-topped block. Model the barrel hood as its own object; don't build it into the cutter (colinurbs: "cut the whole opening; model anything inside it as its own object").
5. **Frame (moulded, so use a loft or SubD cage, never an extrusion).** See section 6 for bpy code.
   - Station loops along the **dust cover** run horizontally. Station loops along the **grip** run along the tilted grip axis (section 2: grip angle).
   - Each station is a superellipse cross-section with its own half-width, half-depth and squareness. The squareness is what gives "rounded front strap, gently bulged sides, curved backstrap".
   - Bridge the stations with `bmesh.ops.bridge_loops`. **Loop spacing controls the transition:** a tight pair of loops reads as a crease, wide spacing as a taper (colinurbs Phase 3).
   - Regions, with the colinurbs starting values for a polymer handgun frame (width w, edge radius r, squareness p; not Glock-measured):
     - Grip: w 30 mm, r 9.5 mm, p 2.4
     - Trigger guard: w 14 mm, r 5 mm, p 2.2
     - Upper frame and rails: w 25.6 mm, r 2.2 mm, p 4
     - Dust cover: w 22 mm, r 2 mm, p 4
     - Beavertail and tang: w 24 mm, r 6.5 mm, p 2.3
   - **Magwell flare:** scale the bottom one or two grip stations outward. The flare shows mostly at the front and sides of the grip bottom **[estimate: +8–12 % on the last 8–10 mm]**. The Gen5 *FS* has **no half-moon cutout** at the front of the grip bottom. Early 2017–19 Gen5 guns had one, and the FS dropped it (Wikipedia).
   - **Beavertail:** the top of the backstrap extends rearward under the slide's rear as a tang. Gen5 ships with optional bigger beavertail backstraps [official].
6. **Trigger guard.** Sweep a rounded-rectangle section, about 14 × 5 mm (colinurbs starting value), along the guard's centreline curve, or make it part of the frame loft.
   - The front face is **squared off and flat** with fine texture. Wikipedia: "squared off at the front and checkered".
   - There is an **undercut** where the guard meets the front strap.
   - Note: "hook" is not a Glock feature. Searches found no source for a hooked Glock guard, so don't model one **[unverified]**.
   - Join it to the frame with a boolean union, then clean the seam. Or loft it in one mesh, which is better because it avoids the seam.
7. **Dust cover rail.** Two longitudinal grooves, one on each lower side, plus the cross slot(s), all as frame cuts.
   - Slot count: Glock calls it the "Universal Glock rail", which is proprietary and not Picatinny. **[unverified: one cross slot on G17 Gen3–5; read it off the photo]**
   - The Gen5 slot is reportedly a bit wider than in earlier generations (YouTuber observation).
8. **Small parts, each its own object.**
   - Trigger: curved shoe with the **trigger-safety blade** standing proud of its centre.
   - **Ambidextrous slide stop:** a thin lever on both sides above the trigger.
   - **Takedown lever:** a flat tab on both sides, just ahead of the slide stop, above the guard.
   - **Reversible enlarged mag catch:** at the rear of the trigger-guard root, on the left by default.
   - Extractor with its loaded-chamber bump: on the right side, behind the ejection port.
   - Front sight and rear sight. The rear sight is a dovetailed block with a U notch; the front sight is narrow.
   - Recoil spring guide rod end and the barrel crown visible in the muzzle face.
   - Magazine floorplate with its **forward-protruding lip** [Wikipedia] [official: "enlarged floor plate"].
9. **Bevel and shading pass, last.**
   - Use the Bevel modifier with `limit_method='WEIGHT'` on hand-picked edges, `harden_normals=True` and `miter_outer='MITER_ARC'`. Follow it with a WeightedNormal modifier (`keep_sharp=True`).
   - Use **different bevel widths per part size.** Applying the same width to small parts "swallows" them and wrecks the bake (80.lv realistic-weapon breakdown).
   - Make edges **a bit softer than the real gun** so the highlight reads at game distance (CGMA).
   - A curved surface like the grip swell is **form**: shape it in the loft, not with a bevel (colinurbs).
10. **Game mesh, UVs and bake** (section 4). Triangulate the bake mesh and the export mesh identically, using a Triangulate modifier with keep normals (Polycount wiki, Buck Mark, Tribuzio).
11. **Review.** Use the existing `render_review.py` sheet (6 angles plus 2 clay views). Compare an orthographic side view against the photo, and also a **top view** and a **front view**. The top view exposes a flat grip; the front view exposes a boxy slide.

---

## 2. Proportions table

| Quantity | Value | Source / status |
|---|---|---|
| Overall length | **202 mm** (7.95 in) | [official] eu.glock.com G17 Gen5 |
| Slide length | **186 mm** (7.32 in) | [official] |
| Overall width | **34 mm** (1.34 in; includes controls) | [official] |
| Slide width | **25.5 mm** (1.00 in) | [official] |
| Height incl. magazine | **139 mm** (5.47 in) | [official]. Some retailers list 156 mm; ignore it. |
| Barrel length | **114 mm** (4.49 in) | [official] |
| Sight radius | **165 mm** polymer sights, 164 steel, 163 GNS | [official] |
| Trigger distance | **70 mm** (2.76 in) | [official]. Useful as trigger-face-to-backstrap reach. |
| Weight, no magazine | 630 g | [official] |
| Gen4 overall length (for comparison) | 204 mm | A colinurbs example uses 204 mm, which is the Gen4/older figure. **Gen5 is 202 mm.** |
| Grip angle | **about 22°** off square to the bore (popular figure); 1911 about 18° | American Rifleman. Wikipedia instead gives "109°" (about 19° from perpendicular), so the reference line differs. **Measure it off the ortho photo** using the backstrap line against the slide top. |
| Rear serrations | **7 grooves, 3.0 mm wide, 0.64 mm deep, 1.78 mm land, so 4.83 mm pitch** | [measured] rifleshooter.com on a Glock 22 (same slide pattern). Gen5 is assumed the same **[unverified]**. Maple Leaf Firearms sells an "8th groove" add-on, which confirms the factory count of 7. |
| Front serrations (FS) | 6 or 7 grooves, model-dependent | Wager Machine Works, Fabricated Arms (6–8). Count them on your reference photo. |
| Serration angle | **Not documented anywhere I found** | Read it from the orthographic photo. Don't assume vertical or slanted. |
| Frame region widths and radii | grip 30, guard 14, upper frame 25.6, dust cover 22, tang 24 mm | colinurbs starting values for a "polymer handgun frame" **[not Glock-measured]** |
| Ratios from official numbers | slide/OAL 0.92; height/length 0.69; slide width/overall width 0.75; barrel/OAL 0.56 | derived |

**Legally viewable orthographic sources.**
- Glock's own product photos are near-orthographic side views. Calibrate them to 202 mm.
- Wikimedia Commons white-background side photos are what `tools\fetch_refs.py` already uses, with licences recorded.
- Gaston Glock's utility patent **US4539889** ("Automatic pistol…", 1985) is on Google Patents. It has true-orthographic line drawings, but of the Gen1 mechanism, so use it for slide and frame relationships only.
- No dimensioned Gen5 blueprint was found, and no Glock design patent turned up.
- Paid models (CGTrader, Blender Market "Glock 17 Gen5 (Modular)") are not references to copy.
- Don't redistribute any of these images; keep them in `refs\` with their licences.

---

## 3. Checklist of telltale Gen5 details (what makes it read as a Gen5 G17)

- [ ] 202 mm long; the slide is ~92 % of the overall length. The barrel hood and guide rod show at the muzzle.
- [ ] **Slide is boxy but not blocky:** flat top, **chamfered top long edges**, and a **rounded or bevelled Gen5 nose**. A sharp box slide reads as a toy or an older generation.
- [ ] Slide wider than the frame's dust cover (25.5 mm vs about 22 mm), with a visible parting gap between slide and frame.
- [ ] **7 rear serrations** at a ~4.8 mm pitch, plus **front serrations (FS)**. Fine 1.2 mm grooves at a 2.6 mm pitch (as in the current build) read too busy.
- [ ] Ejection port on the right and top, with the barrel hood visible. The extractor and loaded-chamber bump sit behind the port.
- [ ] **No finger grooves:** a smooth, straight front strap [official].
- [ ] **Flared magwell** at the grip bottom [official]. **No half-moon cutout** on the FS (early Gen5 had one).
- [ ] Grip tilted about 19–22° (measure it). Rounded front strap, gently convex sides, backstrap with a slight hump in the lower third and a **beavertail tang** at the top.
- [ ] RTF-style texture panels on the grip sides, front strap and backstrap, surrounded by a smooth border. Gen4/Gen5 use the milder RTF4-style pattern carried over from Gen4 (Glock Collectors Association; official page: "Gen4 rough textured frame"). It is **not** the aggressive RTF2 pyramids.
- [ ] Squared-front trigger guard with an undercut at the front strap.
- [ ] Rail on the dust cover with side grooves and a cross slot.
- [ ] **Ambidextrous slide stop** (both sides), takedown tabs on both sides, enlarged reversible mag catch.
- [ ] Trigger with a centre **safety blade**.
- [ ] Magazine floorplate with a forward lip.
- [ ] Materials: **black polymer frame** (albedo ~0.008, roughness ~0.68, per the Props Set 01 lessons) and a matte nDLC black slide [official finish]. A grey frame reads instantly wrong.
- [ ] Roll marks: "GLOCK" logo, "17" and "Gen5" on the left of the slide, Austria/USA markings. These are texture or normal detail, never geometry.

---

## 4. Game-asset specifics

### Triangle budgets

| Use | Budget | Source |
|---|---|---|
| First-person hero pistol (PC/console) | **5–15k tris**; "basic pistol ~5k" | Polycount forum consensus |
| Crytek guidance (recalled) | ~5k first-person, ~1.5k third-person | Polycount post, secondhand **[unverified]** |
| Gears of War 3 weapons | ~1.8–6.5k | UE forum citation |
| Commercial "game-ready" Glock 17 Gen5 | ~5.5–6.1k tris (one lists 5,581) | CGTrader listings |
| Chiappa Rhino portfolio piece | 4.5k gun plus 2.8k sight | 80.lv Rhino guide |
| Roblox MeshPart cap | 20k tris per mesh (older posts say 10k) | Props Set 01 lessons; vendor blogs **[check Roblox docs]** |
| Roblox realistic gun advice | cap around 7–8k | Roblox DevForum |
| **Recommendation for Daniel (mobile-first)** | first-person or viewmodel **3–6k**; world, dropped or third-person **1–2k LOD** | **[estimate]** |

### Texel density
- AAA first-person shooters: **120–170 px/cm**, split over several texture sets by material ID (80.lv weapon breakdown). Shells that are usually hidden go to 50 %, and shells seen only briefly in animation go to 30 %.
- Roblox at 1024 px is much lower, very roughly **20–40 px/cm [estimate]**. That is why modelled silhouette detail matters more than texture detail there.
- Priority: shells the first-person camera sees (left side, top and rear of the slide) get the most space. Never mirror UVs directly in front of the player's face (CGMA, Rhino).

### Modelled vs baked
- **Modelled (silhouette):**
  - slide/frame gap, slide chamfers and nose
  - serrations (they break the top-edge silhouette)
  - ejection port and barrel hood, sights, trigger and safety blade
  - guard opening, magwell flare, controls, rail grooves
- **Baked or texture:**
  - RTF grip texture: a tiled stamp mask in Painter (Cummings), or a mask from a photo because pavement patterns look too uniform (Buck Mark)
  - roll marks and logos, pin heads
  - stippling borders, small panel lines, the loaded-chamber-indicator edge
- Cummings "stamped in" grip patterns, engravings, serials and small indentations in Painter instead of modelling them.

### Workflows pros actually use
- **High→low with SubD:** Cummings, Glock 26, 3ds Max TurboSmooth plus support loops. The low poly is the high poly with the smoothing and support loops removed.
- **CAD high:** Smirnov uses Fusion360 → MoI → ZBrush Polish → decimate. The 80.lv realistic-weapon breakdown uses Plasticity → PiXYZ, with **Marmoset bevel shader** bevels at bake time.
- **Boolean plus SubD:** Buck Mark, using HardOps, BoxCutter and MESHmachine.
- **Blender bevel plus weighted normals:** Tribuzio's settings are Bevel limit Weight, weight 0.1, Clamp Overlap OFF, Loop Slide OFF, Outer Miter Arc, Face Strength "Affected". WeightedNormal uses Corner Angle with Face Influence ON. For hard cases he used a "lazy remesh": crease edges at 1, Triangulate (min verts 5), SubD, Remesh Sharp, then Corrective Smooth.
- **Mid-poly** (bevel plus weighted normals, no unique bake) is legitimate for Roblox, where SurfaceAppearance baking is optional. Long thin bevel triangles cost performance (Polycount wiki FWN).

### UV and bake hygiene
- Split UVs at every hard edge (Polycount wiki, Normal map).
- Name parts `_high` / `_low`.
- Bake moving parts (slide, trigger, mag) **exploded or separately** so AO doesn't print the slide's shadow onto the frame (CGMA, Rhino).
- Triangulate before baking.

### Common amateur Glock mistakes (and what the sources say)
1. **Flat-sided grip:** constant-width extrusion, the "cookie" (colinurbs).
2. **Blocky slide:** no top chamfers, no nose rounding, and an over-uniform bevel on every edge ("mechanically uniform", colinurbs).
3. **Wrong proportions** from eyeballing a perspective photo. The slide is often too tall or the grip too short (CGMA "too thick"; Polycount "slide is the problem because I eye-balled it").
4. Gen4 or Gen3 details on a "Gen5": finger grooves, half-moon cutout, single-side slide stop, 204 mm length.
5. Slide and frame the same width, or touching with no gap.
6. Serrations wrong in count, pitch or depth, or added as noise.
7. Grey frame or chrome slide.
8. Booleans left unapplied or uncleaned on a dense mesh, giving ragged edges (colinurbs pitfalls).
9. One bevel width everywhere.
10. Trigger guard and grip transition that "don't flow" (Polycount HTFDIMT critiques).

---

## 5. Polymer striker pistols in general (transferable rules)

- Same split everywhere (Glock, M&P, P320, VP9, PX4): **steel slide = profile plus chamfers plus booleans; polymer frame = surface or loft modelling**. The PX4 artist built the frame's "soft flowing forms" as surfaces in Plasticity and sculpted the high in ZBrush.
- Frame sections blend between regions. Dust cover (boxy, small fillet) → frame rails (boxy) → tang (rounder) → grip (round straps) → magwell (flared, cut flat at the bottom). Colinurbs' "flat caps where the part meets another part" applies at the slide seam and the magwell mouth.
- Grip-texture panels are a **mask** (vertex attribute or texture) with a smooth border band, not geometry.
- Rebuild a broken compound form rather than fixing it (PX4).
- Model at low resolution and add loops later, because spacing loops is easier than removing them (PX4).

---

## 6. bpy-applicable techniques

**Superellipse station loft (the frame and grip fix).** Build each cross-section as a superellipse, |u/a|^p + |v/b|^p = 1, where a is the half-width (Y), b is the half-depth along the section plane, and p is the squareness: 2 is an ellipse and 4+ is boxy. Place sections along a path, then bridge them.

```python
import bpy, bmesh, math
from mathutils import Vector, Matrix

def superellipse(a, b, p, n=32):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        u = a * math.copysign(abs(c) ** (2 / p), c)
        v = b * math.copysign(abs(s) ** (2 / p), s)
        pts.append((u, v))
    return pts

def loft(name, stations, n=32, cap=True):
    """stations: list of (origin Vector, R Matrix3x3 with columns (depth axis, width axis = +Y, section normal), a, b, p).
    a = half width along Y (m), b = half depth along the depth axis (m)."""
    bm = bmesh.new(); loops = []
    for o, R, a, b, p in stations:
        ring = [bm.verts.new(o + R @ Vector((v, u, 0))) for u, v in superellipse(a, b, p, n)]
        loops.append(ring)
    for r0, r1 in zip(loops, loops[1:]):
        for i in range(n):
            bm.faces.new((r0[i], r0[(i+1) % n], r1[(i+1) % n], r1[i]))
    if cap:
        bm.faces.new(loops[0][::-1]); bm.faces.new(loops[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    for poly in me.polygons: poly.use_smooth = True
    return ob

# grip stations along a tilted axis: angle measured from the reference (~19-22 deg)
ang = math.radians(20)
axis_dir = Vector((-math.sin(ang), 0, -math.cos(ang)))   # down and back
# section frame: depth axis is perpendicular to the grip axis in the XZ plane
depth_dir = Vector((math.cos(ang), 0, -math.sin(ang)))
R = Matrix((depth_dir, Vector((0, 1, 0)), axis_dir)).transposed()
# then list stations top->bottom, e.g. (origin, R, half_width, half_depth, p), flaring the last two
```

Notes:
- Make a and b **per station from measured numbers**. The side photo gives the grip depth at each station and the top/front photos give the width.
- Use a lower p on the front strap side and a higher p on the sides. To do that, split each ring into front and back halves with different p values, or add a small bulge term: v += k·cos(u/a·π/2).
- Use 24–32 verts around the ring for a first-person mesh and 12–16 for a world mesh, in multiples of 4 or 8 (hard-surface skill).

**Other techniques**
- **Varying sections, the clean method:** shape each key station loop, delete the faces between stations, then `bmesh.ops.bridge_loops` (colinurbs Phase 3). Keep the stations where the section really changes: tang, top of grip, mid-grip, bottom of grip, flare.
- **SubD cage alternative:** use a low-resolution frame cage, about 300–600 quads, with a Subdivision Surface modifier (level 2, `use_limit_surface`). Apply it on the export copy, then Decimate (planar, ~2–5°) on the flat areas only. The polycount wiki says creases don't export, so use support loops or bevel-weighted loops instead.
- **SDF / marching cubes** (colinurbs `sdf_mesher.py`): great for a *bake source* high poly of the frame, but ~1M tris and not game topology. Use it only if you are doing a high→low bake.
- **Serrations:** use one cutter with an Array modifier.
  - `arr.use_relative_offset=False; arr.use_constant_offset=True; arr.constant_offset_displace=(0.00483,0,0); arr.count=7`
  - Then add a Boolean modifier on the slide with `operand_type='COLLECTION'` (the Cutters collection), `solver='EXACT'`. Cutters have `display_type='WIRE'` and `hide_render=True`.
  - Order the slide's stack as Mirror → Booleans → Bevel (weight) → WeightedNormal.
- **Bevel weights from Python:**
  - `me.attributes.new("bevel_weight_edge","FLOAT","EDGE")`
  - Set 1.0 on the top chamfer loops and the nose edges, about 0.3 on minor edges.
  - Bevel modifier `limit_method='WEIGHT'`. Use a second Bevel modifier with a different width for small parts, or bevel small parts as separate objects.
- **Texture panel:** shrinkwrap a slightly inset copy of the grip-side faces (`Shrinkwrap` with `wrap_mode='OUTSIDE_SURFACE'`, offset 0.1 mm) for a modelled panel border. Better: store a `grip_tex` float attribute (1 inside the panel, 0 on the border) and drive the bump or roughness in the material from it, then bake to normal for Roblox.
- **Taper and flare without re-lofting:** scale selected station rings with proportional editing in bmesh (scale verts by distance weight), or use a Lattice of 2×2×4 points on the grip.
- **Asymmetry after the mirror:** apply the Mirror on the export copy, then add the right-side ejection port, extractor and slide-stop differences. Keep the mirror live on the source.
- **Numeric gates:** `ob.dimensions` against the section 2 table (5 % tolerance). Check silhouette overlap against a side mask (colinurbs `silhouette_iou` ≥ 0.90). Also check top and front views.

---

## 7. What I could not verify (open questions)

- Serration angle (vertical vs slanted) and the exact Gen5 FS front count: count both on the chosen reference photo.
- The exact radii of the slide-top chamfer and the Gen5 nose. Bore-axis height and grip circumference are unpublished. One retailer lists "barrel height 0.79 in" **[unverified]**.
- Rail cross-slot count on the Gen5 G17.
- YouTube transcripts: the caption endpoint returned empty, so only titles and descriptions were read. No video gave tri counts or techniques in its description.
- Polycount forum threads return HTTP 403 to fetches. Their content here comes from search snippets only.
- Paid courses (CG Cookie FPS weapons, BlenderBros SciFi Weapon Design with Josh Gambrell, Cane's pistol course) were seen as listings only.

---

## Sources

**Official and spec**
1. Glock EU, G17 Gen5 technical data and features: https://eu.glock.com/en/products/pistols/g17-gen5
2. Glock EU, Gen5 technology page (flared magwell, no finger grooves, ambidextrous slide stop, nDLC, front serrations, RTF): https://eu.glock.com/en/technology/gen5
3. Glock EU, G17 Gen5 Cut technical data (slide width 25.5, sight radius): https://eu.glock.com/en/products/pistols/g17-gen5-cut
4. Glock US, G17 Gen5 FS spec page (via search; direct fetch 404): https://us.glock.com/en/Pistols/G17-Gen5-FS-US
5. Wikipedia, Glock (109° grip angle, squared and checkered guard, Gen5 sub-iterations, FS drops the half-moon cutout, RTF names): https://en.wikipedia.org/wiki/Glock
6. American Rifleman, "All In The Grip" (Glock 22°, 1911 18°, backstrap hump, undercut): https://www.americanrifleman.org/content/all-in-the-grip-angles-contours-texturing-in-modern-handguns/
7. rifleshooter.com, milling front serrations on a Glock slide (7 grooves, 3 mm, .025 in deep, .070 in land): https://rifleshooter.com/2015/07/milling-front-cocking-serrations-on-a-glock-slide/
8. Maple Leaf Firearms, enhanced rear serrations (8th groove beyond the factory 7): https://www.mapleleaffirearms.com/enhanced-rear-serrations-glock-oem-rear-serrations-only-standalone/
9. Wager Machine Works, factory-style front serrations (6 or 7 by generation; search snippet, page 403): https://wagermachineworks.com/product/glock-front-side-and-top-serrations/
10. Fabricated Arms, front cocking serrations (6–8 vary by model; snippet): https://fabricatedarms.com/product/glock-simple-cocking-serations/
11. Glock Collectors Association, RTF2 vs RTF4 (snippet): https://glockcollectorsassociation.org/blogs/glock-news/glock-rtf2-vs-rtf4
12. Gen4 vs Gen5 comparisons (rounded or bevelled nose, ambidextrous stop; snippets): https://aliengearholsters.com/blog/glock-gen-4-vs-glock-gen-5/ and https://www.shootingillustrated.com/content/what-are-the-differences-among-the-glock-generations/
13. Google Patents US4539889 (Gaston Glock, orthographic mechanism drawings): https://patents.google.com/patent/US4539889A

**Artist breakdowns**
14. 80.lv, Alex Smirnov, Glock 17 "Marina" (Fusion360 → MoI → ZBrush; Max low; UVLayout; Marmoset): https://80.lv/articles/002mrs-004adk-creating-a-glock-from-high-poly-to-rendering
15. 80.lv, Jay Cummings, Glock 26 Gen4 (TurboSmooth high→low, patterns stamped in Painter, 4K portfolio bake): https://80.lv/articles/video-game-guns-reference-baking-texturing
16. 80.lv, Gucci Glock (Blender plus Plasticity, Painter, Marmoset): https://80.lv/articles/impressive-gucci-glock-model-in-blender-substance-3d-painter
17. 80.lv, realistic weapon breakdown (Plasticity → PiXYZ, Marmoset bevel shader, 120–170 px/cm, 12 texture sets): https://80.lv/articles/breakdown-how-to-make-a-weapon-look-realistic-and-eye-catching
18. 80.lv, Tribuzio vintage gun in Blender 4.0 (bevel and weighted-normal settings, lazy remesh): https://80.lv/articles/hard-surface-modeling-tips-tricks-for-creating-a-vintage-quirky-looking-gun
19. 80.lv, Chiappa Rhino production guide (4.5k plus 2.8k tris, 2k/1k textures, bake groups): https://80.lv/articles/weapon-art-chiappa-rhino-production-guide
20. 80.lv, Browning Buck Mark in Blender (live booleans → SubD high; low from boolean copy; triangulate before bake): https://80.lv/articles/recreating-browning-buck-mark-semi-automatic-pistol-with-blender-substance-3d
21. 80.lv, Beretta PX4 Storm (polymer frame as surfaces, rebuild-not-fix, density on silhouette): https://80.lv/articles/learn-how-to-create-a-beretta-px4-storm-with-unique-details
22. CGMA blog, first hard-surface weapon, mistakes ("too thick", baking groups, no mirrored UVs in front of the face): https://cgmasteracademy.com/blog/how-to-model-your-first-hard-surface-weapon-from-common-mistakes-to-technical-triumphs.html
23. The Rookies, high-quality weapons for VFX and games (scale-matched ref planes, bevel-plus-subdiv): https://www.therookies.co/blog/designing-and-modeling-high-quality-weapons-for-visual-effects-and-games/
24. Games Artist, Flintlock Pistol (Blender Mirror, Bevel, Subdivision, Weighted Normal): https://gamesartist.co.uk/flintlock-pistol/
25. dspazio ArtStation blog, Glock-inspired pistol (boolean/remesh high; page 403, snippet only): https://dspazio.artstation.com/blog/category/5

**Polycount**
26. Polycount wiki, Polygon Count (tris vs verts, triangulate before bake): http://wiki.polycount.com/wiki/Polygon_Count
27. Polycount wiki, Face weighted normals: http://wiki.polycount.com/wiki/Face_weighted_normals
28. Polycount wiki, Subdivision Surface Modeling (creases don't export): http://wiki.polycount.com/wiki/Subdivision_Surface_Modeling
29. Polycount wiki, Normal map (split UVs at hard edges, triangulate before mirroring): http://wiki.polycount.com/wiki/Normal_map
30. Polycount forum, FP weapon tri budgets (5–15k, basic pistol ~5k, Crytek 5k/1.5k; snippets): https://polycount.com/discussion/comment/1309782 and https://polycount.com/discussion/comment/981635
31. Polycount, "How The F*#% Do I Model This?" (guard and grip flow, support loops via bevel; snippets): https://polycount.com/discussion/56014/how-the-f-do-i-model-this-reply-for-help-with-specific-shapes-post-attempt-before-asking/p191
32. Polycount, Sketchbook: Frank Polygon (subdivision topology fundamentals; snippets): https://polycount.com/discussion/221392/sketchbook-frank-polygon
33. Polycount, glock tag and "[Finished] Hard Surface Glock Modeling" (blockout plus booleans; snippet): https://polycount.com/discussions/tagged/glock

**Video and courses (metadata only)**
34. YouTube, Poly Bevel / turbobyte3d, "How To Model a GLock 17 Gen 5 Gun For Games in Blender" (41 min; blockout → detailing → game topology): https://www.youtube.com/watch?v=8KGtETzhbQQ
35. YouTube, DIMENSION 3D, "Glock 19 Modeling in Blender – Part 1: Reference Setup & Blockout" (chapters: references 1:04, slide 4:18, refining topology 9:03): https://www.youtube.com/watch?v=MdljmUn44rA
36. YouTube, StudioNxT, "Glock 18 Gun Modelling and Animating Blender 2.9 Full Tutorial" (80 min, no chapters): https://www.youtube.com/watch?v=uOsyJcMTbuI
37. YouTube, "Modeling a Glock-17 in blender" and "Glock 19 Complete Tutorial" (login-walled; titles from search only): https://www.youtube.com/watch?v=TETPBJ14VPU and https://www.youtube.com/watch?v=9uKeG4DcNSU
38. CG Cookie, Modeling Weapons for a First Person Shooter (pistol high → low → bake → export; listing): https://cgcookie.com/courses/modeling-weapons-for-a-first-person-shooter
39. BlenderBros, SciFi Weapon Design in Blender (Josh Gambrell; HardOps, BoxCutter, DECALmachine; listing): https://theblenderbros.gumroad.com/l/JHSLH
40. Cane, Hard Surface In Blender Part 2 (pistol series; listing): https://cane.gumroad.com/l/HardSurfaceInBlender2

**Game budgets and platforms**
41. Unreal forums, pistol tri count / Gears 3 1.8–6.5k: https://forums.unrealengine.com/t/pistols-tri-count/19361
42. Roblox DevForum, polygons in a gun (7–8k cap advice): https://devforum.roblox.com/t/optimization-question-how-many-polygons-would-you-use-in-a-gun/242069
43. CGTrader Glock 17 Gen5 game-ready listings (5.5–6.1k tris; search snippets): https://www.cgtrader.com/3d-models/military/gun/glock-17-gen-5-game-ready

**Agent skills (local copies of GitHub repos)**
44. colinurbs `claude-modeling-skills/reference-modeling` (Glock example, phases, `dim_gate`, IoU, loft/bridge, `sdf-molded-parts.md` frame field table): `C:\Users\Eriol\blender-skills-library\colinurbs_claude-modeling-skills\skills\reference-modeling\`
45. Installed `blender-hardsurface-modeling` skill (stack order, bevel and weighted-normal settings, segment counts): `C:\Users\Eriol\.claude\skills\blender-hardsurface-modeling\SKILL.md`
46. arjun988 `blender-skills/hard-surface` (weapon specifics, grip pivot at hand contact): `C:\Users\Eriol\blender-skills-library\arjun988_blender-skills\.claude\skills\hard-surface\SKILL.md`
47. Vault: [[Props Set 01 - Weapons, Tools, Reef (lessons 2026-11-18)]] (current build, polymer albedo, Roblox 20k cap)
