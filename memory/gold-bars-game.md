---
name: gold-bars-game
description: "Sell a Million Gold Bars prototype (started 2026-11-04 in Place1): the pitch, the gold bar mesh asset IDs and Blender files, and the FBX upload recipe that worked."
metadata:
  node_type: memory
  type: project
  originSessionId: 20d0d3f2-361c-4c46-8e99-1f34df1b0d49
  modified: 2026-11-05T07:56:10.307Z
---

**DROPPED 2026-11-05 ("just drop this idea for now"), mid-"script the first slice".** No game scripts were ever written; the place holds only the blockout v2, assets, and his TutorialKit/Rig. Don't resume unless he brings it back.

Daniel picked **Sell a Million Gold Bars!** on 2026-11-04 after rejecting many pitches. The pitch: drill gold, smelt it into bars, stack a visible pile, and sell to trucks at a live gold price. Drills merge into better ones. Based on Oil Empire, Lumber Empire and Sell a Million Sushi holding up on a school day; see the vault note "Where Roblox ideas come from". Not approved past prototype.

**Gold bar mesh (done 2026-11-04):**
- Shape: trapezoid ingot, 2.37 x 0.68 x 1.18 studs, 148 tris, beveled edges, sunken top panel.
- Files: `Documents\Assets\03 Blender and 3D\Gold Bar\` (GoldBar.blend, GoldBar.fbx, preview png). Script: scratchpad `goldbar.py` (not kept).
- Model asset 127617385874076, MeshId rbxassetid://129819288667021.
- In Place1 (unsaved, placeId 0): `Workspace.GoldBar`, anchored, Metal, colour 255,184,28, box collision.
- Unused test upload: 105444128434218 (flipped normals). Ignore it.

**Cartoon version (2026-11-04, current, Daniel said the Metal one was too dark):**
- Own painted atlas `GoldBar_Cartoon.png`: bright yellow top panel with stamped GOLD and shine stripes, warm-gradient sides with stripes, orange ends, near-white rims.
- UVs are assigned by face family in `goldbar.py`.
- Mesh model 116348199258001, decal 115759211581930, image id rbxassetid://80596756097804 (decal ids are not image ids; resolve with InsertService:LoadAsset).
- In Place1 as `Workspace.GoldBar_Cartoon`, SmoothPlastic, white Color so the texture shows true. The old dark one was renamed `GoldBar_OldDark`.

**Place:** Daniel saved it as "sell a milly gold bars", place 74871410668381 (the Studio instance id changes on restart). He moved `GoldBar_Cartoon` to about (16.5, 0, -3.5). Leave it there.

**Blockout v1 (2026-11-05, Edit only):**
- `Workspace.Plot1`: 15 Plastic parts, all one grey (163,162,165), anchored. Plot space origin is CFrame (0,1,70), the floor top; the front faces -Z.
- Parts: Base 80x1x80; SpawnPad; DrillSlots Slot1-6 (8x0.2x8 at x -20/0/20, z 16/30); Drills.Drill1 4x8x4 on Slot1; Smelter 10x8x10 at the centre; StackArea 16x0.2x12; MergeStation 6x4x4; SellCounter 8x4x4 on the front edge; Road.RoadStrip 80x0.2x14 and Road.Truck 16x7x8 on the baseplate.
- A raycast check found no gaps. No screenshot was possible because a Rojo update popup covered the viewport.

**Loop change (2026-11-05, Daniel):** hired miner workers instead of drills. A miner goes down the mine, comes back with ore, drops it in a Deposit; the player carries ore to the Smelter, then bars to the stack, then sells. The blockout still has drills until he OKs the swap.

**Mine props (2026-11-05):**
- Low-poly faceted, flat shading, colours from a 4x4 palette atlas with the toon light baked into the UVs (lit vs shade swatch by face normal).
- Source: `Gold Bar\Mine Props\` (`MineProps.blend`, FBX files, `MineAtlas_<Ore>.png`). Script: scratchpad `mineprops.py`.
- Meshes: Pickaxe 118786624078515 (3.1x3.75x0.8, Grip attachment 0.8 above the handle end, PivotOffset there), Ore_Small 94203876892389, Ore_Medium 118657373513178, Ore_Large 81094659992428.
- Texture decals, second darker pass: Copper 86190607006378, Silver 101076562453111, Gold 107621703523491, Diamond 104993073648356.
- In the place: `ReplicatedStorage.Assets.Pickaxe` and `Assets.Ores.<Copper|Silver|Gold|Diamond>.<Small|Medium|Large>` (pivot at the bottom, non-colliding). A review row is in `Workspace.MineProps_Preview`.
- Mesh origins come in centred on their bounds, so pivots need PivotOffset.

**LOCKED CORE LOOP (2026-11-05; Daniel said "u choose"):** Sell a Million Sushi's structure, gold only. Studied from 2 full playthroughs and 3 guides.
- Hire a miner (cost escalates); batch hire x25 or x100 with auto-merge.
- Merge 3 of a tier into the next tier; 24 tiers. Each tier digs a bigger gold find (dust, flakes, nugget, ore S/M/L, bar, brick, crate, statue, crown...), with a 24-slot index.
- Collect finds and drop them in the Smelter at the live gold price (0.5x to 1.5x, refreshes every 30s).
- Smelter speed is the second upgrade (Sushi's chef skill).
- Bars stack, trucks buy them, collect the cash.
- Recruit trucks are the gacha for tier skips (Basic, Rare, Epic, Legendary, Mythic, Secret).
- Robux helpers: Collector, Gold Trader (sells at target price), Foreman 2x, second Smelter, VIP Buyer 1.5x, Cashier; permanent money boosts.
- A few miners walk into the mine as the visual; the tier counts do the real work.
- Copper, silver and diamond were deleted; only Gold ores remain.

**Pickaxe v2 (current):** mesh 135573817536164, about 3.74 x 4.1 x 0.54. Crescent steel head swept along an arc, darker sharpened tips, tapered handle, grip wrap, socket collar, pommel. `Grip` is 1.03 above the bottom. Gold atlas v3 decal 72852918733500 (image rbxassetid://108748736914607) is now on the pickaxe and the gold ores. Source: `Pickaxe_v2.blend` and scratchpad `pickaxe2.py`.

**Blockout v2 (2026-11-05, mine layout), replaces the drills:**
- `Plot1.Mine`: MineEntrance 16x12x6 at plot (0,_,37), MinerPath 4x0.2x10, Deposit 8x3x4 at z 22, CollectPad 6x0.2x4 at z 17, HiringBoard 6x6x1 at (-14, z 26).
- MergeStation moved to (14, z 26).
- `Smelting`: Smelter at the centre, SmeltPad 6x0.2x4 at z -7, PriceBoard 6x6x1 at (11, z 0).
- `Selling`: StackArea, SellCounter, CashPad 4x0.2x4 at (8, z -35).
- SpawnPad moved to z -28; it overlapped the counter in v1.
- `Road`: buyer Truck at x 14, RecruitTruck at x -14.
- **Pivot trap:** the Plot1 model's pivot is Base's centre (y 0.5 in plot space) because PrimaryPart is set, not the floor top. Add 0.5 to y when placing from `plot.WorldPivot`.
- The final check found zero gaps and zero overlaps.

**Upload recipe:** Blender CLI background, FBX with `apply_scale_options='FBX_SCALE_UNITS'`, axis -Z forward / Y up, and 1 Blender unit = 1 stud, which arrived at the right size. The MCP `upload_asset` tool has no key, but the shell has `ROBLOX_OPEN_CLOUD_API_KEY`. POST multipart to `apis.roblox.com/assets/v1/assets` with creator userId 1753695066, poll the operation, then `insert_asset`.

**Trap:** Foil on a gold mesh mirrors the white baseplate and looks hollow from above. That's not flipped normals. Metal reads as gold.
