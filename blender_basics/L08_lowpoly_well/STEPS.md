# L08 - Grant Abbitt "Create A Low Poly Well | Beginners Tutorial | Blender 2.8 | Easy" (OlnkGCdtGEw, 14:09, Blender 2.8x)
https://www.youtube.com/watch?v=OlnkGCdtGEw . First "simple stylised build". Part 1 of a series: this video does the
stone ring (bricks bent into a circle with Simple Deform) and shows the wooden frame (posts, beams, crank). Roof
tiles, ground disc and materials come in his next episode, so there are none here. All ops are the same in Blender
4.x/5.x. (His 2024 Blender 4.2 remake, QPh8h0hWkg0 and 4 more parts, runs ~75 min, too long for this slot.)
New tools vs L01-L07: modelling separate pieces inside one mesh (L select linked), Simple Deform Bend modifier,
Apply modifier, Set Origin > Origin to Geometry, N-panel typed location, R Z rotation to offset brick courses,
M move to collection, proportional editing (O, wheel radius) on several objects at once, Ctrl+A apply scale before bevel.

Study: transcript by faster-whisper small.en (YouTube subtitles hit HTTP 429), 1 fps frames, 5 s contact sheets,
1080p crops. Source files: `C:\Users\Eriol\Downloads\blender_study_OlnkGCdtGEw\` (video.mp4, transcript.txt,
f/ frames, sheets/, crops/).

Honesty about values: these were read on screen: brick bevel width 0.131 m (status bar while dragging, 1:20), Simple
Deform Bend axis Z, angle 360 (panel, 5:30-5:42), ring dimensions 13.8 x 13.8 x 2 m (N panel, 7:00), location typed
0,0,0, beam bevel width 0.118 m (status bar, 13:00). Bevel operator panels stayed collapsed, so segments are taken
as the 2.8 default of 1; the faceted look in the frames agrees. Everything marked ~ is estimated from frames.

## Steps (timestamp - operation - values - bpy)
1. 0:51 Keep the default 2 m cube. Tab, edge mode (2), A all edges.
2. 1:06 Ctrl+B bevel all edges, width **0.131 m**, segments 1 (~), on a 2 m cube (about 6.5% of the size,
   a heavy chunky bevel = the stylised stone look).
   `bpy.ops.mesh.bevel(offset=0.131, segments=1, affect='EDGES')`
   bmesh: `bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.131, segments=1, affect='EDGES', profile=0.5)`
3. 1:45 Face mode (3), A, Shift+D, X: copy beside the first one (~2.1 m along X, small gap).
   bmesh: `d=bmesh.ops.duplicate(bm, geom=all); bmesh.ops.translate(bm, verts=new_verts, vec=(2.1,0,0))`
4. 2:06 Z wireframe, box-select the copy's +X end faces, G X +1 m so the brick is **3 m** long ("one and a half
   times the other"). Ctrl+R one loop cut in the middle, right-click (no slide).
   bmesh: translate end verts (x > centre) by (1,0,0); `bmesh.ops.subdivide_edges(bm, edges=long_edges, cuts=1)`
5. 3:36 Shift+D X the 3 m brick again, G X end faces so it is **4 m** (twice the original). Add a loop cut,
   Alt+LMB the loops and GG edge-slide them so the 4 m brick has ~3 cuts evenly spaced (one per ~1 m).
   Rule (4:08): every brick needs cuts about every metre or the bend leaves straight flat blocks.
   The 2 m brick also gets one cut (visible in the 5:40 edit-mode frame).
6. 4:19 Front view, A, Shift+D X, then once more on all: 4 rows of [2 m, 3 m, 4 m] = ~36-37 m long strip.
7. 4:44 Tab to object mode. Modifier > **Simple Deform**, mode **Bend**, Axis **Z**, Angle **360** degrees (typed).
   It bends about the object origin, which is fine since the origin is the strip's centre.
   `m=obj.modifiers.new("Bend",'SIMPLE_DEFORM'); m.deform_method='BEND'; m.deform_axis='Z'; m.angle=math.radians(360)`
   Then 5:52 **Apply**: `bpy.ops.object.modifier_apply(modifier="Bend")`.
   Result: ring outer diameter **13.8 m**, height 2 m (N panel, 7:00); radius of strip centre about 5.9 m.
8. 6:36 Object > Set Origin > Origin to Geometry, N panel Location typed **0, 0, 0**.
   `bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY'); obj.location=(0,0,0)`
   Why: scaling the copies (next step) has to happen about the ring's centre.
