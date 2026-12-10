---
tags: [roblox, blender, texturing, uv, shading, pbr, surfaceappearance, colour, baking, mobile, stylized]
date: 2026-11-15
status: research note v2 (all code blocks run in Blender 4.5 on 2026-11-18)
scope: Blender 4.5 / 5.x via bpy -> Roblox, mobile first
---

# Texturing, UVs, Shading and Colour

This is the doctrine for an AI 3D artist that drives Blender through Python and ships to Roblox, mobile first. It adds to the five installed skills (`blender-retopology-uv`, `blender-texture-baking`, `blender-texturing`, `blender-pbr-materials`, `blender-stylized-npr`) and doesn't repeat them. Those skills already have the measured PBR value table, the ORM and engine packing table, the bake artifact table, `smart_material.py`, `bake_maps.py`, `texel_density.py`, `uv_pack.py` and `toon_setup.py`. This note covers what they leave out: Roblox-specific numbers, a texel density system in studs, pixel-exact margins, distortion QA code, per-material layer recipes, stylized shading that survives Roblox's lack of custom shaders, colour craft, and mobile memory.

Labels: **[Roblox doc]** comes from official Roblox creator-docs (the repo is cloned locally). **[Blender manual]** comes from docs.blender.org (5.3 manual). **[Polycount]** comes from the Polycount wiki. **[forum]** is a DevForum or community claim. **[unverified]** is not confirmed by a primary source. **[my rule]** is a derived heuristic, so test it.

---

## 0. The 14 rules that matter most

1. **The 1024 cap is real.** SurfaceAppearance maps max at 1024×1024 [Roblox doc, texture-specifications "UV mapping"]. The 4096 figure on the same page applies to general uploaded images. Author at 2048 if you like, but always ship 1024 or less.
2. **Roblox's texel density baseline is about 51 px/stud** (256 px per 5 studs, 512 per 10, 1024 per 20) [Roblox doc]. Built-in Part materials run at **128 px/stud** (1024 per 8 studs). Terrain runs at **64 px/stud**. A prop sharper than 128 px/stud is wasted memory next to Roblox materials.
3. **One UV set, everything in 0–1, overlaps allowed, one material per mesh** [Roblox doc]. Mirrored or stacked UVs are free on Roblox. Unique baked AO on stacked islands is not.
4. **Normal maps must be OpenGL (Y+) tangent space, and the mesh must export with tangents.** Byte 127 is a zero component [Roblox doc, MaterialVariant.NormalMap]. Blender bakes OpenGL by default, so never flip G for Roblox.
5. **Padding per side, in pixels: 256→2, 512→4, 1024→8, 2048→16. The gutter between islands is 2× that** [Polycount]. Roblox can downsample at runtime, so bake to 1024 with **16 px** padding [my rule].
6. **Every hard edge must be a UV seam** (tangent-space normal maps) [Polycount]. Triangulate before baking, the same way the export will be triangulated.
7. **Albedo: dielectrics stay between sRGB 30–50 and 240. Raw metal uses 180–255. Metallic is 0 or 1, with greys only on transition pixels** [Adobe PBR Guide]. No lighting goes in albedo for realistic sets. For stylized sets, paint a subtle gradient (§5.3).
8. **Memory depends on pixel count, not file size. 1024² costs 4× as much as 512²** [Roblox doc, performance]. Ship roughness and metalness at ½ or ¼ of the colour resolution, and skip a metalness map when it would be all 0 (Duvall Drive shipped a 1024 normal, 512 colour, 256 roughness and no metal) [Roblox doc].
9. **Tint, don't duplicate.** `SurfaceAppearance.Color` multiplies the ColorMap at zero performance cost [Roblox doc]. Author tintable maps in near-white greyscale, and use `TintMask` or `Overlay` alpha for partial tint.
10. **Identical SurfaceAppearances batch and different ones don't** [Roblox doc, performance]. Prefer one shared trim or atlas SA across many meshes over many unique 1:1 sets.
11. **Value first, hue second, saturation last.** Check every texture in greyscale and at thumbnail size (64 px) before calling it done.
12. **Shadows shift hue: cool (toward blue or purple) in shade, warm in light.** Never darken by adding black or grey. Ramps step **about 10–20° of hue per swatch** [Slynyrd].
13. **The cheapest stylized prop has no texture at all.** FBX vertex colours × MeshPart.Color (set to white) on a built-in material. Bake AO and hue-shifted top light into the vertex colours (§2.6, tested code) [Roblox staff article].
14. **Bake base colour through Emission, never `DIFFUSE`+`COLOR`.** The diffuse colour pass is black wherever Metallic = 1 (measured in 4.5).

---

## 1. UVs

### 1.1 Roblox UV hard rules
| Rule | Source |
|---|---|
| One UV set per mesh. Studio ignores extra UV maps | [Roblox doc] texture-specifications |
| All UVs inside 0–1 | [Roblox doc] |
| Overlapping UVs allowed | [Roblox doc] |
| Max UV texture space 1024×1024 | [Roblox doc] |
| One material per mesh (multi-material FBX gets split or merged on import) | [Roblox doc] "Single material" |
| Mesh must carry tangents or the normal map does nothing | [Roblox doc] MaterialVariant.NormalMap |
| MaterialVariant tiles by `StudsPerTile` and ignores mesh UVs. `MaterialPattern` Regular (0) = ordered, Organic (1) = less repetition | [Roblox doc] enum MaterialPattern |
| SurfaceAppearance replaces `MeshPart.TextureID`. Delete leftover TextureIDs after applying a shared SA or duplicate textures load | [Roblox doc] Duvall Drive |

Consequence: tiling textures (U beyond 0–1) are **not** available through SurfaceAppearance. For tiling surfaces, use MaterialVariant on Parts/MeshParts, or a trim sheet whose strips run the full 0–1 width of U [my rule].

### 1.2 Seam placement by object type
| Object | Seams go | Unwrap method | Notes |
|---|---|---|---|
| Hard-surface box/panel | every edge > ~60° (also marked sharp), back/bottom edges first | Angle Based on seams, or Smart UV Project 66° (then fix) | Straighten rectangles (Follow Active Quads, `EVEN` or `LENGTH_AVERAGE`). Orient panels axis-aligned so pixels and decals line up [Polycount] |
| Cylinder / pipe / handle | one straight seam along the least-seen side (back or under), plus a loop seam at each cap | cylinder: unwrap, then straighten to a rectangle; caps: planar | A straight rectangle strip means a trim-able, distortion-free island. Caps get a circle island |
| Sphere / rock / organic blob | a single cut along the least visible meridian (organic rock: zigzag along natural cracks) | Minimum Stretch (SLIM, 4.3+) | Minimize Stretch afterwards. Accept small islands over distortion |
| Character body | under the arms, inner legs, down the back, around the wrists/ankles (hidden), behind the ears, back of the head under the hair | Minimum Stretch or Angle Based | Face island biggest (scale ×1.5–2 texel density). Mirror the left/right halves only if no asymmetric decals are needed |
| Blocky R15 / R6 Roblox body part | box seams on the back and inner faces | cube projection, then straighten | Front faces get the most UV space |
| Cloth / clothing | along real garment seams (side seams, inseams, shoulders) | Minimum Stretch | Real seams hide UV seams for free |
| Foliage card | none (planar) | Project from View / planar | Alpha cutout `Transparency` mode with Transparency = 0 (§2.3) |
| Thin trims (rails, frames) | split into length strips | Follow Active Quads | Map to trim sheet strips (§1.6) |

General laws:
- **Hide seams where the camera and lighting aren't.** Roblox accentuates normal-map seams [Roblox doc]. Put them on concave corners, under overhangs, and where colour changes anyway.
- **More seams = less distortion but more vertices.** A UV seam splits vertices: one 3D vert becomes N verts. On mobile this is cheap compared to a texture; accept it.
- **Keep island borders straight** where possible. Straight edges survive LOD reduction and mip filtering with fewer visible seams [Polycount, Texture Coordinates].
- Human-readable layout (upright islands, grouped by part) beats auto-pack for anything hand-painted [Polycount, quoting pior].

### 1.3 Texel density for Roblox

The px/stud equivalents of Roblox's own numbers:

| Reference | Pixels | Span | px/stud |
|---|---|---|---|
| Roblox prop guidance 5×5 | 256 | 5 studs | **51.2** |
| Roblox prop guidance 10×10 / 20×20 | 512 / 1024 | 10 / 20 | **51.2** |
| Avatar PBR budget (256 per 2×2×2 unit) | 256 | 2 | 128 |
| Built-in Part materials | 1024 | 8 | **128** |
| Terrain materials | 512 | 8 | 64 |

Targets [my rule, derived from the table above]:
| Asset class | px/stud | Map size for a 4-stud prop | Notes |
|---|---|---|---|
| Background / far props, big kit pieces | 26–40 | 128–256 | match terrain or lower |
| Standard props (default) | **51** | 256 | Roblox's own guidance |
| Interactable / held / near-camera props | 64–102 | 256–512 | tools, shop items, pickups |
| Hero (thumbnail subject, character face) | up to 128 | 512–1024 | never above the 128 Part materials |
| Avatar items | 128 (per Roblox budget) | | non-albedo maps ≤ 256 for rigid accessories [Roblox doc] |

Spread rule: within one asset keep island density within ±25% (trim-sheet tolerance [Beyond Extent]). Across a scene keep everything within 2× of the scene target. Faces get up to 2× [my rule].

Stud ↔ metres: Roblox's units page defines **1 stud = 28 cm (0.28 m)** for physics [Roblox doc, physics/units]. For textures, what matters is how big the mesh lands in studs after import, and that depends on the import scale. Measure density in **px per Blender unit** and convert with your export scale. With the common workflow where 1 Blender m exports as 1 stud, px/m = px/stud [unverified for your exact import settings; check one known-size cube].

Formula (same as Texel Density Checker and TexTools): `TD = texture_px × sqrt(UV_area) / sqrt(world_area)` in px per unit (repos read: mrven `archive/source/...py`, TexTools `op_texel_density_get.py`).

