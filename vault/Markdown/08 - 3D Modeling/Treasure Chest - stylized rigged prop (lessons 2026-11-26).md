---
tags: [blender, roblox, stylized, rigging, animation, palette-texture, lessons]
status: Built, rigged, animated and QA-passed in Blender 5.3 on 2026-11-26 (blender-asset-qa: pass). FBX import into Studio, the skinned look in Roblox and the animation import are NOT yet tested.
---

# Treasure Chest: a stylized rigged prop (lessons 2026-11-26)

Files: `Assets\03 Blender and 3D\Treasure Chest`:
- `TreasureChest.blend`
- `build_chest.py`, `rig_chest.py`, `export_chest.py`, `review_chest.py`
- `ChestPalette.png`
- `export\Chest.fbx`, `export\ChestOpen.fbx`, `export\ChestIdle.fbx`
- `renders\review_sheet.png`, `renders\anim_strips.png`

Studied from "Stylized Treasure Chest Full Tutorial Modeling" (YouTube 0kfXwK6gM0s, frame by frame at 2 fps). The chest is our own design, not a copy.

## Result
- 4,860 tris (base 3,344, lid 1,516), 3.9 x 2.66 x 1.96 studs, one 64 px palette texture, one material.
- Rig: `Root` plus a `Lid` bone hinged on the base's back edge. Both meshes are skinned 100% to one bone each.
- **ChestOpen** (40 frames at 30 fps):
  1. anticipation squash (x1.07, z0.86) on frame 7
  2. stretch, hop and the lid flying to 112 degrees on frame 11
  3. landing squash as the lid falls back to 94 degrees
  4. settles at about 102 degrees
- **ChestIdle** (60-frame loop): a squash, a hop with a 5-degree roll and a 14-degree lid peek, then the landing.

## What made it read as cartoony (measured)
- **Use the Standard view transform** for stylized flat colour. AgX greyed the gold into khaki at the same values.
- **Linear material colours, then sRGB in the palette PNG.** Writing linear values into an sRGB image turned gold orange and wood maroon. Convert with the sRGB curve before writing the pixels.
- **Chunk:** 16 cm corner posts, end caps that overhang 4 cm, and gold bevels of 2 to 2.4 cm with 3 segments. Thin trims read as cheap.
- **Wood:** linear (0.34, 0.095, 0.022) planks over a darker (0.085, 0.022, 0.007) core. The planks stand proud by 2.8 cm with 1.4 cm gaps, so the planks read at game distance.
- **Faceted lid:** a 5-facet half polygon, flat-shaded with bevels. Gold straps use the same profile pushed out 2.2 cm.

## Bugs worth remembering
- **Parameter collision:** `arch_prism(..., segs=)` meant the number of arch facets, while `segs` in `**kw` was meant for the bevel. Straps silently became 3-facet arches that dipped under the 5-facet wood, so only gold stubs showed. Give geometry and bevel counts different names.
- **Hidden source objects aren't evaluated.** Baking modifiers from a collection hidden in the viewport returned unbevelled meshes (924 tris instead of 4,860). Unhide it while baking.
- **Coplanar undersides:** every arch piece sharing the hinge plane z-fought, and it flickers when the lid opens. Lift the pieces 2 to 4 mm so the rim's underside is the only face there.
- **The opening direction is a sign you must measure.** For a bone pointing +Z with roll 0, local X equals world X. A negative X rotation swings the lid back over a hinge at the back. Checked at the open hold: the lid sits at y 0.296 to 0.646 (behind the hinge at 0.30), and its top reaches z 1.11.

## Palette texture trick (for any flat-colour Roblox prop)
Put each material colour in a 16 px swatch of one 64 px image, then UV every face onto a tiny planar patch inside its swatch. The patch must not be zero-area, because engines compute tangents from UVs. One texture plus one material keeps a skinned MeshPart crisp, with Closest filtering. The lid's downward faces get the dark-wood swatch, so the inside reads as dark when it opens.

## Still to verify in Studio
- Import size: exported at 3.5714 studs per metre, -Z forward, Y up (same as Props Set 01).
- That skinning works on import.
- `ChestOpen`/`ChestIdle` through the Animation Editor's FBX import.
- Whether the Glow swatch needs a Neon part or a PointLight to glow in game.

## v2: rebuilt from the tutorial's actual construction (same day, after Daniel said v1 looked nothing like it)
v1 copied the tutorial's parts list (lid, straps, lock, handles) but not its **form**, so it read as a box with posts. v2 uses the tutorial's method:
- **One side profile is the whole chest:** a tapered base (wider at the seam, chamfered bottom corners) and short straight lid sides with a 3-facet arch, run along the length. The seam is a profile vertex, so everything splits into base and lid for the hinge.
- **End frames, straps and belts are offsets of that profile** (`offset_polygon`, mitred). The frame is the band between +4.5 cm and -8.5 cm, standing 8 cm proud of a recessed end panel. Built one prism per profile edge, then **welded** (`remove_doubles`) so the ring bevels as one piece. Without the weld, every edge shows as a seam.
- **Planks on every profile edge**, about 15 cm boards, 2.2 cm proud with 1.2 cm gaps; the lid facets become plank rows.
- Gold knob blocks on top of the end frames, a heavy belt either side of the seam (stopped 3 mm short of it: no face fights and a crisp seam line), and a big shield lock with a hasp touching the belt.
- 8,678 tris, 4.1 x 3.5 x 2.2 studs. Hinge at y 0.46, z 0.505.

**Lesson: study the tutorial's FORM, not its parts list.** The silhouette and the profile-driven construction are what made it read as "that chest". Compare silhouettes side by side before adding detail.

Smaller v2 lessons:
- Flat bmesh `dissolve_limit` turns a torus's flat side faces into ring-shaped n-gons with holes. Skip the dissolve on tori.
- Belt ends that meet a frame put both bevel chamfers on one plane. Bury one end inside the other part.
- QA still reports 4 coplanar tri pairs in ChestBase that my centroid probes can't find in the source or merged mesh. They're likely sub-millimetre edge contacts. Check by eye in Studio.