9. 7:05 Course 2: Shift+D, Z up ~2.0 m (one brick height, sits on course 1), S ~0.92 (slightly smaller ring =
   inward step), R Z ~10-20 degrees so its joints do not line up with course 1.
   bpy: `c=obj.copy(); c.data=obj.data.copy(); c.location.z=2.0; c.scale=(0.92,0.92,1); c.rotation_euler.z=math.radians(15)`
10. 7:37 Course 3: Shift+D Z from course 2, up 2 m, R Z again (~15 degrees more). Same scale as course 2.
11. 8:03 Course 1 copied to the top (course 4): Shift+D Z up, R Z, then 8:18 S ~1.05 so it is wider than the
    middle courses but **smaller than the bottom** (a lip). Final stack: 4 rings, bottom widest, slight
    stepping inward then a wider lip on top (see ref_*.png).
    Check: from above, no vertical joint lines up with the course below.
12. 8:32 Tidy: select Camera+Light, M > New Collection "camera and light", hide it. Select the 4 rings,
    M > New Collection "well". `bpy.ops.object.move_to_collection(collection_index=0, is_new=True, new_collection_name="well")`
13. 9:27 All 4 rings selected, Tab (multi-object edit), vertex mode, O proportional editing on (Smooth falloff,
    Connected off is the default), G with wheel to make a radius about one brick (~1 m). Pull single verts
    in/out/up by ~0.1-0.3 m all round so bricks look hand-made. Some single verts with O off.
    Scriptable equivalent: per-vertex seeded noise, keep it per brick (linked island) so blocks stay solid:
    for each island, offset its verts by a random (+-0.15, +-0.15, +-0.1) vector, plus per-vert +-0.05.
    `bpy.ops.transform.translate(value=..., use_proportional_edit=True, proportional_size=1.0, proportional_edit_falloff='SMOOTH')`
14. 10:45 Look check in solid view with a MatCap (Viewport Shading > MatCap). Not a material.
15. 11:31 Wooden frame (the "homework", built by timelapse): Shift+RMB places the 3D cursor beside the ring,
    Shift+A Cube, move to the side (one post each side of the ring, on the X axis just outside the ring).
16. 11:59 Post: S Z tall (~5x the ring height, top roughly 2.3 x the well height in the ref), S Shift+Z thin
    (cross-section ~0.6 x 0.6 m). Object-mode scale makes bevel uneven, so **Ctrl+A > Scale** first (12:41),
    then edge mode, Ctrl+B, width **0.118 m** (on a ~0.6 m beam: "only a slight amount" vs the stone).
    `bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)`
    `bpy.ops.mesh.bevel(offset=0.118, segments=1)` (scale this to ~0.03 m if your beam is 0.3 m thick)
17. 13:33 Frame shown finished: 2 posts with a few loop cuts, a top beam with the ends curving up (cuts rotated),
    a second crossbeam lower down, small angled braces, a crank handle on one post. Distort: Alt+LMB a loop cut,
    R ~3-8 degrees, S 0.9-1.1 on some loops ("slight variations").
    bmesh: for each cut loop `bmesh.ops.rotate(bm, verts=loop, cent=loop_centre, matrix=Matrix.Rotation(r, 3, axis))`.

## Materials and look (from the finished turntable at 0:00-0:15 and 14:01-14:09; not built in this part)
Sampled by eye from the renders, all ~:
- Stone light ~#B9B4B2, stone dark ~#7F8590 with a few bluish-grey bricks ~#5E6675 (per-brick colour variation).
- Wood ~#B8783A (warm orange), shadow side ~#8A5424.
- Roof tiles ~#C9675F (salmon red), dark ~#9C4A48.
- Ground disc sand ~#E8BE90, pebbles grey ~#8E8C8E. Background ~#B9D6EA.
View transform: not shown in this video. The turntable is a 2.8-era render and the 2.8 default was **Filmic**
(soft, low-contrast pastel look agrees). Use Filmic, or AgX in 4.x, to match; with Standard the colours above
will look more saturated.

## Roblox notes
- He says himself it is "not optimized for games". Each brick is a beveled box (about 26 faces), and four rings of
  about 18 bricks give about 3.5-4k tris for the base. For Roblox: bevel segments 1 is fine, drop the hidden
  inner bottom faces, or bake the ring as one MeshPart. Keep under about 2-3k tris per well for a placeable prop.
- Scale: his ring is 13.8 m wide, so scale the whole thing to ~0.3 before export (a Roblox well is ~8-10 studs wide
  with 1 m = ~3.57 studs, or export and set the size in Studio). Apply scale (Ctrl+A) before FBX export.
