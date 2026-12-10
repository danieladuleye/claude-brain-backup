---
tags: [3d-modeling, blender, roblox, art-style, references, mobile, research]
date: 2026-11-15
updated: 2026-11-18
status: researched; reference pipeline tested on this laptop; style recipes are code skeletons, not yet benchmarked in Studio
aliases: [Style Matrix, Subject Recipes, Reference Gathering Pipeline]
---

# Modelling Styles, Subjects and References

The working reference for an AI artist modelling in Blender from Python for Roblox, mobile first. It does not repeat Codex's route maps (`05 Guides and Research\Blender AI Skills Research 2026-11-15\STYLE COVERAGE.md`, `DOMAIN COVERAGE.md`, `GENERAL MODELING PLAYBOOK.md`). Those say which skill file to open. This note gives the numbers, the code and the failure tests.

Use with [[Roblox Environment Art Production Pipeline]], [[Studio vs Blender Decision Guide]], [[Blender to Roblox Export Checklist]] and [[Test Fish - Coral Snapper (lessons 2026-11-15)]].

**Labels used below.** **[DOC]** comes from Roblox's own documentation. **[TESTED]** was run on this laptop between 2026-11-15 and 2026-11-18. **[SRC]** is stated by a named article, thread or repo (see Sources). **[DEFAULT]** is my working starting value, synthesized from several sources and not measured. Tune it against references and an in-Studio check.

---

## 0. The order of operations (every asset)

1. **Brief.** Write down the subject, the style row from section 2, the camera distance, how many instances will be on screen, and whether the asset is static, articulated (rigid parts with pivots) or skinned.
2. **References before geometry** (section 5). You need at least front and side views at one scale, plus one anchor dimension in metres or studs. No views means no modelling. Label every guessed side "inferred".
3. **Measure.** Turn the references into a numbers table: overall L/W/H, three or more key ratios and part start/end positions. Write it into the build script as constants.
4. **Blockout** from primitives at stud scale. Compare silhouettes front, side and top against the references (same camera, ortho).
5. **Form pass** in the style's edge language (section 2), then **surface** (palette, gradient, painted or PBR), then **budget** (section 1).
6. **Review gate.** Render front, side, back, top, 3/4 and the gameplay-distance view under neutral light. Run `blender-asset-qa`. Then get a cold reviewer pass with measurable fixes, at most three cycles. This loop took the Coral Snapper from 5/10 to approved.
7. **Studio check.** Import one test object first. Check size, facing, pivot, Color/TextureID/SurfaceAppearance and the far view (RenderFidelity). Then batch.

---

## 1. Roblox hard facts that shape every style