### 1.4 Padding, margins and packing in pixels
| Res | Padding per side [Polycount] | Gutter between islands | Blender `margin` (FRACTION method) = pad/res | Bake `margin` px [my rule, survives 1–2 runtime downsamples] |
|---|---|---|---|---|
| 128 | 1 | 2 | 0.0078 | 4 |
| 256 | 2 | 4 | 0.0078 | 4 |
| 512 | 4 | 8 | 0.0078 | 8 |
| 1024 | 8 | 16 | 0.0078 | 16 |
| 2048 (authoring) | 16 | 32 | 0.0078 | 32 |

- Blender `margin_method='FRACTION'`: a margin of 1/1024 at 1024 px means ≥1 px around each island and ≥2 px between islands [Blender manual]. **So `margin = pad_px / res`.** If you author at 2048 and downsize to 1024, pack for the *shipping* resolution, so the 1024 column applies.
- The padding (dilation) should fill *all* empty space when possible. Blender's bake `margin_type='EXTEND'` or `'ADJACENT_FACES'` (Adjacent Faces copies pixels from across the seam: better for seams) [Blender manual].
- Packing speed [Blender manual]: `AABB` + `ADD` is fastest. `FRACTION` can be up to 10× slower. `CONCAVE`/`CONVEX` are much slower. Rotation is cheap, so always enable it.
- `pack_islands(udim_source='ORIGINAL_AABB')` packs inside the current bounds, and `'CUSTOM_REGION'` packs into a set rectangle (5.x). Use custom regions for atlas slots or trim zones.
- `merge_overlap=True` keeps stacked or mirrored islands stacked while packing.
- Mips need the padding: a 1024 map viewed at its 128 mip has 1 px left of an 8 px pad. Large flat-colour stylized maps survive. High-contrast seams don't [Polycount Edge padding / Mip mapping].

### 1.5 Mirrored, stacked and overlapped UVs
- Roblox allows overlaps, so mirror symmetric halves (UV space ×2) and stack identical parts (bolts, wheels, planks). Duplicate the part rather than re-unwrapping it, so the overlap is exact [Polycount].
- **Bake rule:** before baking AO, curvature or lighting, move every duplicate island by exactly +1 U (outside 0–1). Only one copy receives rays. Move it back after baking. Normal-map bakes on mirrored islands are fine with MikkTSpace, but the mirror seam must be a UV seam (MikkTSpace handles the bitangent sign) [installed skill + MikkTSpace header].
- Triangulate **before** mirroring [Polycount]. MikkTSpace notes the quad split diagonal changes the interpolated tangent, so split by the shortest diagonal and keep that triangulation through export [MikkTSpace README/header].
- Don't stack anything that gets unique text, numbers or asymmetric damage.

### 1.6 Trim sheets, atlases and palette textures (UDIM-free)
Roblox has no UDIMs and no tiling through SA, so these three are the toolset.

**Trim sheet (environment kits, buildings, furniture):**
- One 1024² sheet of horizontal strips. Each strip tiles in U. Strip heights in powers of two (32/64/128/256 px), with the most-used strip tallest. Keep 4–8 px gutters between strips (installed skill).
- Build the sheet at the scene texel density: a 128 px strip at 51 px/stud is a 2.5-stud-tall band [my rule, from [Patreon trim post via search]: build trims at project density].
- Model for trims: quads in linear strips, inset large faces to create border strips, and add a loop to terminate surfaces as "built" bands [DevForum, Trim Textures 3171223].
- Unwrap: select the strip, Follow Active Quads, rotate so the length runs along U, and scale V to the strip's height and U to the density (U may exceed the strip length only up to the 0–1 width, because SA can't tile beyond 1) [my rule].
- Island density may deviate ±25% when snapping to the nearest strip [Beyond Extent]. Author trims with low-frequency detail so density mismatch hides [DevForum 3171223].
- Unique damage or heavy dirt gets a unique 1:1 map, not the trim [Roblox doc, Duvall Drive]. Frozenbyte: grid aspect must match the texture aspect; alpha-tested pseudo-decals in a trim are OK, alpha *blend* is not because it changes render mode for the whole sheet [Frozenbyte wiki].

**Atlas (several small props, one SA, one draw call each batch):** pack all props' islands into one 1024 map at one density. Group islands by prop and put the most-viewed prop in the largest region. Use `CUSTOM_REGION` packing per prop.

**Palette texture (the mobile stylized default for flat-colour props):** a 64×64 or 256×256 image of colour swatches (8×8 px or larger cells). Collapse each face's UVs to the centre of its colour cell (scale 0). One texture serves the whole game's props. Batching is maximal, memory tiny, and recolouring is a pixel edit. Add a gradient strip column (top-light gradients per hue) for cheap stylized shading. Requires `ResampleMode` Default and swatches ≥ 4 px so bilinear filtering doesn't bleed [my rule; Roblox `ResampleMode` doc]. This is what the installed `blender-lpm-skill` calls "one palette material".

### 1.7 Distortion and QA checks
| Check | Pass | Tool |
|---|---|---|
| Area distortion (UV share ÷ 3D share per face) | 0.8–1.25 for 95% of faces; nothing < 0.5 or > 2 | code §1.8 |
| Angle distortion (mean abs corner angle diff) | < 5° typical, < 10° worst islands | code §1.8 |
| Texel density spread within asset | p95/p5 ≤ 1.5 (≤ 1.3 in installed skill) | code §1.8 |
| Out of 0–1 | 0 loops | code |
| Zero-area UV faces | 0 | code / TexTools Select Zero |
| Flipped islands (negative UV winding) | 0 unless deliberately mirrored | TexTools Select Flipped |
| Unintended overlaps | 0 (intended stacks listed) | `bpy.ops.uv.select_overlap()` |
| Hard edge without seam | 0 | code §1.8 |
| Checker test | squares square, same size everywhere | Texel Density Checker / TexTools checker map |

Visual: UV Editor overlay "Display Stretch" (Area or Angle) is UI-only. Headless, use the code.

### 1.8 bpy: seams, unwrap, pack, measure, check
**Tested:** every code block in this note (§1.8, §3.4 A–C, §4.5) ran headless in Blender 4.5 (`blender -b --factory-startup -P`) on a bevelled 2 m cube: seams, unwrap and pack, report, set TD, mask group, bakes of colour/normal/roughness/metallic/AO/coverage, validation, downsample, k-means, ramp. Results: TD spread 1.03, area OK 100%, angle mean 1.9°, colour bake linear (0.5,0.1,0.05) → sRGB (188,89,63) exact, normal mean (128,128,255). Not yet run on 5.x. Run in Object Mode on a mesh with applied scale.

Gotchas found while testing:
- **4.5: `bpy.data.materials.new()` has `node_tree = None` until `mat.use_nodes = True`.** In 5.x `use_nodes` is deprecated and nodes always exist. Set it anyway for 4.5 compatibility.
- **`bake(type='DIFFUSE', pass_filter={'COLOR'})` returns black wherever Metallic = 1.** Bake base colour through the Emission route instead (code in §3.4 B).
- Setting texel density by scaling UVs pushes islands out of 0–1. Re-pack with `scale=False`. If islands still fall outside, the density doesn't fit that map size.

```python
import bpy, bmesh, math
import numpy as np

def seams_from_sharp(obj, angle_deg=60.0, mark_sharp=True):
    """Every edge sharper than angle becomes a UV seam (and sharp). Boundary edges become seams too."""
    me = obj.data
    bm = bmesh.new(); bm.from_mesh(me)
    lim = math.radians(angle_deg); n = 0
    for e in bm.edges:
        if len(e.link_faces) != 2:
            e.seam = True; continue
        if e.calc_face_angle(0.0) > lim:
            e.seam = True; n += 1
            if mark_sharp: e.smooth = False
    bm.to_mesh(me); bm.free(); me.update()
    return n

def unwrap_and_pack(obj, res=1024, pad_px=8, method='ANGLE_BASED', shape='CONCAVE'):
    """method: ANGLE_BASED | CONFORMAL | MINIMUM_STRETCH (4.3+). Margin is exact pixels at `res`."""
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True); bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.unwrap(method=method, fill_holes=True, correct_aspect=True,
                      margin_method='FRACTION', margin=pad_px / res)
    bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(udim_source='CLOSEST_UDIM', rotate=True,
                            rotate_method='AXIS_ALIGNED', scale=True,
                            merge_overlap=True, margin_method='FRACTION',
                            margin=pad_px / res, shape_method=shape)
    bpy.ops.object.mode_set(mode='OBJECT')

def uv_report(obj, res=1024, uv_name=None):
    """Texel density (px per Blender unit), spread, distortion, bounds, zero-area, hard-edge-no-seam."""
    bm = bmesh.new(); bm.from_mesh(obj.data); bm.transform(obj.matrix_world)
    uvl = bm.loops.layers.uv[uv_name] if uv_name else bm.loops.layers.uv.active
    A3, A2, ang = [], [], []
    out = zero = 0
    for f in bm.faces:
        a3 = f.calc_area()
        uv = [l[uvl].uv.copy() for l in f.loops]
        a2 = 0.5 * abs(sum(uv[i-1].x * uv[i].y - uv[i].x * uv[i-1].y for i in range(len(uv))))
        out += sum(1 for p in uv if p.x < 0 or p.x > 1 or p.y < 0 or p.y > 1)
        if a2 < 1e-12: zero += 1
        if a3 > 1e-12 and a2 > 1e-12:
            # corner-angle distortion
            for i, l in enumerate(f.loops):
                a3d = l.calc_angle()
                e1 = uv[i-1] - uv[i]; e2 = uv[(i+1) % len(uv)] - uv[i]
                if e1.length > 0 and e2.length > 0:
                    ang.append(abs(a3d - e1.angle(e2)))
        A3.append(a3); A2.append(a2)
    A3 = np.array(A3); A2 = np.array(A2); ok = (A3 > 1e-12) & (A2 > 1e-12)
    td_face = res * np.sqrt(A2[ok]) / np.sqrt(A3[ok])           # px per unit per face
    td = res * math.sqrt(A2.sum()) / math.sqrt(A3.sum())        # whole-object TD
    ratio = (A2[ok] / A2.sum()) / (A3[ok] / A3.sum())            # 1.0 = no area distortion
    hard_no_seam = sum(1 for e in bm.edges if not e.smooth and not e.seam and len(e.link_faces) == 2)
    bm.free()
    p5, p50, p95 = np.percentile(td_face, [5, 50, 95])
    return dict(td=round(td, 2), td_p5=round(p5, 2), td_p50=round(p50, 2), td_p95=round(p95, 2),
                spread=round(p95 / p5, 3),
                area_ok_pct=round(100 * np.mean((ratio > 0.8) & (ratio < 1.25)), 1),
                area_worst=(round(ratio.min(), 3), round(ratio.max(), 3)),
                angle_mean_deg=round(math.degrees(np.mean(ang)), 2) if ang else None,
                uv_fill_pct=round(100 * A2.sum(), 1),   # >100 means overlaps/stacking
                loops_out_of_01=out, zero_area_faces=zero, hard_edges_without_seam=hard_no_seam)

def set_texel_density(obj, target_px_per_unit, res=1024, pad_px=8):
    """Scale all UVs to hit a target density, then re-pack WITHOUT rescaling.
    If uv_report(...)['loops_out_of_01'] > 0 afterwards, the target doesn't fit: use a bigger map or lower TD."""
    cur = uv_report(obj, res)['td']
    s = target_px_per_unit / cur
    uv = obj.data.uv_layers.active.uv
    a = np.empty(len(uv) * 2, np.float32); uv.foreach_get("vector", a)
    a = (a.reshape(-1, 2) - 0.5) * s + 0.5
    uv.foreach_set("vector", a.ravel()); obj.data.update()
    bpy.ops.object.select_all(action='DESELECT'); obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.pack_islands(rotate=True, scale=False, merge_overlap=True,
                            margin_method='FRACTION', margin=pad_px / res, shape_method='AABB')
    bpy.ops.object.mode_set(mode='OBJECT')
    return s

def offset_stacked_for_bake(obj, face_indices, du=1.0):
    """Move duplicate (stacked/mirrored) islands +1 U before an AO/curvature bake; call with -1 after."""
    me = obj.data; uv = me.uv_layers.active.uv
    for fi in face_indices:
        for li in me.polygons[fi].loop_indices:
            uv[li].vector.x += du
```