- Join the 4 rings into one mesh = one MeshPart and one draw call; the frame can be a second MeshPart.
  Use a collision fidelity of Box or Hull for the ring (players don't need to fall in), and CanCollide off on the roof.
- Brick colour variation: vertex colours or a small palette texture atlas (one material) suits Roblox better than
  many materials. Roblox does not use Filmic/AgX; colours in Studio look like Standard, so pick hex values from a
  Standard-view render.
- Simple Deform Bend to 360 is the reusable trick: any straight strip (fence, wall, ring of planks, tower) can be
  bent into a closed circle. Strip length = 2 pi r; add cuts about every metre.

## Reference images
ref_000_5 to ref_014_5 (opening turntable, 15 angles) and ref_841_5 to ref_848_5 (closing turntable, 8 angles):
the finished well with roof, ground and materials from the full series. The part-1 result is the 4-ring base and
the grey frame at 13:30-14:00 (see sheets/s13.jpg in the study folder).

---

# Part 2 (+ Part 3) - roof tiles, ground, materials, lighting, render

Sources: "Create A Low Poly Well | Beginners Tutorial | Blender 2.8 | PART2" (YouTube bWHhx4uos84, 16:33) and "... PART3" (m7m3QkwRcGE, 26:34).
Local study: `C:\Users\Eriol\Downloads\blender_study_bWHhx4uos84\` and `...\blender_study_m7m3QkwRcGE\` (f/ = 1 fps frames, sh/ = contact sheets, hi/ = full-res panel frames).
Blender 2.80, EEVEE. Part 2 = roof tiles only. Part 3 = winch rope detail, ground pebbles, ALL materials, HDRI, 3 sun lights, render.

## Key finding: his "shading" is just flat Principled BSDF colours
Every material is a plain **Principled BSDF -> Material Output**, no textures, no vertex colour, no noise, no AO node, no edge wear. The look comes from:
1. **Modelling with chunky, irregular, hand-placed shapes** (each brick and tile a separate, slightly rotated/scaled piece, gaps visible). Light catches the many small faces.
2. **Colour variation by assigning 2-4 shades of the same material per object, face by face** (stones: base grey-blue plus darker/lighter bricks; roof: "brown red", "brown red light", "brown red dark" assigned to random individual tiles in Edit Mode).
3. **Lighting**: HDRI world at 0.8 + warm key sun + cool blue fill sun + a third sun, EEVEE AO on, soft shadows, SSR.
So the fix for "default slop" is NOT procedural textures: it is irregular hand-built geometry, a curated warm palette, per-piece shade variation and proper EEVEE light setup. Flat-colour slop looks bad because geometry is uniform, colours are untuned defaults, and lighting is one default light.

## Modelling (Part 2)
- **Bevels:** no Bevel modifier anywhere in Parts 2/3 (modifier panels show only "Add Modifier"). The softness of bricks came from Part 1's modelling; tiles are NOT bevelled at all, edges stay sharp. Do not add bevels to tiles, wood or ground.
- **Roof tile method:**
  1. Add Plane, Edit Mode, cut/merge the bottom corners so the tile has a pointed/clipped bottom (5-6 sided shingle). Extrude for a little thickness.
  2. Shift+D duplicate along X to make a row of ~8-10 tiles; vary each slightly (G/R/S per tile, some clipped differently) so no two are identical.
  3. Duplicate rows upward, offset half a tile, overlapping like shingles -> a flat irregular patch (~4-5 rows).
  4. Join, then in **Sculpt Mode Grab brush** (radius ~57px, strength 1.0) push tiles to break the grid and lift some edges.
  5. Move patch onto the roof; add a **Lattice** (two lattices: Lattice, Lattice.001) and use a Lattice modifier to bend the patch to the curved roof beam (dips in the middle, ends lift). Mirror/duplicate for the other side of the roof. Some tiles nudged by hand afterwards so they stick out and hang over the gable.
- **Ground disc:** a low-segment Cylinder (Cylinder.004), very flat, wide; edges stay sharp.
- **Pebbles:** Icospheres (subdiv 1), scaled non-uniformly, flattened, scattered randomly on the disc in clusters, plus a few bigger rocks leaning against the well base. Some placed on top of the well wall rim.
- Part 3 start: winch drum gets a rope wrap = row of separate rings (cylinders) around the axle, rope line down into the well.

## Materials (Part 3) - all Principled BSDF, Specular 0.5, Metallic 0
Hex values are sampled from the on-screen colour swatches (display sRGB, so +-small error):
| Material | Base colour | Roughness | Notes |
|---|---|---|---|
| Wood (frame, winch, bucket) | `#DB9D60` (warm tan-orange) | ~0.5 | one material on all wood |
| Roof tiles, first pass | `#9E6456` (dusty brown-red) | 0.5 | later changed |
| Roof "brown red" (main) | `#DE7C4C` -> tuned to about `#E17253` | 0.5 | |
| Roof "brown red light" | very light pink, approx `#E6A08A`-ish (swatch shown white while editing) | 0.5 | assigned to random single tiles |
| Roof "brown red dark" | `#854532` | 0.5 | assigned to random single tiles |
| Stone bricks (main) | `#72767C` grey-blue (final reads lighter blue-grey in render) | 0.655 | |
| Stone variants | darker blue-grey and lighter grey bricks | ~0.65 | assigned per brick, maybe 1 in 6 dark |
| Ground disc | `#F9CB79` sand/cream (renders peachy cream) | ~0.5 | |
| Pebbles | same stone greys | | |
| Rope | pale cream / light beige | | |
Workflow: pick a colour in the viewport (Material Preview), Edit Mode, select individual faces/tiles (L to select linked), add material slot, Assign. He compares against reference images (a stylised blue-roof well) for palette.

## Lighting & world (Part 3)
- **World:** Environment Texture "Old City Centre.jpg" (an HDRI-like photo, Equirectangular, sRGB) -> Background **Strength 0.8** -> World Output. Gives coloured ambient and reflections.
- **Light (key):** Sun, colour `#FFF1DB` (warm white), **Strength 2.0**, Specular 1.0, Angle 11.4 deg (soft shadow), shadow softness 3.0, bias 1.0, contact shadows off.
- **Light.001 (fill):** Sun, colour `#9AB7FF` (cool blue), **Strength 0.4**, Angle 11.4 deg, coming from the opposite side.
- **Light.002:** a third sun (rim/back); exact values not shown on screen.
- **EEVEE:** Render samples 64, viewport 16; **Ambient Occlusion ON** (factor 1.0, trace precision 0.25, bent normals ON, bounces approx ON; distance small, value hidden by cursor); **Bloom OFF**; **Screen Space Reflections ON** (trace 0.25, max roughness 0.5, thickness 0.2m, edge fading 0.075, clamp 10); Shadows VSM, cube 512px, cascade 1024px, **Soft Shadows ON**, light threshold 0.01; Film filter 1.5px, **Transparent ON** (background added later in compositing / the final shows a flat light blue `#B7D2EC` backdrop).
- **Colour management:** panel not opened on screen -> Blender 2.80 default = **Filmic, Look None**.

## Final camera
- Camera ~ three-quarter, elevated about 30 deg looking down (camera rotation X ~ 60-ish), well framed centred with the disc filling the lower half. Viewport focal length shown 50mm; the camera itself is default **50mm**. Lock Camera to View used to frame. Final renders show a slow turntable on a light blue background.

## Refs saved here
ref_p2_turntable_1..6.png (finished well turntable), ref_p3_final_2/6.png, ref_p3_end_1585/1590.png (final renders), ref_p3_render_1395.png, ref_p3_viewport_stone_variation.png, ref_p3_fill_sun_world.png (fill sun + world nodes), ref_p3_eevee_settings.png, ref_p3_roof_tile_colour_steps.png (light/dark tile assignment).

### Corrections from the Part 3 transcript (faster-whisper)
- **Bevels do exist, but only on a few pieces:** the winch handle is "the usual bevelled cube"; the rope/drum ends get Ctrl+B with a few segments; the rope rings are "a cylinder with a bevel around the top and the bottom" for a smooth look. Tiles, ground disc and wood frame are not bevelled in these parts.
- **Pebbles:** after duplicating he rotates each one on Z (and varies it) so copies don't look the same.
- **Light strengths: 2.0 (key, the only one that casts the visible shadow), 0.4 and 0.2.** All three keep default shadow settings, no contact shadows.
- **AO Distance = 7** (the default 0.2 does almost nothing; too high over-darkens contact areas). Soft Shadows "always on" in EEVEE.
- **Roughness:** he raises it on the roof to remove shine. Rope is "fairly yellowy but bright". He picks colours from references and mentions complementary colours.
- **Variation workflow:** a new slot based on an existing material, renamed (e.g. "brown red dark"), tone nudged, then L-select a couple of tiles and Assign. Only a few tiles per variant.
- **HDRI:** world strength about 0.8; swapping the HDRI changes the mood, so rebalance the light strengths after.
