# Sheep v12/v13 wool rebuild

The wool is ONE watertight mesh, made as an exact-boolean union of a few big chamfered solids (`wool()` in sheep_build.py, helpers cbox, band_solid and union_into). Shading is flat, with pack_tone and a flat-painted rim. The cap is a light tone on top and the CREASE cream goes on the downward faces.

## Tried (renders: turn_v12A/B/C, turn_v13D/E/F)
- A, chunky clumps: a core, 3 back clumps and side bulges, plus a zig-zag skirt. Reads fluffy, but the side bulges look like cubes stuck on. That is the v11 complaint again.
- B, a coarse convex hull of a barrel with pushed-out points, plus a skirt. It reads as a faceted rock or gem, not fleece. Rejected.
- C, llama tiers: a core, a cap band with a zig-zag hem and a skirt band with a zig-zag hem, all fused. This is the cleanest and the closest to the pack's llama fleece, but the top is flat like a table.
- D/E/F are iterations on C. They add low back clumps to round the top. D has fine teeth. E has fewer, bigger teeth. F adds a third tier, which got busy and messy.
- WINNER: E. It has two clear zig-zag fleece tiers (the llama trick) and a crown broken into 3 soft chamfered lumps. It is goat torso size plus about 15%, and the legs show below the hem.

## Fixes
- Head gap: a wool collar is fused into the wool and overlaps the back of the head. A black neck core sits on the neck bone. Checked at graze (frame 50) and baa (frame 158): idle_gapcheck.png.
- Mouth: the throat is part of the head and stays static. Only the chin hinges, with the jaw bone head at (0, 0.3, -2.85). The baa pitch is 12° and the chew is 6°. At rest the mouth is a thin dark slit. See baa_strip.png (frames 50, 132, 140, 146, 158, 170).
- Head tuft: a camel-style zig-zag prism_x, with its spikes leaning forward.
- Tail moved back to z 1.62..1.98 so it is not inside the wool.

## Rebuild
Set the env var SHEEP_WOOL (default E), then run install_sheep.py and then rig_sheep.py live. The backup is sheep_build_v13.py.

## v14 (after Daniel's v13 verdict): computed llama-neck tiers
- The wool is `wool_tiers()` (SHEEP_WOOL=G, now the default). It is one crown block with a flat crisp top and no pads, plus 3 tiers built as frustum rings (`tier_solid`), like the llama neck. Every tier uses the same numbers: drop H=0.52, teeth depth D=0.2, tops step out 0.05, hems flare 0.15, and the teeth pitch is 0.36.
- Each tier's top tucks inside the hem of the tier above, so the teeth above hang over the next ledge. The ring corners are verts with an even tooth count per edge, so the teeth wrap the corners cleanly. Tooth tips are set on the side-wall plane, which removed the pleated look of v14b/c.
- Neck collar: 2 square-cornered tiers built the same way, with no chamfers. The neck block is square.
- The boolean solver is now MANIFOLD. EXACT dropped the middle tier and the core in v14d.
- Iteration renders: turn_v14a..g; the final is turn_v14.png, shown next to the pack llama.