| Fact | Value | Label |
|---|---|---|
| Max triangles per mesh | 20,000 | [DOC] specifications |
| Rigid / layered accessory | 4,000 tris, one render mesh | [DOC] via the roblox-ugc corpus snapshot 2026-10-13 |
| Body parts | head 4,000; torso 1,750; each arm or leg 1,248 | [DOC] same |
| Bone influences | max 4 per vertex; bones need scale 1, rotation 0; root at 0,0,0 | [DOC] |
| Materials | **one material per mesh**, one UV set, UVs in 0–1, overlapping UVs allowed | [DOC] texture specifications |
| Texture size | up to 4096 in general. SurfaceAppearance and "UV mapping" are listed at 1024. Perf guide: keep about ≤512, minor images ≤256. 1024² costs 4x the memory of 512² | [DOC] (pages contradict each other on 4096 vs 1024; treat 1024 as the PBR ceiling) |
| Size guidance | 256² for a 5×5-stud object, 512² for 10×10, 1024² for 20×20, i.e. **≈51 px/stud** (≈183 px/m). Default Part materials are 1024 on 8 studs (128 px/stud); Terrain is 512 on 8 studs (64 px/stud) | [DOC] texture specifications; px/stud figures derived by me |
| SurfaceAppearance maps | Color (RGB), Normal (**OpenGL**, tangent space), Roughness, Metalness, Emissive mask (8-bit grey) | [DOC] |
| AlphaMode | **Overlay** (MeshPart.Color shows through the ColorMap's alpha), **Transparency** (alpha cuts out), **TintMask** (alpha decides where SurfaceAppearance.Color tints). Tinting costs nothing; one map plus many tints is the cheap variant system | [DOC] |
| Vertex colours | Imported from FBX on MeshParts and **multiplied by MeshPart.Color**. Set Color to white (255,255,255) to see them true. Under Overlay they tint the alpha-masked areas. SpecialMesh ignores them. OBJ carries none | [SRC] DevForum 3050119 (Roblox art-team article, 2024) and 361005 |
| Batching | Same MeshId plus the same SurfaceAppearance (or TextureID, or Material) means one draw call. Import a mesh once and duplicate it in Studio; whole-map imports give each copy a new id | [DOC] improve performance |
| LOD | RenderFidelity Automatic: Highest under 250 studs, Medium 250–500, Lowest beyond 500. Precise never reduces. Performance trades looks for speed | [DOC] RenderFidelity enum |
| Collision | Box is cheapest and safest for small anchored props; Hull next; Precise/Default use far more memory. Big complex meshes get box-part collision proxies | [DOC] |
| Units | Studio "replaces incoming units with studs" (2 m → 2 studs); one stud is about 0.28 m. Exporter settings: FBX, Path Mode Copy, Embed Textures, Apply Scalings = FBX Unit Scale, no leaf bones, Bake Animation off unless animated | [DOC] export settings; Beyond the Dark. **Verify each pipeline with one test import** (the Export Checklist has verified cases) |
| Toon or outline | No custom shaders. Highlight renders at most **31 at once**. Outlines therefore mean inverted-hull geometry (doubles the tris) or Highlight on a few hero objects | [SRC] DevForum 1851704, 4526697, 361005 |
| Tools | Exactly one part named `Handle`; Tool.Grip is a CFrame. Model the grip at the origin and keep the handle axis consistent | [DOC] in-experience tools |
| Modular kits | One consistent pivot (forward lower corner). Sizes are multiples of the smallest module: the Modern City kit uses a 7.5-stud grid with 45° steps, the env-art curriculum kit 5 studs, Beyond the Dark 16 studs. Trim sheets must be square (X=Y) | [DOC] |

**Budget table for Roblox mobile.** [DEFAULT] values, cross-checked against the LPM skill, EL4CTEO optimisation, solcat, treegen, the Sketchfab survey and the Coral Snapper:

| Asset | Tris (mobile) | Texture | Note |
|---|---|---|---|
| Coin, gem, small pickup | 50–300 | palette atlas | hundreds on screen |
| Small prop (crate, bucket, food item) | 200–800 | palette or 256–512 | |
| Furniture | 400–1,500 | 512 or trim | |
| Handheld tool or weapon | 600–2,000 | 512 (hero 1024) | close to camera |
| Pet or companion (cute) | 800–3,000 | 512–1024 | Sketchfab "pet simulator" median 2,759 [TESTED survey] |
| Collectible fish (semi-real) | 1,500–3,500 | 1024 colour + normal | Coral Snapper 3,164 [TESTED] |
| Tree, stylized | 1,000–3,000 (hero 7k) | atlas | treegen detail 0/1/2 ≈ 1k/3k/7k [SRC] |
| Rock | 100–800 (hero 2k) | tiling or palette | |
| Bush, plant | 100–600 | atlas, avoid alpha | opaque beats alpha cards on mobile [SRC] DevForum 3171224 |
| Vehicle, drivable | 3,000–10,000 split into parts | 1024 | wheels as separate meshes |
| Building module | 300–3,000 | trim sheet | kit grid as above |
| Character NPC (custom) | 3,000–8,000 | 1024 | Marketplace bodies use the body budgets |

Ignore AAA tables (arjun `polycount-budgets.md`: 15–50k hero props, 30–80k vehicles). They are 10x too high for this target. Sketchfab "low poly X" uploads have a median of 15k–95k tris because they are portfolio scenes, so never copy a count from Sketchfab [TESTED survey, section 5.4].

**Vertex count is the real cost.** Every UV seam, hard edge (flat shading) and material break duplicates vertices [SRC] Polycount wiki. A flat-shaded low-poly mesh costs 3 vertices per triangle, so "fewer tris" in a faceted style is not free.

---

## 2. Style matrix

### 2.1 Traits at a glance

| Style | Shape and exaggeration | Edges and bevel | Density | Surface | Palette and values | Outline | Light response | Roblox route |
|---|---|---|---|---|---|---|---|---|
| **Simulator cartoony** (front-page sims) | Chunky; the function feature 1.3–2x real (handles, buttons, heads); stubby supports; no parallel lines | Broad rounded bevel ≈8–15% of the smallest dimension, 2–3 segments; smooth shading plus weighted normals | Low–mid | Flat colour or palette plus vertical gradient; little texture noise | High saturation, 3 value steps per material, one hot accent | Optional; thick inverted hull on heroes only | SmoothPlastic-like, low roughness, bright ambient | MeshPart plus palette atlas or vertex colour |
| **Pet-sim cute** (Adopt Me, PS99) | Head ≈ body (1:1 to 1.5:1); big low-set eyes; "cup feet" [SRC]; no neck; tiny limbs; rounded cube base | Very soft: bevelled cube 0.2 width, 6 segments [SRC], or subsurf 2 on a cube cage; all smooth | 800–3k | Texture-painted face and markings; **gradient lighting painted in** [SRC] | Pastel or candy body, darker belly or underside, white eye highlight | None or thin | Mostly from the painted gradient; tint variants by TintMask | MeshPart + 512–1024 colour; golden/rainbow via tint or alternate maps |
| **Stud / blocky** (classic and neo) | Rectilinear on a grid; plates 0.2–0.4 stud, bricks 1.2 [DEFAULT, classic]; wedges for slopes | Hard 90°, no bevel; seams read as block joins | Very low | Native Roblox materials (Studs/SmoothPlastic) or a stud normal/colour decal on top faces | Primary colours, 2008 brick palette or the game's own | None | Engine default | **Build in Studio Parts** (roblox-build-polished-structures); Blender only for grid-exact block meshes |
| **Voxel** | Everything on one cell size; stair-step diagonals; odd widths (3,5,7) for round parts [SRC mc-voxel] | None: cube faces, flat | Greedy-meshed: 32³ often 100–500 tris [SRC] | Flat colour per cell, or a palette texture with one texel per cell | 16–32 colours; each material gets shadow/mid/highlight about ±30% [SRC] | None | Flat or hard | MeshPart, one palette texture with nearest-texel UVs |
| **Flat-faceted low poly** | Big planes, origami facets; keep the defining feature (a pine as stacked octagons) [SRC] | Hard: every face flat-shaded | 50–1,500 | One flat colour per face (palette UV or face colour) | Limited palette, mood from lighting | None | Lighting and grading carry the look [SRC] | MeshPart; check the vertex cost |
| **Smooth low poly / palette gradient** (Synty-like) | Simplified real proportions | Smooth by angle about 30°, sparse bevels | 300–3k | One small atlas of colour swatches plus gradient strips; one material for the whole kit | 8–16 swatches per family | None | Normal PBR plastic | MeshPart; one atlas reused means one batch |
| **Hand-painted** (WoW, Sea of Thieves) | Simplified, slightly wonky; geometry only where it changes the silhouette [SRC] | Painted edge highlights rather than modelled bevels | Low | Diffuse-only texture with light baked in: top-down gradient, warm light, cool shadows, painted AO and bounce [SRC] | Saturated shadows, colour-dodged highlights [SRC] | None | Must still read under engine light, so keep painted light soft | MeshPart + TextureID or SurfaceAppearance colour only |
| **Stylized PBR** (Fortnite-like) | Real objects with parallels removed, wonky [SRC]; nothing smaller than a mailbox as gameplay geometry [SRC] | Medium bevels, weighted normals | Mid | PBR maps with simplified hand-painted albedo, curvature edge highlight | Saturated, clean | None | PBR | SurfaceAppearance, 1024 |
| **Semi-realistic collectible** ("Net a Fish", Fisch-style catches) | Real anatomy with appeal fixes: bigger eye, smiling mouth, thicker fins, simplified markings | Smooth, subdivision-quality silhouette | 1.5–3.5k | Painted colour (scale pattern, one strong marking) plus normal at half depth | Natural hues pushed about 15% more saturated | None | PBR, roughness 0.3–0.5 wet look | SurfaceAppearance colour + normal |
| **Realistic PBR** | Measured real proportions | Real micro-bevels via baked normals | Mid–high (≤20k) | Full PBR, measured albedo/roughness | Natural | None | PBR, Future lighting | SurfaceAppearance; budget memory |
| **Toon / cel + outline** | Graphic, simplified | Clean, smooth; hard creases where shadow bands should break | Mid | Flat colour with a **baked** 2–3 band shadow ramp (no runtime toon shader in Roblox) | Flat fills plus one shadow tone | Inverted hull (solidify, flipped, black) | Studio lights still shade it; keep ambient high | MeshPart + hull |
| **Toy / miniature / clay** | Thick parts, soft corners, base plate | Big round bevels (≥20% of smallest dimension); clay adds lumps and thumb marks via displace | Mid | Satin plastic or matte clay; subtle noise roughness | Toy primaries or clay pastels | None | Soft, satin | SurfaceAppearance roughness 0.4 (toy) or 0.8 (clay) |

### 2.2 Shared bpy helpers (Blender 4.5; all recipes use these)

```python
import bpy, bmesh, math
from mathutils import Vector, Color

def tri_count(obj):
    dg = bpy.context.evaluated_depsgraph_get()
    return len(obj.evaluated_get(dg).data.loop_triangles)

def add_bevel(obj, width, segs=2, angle=30, profile=0.5, harden=True):
    m = obj.modifiers.new("Bevel", 'BEVEL')
    m.width, m.segments, m.profile = width, segs, profile
    m.limit_method, m.angle_limit = 'ANGLE', math.radians(angle)
    m.harden_normals = harden            # needs smooth shading on
    return m

def smooth(obj, angle=30):              # 4.1+: replaces auto-smooth
    bpy.context.view_layer.objects.active = obj; obj.select_set(True)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(angle))

def weighted_normals(obj):
    m = obj.modifiers.new("WN", 'WEIGHTED_NORMAL'); m.keep_sharp = True; m.weight = 50

def palette_image(name, swatches, cell=8):
    """swatches: list of (r,g,b) 0-1. Returns image plus the uv centre of each swatch. Cells are 8px so mips don't bleed."""
    n = math.ceil(math.sqrt(len(swatches))); size = n * cell
    img = bpy.data.images.new(name, size, size, alpha=False)
    px = [0.0] * (size * size * 4); uv = []
    for i, c in enumerate(swatches):
        cx, cy = i % n, i // n
        for y in range(cy * cell, cy * cell + cell):
            for x in range(cx * cell, cx * cell + cell):
                k = (y * size + x) * 4; px[k:k + 4] = [*c, 1.0]
        uv.append(((cx + .5) / n, (cy + .5) / n))
    img.pixels.foreach_set(px); img.update()
    return img, uv

def paint_faces_to_swatch(obj, face_to_swatch, uv_centres, layer="UVMap"):
    bm = bmesh.new(); bm.from_mesh(obj.data)
    uvl = bm.loops.layers.uv.get(layer) or bm.loops.layers.uv.new(layer)
    for f in bm.faces:
        u = uv_centres[face_to_swatch(f)]
        for l in f.loops: l[uvl].uv = u
    bm.to_mesh(obj.data); bm.free()

def vertical_gradient_vcol(obj, dark=0.75, light=1.0, name="Col"):
    """Roblox multiplies vertex colour by MeshPart.Color, so this is a free top-light gradient."""
    me = obj.data
    ca = me.color_attributes.get(name) or me.color_attributes.new(name, 'BYTE_COLOR', 'CORNER')
    zs = [v.co.z for v in me.vertices]; z0, z1 = min(zs), max(zs); h = max(z1 - z0, 1e-6)
    for li, loop in enumerate(me.loops):
        t = (me.vertices[loop.vertex_index].co.z - z0) / h
        g = dark + (light - dark) * (t ** 0.8)
        ca.data[li].color = (g, g, g, 1.0)

def inverted_hull(obj, thickness, black_uv=None):
    """Outline: solidify outward with flipped normals. One-material rule: put the hull's UVs on a black
    swatch of the same atlas and apply the modifier before export; Roblox culls backfaces (DoubleSided off)."""
    m = obj.modifiers.new("Hull", 'SOLIDIFY')
    m.thickness = thickness; m.offset = 1.0; m.use_flip_normals = True   # offset +1 grows outward (same as the
    # common "thickness -t, offset -1" setup); check one render, the hull must sit OUTSIDE the body
    m.use_rim = False; m.material_offset = 1     # rim off: no faces joining hull to body
    return m
```

Rule for every style: apply modifiers, triangulate (`TRIANGULATE`, BEAUTY), and recount with `tri_count` on the **evaluated** mesh before judging the budget.

### 2.3 Per-style recipe skeletons and "how to recognise it is wrong"

**Simulator cartoony**
```python
bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
o.dimensions = (W, D, H)                        # from the reference table, studs
bpy.ops.object.transform_apply(scale=True)       # apply BEFORE bevel or widths go non-uniform
add_bevel(o, width=0.12 * min(W, D, H), segs=3, profile=0.6)  # chunky, slightly convex
smooth(o, 30); weighted_normals(o)
# exaggerate the read feature: scale the handle, lid or button set 1.3-2x, taper bases inward 10-20%
img, uv = palette_image("Pal", [(0.98,0.33,0.25), (0.75,0.2,0.15), (1,0.85,0.2), (0.15,0.15,0.2)])
paint_faces_to_swatch(o, lambda f: 0 if f.normal.z > -0.5 else 1, uv)   # darker underside = cheap AO
vertical_gradient_vcol(o, 0.8, 1.0)
```
Wrong if: in a squint-test greyscale render the silhouette reads as a real-world catalogue object, or bevel highlights flicker as thin lines at 30 studs (the bevel is too small to read).

**Pet-sim cute**
```python
bpy.ops.mesh.primitive_cube_add(size=1); body = bpy.context.object
body.scale = (1.0, 1.1, 0.9); bpy.ops.object.transform_apply(scale=True)
s = body.modifiers.new("S", 'SUBSURF'); s.levels = 2       # or bevel 0.2 x 6 segs (DevForum 517174)
# head: same recipe, scale 1.0-1.5x body, overlapping the body by ~15%; ears/feet = separate bevelled cubes
# eyes sit BELOW the head's mid-height, spacing ~= 1 eye width apart; face painted in texture, not modelled
# feet: short cylinders / cups, 25-35% of body height, slight outward splay
# texture: paint base hue, darker belly (-15% value), top-down gradient (+10% top), cheek blush, eye highlights
# variants: SurfaceAppearance AlphaMode=TintMask with a near-white map; Golden/Rainbow = alternate ColorMap
```
Wrong if: the pet has a neck or long legs, the eyes sit at the vertical centre of the head (reads "realistic plush", not cute), or the colour is flat with no painted gradient (reads as clay, not PS99).

**Stud / blocky**
```python
GRID = 1.0; PLATE = 0.4                           # studs; classic brick 1.2 [DEFAULT, check target game]
def block(x, y, z, w, d, h):                       # every value snapped to the grid
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x + w/2, y + d/2, z + h/2))
    o = bpy.context.object; o.dimensions = (w, d, h); return o
# no bevel, flat shading; stud look = Roblox "Studs" material on top faces, or a baked stud normal decal
# PREFERRED: build in Studio with Parts (roblox-build-polished-structures + vault "Stud ground technique")
```
Wrong if: any coordinate is off-grid (`round(v/GRID*5) != v/GRID*5`), smooth shading appears, or studs are modelled as real cylinders on a mobile mesh (huge tri cost; use material or decal).

**Voxel**
```python
# Route A, voxelize a smooth blockout: Remesh in BLOCKS mode gives a uniform cell grid
m = o.modifiers.new("Vox", 'REMESH'); m.mode = 'BLOCKS'; m.octree_depth = 5   # 32 cells on the long axis
m.use_remove_disconnected = False
# Route B, author cells explicitly (mc-voxel / Blocky-Voxel skills): occupancy dict -> emit only exposed
# faces -> greedy-merge coplanar faces. Merge across colours by UV-mapping each merged quad onto a
# per-cell texture strip (my method, untested), or merge per colour only (standard greedy).
# colour: one texel per cell in a palette PNG, nearest sampling; 16-32 colours; shadow/mid/highlight per material
```
Wrong if: a voxel is visible as less than 2 screen pixels at gameplay distance (resolution too high; the sweet spot is 2–4 px per voxel [SRC]), a diagonal is smooth instead of stair-stepped, or the exported tri count is near 12 per voxel (no face culling).

**Flat-faceted low poly**
```python
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1)           # or cylinder with 5-8 sides
d = o.modifiers.new("D", 'DECIMATE'); d.decimate_type = 'DISSOLVE'; d.angle_limit = math.radians(15)
bpy.ops.object.shade_flat()
# jitter verts a little (10-20% of edge length) for a hand-cut look; one colour per face via palette UV
# 1 sun + strong ambient; mood comes from lighting and grading [SRC 80.lv]
```
Wrong if: Decimate COLLAPSE left needle triangles (shards under 5° angles), faces vary randomly in colour (noise, not facets), or the asset is smooth-shaded anywhere.

**Smooth palette (Synty-like)**
```python
smooth(o, 30)                                         # soft but crisp silhouette
img, uv = palette_image("Kit", KIT_SWATCHES)          # ONE image for the whole kit -> batching
paint_faces_to_swatch(o, material_index_to_swatch, uv)
# gradient strips: a 1xN row of a hue ramp; place a face's UVs along the strip to get a gradient for free
```
Wrong if: each prop ships its own texture (kills batching), or swatch UVs touch a cell edge (mip bleed: keep UVs at cell centres, cells ≥8 px).

**Hand-painted**
```python
# 1. UV by readable regions; straight islands; consistent texel density (Texel Density Checker add-on)
# 2. bake helper maps in Cycles to drive painting: AO + a top-down gradient + curvature
scene = bpy.context.scene; scene.render.engine = 'CYCLES'
bpy.ops.object.bake(type='AO')                        # into an Image Texture node made active
# 3. compose albedo in numpy: base * (0.75 + 0.25*AO) * lerp(0.85, 1.1, height) + edge_highlight
# 4. light direction fixed for the whole set (e.g. warm top-left), shadows hue-shifted cool [SRC 80.lv food]
```
Wrong if: painted light directions disagree between props, highlights sit on faces that face away from the chosen light, or noise reads as photo texture (hand-painted means big value shapes first, then sparse marks).

**Stylized PBR**: the hand-painted albedo above plus a baked normal (high-to-low; triangulate before baking [SRC]), roughness 0.5–0.8 with broad variation, and edge highlight from a curvature-driven mask. Wrong if roughness is uniform (reads plastic-CG) or the normal map carries detail smaller than about 4 texels at 51 px/stud.

**Semi-realistic collectible**: follow [[Test Fish - Coral Snapper (lessons 2026-11-15)]]. Loft from cross-sections (back, belly and width profile curves per station), superellipse rings, fins as solidified grids about 2% of length thick, UV as (along, around), numpy-painted scales with about 20 rows, normal map at half depth, one strong marking. Wrong if the depth:length ratio or head length is off by more than 10% versus the measured reference, or fins vanish edge-on.

**Realistic PBR**: measured dimensions (section 5), real bevel radii baked to normal, albedo within PBR ranges (metals metallic 1 and roughness 0.3–0.45; painted or wood 0.65–0.9 [SRC LPM]), 1024 SurfaceAppearance. Wrong if albedo has baked shadows, or the object looks right only under one light.

**Toon / cel**
```python
# bake the shadow ramp into albedo (Roblox has no toon shader): light vector L fixed per set
# per-vertex: band = 1 if dot(N, L) > 0.2 else 0  -> two-tone vertex colour or texture
inverted_hull(o, thickness=0.02 * max(o.dimensions))   # 1.5-3% of size [DEFAULT]
```
Wrong if the outline shows gaps at hard corners (the hull needs a smooth-normal copy or wider thickness), the hull z-fights the body (thickness too small for the camera distance), or the tri count doubled on dense scenery (outline only heroes).

**Toy / clay**: bevel width ≥20% of the smallest dimension, 4 segments; clay adds a Displace with a low-strength noise (Voronoi/Clouds, strength 1–3% of size) and keeps the result smooth. Wrong if surface noise survives decimation as triangle crumple (decimate first, displace in the texture or normal instead).

---

## 3. Subject recipes

Each subject: budget (section 1), views needed, build order, and three common failures.

### Animals and pets
- **Views:** strict side profile (the key one), front, top (body width is the most guessed dimension), 3/4 for volume; plus a walk-cycle photo set if it will animate.
- **Build:** measure body length, height at shoulder, head length/body length, leg length/shoulder height → torso block (box or loft) → head as a separate volume overlapping → legs as tapered boxes with knee/hock loops if rigged → tail and ears → merge or keep separate for rigid animation → stylize (section 2) → UV → paint.
- **Fails:** (1) the silhouette is unreadable as the species (proportions matter more than detail [SRC Polylusion]); (2) legs attached under the body centre instead of at the shoulder and hip corners; (3) no edge loops at the joints, so it collapses when rigged.

### Fish and sea life
- **Views:** side (identity), top (width), front (cross-section shape), fin close-ups.
- **Build:** cross-section loft (Coral Snapper method) → fins as thin solidified grids → eye UV azimuthal → paint.
- **Fails:** (1) needle tail lobes that vanish edge-on; (2) a dark gill seam reads as a mask; (3) a wave on one bone kinks the mesh (spread it 0.12-cycle lag per bone, ≤16°).

### Trees
- **Views:** whole-tree side photo with a person or known object for scale; crown width/height; bark and leaf close-ups.
- **Crown spread (width ÷ height)**: acacia ≈1.5, oak ≈1.2, round ≈0.75, conifer ≈0.5 [SRC treegen, measured from photos].
- **Build:** trunk spine with a forking option (acacia 2–4 low limbs) → recursive branches toward a crown hull → foliage clusters at branch tips only (never floating) → three leaf tones by exposure (sun side light) → merge to two meshes (bark and foliage), vertex coloured → LOD0/1/2.
- **Fails:** (1) foliage blobs floating off branch ends; (2) a uniform lollipop crown (no species silhouette); (3) alpha leaf cards everywhere (overdraw on mobile; prefer opaque clumps; one atlas for all foliage [SRC DevForum 3171224]).

### Rocks and cliffs
- **Build (the tested-in-code stack from Stylized-Rock-Blender):** Subsurf → Displace (Voronoi-F2-F1 multifractal, size 4, strength 1.0 cliff / 0.7 boulder / 0.4 pebble) → second Displace (size 3, half strength) → Decimate collapse (0.1 / 0.25 / 0.6) → Decimate planar 15° → Smooth 0.5 ×4 → Bevel 10% angle-limited at 20°, 1 segment → Weighted Normal → Triangulate → final collapse 0.7. Then palette or top-down moss gradient (top faces greener).
- **Views:** none strict; 3–5 photos for planar break style.
- **Fails:** (1) a blobby potato with no planes (needs the planar dissolve); (2) the same rock rotated everywhere (make 3–5 variants and an instanced MeshId); (3) the base floats (sink 10–20% into the ground).

### Plants, grass, flowers
- **Build:** a single leaf from one quad subdivided once or twice → duplicate around a centre with rotation and scale jitter → clumps for density (an ivy section was 46 tris [SRC DevForum 3171224]) → one atlas, padded "invisible rectangles" with spare space.
- **Fails:** (1) alpha dead space bigger than the leaf (overdraw matters more than tris [SRC]); (2) inconsistent texel size between plants on the atlas; (3) flat cards visible edge-on from the gameplay camera.

### Tools (pickaxe, hammer, net, rod)
- **Views:** side (profile), front (thickness), top; one held-in-hand photo for grip position.
- **Build:** grip cylinder 8 sides along +Y (or the project's handle axis) with the origin at the grip centre → head from cube with bevel → exaggerate the head 1.3–1.6x for sim style → one Handle part in Roblox, Tool.Grip tuned.
- **Fails:** (1) the origin isn't at the grip, so it's held by the head; (2) the handle is too thin to read at 30 studs (≥0.25 stud thick [DEFAULT]); (3) the head is too small next to an avatar (check against a 5-stud R15 rig).

### Weapons
- **Views:** strict side (blade or barrel), top for thickness, front for guard width; museum photos (Met arms and armor are public domain).
- **Ratios example (LPM):** gladius 0.6–0.7 m, blade width 0.05, guard width 1.5x blade. Blade from a 7–9-point outline sweep [SRC LPM].
- **Build:** silhouette outline in side view → extrude to thickness → bevel edges → guard/grip/pommel as separate lathe pieces (8–12 sides) → merge.
- **Fails:** (1) a bore or cylinder modelled on the wrong axis (declare the axis per part [SRC mc-voxel axis contract]); (2) painted-on holes instead of real recesses at muzzles; (3) a paper-thin blade invisible from the front.

### Props and furniture
- **Views:** front, side, top, and **back/underside** (the parts a photo never shows; label them inferred).
- **Build:** real dimensions (0.28 m per stud; a chair seat is about 1.6 studs high) → blockout → supports actually touch the floor and each other → thickness that reads (≥0.15 stud) → palette or trim.
- **Fails:** (1) floating parts or legs not touching; (2) scale wrong against the avatar; (3) a CC0 scan used as-is (150k tris, mm units: see section 5.3).

### Food
- **Views:** side and top; close-ups of the surface (crispy, glazed, sliced).
- **Build:** break into parts (bun, patty, layers) → each part a simple primitive with a soft bevel → slight wonkiness (rotate layers 2–5°) → **paint light into the albedo** with a fixed direction, warm highlights, cool shadows, coloured cast and bounce shadows [SRC 80.lv food] → reuse or mirror UVs for repeated elements.
- **Fails:** (1) over-detailing so it reads noisy; (2) perfectly symmetric layers (looks CG); (3) a desaturated real-food palette (food in games is pushed warmer and more saturated).

### Vehicles
- **Views:** a true blueprint set (side, front, rear, top) at one scale; wheel close-up; your own photos beat web ones for hidden parts [SRC 80.lv vehicle].
- **Build:** wheelbase, track and wheel diameter first (they set every proportion) → body blockout with all wheels on one ground line → panels → separate objects for wheels, doors and steering with pivots at their real axes → for toy or sim style, keep real height/width and compress length to about 0.73x (vault "Car modelling recipe") → simple collision.
- **Fails:** (1) proportions drift from the blueprint; (2) wheel wells cut through the full width; (3) the steering wheel blocks the gauges, or interiors that will never be seen get modelled.

### Buildings and modular kits
- **Views:** elevations (front, side, rear) for real buildings; for kits, a top-down layout and an avatar-height eye view.
- **Build:** choose a grid (5, 7.5 or 16 studs [DOC]) → minimum kit (wall, corner, door, window, floor, roof) → pivot at the forward lower corner → every size a multiple of the smallest → square trim sheet, one SurfaceAppearance shared → test snapping at 0/90/180/270° → doors ≥ avatar height + 2 studs [DEFAULT].
- **Fails:** (1) inconsistent pivots, so pieces overlap when rotated [DOC]; (2) roof or corner gaps; (3) unique textures per wall instead of a trim (90% of the Beyond the Dark station used a few trim sets [DOC]).

### Materials and surfaces
- **Sources:** ambientCG and Poly Haven (CC0; both APIs tested), Roblox MaterialVariant for tiling surfaces.
- **Rules:** albedo with no lighting (PBR); roughness variation sells it; normal maps OpenGL for Roblox; padding 4–8 px at 2K [SRC omer-metin texture-art]; stylized surfaces can skip normal and roughness and use only a strong albedo [SRC 80.lv optimisation].
- **Fails:** (1) a DirectX normal (green inverted) imported to Roblox; (2) texel density mismatch between neighbours; (3) visible tiling (use MaterialVariant organic tiling or decals [DOC]).

---

## 4. Style failure gate (run before showing anything)

1. Greyscale squint at the gameplay pixel size: identity readable? (silhouette carries about 70% [SRC RocketBrush heuristic])
2. Primary, secondary and tertiary shapes present in that order, and no tertiary detail smaller than about 4 texels or 0.1 stud at the gameplay distance.
3. One edge language across the set, with the same bevel ratio on every prop.
4. One light direction in everything painted.
5. Evaluated tris within budget; vertex count checked; one material; UVs in 0–1.
6. Matches the reference ratios within 5% (section 5.2), or the deviation is a deliberate style exaggeration that is written down.

---

## 5. References: gathering, sheets and measuring

### 5.1 Free sources tested from this laptop (2026-11-15 to 2026-11-18)

| Source | What | Licence | Access tested | Result |
|---|---|---|---|---|
| **Wikimedia Commons API** | photos, blueprints, line drawings | per file; filter CC0/PD/CC BY/BY-SA | `action=query&generator=search&prop=imageinfo&iiprop=url|size|extmetadata` | Works, no key. **Request `iiurlwidth` at a standard step (…500, 960, 1280, 1920, 3840)**: non-standard sizes or originals hit HTTP 429 (Wikimedia now rejects non-standard hotlink sizes, phab T414805). The existing `fetch_refs.py` has a 429 backoff |
| **Openverse API** | Flickr + Commons + museums aggregated | `license_type=commercial,modification` | `api.openverse.org/v1/images/?q=` | Works anonymously; returned CC BY and BY-SA red-fox side views |
| **iNaturalist API** | research-grade animal and plant photos | `photo_license=cc0,cc-by,cc-by-sa` | `/v1/observations?taxon_name=` | Works; 13,665 red-fox observations; `square`→`large` gives 1024 px. **No view metadata**: you get 3/4 nature shots and must pick views by eye |
| **GBIF** | occurrence images | `license=CC0_1_0` | `/v1/occurrence/search?mediaType=StillImage` | Works; 27,502 CC0 fox records (images hosted by iNat) |
| **Met Museum API** | arms, armour, objects, furniture | Public domain filter | **v1 search retired 2026-10-01**; use `/public/collection/v1.1/search?isPublicDomain=true&hasImages=true&q=` | v1.1 works: 10,008 PD swords |
| **Smithsonian Open Access (EDAN)** | 5M+ CC0 images | CC0 | `api.si.edu/openaccess/api/v1.0/search?api_key=DEMO_KEY` | Works; DEMO_KEY is 30 requests/hour and 50/day per IP; get a free api.data.gov key (1,000/hour) |
| **Smithsonian 3D API** | CC0 3D scans (≈3.5k) as GLB | CC0 | `3d-api.si.edu/api/v1.0/content/file/search?q=&file_type=glb` | Works, no key. Qualities Thumb/Low/Medium/High/AR. Downloaded a 1750s side chair (Low, 0.74 MB, 150k tris) |
| **Sketchfab API** | style study, measure tri counts | per model | `api.sketchfab.com/v3/search?type=models&q=` | Search works anonymously and returns `faceCount`, `vertexCount` and licence. **Study only**: CC-BY downloads need OAuth (not tested), and most are portfolio scenes |
| **Poly Haven API** | CC0 models, HDRIs, textures | CC0 | `api.polyhaven.com/assets?t=models` | Works; 85 furniture models |
| **ambientCG API** | CC0 PBR materials | CC0 | `ambientcg.com/api/v2/full_json?q=` | Works |
| Unsplash, Pexels | photos | own licences | search without a key | **401**: need a free API key each |
| NASA 3D Resources | spacecraft and planet models | mostly PD | github.com/nasa/NASA-3D-Resources | Reachable |
| Roblox Creator Store | genre style study (PS99 pets etc.) | Roblox terms | Studio Toolbox, insert and inspect | Study only: measure tris and proportions, never ship |
| Blueprint sites (the-blueprints.com, drawingdatabase) | vehicle orthographics | site terms, mostly study-only | not tested | Use for measuring, not redistribution |

### 5.2 Measuring proportions (rules from dsh-skill-blender-modeling, which measured them in Blender)
- **Calibrate each view on its own.** Orthographic views do *not* share one px-per-mm by default. Three strictly orthographic cameras at ortho_scale 4/8/2 gave 0.48/0.24/0.96 px/mm. Fit `px = cx + s·u` per view by least squares.
- **Use at least 3 known features per view.** Two points always fit perfectly (residual 0), so they cannot detect perspective. Thresholds: in-view residual >2% means perspective or a bad pick; a shared dimension converted to mm differing >3% between views means the views are incompatible; a px/mm difference >1% between views means different scales, which is **not** perspective.
- **Perspective photo error across depth ≈ Δz/(D+Δz).** At a camera distance of 8 m, depth offsets of 0.5 m, 1 m and 3 m give −5.9%, −11.1% and −27.3%. Measure only features at the same depth as the scale bar.
- **A 4-point homography only corrects one plane.** Off-plane errors measured 52 mm at 0.05 m, 211 mm at 0.2 m and 543 mm at 0.5 m.
- **Two pieces of evidence for shape:** bbox numbers versus the spec, and same-camera overlay renders. IoU is a single-view silhouette check only.
- **Axis contract** (mc-voxel): state each cylinder or bore's axis before modelling; front ortho looks along X, side along Z, top along Y. Never infer an axis from the biggest visible circle.

### 5.3 The tested reference pipeline (tools in `Assets\03 Blender and 3D\tools`)

| Step | Tool | Command | Tested result |
|---|---|---|---|
| A. Real object exists as a CC0 scan (chair, statue, skull, vehicle, artefact) | `ortho_sheet.py` (new) | search the Smithsonian 3D API → download the Low GLB → `blender -b --factory-startup -P ortho_sheet.py -- model.glb out_dir` | Renders true front/back/side/top at **one** ortho scale and prints dimensions, ratios and stud sizes. The chair's side view is a perfect profile. **Trap:** this scan's units were mm (957 "m" tall), so check whether height ≈ the real size and scale by 0.001 when needed |
| B. Photo views by keyword (objects, buildings) | `ref_views.py` (new) | `python -I ref_views.py "subject" out --views side,front,top,back --per 3` | Commons + Openverse, licence-filtered, `sources.json` for credit, 2×2 sheet on neutral grey with a 10% grid and a silhouette box. **Finding:** keyword "back view" returned a pub called The Red Fox. Keyword search cannot classify views, so the agent must look at every image and pick |
| C. Animals and plants | `ref_views.py ... --inat` or `fetch_refs.py` | iNaturalist or Commons | Works; same rule: pick strict side and front frames by eye and reject 3/4 shots for measuring |
| D. Contact sheet of a folder | `ref_sheet.py` (existing) | `python ref_sheet.py refs\x sheet.png` | Existing, from the fish test |
| E. Profile measurement | `measure_ref.py` (existing) | `python measure_ref.py side.png <real_length_mm> 40` | Prints top and bottom silhouette in mm at 40 stations (built the Coral Snapper loft) |
| F. Background removal for photo silhouettes | rembg (MIT, 25k stars) | **not installed**: ask before installing | The silhouette box is "unreliable" (fill >85%) on busy photos; keyed images or blueprints are needed |

**Arranging a sheet in Blender:** load each view as an Image Empty (`bpy.data.objects.new(name, None)`, `empty_display_type='IMAGE'`, `data=image`), then rotate front to (90°,0,0), side to (90°,0,90°) and top to (0,0,0), scale so the measured anchor equals its real length in studs, and set `empty_image_side='FRONT'` and `show_empty_image_perspective=False`.

**Reference board apps:** BeeRef (GPL, free; .bee files are SQLite with an `items` table and an `sqlar` table of images, so an agent can generate a board by writing SQLite), Kanvaz (MIT, offline, also loads 3D models and PureRef boards), PureRef (closed). For AI-generated multi-view concept sheets: generate one master front image first, then derive the other views from it on a neutral grey background, one image per call, and add scale text locally afterwards [SRC four-grid-character-board; its licence forbids reuse, so the method only is noted here].

### 5.4 Sketchfab tri-count survey (24 most-liked per query, 2026-11-15)

| Query | p25 | median | p75 |
|---|---|---|---|
| pet simulator | 920 | 2,759 | 63k |
| roblox pet | 2,008 | 5,662 | 53k |
| low poly rock | 3,076 | 6,683 | 40k |
| low poly chest | 2,882 | 6,518 | 73k |
| hand painted sword | 2,241 | 7,204 | 20.7k |
| low poly fox | 2,090 | 8,273 | 54.6k |
| low poly sword | 8,124 | 15,346 | 44.8k |
| low poly fish | 9,632 | 21,422 | 63.7k |
| low poly tree | 12,533 | 47,526 | 151k |
| low poly car | 19,505 | 44,458 | 108k |
| stylized house | 14,137 | 80,147 | 235k |
| toon shaded character | 41,440 | 145,204 | 667k |

Lesson: only "pet simulator", "hand painted" and the p25 of small props look like real mobile assets. Everything else is a scene or portfolio piece. faceCount is assumed to be triangles (unverified).

---

## 6. GitHub repos read for this note (25) and what each contributes

| Repo | Licence | Useful technique |
|---|---|---|
| jakuza0ae/roblox-ugc-skill | MIT | Offline snapshot of Roblox avatar docs (2026-10-13) with `rules.json`: accessory 4k, body part budgets, attachments; PASS/FAIL/NOT_CHECKED evidence discipline |
| sixtysevenlf/dsh-skill-blender-modeling | MIT (derived) | Multi-view calibration script and thresholds (section 5.2); "faceted armour must not get SubSurf"; bmesh over `bpy.ops` headless |
| spawnroadbrainrot365-gif/Blocky-VoxelSkill | none | Chunky voxel grammar: limb width 12–16% of length, 3-segment stepped taper (38/32/30% length, 100/80/60% width), oversized joint blocks 1.3x, staircase membranes, under 3k faces |
| Love0118/mc-voxel-skill | none | ASCII-blueprint → voxel item; axis/depth contract; 4 depth roles (body, inset, thin, raised); ≤12 colours; 4-neighbour connectivity checks |
| dcc-mcp/dcc-asset-smithsonian3d | MIT | Smithsonian 3D search, Voyager derivatives, download with licence descriptor |
| cyanheads/smithsonian-mcp-server | Apache-2.0 | MCP over 14.5M Smithsonian records, CC0 image retrieval (needs api.data.gov key) |
| andreglegg/treegen | none | Species crown ratios, fork and curtain rules, leaves only at branch tips, merge to bark + foliage vertex-coloured, LOD node names, tri tiers 1k/3k/7k |
| mertnizamoglu/Stylized-Rock-Blender | GPL-3.0 | The exact rock modifier stack (section 3) |
| hansagames/carvers-guide | MIT | Headless glTF → 5 ortho views scaled to a block, Freestyle edges, DPI-exact output |
| lurenjia-l/dsh-blender-stylized-shading (+ Stylized-Shading-Tools) | none / GPL | Blender NPR node pipeline (Shader-to-RGB ramp, rim, AO, lightgroups). Blender-only: bake its result to albedo for Roblox |
| amusingimpala75/wikimedia-commons-downloader | none | Rust category downloader with rate-limit delays (self-described "vibe-coded") |
| LuFlo/low-poly-tree-generator | GPL-3.0 | Skin-modifier trunks + ico/cube leaves (skin modifier can drop faces) |
| omer-metin/skills-for-antigravity | Apache-2.0 | `voxel-art` (resolution by use case, 2–4 px per voxel, greedy meshing 95% cut, character voxel heights), `texture-art` (texel density 512 px/m third-person, padding, trim sheets), `art-consistency`, `environment-art` |
| mordor-forge/trident-mcp | Apache-2.0 | Image → multiview → mesh (paid Tripo API): front + one more view is enough for their solver |
| JonFermin/cadsmith | MIT | Parametric build123d models, mechanism clearance sweeps (for functional props) |
| pandabearemoji/LODService | MIT | Roblox runtime/baked LODs: vertex clustering vs quadric simplification (13k → 10k / 6k), billboard imposters |
| James0384/grok-ortho-reference-generator-blender | MIT | Generates front and side refs via paid xAI API, auto-imports as Image Empties at correct rotation |
| IuriiKruglov/UVShellGapOverlay | GPL-3.0 | UV padding in pixels, texel density per shell, overlap and flip detection (Blender 3.6–5.3) |
| MonumentalSystems/Atlas-Agent-Teams | MIT | Generic modelling primer (low value) |
| solcat1007/solcat-skills | none | Budget table (mobile main object 500–3,000 faces), modifier order, boolean fixes |
| p4inz-code/kanvaz | MIT | Offline reference board with 3D cards and typed links |
| mrven/Blender-Texel-Density-Checker | GPL-3.0 | Calculate, set and copy TD; checker and TD-to-vertex-colour; install from Blender Extensions |
| rbreu/beeref | GPL-3.0 | Scriptable reference board (SQLite format) |
| mariozhaofan-pixel/four-grid-character-board | all rights reserved | Master-image anchored multi-view generation (method noted, not cloned) |
| danielgatis/rembg | MIT | Background removal for silhouettes (not installed) |

### Cloned to `C:\Users\Eriol\skills-library\styles-subjects\` (depth 1, `.git` removed, nothing run or installed)
- `jakuza0ae_roblox-ugc-skill`: Roblox UGC and avatar spec corpus with preflight scripts.
- `sixtysevenlf_dsh-skill-blender-modeling`: calibrated multi-view reference fitting and the measurement gates (Chinese with English references).
- `spawnroadbrainrot365-gif_Blocky-VoxelSkill`: numeric chunky-voxel creature grammar.
- `Love0118_mc-voxel-skill`: reference → voxel blueprint pipeline with axis contract and overlay compare.
- `dcc-mcp_dcc-asset-smithsonian3d`: Smithsonian CC0 3D search and download skill.
- `cyanheads_smithsonian-mcp-server`: Smithsonian Open Access MCP server (source only).
- `andreglegg_treegen`: species-accurate stylized tree generator (JS) and its rules.
- `mertnizamoglu_Stylized-Rock-Blender`: stylized rock modifier stack add-on.
- `hansagames_carvers-guide`: headless orthographic reference renderer.
- `lurenjia-l_dsh-blender-stylized-shading`: NPR shading skill for Blender stills.
- `omer-metin_skills-for-antigravity`: voxel-art, texture-art, art-consistency and environment-art references (whole pack).
- `IuriiKruglov_UVShellGapOverlay`: UV padding and texel-density overlay add-on.
- `LuFlo_low-poly-tree-generator`: skin-modifier low-poly tree add-on.
- `solcat1007_solcat-skills`: Blender modelling budgets and modifier-order cheat sheet.
- `pandabearemoji_LODService`: Roblox LOD and imposter plugin source.

Not cloned: four-grid (licence), Texel Density Checker (156 MB; install from Blender Extensions), BeeRef, Kanvaz and rembg (apps, install on request), trident and grok-ortho (paid APIs), cadsmith, Atlas, the wikimedia downloader (low value), and p4inz 3d-ref-skills (already in the library).

---

## 7. Open questions and what to test next
- Confirm in Studio that a vertex-colour gradient survives FBX import on a MeshPart with SurfaceAppearance Overlay (the DevForum says yes; not tested here).
- Confirm that an inverted hull with UVs on a black swatch renders correctly with DoubleSided off on mobile.
- Measure a real PS99 or Adopt Me pet from the Creator Store (tris, head:body ratio, eye height) to replace the [DEFAULT] cute ratios.
- Benchmark one crate in six styles with the section 2.3 skeletons, at the same camera, and keep the approved one per style as the canonical example.

## Sources
Roblox docs
- https://create.roblox.com/docs/art/modeling/specifications
- https://create.roblox.com/docs/art/modeling/texture-specifications
- https://create.roblox.com/docs/art/modeling/surface-appearance
- https://create.roblox.com/docs/performance-optimization/improve
- https://create.roblox.com/docs/parts/meshes
- https://create.roblox.com/docs/reference/engine/enums/RenderFidelity
- https://create.roblox.com/docs/art/modeling/export-requirements
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets
- https://create.roblox.com/docs/tutorials/curriculums/environmental-art/assemble-an-asset-library
- https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments
- https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture
- https://create.roblox.com/docs/players/tools
- https://create.roblox.com/docs/avatar/rigid-accessories/specifications (via the roblox-ugc corpus)
- https://create.roblox.com/docs/avatar/character-bodies/specifications (via the roblox-ugc corpus)

Roblox DevForum
- https://devforum.roblox.com/t/517174 (Creating Simulator-Styled Pets in Blender)
- https://devforum.roblox.com/t/2882620 (How are modern simulator pets made?)
- https://devforum.roblox.com/t/3048637 (How do you make pets for a simulator game)
- https://devforum.roblox.com/t/1468850 (How to make pets in Blender)
- https://devforum.roblox.com/t/3050119 (Vertex Colored Meshes using Blender and Studio)
- https://devforum.roblox.com/t/361005 (Cel/toon shading with Blender)
- https://devforum.roblox.com/t/1851704 (Adding a toon shader; Highlight limit)
- https://devforum.roblox.com/t/4526697 (Feature request: native cel shading)
- https://devforum.roblox.com/t/3950556 (Outline technique with variable thickness)
- https://devforum.roblox.com/t/1124673 (Ultimate Guide to Stylized Trees)
- https://devforum.roblox.com/t/3171224 (Texture atlases for foliage)
- https://devforum.roblox.com/t/1229799 (Stylized cartoon rocks)
- https://devforum.roblox.com/t/197600 (Good triangle count for a mesh)
- https://devforum.roblox.com/t/2167959 (Lighting settings for cartoony style)
- https://devforum.roblox.com/t/4515374 (Solid modeling on meshes, Fragment and Sweep APIs)
- https://devforum.roblox.com/t/4218799 (LODService)

Art breakdowns and references
- https://80.lv/articles/optimization-of-stylized-game-assets
- https://80.lv/articles/stylized-production-tips-and-tricks
- https://80.lv/articles/the-craft-of-hand-painted-food-for-games/
- https://80.lv/articles/vehicle-production-for-games/
- https://80.lv/articles/the-secrets-of-low-poly-visuals-in-unreal-engine-4
- https://80.lv/articles/the-drunk-lake-inn-stylized-environment-breakdown (search summary)
- https://80.lv/articles/creating-a-stylized-leather-bag-prop-in-maya-zbrush-substance-3d-painter (search summary)
- https://blog.habrador.com/2018/08/stylized-graphics-fortnite-sea-of-thieves.html
- http://wiki.polycount.com/wiki/Polygon_Count
- https://polycount.com/discussion/comment/1961384 (top-light gradient bake, Dota 2 method)
- https://rocketbrush.com/blog/shape-language-in-game-character-design-how-to-make-characters-readable-and-consistent
- https://steveyang.readthedocs.io/Modeling/123/
- https://gdcvault.com/play/1024268/ (Overwatch art direction)
- https://gamedeveloper.com/art/video-developing-the-stylized-art-of-i-fortnite-i-
- https://polylusion-games-site.pages.dev/blog/low-poly-modeling-guide
- https://www.mojo-nation.com/?p=29382 (Adopt Me pets: cup feet, big eyes)
- https://themattempire.gitbook.io/documentation/asset-creation/the-crate-series/palette-and-gradient-texturing
- https://papaya-games.itch.io/duck-in-town/devlog/73530/blazing-fast-rendering-with-a-single-material-per-scene
- https://www.theseus.fi/bitstream/handle/10024/107534/Thesis_ZuzanaBubenova.pdf (hand-painted value gradients)

Reference sources and APIs
- https://commons.wikimedia.org/w/api.php
- https://www.mediawiki.org/wiki/Common_thumbnail_sizes
- https://api.openverse.org/v1/
- https://api.inaturalist.org/v1/
- https://api.gbif.org/v1/
- https://collectionapi.metmuseum.org/public/collection/v1.1/search
- https://api.si.edu/openaccess/api/v1.0/
- https://3d-api.si.edu/api/v1.0/
- https://3d.si.edu/cc0
- https://api.data.gov/docs/developer-manual/
- https://api.sketchfab.com/v3/search
- https://api.polyhaven.com/assets
- https://ambientcg.com/api/v2/full_json
- https://github.com/nasa/NASA-3D-Resources

GitHub repos: all 25 listed in section 6 (https://github.com/<owner>/<repo>).
