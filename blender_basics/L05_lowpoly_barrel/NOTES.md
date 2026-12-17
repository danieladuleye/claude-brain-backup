# L05: Grant Abbitt, low-poly barrel (0jWLjAaIEMg)

**Result:** `build_barrel.py`, a headless build of his steps 1:1 in bmesh. Renders and `barrel.blend` are in `out/`.
- 448 tris, 226 verts, 2 material slots (Wood, Metal), UV mapped.
- blender-asset-qa with the roblox profile passes: 0 errors, 0 warnings, resting on z=0.
- The wire review sheet (`out/qa_wire.png`) is clean.

**Grade: B-.**
- Matches him: the silhouette, the thick plank rim, the sunken caps, the hoops, the material split, and the stack layout.
- Off: the wood between the hoops should bulge out as the widest part (see his frame f/0430); mine is straight there, because I scaled the rings out *before* the bevel. Fix: bevel first, then scale the middle loop out.
- Off: his metal has brighter silver highlights. The radial backdrop is approximated with a floor the same colour as the world.

**Values read on screen beat the study's estimates.** The inset thickness is 0.2953 (estimated 0.12), and the cap sink is "Scale 0.8359 along global Z" (estimated 0.85). Always crop the operator panel in the frames before guessing a value.

**Script lessons:**
- `bmesh.ops.bevel` on a loop returns the new band faces in `r['faces']`; those are the hoop faces.
- Deleting the source faces after `extrude_face_region` (FACES_ONLY) leaves their side edges as wire edges, 32 here. Delete any edge with no linked faces afterwards.
- Roblox has no n-gons, so fan the sunken caps with `bmesh.ops.poke`.
- Dark scenes make metal render black. A metal needs something bright in the world to reflect.
- The skill `blender-asset-qa/scripts/review_shots.py` used a Blender 5 attribute (`media_type`). It now has a `hasattr` guard so it runs on 4.5. Its `--out` argument must be a .png file path, not a folder.