Roblox stud targets: `set_texel_density(obj, 51.2)` when 1 Blender unit exports as 1 stud. Hero: 102.4.

---

## 2. Shading

### 2.1 PBR in one table (metal/roughness, the only Roblox workflow)
| Channel | Range | Rule |
|---|---|---|
| Base colour, dielectric | sRGB 30–240 (strict 50–240) | no light, no AO. Charcoal ≈ 39–50, fresh snow ≈ 237–240. Physicallybased: concrete 189, brick (140,87,70), grass (91,102,57), tire 42, sand (177,167,132), rust (118,68,35), bone (230,230,213), skin I–VI (237,209,196)→(85,63,39) |
| Base colour, raw metal | sRGB 180–255 (Adobe). Iron (192,190,187), stainless (214,209,203), aluminium 245, gold (255,228,150), copper (247,207,191), brass (245,228,174), chromium (211,216,218), titanium (177,170,162) | [physicallybased repo, linear→sRGB converted here] |
| Coated or anodized metal (exception) | dark base OK with metallic 1: black anodized aluminium 63, cast iron 46 (roughness 0.3) | physicallybased lists these as metal=1. Substance's ≥180 rule is for *raw* metal. Pick by look |
| Metallic | 0 or 1. Greys only for dirt/oxide transitions | dirt on metal = metallic 0 with dirt albedo |
| Roughness | 0 = mirror, 1 = matte | carries realism; never constant, vary ±0.1–0.2. Roblox: roughness also affects Fresnel, so add **about +0.1** to compensate for unwanted edge sheen on rough surfaces [Roblox doc] |
| Dielectric F0 | 4% fixed (0.02–0.05 real) | not authorable in Roblox |
| Normal | OpenGL Y+, tangent, (127/128,127/128,255) flat | blur height detail; normals carry fine detail [Adobe] |
| AO | not a Roblox map | bake into albedo **only** as cavity (subtle, ≤ 20–30% darken) since Roblox has no AO slot [my rule; Adobe says no AO in albedo for true PBR, which is the trade-off] |
| Emissive | greyscale mask × `EmissiveTint` × `EmissiveStrength` | avatar items: strength 0–40 to pass validation [Roblox doc] |

Fringe artifact: metal/rough gives **white fringes** where bright metal meets dielectric at low res [Adobe]. At 256–512 px, keep metal masks chunky (≥ 3 px features) or avoid metal edges entirely.

### 2.2 Roblox SurfaceAppearance: the full spec
| Property | Format | Notes |
|---|---|---|
| `ColorMap` | RGB(A) 24/32-bit | albedo. Alpha meaning depends on `AlphaMode` |
| `NormalMap` | RGB 24-bit | OpenGL, tangent space only. Byte 0→-1, 255→+1.016, 127 = 0. "Bumps look like dents" means flip G. "No effect" means re-export with tangents [Roblox doc] |
| `RoughnessMap` | 8-bit grey | black = smooth |
| `MetalnessMap` | 8-bit grey | usually 0/1. Partial values suit satin or silk [Roblox doc] |
| `EmissiveMaskContent` + `EmissiveStrength` + `EmissiveTint` | 8-bit grey | per-texel glow, unlike all-or-nothing Neon |
| `Color` (Color3) | tint multiplier on ColorMap | no perf cost, scriptable at runtime [Roblox doc API] |
| `AlphaMode` | Overlay(0, default) / Transparency(1) / TintMask(2) / Opaque(3, beta) | see §2.3 |
| `ResampleMode` | Default (bilinear) / Pixelated (nearest) | Pixelated for pixel-art textures |
| Map properties (ColorMap etc.) | PluginSecurity | can't be changed by game scripts at runtime. Swap whole SA instances instead [Roblox doc] |
| Sizes | ≤ 1024² per map | Roblox downsamples when many textures render [Roblox doc] |
| Formats | .png .jpg .tga .bmp | uploads are transcoded, so file compression doesn't change memory [Roblox doc perf] |
| Colour spaces | not documented | **convention:** ColorMap sRGB, other maps linear data. Export as Blender sRGB / Non-Color respectively [unverified, standard practice] |
| Packing | none: separate greyscale maps | ORM/ARM packs must be split [Nilo; Roblox doc table] |
| Displacement / height / AO maps | unsupported | bake the effect into normal or albedo |

Size budget per SA [Roblox doc + Duvall Drive]:
| Asset footprint | Colour | Normal | Roughness | Metal |
|---|---|---|---|---|
| 1×1×1 (jewellery, small pickups) | 64–128 | 64–128 or none | none (flat) | none |
| 2×2×2 (hair, shoes, small props) | 256 | 256 | 128–256 | none / 128 |
| 4×4×4 (jackets, furniture) | 512 | 512 | 256 | 256 or none |
| 8×8×8 (characters, big props) | 1024 | 1024 | 512 | 256–512 |
Duvall Drive's leather: normal 1024, colour 512, roughness 256, no metal. Colour, roughness and metal "can drop by 1 or 2 times without losing any visual fidelity" [Roblox doc].

Mobile trick: a flat roughness or metal value is still a texture in SA. If you need uniform roughness, upload a **4×4 or 8×8 grey PNG** and share that one asset ID game-wide [my rule].

### 2.3 Alpha modes (decision table)
| Want | Mode | MeshPart.Transparency | Why |
|---|---|---|---|
| Foliage, lace, nets, chain-link (hard cutout) | Transparency | **0** | depth-correct occlusion, works with DOF, refraction, water reflection [Roblox doc] |
| Dirty glass, feathers, soft gradients | Transparency | **≥ 0.02** (0.01 may read as opaque) | blended path, not all effects work |
| Skin-tone reveal, recolourable base under printed detail | Overlay | any | transparent texels show `MeshPart.Color` |
| Recolour only *some* regions (car body but not tyres, bricks not grout) | TintMask | any | alpha = tint strength. Keep colour under transparent texels and **disable premultiplied alpha** [Roblox doc] |
| Ignore stray alpha | Opaque (beta) | any | |
Blender export for alpha maps: save PNG RGBA, `image.alpha_mode = 'STRAIGHT'` (not premultiplied).

### 2.4 How Roblox lighting changes material choices
Since July 2025 `Lighting.Technology` is replaced by **Unified Lighting**: `LightingStyle` (Realistic / Soft) + `PrioritizeLightingQuality` (bool). Old mapping: Future = Realistic + Prioritize on. ShadowMap = Soft + on. Voxel = Soft + off. Neither property is scriptable [DevForum official 3401512, Roblox doc lighting].

| Situation | Effect on materials | Do |
|---|---|---|
| **Realistic** | detailed shadows and shading, local-light shadows and specular, ShadowSoftness 0–1 active | full PBR pays off. Roughness variation reads. Normal maps read under local lights |
| **Soft** | flatter, lower contrast, non-directional, "classic Roblox" | normal maps and roughness read weakly. Put form into **albedo** (painted gradients, cavity), keep metallic rare, push value contrast |
| Low/mid devices (any style) | engine drops lighting quality first unless Prioritize is on. Mobile Android reportedly falls back to ShadowMap-like lighting on weak devices [DevForum 3235808] | design so the asset reads with **no specular and blocky shadows**: value and colour carry identity |
| `EnvironmentSpecularScale` near 0 | metals lose reflections and look dull grey/black | for stylized games with low env specular: fake metal as a **dielectric with low roughness (0.2–0.35) plus painted highlights** [Velan Studios via search; my rule] |
| `EnvironmentSpecularScale` near 1 | metals and smooth objects reflect the sky | real metal (metal=1, base ≥180) works |
| Local lights + SA | reports say local lights only affect SA properly in Future/Realistic [forum, unverified] | don't rely on point lights to reveal normal detail on mobile |

Rule of thumb: **author for Soft-quality reading, then let Realistic add polish.** Check the asset in Studio on the Phone device emulator with graphics quality 1–3, not just in Blender.

### 2.5 Stylized shading in a game with no custom shaders
Roblox can't run toon ramps, rim shaders or outline shaders. Everything stylized must be **in the geometry or the textures**. Options, cheapest first:

