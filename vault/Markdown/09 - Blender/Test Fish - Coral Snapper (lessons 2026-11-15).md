---
tags: [blender, modelling, creature, rig, animation, field-tested]
date: 2026-11-15
---

# Test fish: Coral Snapper (2026-11-15)

Daniel's first test of the GitHub skills haul. Files are in `Assets\03 Blender and 3D\TestFish`: `build_fish.py` (whole asset from code), `render_fish.py` (review sheets), `CoralSnapper.blend` / `.fbx`, color and normal PNGs, `renders\`.
Verdict from Daniel: "looks good, good first try." He wants the animation to feel more alive next time.

## Final numbers

3,164 tris, 1 material, one 1024 color map plus normal map, 9 bones (Root does not deform), at most 2 influences per vertex, 0 unweighted verts. Actions: Swim (30f loop), Idle (60f), Flop (40f). FBX is 0.95 MB with embedded textures; nose faces -Z in Roblox.

## Method that worked

- The body is lofted from cross-sections: separate back, belly and width profile curves per station, plus a superellipse ring. Fins are flat grids solidified in bmesh with rim faces, so the whole fish is one bmesh and its bone weights are written while building.
- Body UV is (along, around), not (around, along), so scale texels stay even. Paint the texture in the same space with numpy; no PIL needed.
- Scales use overlapping discs: the visible scale at a point is the most forward disc that covers it. Its distance from that disc's centre drives the rim shading and the normal map.
- Eye UV uses an azimuthal projection (angle off the outward axis becomes the disc radius), so the back of the eye keeps UV area.
- The review loop caught everything worth fixing: self-check, then a cold subagent review with measurable fixes, two cycles.

## Mistakes the reviewer caught (cycle 1, 5/10)

- **Snapper proportions:** depth about 2.7:1 (the first pass was 3.5:1), head 27% of body length, a hump behind the head, a short tail stalk.
- **Face appeal:** blunt snout, eye 40% bigger with a highlight, mouth 1.5x longer, a faint gill seam (the dark seam read like a mask). Mouth corners turn up, because a straight downward slope reads grumpy.
- **Tail:** fork 40% of tail length, broad lobes. Needle lobes vanish edge-on.
- **Fins:** give them real thickness (about 2% of length) or they disappear from the front and top. The dorsal fin needs uneven spines, the tallest at the front and a rounded soft lobe at the back.
- **Texture:** about 20 scale rows, not 40. Fade scales off the head and belly, darken the back, and add one strong marking (a wide stripe or a dark tail rim). Halve the normal-map depth.
- **Swim:** spread the wave over every bone at 0.12 of a cycle lag each, with no bone over about 16°. A lag of 0.2 cancels the wave out, and big angles on one bone kink the mesh.
- **Flop:** spread the curl over 4+ bones at 25° or less each. Add a hop of 0.3 body-heights and some roll.

## Tooling found

- The Blender 4.5 add-on `blender_mcp_bridge` (port 9876) speaks newline JSON (`python.execute`), not the protocol the official Blender MCP tools expect, so those tools time out. `Assets\03 Blender and 3D\tools\blender_live.py` drives the open window: `python blender_live.py script.py`. Build scripts check `bpy.app.background`: they factory-reset only when headless; live, they replace just their own objects.
- `blender-asset-qa/qa_check.py` works on 4.5. It checks the posed frame, so a pectoral flap touching the body shows up as z-fighting. Use `no_modifiers=True` for the rest-pose check.
- A cap fan whose centre shares the ring's u makes zero-area UVs. Nudge the centre inward.

## Next time (animation must feel alive)

Idle needs secondary motion: fins fanning out of sync, small pitch and roll drift, an occasional tail flick, a breathing pulse on the gills. Add hit-react, turn or dart, and a caught-struggle clip, with overlapping action (tail lags the head), ease in and out, and holds instead of pure sine loops.