| Look | How on Roblox | Recipe |
|---|---|---|
| Flat colour (low-poly) | palette texture (§1.6) or Part colours; `LightingStyle` Soft | 1 hue per material, 3 values max per object |
| Gradient (top-light) | bake a top-down gradient into albedo | value +10–20% at top, −10–20% at bottom, hue shifts warm at top and cool at bottom (§4) |
| Hand-painted | paint light and form into albedo; roughness flat-ish (0.6–0.8); no or weak normal map | §3.1 |
| Toon / cel | bake a **2–3 band ramp** of a fixed key light into albedo (or into vertex colour, §2.6); Soft lighting; edges in geometry (inverted hull mesh, second MeshPart, dark shadow-hue not pure black, `CastShadow` off) | threshold 0.5, softness 0.02–0.1; shadow band = base × (0.82,0.76,0.85), 2nd band × (0.68,0.66,0.79) (lilToon defaults) + hue shift. Hull 2–6 mm on a 1.75 m character, scaled proportionally (installed `blender-stylized-npr`). The hull doubles triangles, so heroes only on mobile |
| Unlit / emissive look | emissive mask white + tint = albedo, strength ~1 | [unverified, test in Studio; bloom may blow it out] |
| Inner lines (anime) | paint lines in albedo with straightened UVs so lines stay crisp (Guilty Gear Xrd technique: lines drawn in texture along straight UV strips) | GG Xrd talk [GDC 2015; forum summaries]. Vertex-colour threshold offsets are not possible on Roblox |

Shadow-colour multipliers that work (lilToon shader defaults, read from the repo): 1st shadow border 0.5, blur 0.1, colour **(0.82, 0.76, 0.85)**. 2nd shadow border 0.15, blur 0.1, colour **(0.68, 0.66, 0.79)**. Both are desaturated violet multipliers, which is exactly the cool-shadow rule. Use them as the albedo multiplier for baked toon bands.

Engine-side toon (for reference renders in Blender only): `smoothstep(0, 0.01, N·L)` banding, Blinn spec `pow(N·H, gloss²)` stepped at 0.005–0.01, rim `1 − V·N` stepped at ~0.716 and masked by N·L, ambient ~0.4 [Roystan]. UTS2/lilToon-style: 1st shade colour + 2nd shade colour, step 0.5, feather 0.0001–0.1, a "shading grade map" texture biases where shadow falls [UTS2 manual, lilToon repo].

### 2.6 The zero-texture path: vertex colour (the cheapest stylized look on mobile)
Facts from Roblox's own staff article (DevForum 3050119, July 2024) plus a Oct 2025 feature request (3981469):
- FBX vertex colours import automatically. Final colour = **vertex colour × `MeshPart.Color`**. A new MeshPart is Medium Stone Grey (163,162,165), so **set Color to white (255,255,255)** to see true vertex colours.
- Works with **built-in materials** (Roblox's example: a carnival canvas using the built-in Fabric material, coloured entirely by vertex colour, no uploaded textures).
- With a SurfaceAppearance in **Overlay** mode, vertex colours tint the alpha-masked (revealed) regions. Elsewhere SA ignores vertex colour (feature request 3981469: "no effect on surface appearance rendering").
- SpecialMesh drops vertex colours (bug report). Use MeshPart.
- Resolution = vertex density. A cube's 8 verts give 8 colours. Paint per face (face mask) for hard colour blocks, and add loops where you want gradients.

When to use it: props and environment in a flat or gradient stylized game, all on built-in SmoothPlastic, Plastic or Fabric (or a MaterialVariant). **Zero texture memory, full batching on shared meshes**, and per-vertex gradient, AO and hue-shift shading baked in Blender. Combine with `LightingStyle` Soft.

Tested in Blender 4.5 (icosphere on a ground plane): AO baked to corner colours (range 0.06–1.0), then the stylizer gave lit corners (255,204,88) and shadow corners (142,56,62) from an orange base (217,115,64). FBX export with `colors_type='SRGB'` carried them.

```python
import bpy, numpy as np, colorsys

def vc_bake_ao(obj, name="Col", distance=0.3, samples=64):
    """Bake AO straight into a per-corner colour attribute (Cycles). Mid/high vertex density needed."""
    me = obj.data
    attr = me.color_attributes.get(name) or me.color_attributes.new(name, 'BYTE_COLOR', 'CORNER')
    me.color_attributes.active_color = attr
    scn = bpy.context.scene; scn.render.engine = 'CYCLES'; scn.cycles.samples = samples
    if scn.world is None: scn.world = bpy.data.worlds.new("W")
    scn.world.light_settings.distance = distance
    scn.render.bake.target = 'VERTEX_COLORS'; scn.render.bake.use_selected_to_active = False
    if not me.materials:
        m = bpy.data.materials.new("VC"); m.use_nodes = True; me.materials.append(m)
    bpy.ops.object.select_all(action='DESELECT'); obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.bake(type='AO')
    scn.render.bake.target = 'IMAGE_TEXTURES'
    return me.color_attributes[name]          # re-fetch: the pre-bake reference goes stale

def vc_stylize(obj, base_rgb, name="Col", ao_strength=0.6, top_gain=0.18, hue_step=0.06,
               warm=60/360, cool=250/360):
    """Final vertex colour = base shaded by baked AO and a top-light term. Lit side drifts toward
    `warm` and brightens; shadow/occluded side drifts toward `cool` and darkens. base_rgb sRGB 0..1."""
    me = obj.data; attr = me.color_attributes[name]; n = len(me.loops)
    ao = np.empty(n * 4, np.float32); attr.data.foreach_get("color", ao); ao = ao.reshape(-1, 4)[:, 0]
    nz = np.empty(n * 3, np.float32)               # 4.1+: corner_normals (object space; apply rotation first)
    me.corner_normals.foreach_get("vector", nz); nz = nz.reshape(-1, 3)[:, 2]
    t = (np.clip(nz, -1, 1) * 0.5) - ao_strength * (1 - ao)     # >0 lit, <0 shadow, about -1..0.5
    h, s, v = colorsys.rgb_to_hsv(*base_rgb)
    tgt = np.where(t > 0, warm, cool)
    d = ((tgt - h + 0.5) % 1.0) - 0.5                          # shortest signed arc to target
    amt = np.minimum(np.abs(d), np.abs(t) * hue_step * 2)
    hh = (h + np.sign(d) * amt) % 1.0
    vv = np.clip(v * (1 + top_gain * 2 * t), 0, 1)
    ss = np.clip(s * (1 - 0.15 * np.abs(t)), 0, 1)
    rgb = np.array([colorsys.hsv_to_rgb(a, b, c) for a, b, c in zip(hh, ss, vv)], np.float32)
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)  # 'color' is linear
    out = np.concatenate([lin, np.ones((n, 1), np.float32)], 1)
    attr.data.foreach_set("color", out.ravel()); me.update()

# Export: bpy.ops.export_scene.fbx(filepath=..., use_selection=True, colors_type='SRGB')
# Studio: MeshPart.Color = white, Material = SmoothPlastic (or Fabric etc.), no SurfaceAppearance.
```
Per-material base colours come from the game palette (§4.5). For multi-colour props, run `vc_stylize` per face-set (mask by material index) or paint the base colours first and shade multiplicatively [my rule].

Decision: **SA textures vs palette texture vs vertex colour**
| Need | Pick |
|---|---|
| Realistic PBR, normal detail, metal | SurfaceAppearance (§2.2) |
| Many flat-colour props, shared look, crisp colour blocks | palette texture + one SA (§1.6) |
| Gradients, baked AO, hue-shifted shading, no texture memory | vertex colour + built-in material (§2.6) |
| Tiling surfaces (floors, walls, terrain) | MaterialVariant (`StudsPerTile`, Regular/Organic pattern) |
| Recolourable variants of one asset | SA `Color` tint + `TintMask`, or Overlay + MeshPart.Color / vertex colour |

---

## 3. Texturing

### 3.1 Hand-painted workflow (Blender-only, agent-drivable)
Pro chain [80.lv 002mrs WoW diorama; gamesartist Forest Witch]:
1. **Bake helpers** from the high or mid poly: AO (several distances), world-space normal, curvature, position (Y = height), thickness, material ID.
2. **Procedural base (agent does this):** a greyscale value comp from the maps, then gradient-mapped to colour per ID region:
   - top light = world-normal **Z** (Blender is Z-up; the articles say "green channel" because their engines are Y-up)
   - top-down gradient = normalized position Z
   - AO for soft cavities (Multiply). Curvature sparingly, on metals and sharp edges only
   - blend modes: Multiply (shade), Color Dodge / Screen (highlights), Overlay / Soft Light (contrast)
3. **Colorize** by gradient map (dark→light ramp with hue shift) per ID, not by flat fills [80.lv].
4. **Paint pass** (human or agent pixel ops): start darker and build light. Value per plane from a fixed top-front light. Warm light, cool shadow. Gradients inside each face. Paint AO in corners. **Edge highlights on bevels, not perfectly straight lines.** Hue-variation brush. Never fill a face with one flat colour.
5. **Polish:** grime, moss, rust, dust as small value or hue accents. Check in greyscale [Forest Witch]. Keep one material looking the same on every object ("the same gold everywhere") [80.lv].
6. Sea of Thieves / Fortnite lessons: simplify photo reference by hand (photos are too noisy), remove parallel lines (wonky), add story wear (patches, dents, repairs), keep normal and spec even when stylized [habrador GDC summary].

Agent-specific: Blender brush strokes from Python are fragile (installed skill). The agent does steps 1–3 procedurally plus §3.3 masks, bakes to albedo, then optionally writes pixel-level accents with numpy. Human painting (if Daniel wants it) happens on that base in Texture Paint mode.

### 3.2 Mask sources in Blender (what each costs)
| Mask | Node / bake | Engine | Notes |
|---|---|---|---|
| Convex edges (wear), **use this** | `ShaderNodeBevel` radius r; `1 − dot(bevel_normal, true_normal)` × 8, clamped | Cycles only | **measured on a bevelled 2 m cube in 4.5:** max 0.37 / 0.56 / 0.81 at r = 0.02 / 0.05 / 0.15 m. Radius ≈ the wear band width. Also gives free bevelled normals for low-poly bakes (TexTools `normal_tangent_bevel` mode) |
| Edge (weak alt) | `ShaderNodeAmbientOcclusion` **Inside**, Only Local, inverted | Cycles only | **measured weak:** max 0.03 / 0.07 / 0.18 at 0.02 / 0.05 / 0.15 m. Needs a Map Range 0–0.15 → 0–1 to be usable |
| Pointiness | Geometry > Pointiness | Cycles only | per-vertex, so needs density. Useless on low-poly |
| Cavity / grime | AO node (outside), distance 0.05–0.3 m, inverted | Cycles | dirt where it can't be wiped |
| Up-facing (dust, snow, moss) | Geometry Normal → Separate XYZ → Z → Map Range (0.5→0.9 ⇒ 0→1) | any | world space, so bake with the final orientation |
| Height gradient | Geometry Position Z / Texture Coordinate Object → Map Range | any | grime and water staining at the bottom, bleaching at the top |
| Per-part variation | Geometry > Random per Island; Object Info > Random | Cycles (Random per Island) | ±5–10% value, ±3–8° hue per plank, stone or brick |
| Breakup | Noise (scale = 1/feature size), Voronoi, Musgrave-style FBM | any | always multiply edge/cavity masks by noise; uniform wear looks fake (installed skill) |
| Scratches | Wave or stretched noise (scale U ≫ V), thresholded high (0.85–0.95) | any | thin, directional, roughness −0.15 on metal. Material Maker's `scratches` node defaults (a good starting set): length 0.25, width 0.5, layers 4, waviness 0.5, randomness 0.5, one dominant angle per surface |
| Painted layer mask types to copy | Ucupaint mask/layer types: AO, CURVATURE, EDGE_DETECT, HEMI (directional light), COLOR_ID, VCOL, OBJECT_INDEX, BACKFACE, gradient and noise generators | any | this is the full vocabulary of a Substance-style layer stack inside Blender nodes |
| Vertex colour dirt | `bpy.ops.paint.vertex_color_dirt()` (TexTools dust and cavity modes use it) | any | cheap cavity from mesh angles, mid-poly only |

### 3.3 Layer recipes per material (Roblox-ready)
Values are sRGB 0–255 for albedo and 0–1 for roughness and metal. Masks from §3.2. "Real" = PBR, for Realistic lighting. "Stylized" = what to bake into albedo for Soft lighting and mobile.

| Material | Base | Layers (bottom → top) | Stylized version |
|---|---|---|---|
| **Wood (bare/oiled)** | albedo (150,105,65) ±15 per plank (Random per Island); grain = stretched noise along length, darker 0.75×; R 0.6–0.75; M 0 | 1. per-plank hue ±5° and value ±10% · 2. end-grain darker 0.8× · 3. edge wear: lighter +15 value, R +0.1 (fibres) · 4. cavity grime (70,55,40) at 40% · 5. dust on top faces (175,165,150) at 20% | big 2–3 tone grain strokes, warm yellow-orange highlight bevels (+25% value, hue −10° toward yellow), cool red-brown cavities, R 0.7 flat, no normal at ≤256 |
| **Wood (varnished/painted)** | varnish R 0.25–0.4; paint as plastic below | chips on convex edges × noise reveal bare wood | edge chips painted as clean light shapes |
| **Raw metal / steel** | M 1, albedo (192,190,187)–(214,209,203), R 0.3–0.5 | 1. roughness breakup ±0.1 FBM · 2. directional scratches R −0.15 · 3. edge polish: albedo +10, R −0.1 on convex · 4. grime in cavities: **M 0**, albedo (60,55,50), R 0.8 · 5. fingerprints/smudges R ±0.05 | dielectric light grey (170–200) R 0.25, sharp white highlight strip on top bevels, cool blue-grey shadow side |
| **Gunmetal / blued / anodized** | M 1, albedo (60–90, slight blue +5 B), R 0.35–0.5 (physicallybased black anodized: 63, R 0.3) | 1. edge wear → raw steel (200, R 0.25) on convex × noise · 2. holster/handling wear on grips (R −0.1) · 3. cavity grime M 0 | dark blue-grey dielectric (55,60,75), R 0.3, bright cyan-white edge lines; reads as metal without env reflections |
| **Painted metal** | paint: M 0, any colour within 30–240, R 0.4–0.6 (gloss 0.2–0.3) | 1. primer under chips (red-oxide (130,60,45) or grey 120) at the chip rim, 1–2 px · 2. bare metal in the chip core: M 1, 190, R 0.35 · 3. rust from chips and seams: M 0, (118,68,35)/(140,80,40), R 0.85–1.0, streaks drip down in −Z · 4. grime cavities · 5. sun fade: desaturate top faces 10–20% | flat paint 2 values; chips as clean bright-steel shapes with dark outline; rust as warm orange accents (saturation up) |
| **Plastic** | M 0, albedo per colour, R 0.3–0.5 (molded), 0.15 glossy | 1. mould micro-roughness noise ±0.05 · 2. edge wear = **stress whitening**: value +15, saturation −20%, R +0.15 (never chips to metal) · 3. scuffs R +0.2 in patches · 4. cavity grime light | saturated flat colour, 1 highlight band, R 0.35, "toy" look, the best Roblox default |
| **Rubber** | M 0, albedo 40–50, R 0.8–0.95 (tyre 42, R 0.7 per physicallybased) | 1. powdery dust bloom on tops: value +15–25, R 0.95 · 2. worn contact faces smoother R 0.6, darker · 3. cracks via cavity | near-black has no room for value: lift to 55–65 and shade with blue-purple |
| **Cloth** | M 0, albedo ≤ 230, saturated colours lower value, R 0.8–1.0 | 1. weave normal (tiling detail baked in) · 2. fold tops lighter +10, fold valleys darker plus hue-shifted · 3. edge fuzz: lighter rim on seams/hems · 4. hem dirt: bottom gradient (Position Z) | big fold shapes painted in 3 values; stitch lines as 1 px darker dashes on straightened UV strips |
| **Stone / rock** | M 0, albedo 110–170 grey or tinted, R 0.75–0.95 | 1. per-block/island colour variation ±10% value, ±5° hue · 2. cavity darkening Multiply 40–60% · 3. edge chips lighter +15 (exposed fresh stone) · 4. moss/lichen on up-faces × noise (90,105,55), R 0.85 · 5. dust/sand on tops · 6. wet streaks R 0.3 at the bottom | 3-tone planes per face (top light, side mid, bottom cool dark), crack lines dark warm, edge highlights chunky |
| **Coral / reef organics** | M 0, saturated base (pink (230,120,130), orange (240,140,70), purple), R 0.6–0.8 | 1. pores/polyps via cavity normal · 2. **cavities go more saturated and redder, not black** (fake SSS) · 3. tips lighter and desaturated (bleaching) via Position/thickness · 4. algae film green-brown in deep cavities · 5. wet R 0.25–0.35 for underwater gloss | strong hue gradients base→tip (e.g. purple→pink→peach), no grey anywhere |
| **Organics: skin, leaves, fruit** | skin: physicallybased Skin I–VI; leaf ~ grass (91,102,57); fruit (orange 206,125,25), R 0.4–0.6 | 1. subdermal warm (red) in thin areas (ears, fingers) from thickness bake · 2. cool in hollows · 3. leaf veins lighter, edges yellower · 4. fruit speckle noise | skin: 2–3 tones with a warm terminator line (saturated red-orange between light and shadow) |

Coverage check: wear 0.2–0.4 reads as used and 0.7+ as abandoned (installed skill). At 256 px, any mask feature narrower than 2 px disappears, so scale noise up for small textures [my rule].

### 3.4 bpy: procedural layer stack and bake chain

**A. Mask node group (Cycles bake source).** Adds `EdgeMask`, `CavityMask`, `UpMask`, `IslandRand` outputs you can wire into any material:

```python
import bpy

def mask_group(edge_dist=0.02, cavity_dist=0.15, up_lo=0.5, up_hi=0.9):
    name = "TX_Masks"
    g = bpy.data.node_groups.get(name) or bpy.data.node_groups.new(name, 'ShaderNodeTree')
    g.nodes.clear(); g.interface.clear()
    for s in ("EdgeMask", "CavityMask", "UpMask", "IslandRand"):
        g.interface.new_socket(s, in_out='OUTPUT', socket_type='NodeSocketFloat')
    N = g.nodes; L = g.links
    out = N.new('NodeGroupOutput')
    # Edges: 1 - dot(Bevel-rounded normal, true normal), amplified. Tested 4.5: much stronger than
    # AO-inside (AO-inside maxed at 0.18 on a bevelled cube even at 0.15 m distance).
    bv = N.new('ShaderNodeBevel'); bv.inputs['Radius'].default_value = edge_dist; bv.samples = 8
    geo0 = N.new('ShaderNodeNewGeometry')
    dp = N.new('ShaderNodeVectorMath'); dp.operation = 'DOT_PRODUCT'
    L.new(bv.outputs['Normal'], dp.inputs[0]); L.new(geo0.outputs['True Normal'], dp.inputs[1])
    inv_e = N.new('ShaderNodeMath'); inv_e.operation = 'SUBTRACT'; inv_e.inputs[0].default_value = 1.0
    L.new(dp.outputs['Value'], inv_e.inputs[1])
    gain = N.new('ShaderNodeMath'); gain.operation = 'MULTIPLY'; gain.inputs[1].default_value = 8.0
    gain.use_clamp = True
    L.new(inv_e.outputs[0], gain.inputs[0]); L.new(gain.outputs[0], out.inputs['EdgeMask'])
    # Cavity: normal AO, inverted
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = cavity_dist; ao.samples = 16
    inv_c = N.new('ShaderNodeMath'); inv_c.operation = 'SUBTRACT'; inv_c.inputs[0].default_value = 1.0
    L.new(ao.outputs['AO'], inv_c.inputs[1]); L.new(inv_c.outputs[0], out.inputs['CavityMask'])
    # Up-facing (world Z)
    geo = N.new('ShaderNodeNewGeometry'); sep = N.new('ShaderNodeSeparateXYZ')
    mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = up_lo; mr.inputs['From Max'].default_value = up_hi
    L.new(geo.outputs['Normal'], sep.inputs[0]); L.new(sep.outputs['Z'], mr.inputs['Value'])
    L.new(mr.outputs['Result'], out.inputs['UpMask'])
    L.new(geo.outputs['Random Per Island'], out.inputs['IslandRand'])
    return g
```

Use: `edge = EdgeMask × step(noise, 0.55)`; `grime = CavityMask × noise`; mix `Base Color`/`Roughness`/`Metallic` with Mix nodes (`ShaderNodeMix`, `data_type='RGBA'` for colour, `'FLOAT'` for scalars). The installed `smart_material.py` already wires an equivalent stack. Use this group when you want Cycles-accurate edges on low and mid poly.

**B. Bake any input to a Roblox map (self-bake, procedural → texture):**

```python
import bpy, os

def _target(obj, name, res, colorspace, alpha=False):
    img = bpy.data.images.get(name) or bpy.data.images.new(name, res, res, alpha=alpha)
    img.colorspace_settings.name = colorspace          # 'sRGB' or 'Non-Color'
    for slot in obj.material_slots:
        nt = slot.material.node_tree
        n = nt.nodes.get("BAKE_TARGET") or nt.nodes.new('ShaderNodeTexImage')
        n.name = "BAKE_TARGET"; n.image = img
        for x in nt.nodes: x.select = False
        n.select = True; nt.nodes.active = n
    return img

def _route_to_emission(obj, socket_name):
    """Temporarily feed a Principled input (Metallic, Alpha...) into Emission so EMIT bakes it."""
    undo = []
    for slot in obj.material_slots:
        nt = slot.material.node_tree
        p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
        src = p.inputs[socket_name]
        old_col = p.inputs['Emission Color'].default_value[:]; old_str = p.inputs['Emission Strength'].default_value
        old_links = [l.from_socket for l in p.inputs['Emission Color'].links]
        if src.links:
            nt.links.new(src.links[0].from_socket, p.inputs['Emission Color'])
        else:
            v = src.default_value
            p.inputs['Emission Color'].default_value = tuple(v) if hasattr(v, '__len__') else (v, v, v, 1)
        p.inputs['Emission Strength'].default_value = 1.0
        undo.append((nt, p, old_col, old_str, old_links))
    return undo

def _restore(undo):
    for nt, p, col, st, links in undo:
        for l in list(p.inputs['Emission Color'].links): nt.links.remove(l)
        for s in links: nt.links.new(s, p.inputs['Emission Color'])
        p.inputs['Emission Color'].default_value = col; p.inputs['Emission Strength'].default_value = st

def bake_map(obj, kind, res, out_dir, high=None, margin=16, extrusion=0.02, samples=16):
    """kind: color | normal | roughness | metallic | ao | emission. Saves T_<obj>_<kind>.png."""
    scn = bpy.context.scene; scn.render.engine = 'CYCLES'; scn.cycles.samples = samples
    b = scn.render.bake
    b.margin = margin; b.margin_type = 'ADJACENT_FACES'; b.use_clear = True
    b.use_selected_to_active = high is not None
    if high is not None:
        b.cage_extrusion = extrusion; b.max_ray_distance = extrusion * 2
    cs = 'sRGB' if kind == 'color' else 'Non-Color'
    img = _target(obj, f"T_{obj.name}_{kind}", res, cs)
    bpy.ops.object.select_all(action='DESELECT')
    if high is not None:
        for h in high: h.select_set(True)
    obj.select_set(True); bpy.context.view_layer.objects.active = obj
    undo = None
    if kind == 'color':
        # NOT type='DIFFUSE' + COLOR: that returns black wherever Metallic=1 (tested 4.5).
        undo = _route_to_emission(obj, 'Base Color')
        bpy.ops.object.bake(type='EMIT')
    elif kind == 'normal':
        b.normal_space = 'TANGENT'; b.normal_r, b.normal_g, b.normal_b = 'POS_X', 'POS_Y', 'POS_Z'  # OpenGL = Roblox
        bpy.ops.object.bake(type='NORMAL')
    elif kind == 'roughness':
        bpy.ops.object.bake(type='ROUGHNESS')
    elif kind == 'ao':
        scn.world.light_settings.distance = 0.3   # AO distance in m, scale to the asset
        bpy.ops.object.bake(type='AO')
    elif kind in ('metallic', 'alpha'):
        undo = _route_to_emission(obj, 'Metallic' if kind == 'metallic' else 'Alpha')
        bpy.ops.object.bake(type='EMIT')
    elif kind == 'emission':
        bpy.ops.object.bake(type='EMIT')
    elif kind == 'coverage':                       # 1 inside UV islands, 0 in gutters (for validation)
        b.margin = 0
        undo = []
        for slot in obj.material_slots:
            nt = slot.material.node_tree; p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
            ls = [l.from_socket for l in p.inputs['Emission Color'].links]
            for l in list(p.inputs['Emission Color'].links): nt.links.remove(l)
            undo.append((nt, p, p.inputs['Emission Color'].default_value[:],
                         p.inputs['Emission Strength'].default_value, ls))
            p.inputs['Emission Color'].default_value = (1, 1, 1, 1); p.inputs['Emission Strength'].default_value = 1
        bpy.ops.object.bake(type='EMIT')
    if undo: _restore(undo)
    img.filepath_raw = os.path.join(out_dir, img.name + ".png"); img.file_format = 'PNG'
    img.save()
    return img.filepath_raw
```

Notes: with selected-to-active, the high objects' materials supply colour, roughness and metal. For the metallic route on high objects, call `_route_to_emission` on the highs, not the low. Bake normal at 16 samples, AO at 64–256. Bake at 2048, then downsample (C) for mobile.

**C. Downsample, validate and split for Roblox (numpy, no Pillow needed):**

```python
import bpy, numpy as np

def px(img):
    a = np.empty(img.size[0] * img.size[1] * 4, np.float32); img.pixels.foreach_get(a)
    return a.reshape(img.size[1], img.size[0], 4)

def save_scaled(img, size, path):
    c = img.copy(); c.scale(size, size)                 # box-ish filter; fine for 2x steps
    c.filepath_raw = path; c.file_format = 'PNG'; c.save(); bpy.data.images.remove(c)

def validate_set(color_img, rough_img=None, metal_img=None, normal_img=None, coverage_img=None):
    """coverage_img: bake_map(obj, 'coverage', same res) so gutters don't count as 'too dark'."""
    r = {}
    cov = px(coverage_img)[..., 0] > 0.5 if coverage_img is not None else None
    sel = (lambda a: a[cov]) if cov is not None else (lambda a: a.reshape(-1, *a.shape[2:]))
    c = sel(px(color_img)[..., :3])                    # floats as stored (sRGB image => sRGB values)
    v = c.mean(-1) * 255
    r['albedo_mean_srgb'] = [round(x) for x in (c.mean(0) * 255)]
    m = None
    if metal_img is not None:
        m = sel(px(metal_img)[..., 0])
        r['metal_greys_pct'] = round(100 * np.mean((m > 0.1) & (m < 0.9)), 2)   # want < 2-5%
    diel = v if m is None else v[m < 0.5]
    r['dielectric_too_dark_pct'] = round(100 * np.mean(diel < 30), 2)        # want ~0
    r['dielectric_too_bright_pct'] = round(100 * np.mean(diel > 240), 2)
    if m is not None and (m >= 0.5).any():
        r['metal_too_dark_pct'] = round(100 * np.mean(v[m >= 0.5] < 180), 2)  # raw metal: want ~0
    if rough_img is not None:
        rr = sel(px(rough_img)[..., 0]); r['rough_std'] = round(float(rr.std()), 3)   # < 0.02 = flat, add breakup
    if normal_img is not None:
        n = sel(px(normal_img)[..., :3]).reshape(-1, 3).mean(0) * 255
        r['normal_mean_rgb'] = [round(x) for x in n]                          # ~ (128,128,255); B < 200 => wrong
    return r
```

Roblox delivery naming: `T_<Asset>_Color.png` (sRGB), `_Normal.png`, `_Roughness.png`, `_Metalness.png`, `_Emissive.png` (all Non-Color, greyscale saved as single-channel when possible). Upload, then set the SA properties. The plugin route exports FBX with `path_mode='COPY'`, `embed_textures=True`, axes −Z forward / Y up [Roblox/roblox-blender-plugin `lib/export_fbx.py`].

### 3.5 High-to-low bake chain (order that avoids rework)
1. QA low and high (`blender-asset-qa`): normals, scale applied, no floaters without cage space.
2. Low: hard edges = seams (§1.8), triangulate (Triangulate modifier, `quad_method='SHORTEST_DIAGONAL'` to match MikkTSpace advice), UVs packed with shipping padding.
3. Explode pairs, or bake per `_low/_high` pair [Polycount].
4. Bake **normal** → check in Blender with the image on a Normal Map node (OpenGL).
5. Bake **AO** (high only, max distance below floater gaps) → **curvature** (from normal, TexTools-style composite, or the EdgeMask group) → **ID** → **position/thickness** as needed.
6. Build albedo/roughness/metal procedurally on the low using those bakes as masks (installed `smart_material.py --curvature-map --ao-map`).
7. Self-bake colour, roughness, metal (§3.4 B). Multiply AO into albedo at 20–30% for Roblox (no AO slot).
8. Downsample to the §2.2 budget, validate (§3.4 C), export, upload, assign SA.

Bake numbers that matter [Marmoset baking tutorial, Polycount]:
- **Details smaller than 1 texel at bake resolution don't bake.** At a 512 shipping map on a 4-stud prop (128 px/stud), a bevel narrower than about 1/128 stud is invisible, so don't model it.
- Protrusion depth doesn't change the normal map, so floaters can sit close and keep the cage small.
- AO rays: 256 = medium (default), ≥512 = high, below 256 for tests only. Blender AO bakes: 64 samples for tests, 256 to ship.
- Cage just far enough to cover the highest high-poly point. Smoothed cages: unsmoothed cages seam at hard edges.
- Bake 16-bit and dither on the 8-bit save to avoid banding (Marmoset dithers by default). In Blender: `bpy.data.images.new(..., float_buffer=True)` then save PNG 8-bit with `scene.render.dither_intensity` > 0 [Blender: dither applies on 8-bit output, unverified for `image.save()`; save via `save_render` to be safe].
- Use as many bake groups (exploded pairs) as needed. Keep `_high`/`_low` naming.
- Tangent space must match the engine: MikkTSpace for Roblox (Blender's default). Flip Y only for DirectX targets (never for Roblox).

### 3.6 Compression and memory on mobile
| Format (GPU) | Bits/px | 1024² + mips | 512² + mips | Best for |
|---|---|---|---|---|
| RGBA8 uncompressed | 32 | 5.6 MB | 1.4 MB | worst case |
| BC1 (RGB, 1-bit alpha) | 4 | 0.7 MB | 0.17 MB | albedo. Bands on smooth gradients (5:6:5 endpoints) |
| BC4 (1 channel) | 4 | 0.7 MB | 0.17 MB | greyscale masks (roughness, metal, emissive): near-lossless |
| BC5 (2 channels) | 8 | 1.4 MB | 0.35 MB | normal maps (XY, Z rebuilt). Never BC1 for normals |
| BC3 / BC7 (RGBA) | 8 | 1.4 MB | 0.35 MB | alpha / high-quality colour (skin, skies) |
| ASTC 4×4 / 5×5 / 6×6 / 8×8 / 12×12 | 8 / 5.12 / 3.56 / 2.0 / 0.89 | 1.4 / 0.89 / 0.62 / 0.35 / 0.16 MB | ÷4 | mobile standard |
| ETC2 RGB / RGBA | 4 / 8 | 0.7 / 1.4 MB | | older Android |
Sources: BCn table [Reedbeta], ASTC bit rates [Wikipedia ASTC], mips add 33% [Polycount/NVIDIA].
Practical consequence for authoring: greyscale maps compress far better than colour (BC4). Smooth albedo gradients band under BC1-class formats, so add 1–2% noise or dither to large stylized gradients [my rule, from the Reedbeta banding note]. **What Roblox uses on mobile is not public.** Forum reports say Windows got native DXT and ASTC had "no immediate plan" [DevForum 717554, dated, unverified]. Treat a full 1024 SA set (5 maps) as roughly **4–25 MB of GPU memory** depending on format [my estimate] and budget accordingly.
- Roblox ramps texture quality up from low based on device memory and downsamples under pressure [Roblox doc]. Your 1024 may display at 512 on phones anyway, so author detail that survives ½ resolution.
- Alpha or removing alpha doesn't change memory after transcoding [Roblox doc].
- Per-asset rule of thumb [my rule]: standard prop ≤ 512 colour + 512 normal + 256 roughness + no metal. Hero ≤ 1024 / 1024 / 512 / 256. Count unique textures per scene, not per asset: reuse trims and SA instances.

---

## 4. Colour

### 4.1 Palette building
- **Ramps, not swatches:** each material gets a 3–5 step ramp (shadow → mid → light → highlight). Each step **rotates hue ~10–20°** (warmer toward light, cooler toward shadow), brightness rises with smaller steps near the top, and saturation **peaks in the middle** and drops at both ends. Never high saturation + high brightness together [Slynyrd Pixelblog 1: 9 swatches, +20°/swatch practical max].
- Neutrals: duplicate the mid ramp steps and desaturate, so greys carry the palette's hue bias [Slynyrd].
- Proportion: one dominant hue family, one secondary, one accent (≈60/30/10) [common practice, my rule].
- **The one hot accent colour is reserved for interactables and rewards**, matching the vault UI law of one hot-action colour.
- Darkest dark: never pure black. Use a desaturated dark of the scene's shadow hue (navy, purple or deep teal) at sRGB 20–40 value.

### 4.2 Value grouping
- Sort every shape into **light / mid / dark** and let one family dominate (not 33/33/33) [painting sources via search].
- Gameplay objects (pickups, interactables, the player) sit in a **different value band** than the background. Background detail is pushed down in value contrast and saturation [icewyrm "Reducing visual confusion"; bugnet].
- Squint or blur test: blur the screenshot ~1% of its width. The silhouette and focal object must still read. "Most readability failures are value failures."
- Per texture: big shapes use 3 values, and detail lives within ±10% of its region's value. A hand-painted texture that reads in greyscale reads in colour [Forest Witch].

### 4.3 Hue shifting in shadows and light
| Zone | Hue | Saturation | Value |
|---|---|---|---|
| Highlight | toward yellow/warm (−10..−20° toward 60°) | −10–20% | +15–25% |
| Lit mid | base | base (max) | base |
| Terminator (light→shadow edge) | toward red/orange (skin, organics) | **+10–20%** | −5% |
| Shadow | toward blue/purple (+15..+30° toward 240–270°) | −5..−15% | −20–35% |
| Cavity / occlusion | toward the warm-dark of the material (wood: red-brown; foliage: blue-green) | +5% | −35–50% |
| Bounce light (bottom) | complement of the ground colour, faint | low | +5–10% over shadow |
Warm light / cool shadow is the default. Invert it (cool light, warm shadow) for night or underwater scenes [80.lv 002mrs; Forest Witch].

### 4.4 Saturation for readability at small size (mobile)
- Phones show props at 30–120 px. Fine noise averages to grey, so **push mid-tone saturation 10–20% above the "real" value** and simplify the noise (larger features) [my rule, consistent with Fortnite/SoT simplification].
- Adjacent materials need ≥ ~20 L* (CIELAB lightness) difference or a strong hue contrast, or they merge at distance [my rule; test it].
- Thumbnail test: render at 64×64 and in greyscale. Each main part should still be distinguishable.
- Avoid big saturated plus bright areas: they look neon and bloom under Realistic lighting. Keep large surfaces mid-saturation and spend high saturation on small accents.

### 4.5 Matching a game's existing palette
1. Capture 3–5 screenshots of the target game (Studio, Phone emulator, typical lighting).
2. Extract the palette with k-means (code below) to 12–16 clusters; separate albedo-like colours from lit/shadowed variants by grouping hue.
3. Build ramps (§4.1) from those hues. New assets only use ramp colours ± small variation. This is the vault's **colour scheme law**: prop colours come from the scene's own palette.
4. Validate: map the new asset's albedo to the nearest palette colour (ΔE in Lab). Mean ΔE < 10 means it belongs; > 20 means it will look imported.

```python
import numpy as np

def srgb_to_lab(rgb):                       # rgb: (...,3) in 0..1 sRGB
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

def kmeans_palette(pixels_rgb, k=12, iters=20, seed=0):
    """pixels_rgb: (N,3) sRGB 0..1 (subsample to ~50k). Returns k colours sorted by L*."""
    rng = np.random.default_rng(seed); X = srgb_to_lab(pixels_rgb)
    C = X[rng.choice(len(X), k, replace=False)]
    for _ in range(iters):
        lab = ((X[:, None, :] - C[None]) ** 2).sum(-1).argmin(1)
        C = np.array([X[lab == i].mean(0) if (lab == i).any() else C[i] for i in range(k)])
    used = [i for i in range(k) if (lab == i).any()]          # drop empty clusters (flat images)
    C = C[used]; order = C[:, 0].argsort()
    centers_rgb = np.array([pixels_rgb[lab == i].mean(0) for i in used])[order]
    return centers_rgb, C[order]

def palette_distance(asset_rgb, palette_lab):
    """Mean and p95 ΔE76 from each asset pixel to its nearest palette colour."""
    d = np.sqrt(((srgb_to_lab(asset_rgb)[:, None, :] - palette_lab[None]) ** 2).sum(-1)).min(1)
    return float(d.mean()), float(np.percentile(d, 95))

def _toward(h, target, amount):
    """Move hue h (0..1) toward target along the shortest arc by `amount` turns, without overshoot."""
    d = ((target - h + 0.5) % 1.0) - 0.5
    return (h + max(-abs(d), min(abs(d), amount)) * (1 if d >= 0 else -1)) % 1.0

def hue_shift_ramp(base_hsv, steps=5, hue_step=12/360, light_gain=0.16,
                   warm=60/360, cool=250/360):
    """Ramp around a base HSV (0..1): lights drift toward yellow, shadows toward blue-violet,
    saturation peaks at the base step, value steps shrink toward the top."""
    import colorsys
    h, s, v = base_hsv; mid = steps // 2; out = []
    for i in range(steps):
        t = i - mid                                   # negative = shadow side
        hh = _toward(h, warm if t > 0 else cool, abs(t) * hue_step)
        ss = max(0.0, min(1.0, s * (1 - 0.12 * abs(t))))
        vv = max(0.0, min(1.0, v + t * light_gain * (0.8 if t > 0 else 1.0)))
        out.append(colorsys.hsv_to_rgb(hh, ss, vv))
    return out
```

Tested in Blender 4.5: an orange base (h 0.08) gives a shadow end shifted toward red-violet and a light end shifted toward yellow. Check the ramp visually anyway, because a fixed step can overshoot for bases already near yellow or blue.

---

## 5. Checklists

### 5.1 UV done
- [ ] Scale applied; seams from sharp ≥ 60° plus hidden manual seams
- [ ] Hard edges ⊂ seams (`hard_edges_without_seam == 0`)
- [ ] TD at target (51 px/stud default), spread ≤ 1.5, faces ≤ 2×
- [ ] Area OK ≥ 95%, angle mean < 5°
- [ ] Inside 0–1, no zero-area faces, overlaps only where intended
- [ ] Padding = shipping-res column of §1.4
- [ ] One UV map only (delete extras before export)

### 5.2 Texture set done
- [ ] Colour sRGB, others Non-Color; normal OpenGL; tangents exported
- [ ] Dielectric 30–240, raw metal ≥ 180, metal greys < 5%
- [ ] Roughness std ≥ 0.02 (unless stylized flat by choice)
- [ ] Sizes within the §2.2 budget; R/M at ½–¼ of colour, or omitted
- [ ] Greyscale check passes (3 value groups, focal contrast)
- [ ] 64 px thumbnail check passes
- [ ] Palette ΔE mean < 10 vs the game palette
- [ ] Alpha: straight, not premultiplied; correct AlphaMode and Transparency value
- [ ] Studio check: Phone emulator, graphics 1–3 and 10, both Soft and Realistic if the game may switch

### 5.3 Vertex-colour prop done
- [ ] Enough loops where gradients are wanted; face-masked colour blocks elsewhere
- [ ] AO baked to corners, then stylized (`vc_stylize`), with the palette base colours
- [ ] FBX `colors_type='SRGB'`; Studio MeshPart.Color = white; built-in material; no SA

---

## 5.5 Conflicts between sources (and the call made)
| Topic | Says A | Says B | Call |
|---|---|---|---|
| Max texture size | texture-specifications: 4096×4096 for uploads | same page: UV texture maps max 1024 | ship SA maps ≤ 1024 |
| Padding | Polycount: 512→4, 1024→8, 2048→16 px | omer-metin texture-art skill: 512→2, 1K→4, 2K→8 | use Polycount (×2 safer), and bake 16 px at 1024 for Roblox downsampling |
| Rusted/oxidized metal | Adobe PBR guide: oxidation lowers metallic (dielectric layer) | omer-metin skill: "oxidized metal still metallic=1" | rust = **metallic 0** (physicallybased lists Rust as metal 0, albedo (118,68,35), roughness 1.0). Thin tarnish on polished metal may stay metal 1 with a darker, tinted base |
| Dark metals | Adobe: raw metal base ≥ 180 sRGB | physicallybased: anodized black aluminium 63, cast iron 46, both metal 1 | ≥180 for raw metal. Coatings and cast iron may go dark |
| Vertex colour + SA | Roblox staff article: vertex colours tint Overlay-masked SA areas | Feature request: "no effect on SA rendering" | both are true: vertex colour shows only where the SA alpha reveals the mesh colour |
| Lighting modes | old docs/forums: Voxel / ShadowMap / Future | July 2025: Unified Lighting (LightingStyle + PrioritizeLightingQuality) | use the new properties. Old Technology values are auto-mapped |
| Roughness in Studio vs Substance | Roblox doc: brightness and reflectivity may differ from Substance | | always judge in Studio, not in Blender or Substance |

---

## 6. Sources

Roblox (official)
1. https://create.roblox.com/docs/art/modeling/surface-appearance
2. https://create.roblox.com/docs/art/modeling/texture-specifications
3. https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance
4. https://create.roblox.com/docs/reference/engine/classes/MaterialVariant (local yaml)
5. https://create.roblox.com/docs/reference/engine/enums/AlphaMode and MaterialPattern (local yaml)
6. https://create.roblox.com/docs/parts/materials
7. https://create.roblox.com/docs/environment/lighting
8. https://create.roblox.com/docs/performance-optimization/improve
9. https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world
10. https://create.roblox.com/docs/art/modeling/assign-textures (local)
11. https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-enters-studio-beta/3401512
12. https://devforum.roblox.com/t/future-is-bright-on-android-is-fully-rolled-out-client-beta/3235808
13. https://devforum.roblox.com/t/future-is-bright-phase-3-studio-beta/639903 (fallback chain, via search)
14. https://devforum.roblox.com/t/surfaceappearance-studio-beta/663449
15. https://devforum.roblox.com/t/3171223 (Trim Textures: modeling and unwrapping)
16. https://devforum.roblox.com/t/guide-to-texturesmaterials/1658926
17. https://devforum.roblox.com/t/upcoming-platform-wide-native-dxt-textures-for-windows-clients-experiment/717554 (via search, ASTC claim)

Blender
18. https://docs.blender.org/manual/en/latest/modeling/meshes/editing/uv.html
19. https://docs.blender.org/manual/en/latest/modeling/meshes/uv/editing.html (Pack Islands, Average Island Scale)
20. https://docs.blender.org/manual/en/latest/render/cycles/baking.html
21. https://docs.blender.org/manual/en/latest/render/shader_nodes/input/geometry.html
22. https://docs.blender.org/manual/en/latest/render/shader_nodes/input/ao.html
23. https://docs.blender.org/manual/en/latest/render/shader_nodes/input/bevel.html
24. https://docs.blender.org/manual/en/latest/sculpt_paint/texture_paint/introduction.html

Polycount wiki
25. http://wiki.polycount.com/wiki/Edge_padding
26. http://wiki.polycount.com/wiki/Normal_map
27. http://wiki.polycount.com/wiki/Texture_Coordinates
28. http://wiki.polycount.com/wiki/Texture_atlas
29. http://wiki.polycount.com/wiki/Curvature_map
30. http://wiki.polycount.com/wiki/Texture_Baking
31. http://wiki.polycount.com/wiki/Normal_Map_Technical_Details
32. http://wiki.polycount.com/wiki/ChannelPacking
33. http://wiki.polycount.com/wiki/Ambient_occlusion_map
34. http://wiki.polycount.com/wiki/Mip_mapping

PBR, texel density, trims
35. https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2
36. https://physicallybased.info/ (and the cloned repo data)
37. https://www.beyondextent.com/deep-dives/deepdive-texeldensity
38. https://wiki.frozenbyte.com/index.php/3D_Asset_Workflow:_Tile_Textures_and_Trimsheets
39. https://www.nilo.io/articles/roblox-prop-textures-guide (third-party; marketing claims excluded)

Stylized, hand-painted, toon, GDC
40. https://80.lv/articles/002mrs-crafting-a-wow-diorama-textures-painting-lighting
41. https://gamesartist.co.uk/forest-witch/
42. https://80.lv/articles/kraken-attack-stylized-approach-to-pbr
43. https://80.lv/articles/mastering-hand-painted-textures-with-angelina-diez
44. https://80.lv/articles/tutorial-creating-stylized-textures-for-games
45. https://blog.habrador.com/2018/08/stylized-graphics-fortnite-sea-of-thieves.html (Fortnite + Sea of Thieves GDC summaries)
46. https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The (GDC 2015, Motomura) + polycount threads on it
47. https://roystan.net/articles/toon-shader/
48. https://medium.com/velan-studios/tip-of-the-brush-creating-stylized-art-in-a-pbr-world-b803b91c082f (403; claim via search snippet)

Colour and readability
49. https://www.slynyrd.com/blog/2018/1/10/pixelblog-1-color-palettes
50. https://icewyrmgames.github.io/research/reducing-visual-confusion-in-your-game (via search)
51. https://bugnet.io/blog/readable-game-art-why-clarity-beats-detail (via search)

Added in v2
52. https://devforum.roblox.com/t/3050119 (Roblox staff: Vertex Colored Meshes using Blender and Studio, 2024)
53. https://devforum.roblox.com/t/vertex-coloring-support-for-surfaceappearance/3981469 (2025 request: vertex colour vs SA)
54. https://create.roblox.com/docs/physics/units (1 stud = 28 cm)
55. https://create.roblox.com/docs/art/modeling/gltf-export (local; glTF export beta carries textures + vertex colours)
56. https://marmoset.co/posts/toolbag-baking-tutorial/
57. https://www.reedbeta.com/blog/understanding-bcn-texture-compression-formats/
58. https://en.wikipedia.org/wiki/Adaptive_scalable_texture_compression (ASTC bit-rate table)
59. https://github.com/unity3d-jp/UnityChanToonShaderVer2_Project/blob/release/legacy/2.0/Manual/UTS2_Manual_en.md (local; step, feather, shading grade map)
60. lilToon shader property defaults (local repo `.shader` files)
61. https://docs.blender.org/manual/en/latest/addons/import_export/scene_gltf2.html (local rst; ORM channels, glTF Material Output for AO)
62. https://github.com/nutti/Magic-UV/wiki (pack UV that stacks similar islands; world scale UV)
63. https://github.com/RodZill4/material-maker (node library; scratches defaults read from `scratches.mmg`)
64. https://ucupumar.github.io/ucupaint-wiki/ (layer/mask types read from source `common.py`)

---

## 7. Cloned repos (`C:\Users\Eriol\skills-library\texturing\`, .git removed, nothing executed)

| Folder | What it's for |
|---|---|
| `Roblox_creator-docs` | sparse: art/modeling, parts, lighting, performance, SA/MaterialVariant/Lighting/AlphaMode/MaterialPattern yaml. Primary Roblox facts |
| `Roblox_roblox-blender-plugin` | official uploader. FBX export settings (`lib/export_fbx.py`: COPY + embed textures, −Z fwd, Y up) |
| `franMarz_TexTools-Blender` | UV tools + 40 bake modes (bevel normal, curvature composite, dust, cavity, thickness, ID). Texel density get/set, checker maps |
| `mrven_Blender-Texel-Density-Checker` | TD calc/set/visualize. The formula and units doc |
| `nutti_Magic-UV` | ships inside Blender. `uv.muv_pack_uv` packs while **stacking near-identical islands** (center/size deviation tolerances), plus World Scale UV (texel density), UV Inspection (overlap/flip), Texture Lock/Projection, Copy/Paste UV |
| `Radivarig_UvSquares` | `uv.uv_squares`, `uv_squares_by_shape`, `uv_snap_to_axis(_and_equal)`: quad islands to a grid, for trim strips |
| `oRazeD_UVToolkit` | archived re-upload of the paid UV Toolkit 2.1 (GPL): straighten, select by type, island ops |
| `mio3io_mio3_uv` | v2 for Blender 5 (v1.5 for 4.x): Straight, Gridify, Rectify, Virtual Mirror, Align, Orient World, Sort. Character-friendly |
| `jpcy_xatlas` | chart and pack algorithm reference: padding, texelsPerUnit, bilinear, chart cost weights |
| `mmikk_MikkTSpace` | tangent-space standard. Quad split by shortest diagonal |
| `danielenger_Principled-Baker` | bakes Principled inputs to maps (emission-route technique) |
| `GarikDog_autobake_tools` | bevel-shader normal + AO auto bake |
| `ucupumar_ucupaint` | Blender layer-based texture painting (Substance-style layers in nodes) and bake to image |
| `RodZill4_material-maker` | procedural material node library (edge wear, grunge, tiling generators) |
| `AntonPalmqvist_physically-based` | measured PBR values database (materials.json). Source of the sRGB numbers above |
| `lilxyzw_lilToon` | toon shader reference: shade colours, borders, rim, matcap |
| `unity3d-jp_UnityChanToonShaderVer2_Project` | UTS2 manual: base/1st/2nd shade, step and feather, shading grade map |
| `KhronosGroup_glTF-Blender-IO` | docs only: which Blender node setups export as glTF materials |
| `davincidreams_agent-team-plugins` | agent texturing skill: generic overview, no numbers. Low value, kept for comparison |
| `omer-metin_skills-for-antigravity` | `texture-art` skill: useful "sharp edges" list (BC5 for normals, never BC1; metallic histogram check). Its padding numbers are half Polycount's and its rust rule conflicts with Adobe (§5.5) |

20 repos cloned. All were opened. Readmes or key source files read: Roblox docs, Roblox plugin `export_fbx.py`, TexTools `op_bake.py`/`utilities_bake.py`/`op_texel_density_get.py`, Texel Density Checker docs + formula, Magic-UV `pack_uv.py`, UvSquares ops, mio3 readme, UVToolkit readme, xatlas `xatlas.h` options, MikkTSpace header, Principled-Baker readme, autobake readme, Ucupaint `common.py` types, Material Maker `scratches.mmg`/`dirt.mmg`, physically-based `materials.json` (full table converted), lilToon shader defaults, UTS2 manual, glTF docs rst, both agent skills.
