---
tags: [roblox, studio, practice, build-plan]
---

# Practice Build Plan - Studio: "Teal Awning Shop"

Goal: a compact cartoony shop (26 x 19 stud footprint, about 23 studs to the chimney cap, 106 parts) built from Parts and WedgeParts only, no CSG, no meshes. Research: [[Studio Building]]. Blender preview and its critique are at the bottom. Do this in a NEW empty Studio place or a scratch place, never in one of Daniel's game places. Do not start a playtest.

## Contract

- Production path: Studio Parts + WedgeParts. Style: cartoony, chunky, readable at phone distance. Camera: third person, about 20-40 studs away.
- Grid: 1 stud structure, 0.5 trim, 0.25 offsets (doctrine). Roof panels are the only off-grid values (45 degree maths).
- Materials: Plastic with MaterialVariant `Universal` if the place uses that contract (his doctrine), SmoothPlastic is fine in a throwaway place. All Anchored, BottomSurface Smooth, TopSurface Smooth (no studs, minimal-accent look; thin trim must stay smooth anyway).
- Palette: cream walls #F4E4C1 dominant, supports timber #7B4B2E and terracotta roof #C8553D, accents teal #2E9E8F, yellow sign #F2B94B, glass #A9DDF2 at Transparency 0.4.
- Origin: centre of footprint at ground, ground top Y=0, front = +Z. Build everything in these numbers, then group and set the PrimaryPart to Plinth with its pivot moved to (0,0,0).
- Studio set-up: Move snap 0.25, Rotate snap 45 (then 90/1 as needed), Collisions off while placing.
- Add a 5-stud R15 rig 10 studs in front of the door to check scale. Delete it after.

## Build order (each pass: stop, screenshot front 3/4, fix, go on)

1. **Foundation** (Shell): Plinth, two steps, Floor.
2. **Walls**: front piers (4), sill walls (2), headers (2), door header, back wall four pieces (window hole), two side walls. Check with the rig: door 6 wide x 8 tall, sill at 3.5.
3. **Roof closure**: eave filler wedges (front and back), four gable wedges. TEST ONE WEDGE FIRST: the assumed default is tall edge on +Z. If the sloped face points the wrong way, flip every wedge's Y rotation by 180 in this list (the table's Rot column is written for that assumption).
4. **Roof**: Roof_Front (rotation X +45), Roof_Back (rotation X -45), then Ridge_Cap. Roof panels are Size 26 x 1 x 13.44. CanCollide false is fine (nothing walks on them), or true if you want to jump on the roof.
5. **Door frame, windows, shutters**: frames proud of the wall by 0.25; glass in the wall mid-plane.
6. **Awning**: ten wedge slabs alternating teal and cream with ten valance strips. Clearance check: roof eave bottom at the front is Y 9.5, awning top at the wall is Y 9.5 and falls to Y 8.5; a gap under 0.5 is OK because they don't touch. If the eave visually swallows the awning, shorten the roof overhang by 1 (Roof size Z 12.0, shift centres) or raise the awning 0.5.
7. **Sign, chimney, back window dressing, gable portholes**.
8. **Interior**: counter, shelf with six items. Walk the rig in: aisle between door and counter is 3.75 studs.
9. **Outdoor dressing**: planters + bushes, two barrels (not the same rotation), crates, small crate rotated 25.
10. **Collision pass**: only the rows marked Collide yes stay CanCollide (32 parts, 30%). Everything else CanCollide off, CanQuery off, CanTouch off, CastShadow off for bushes, shelf items, barrels.
11. **Gap probe**: run `roblox-build-and-model/scripts/probe_build_gaps.luau`, scoped to Shell and Roof. Expect zero misses. If it flags the front eave line, the eave filler wedge is the wrong way round.
12. **Audit**: `audit_studio_build.luau`; check Anchored 100%, no scripts, no unanchored parts. Grid test on non-roof parts.

## Wedge and CSG notes

- 45 degree roof means every wedge has equal legs (1 x 1 eave filler, 8 x 8 gable). That is why the numbers close with no gaps.
- Roof panel underside line: y = 19 - |z|. Panel centre is the underside midpoint (z 4.75, y 14.25) plus half the thickness along the normal (+0.354, +0.354) = (5.10, 14.60).
- Awning slab: tall edge at the wall (z 8), tapers to a point at z 11.5.
- No CSG. The round gable windows are a cylinder disc inside a darker cylinder ring (axis along X, so Size X is the thickness). If Daniel wants a hole through a wall later, that's the one place a Negate is worth it.

## Success checks (pass/fail)

- Gap probe 0 misses; Anchored 100%; CanCollide 25-40%.
- Rig walks through the door without hitting the lintel; reaches the counter.
- From 40 studs away, the silhouette reads: pitched roof, striped awning, chimney, hanging sign.
- Front facade has depth: awning shadow band visible in default lighting.
- Back and sides are not blank: back window with sill, gable portholes.
- At most 8 colours.

## Known weaknesses to fix in the second iteration (from the Blender critique)

See the bottom section. The first build should follow the table as written; the second pass applies the fixes.

## Exact part list

Folders: Shell, Roof, Details, Awning, Props. Units are studs; sizes are X, Y, Z; "T0.4" after the colour is Transparency 0.4. Positions are part centres. Rot is X,Y,Z degrees.

| Folder | Name | Class | Size X,Y,Z | Qty | Positions (X,Y,Z) | Colour | Rot | Collide |
|---|---|---|---|---|---|---|---|---|
| Shell | Plinth | Part | 26 x 1 x 19 | 1 | (0,0.5,0) | #8E8A86 | - | yes |
| Shell | Step_Upper | Part | 8 x 1 x 1 | 1 | (0,0.5,10) | #8E8A86 | - | yes |
| Shell | Step_Lower | Part | 8 x 0.5 x 1 | 1 | (0,0.25,11) | #8E8A86 | - | yes |
| Shell | Floor | Part | 22 x 0.5 x 14 | 1 | (0,1.25,0) | #C48A55 | - | yes |
| Shell | Front_Pier | Part | 1.5 x 10 x 1 | 4 | (-11.25,6,7.5); (-3.75,6,7.5); (3.75,6,7.5); (11.25,6,7.5) | #F4E4C1 | - | yes |
| Shell | Front_SillWall | Part | 6 x 2.5 x 1 | 2 | (-7.5,2.25,7.5); (7.5,2.25,7.5) | #F4E4C1 | - | yes |
| Shell | Front_Header | Part | 6 x 3.5 x 1 | 2 | (-7.5,9.25,7.5); (7.5,9.25,7.5) | #F4E4C1 | - | yes |
| Shell | Door_Header | Part | 6 x 2 x 1 | 1 | (0,10,7.5) | #F4E4C1 | - | yes |
| Shell | Back_Left | Part | 10 x 10 x 1 | 1 | (-7,6,-7.5) | #F4E4C1 | - | yes |
| Shell | Back_Right | Part | 10 x 10 x 1 | 1 | (7,6,-7.5) | #F4E4C1 | - | yes |
| Shell | Back_Under | Part | 4 x 4 x 1 | 1 | (0,3,-7.5) | #F4E4C1 | - | yes |
| Shell | Back_Over | Part | 4 x 2 x 1 | 1 | (0,10,-7.5) | #F4E4C1 | - | yes |
| Shell | Side_Wall | Part | 1 x 10 x 14 | 2 | (-11.5,6,0); (11.5,6,0) | #F4E4C1 | - | yes |
| Roof | Eave_Filler_Front | WedgePart | 24 x 1 x 1 | 1 | (0,11.5,7.5) | #F4E4C1 | 0,180,0 | yes |
| Roof | Eave_Filler_Back | WedgePart | 24 x 1 x 1 | 1 | (0,11.5,-7.5) | #F4E4C1 | - | yes |
| Roof | Gable_Wedge | WedgePart | 1 x 8 x 8 | 2 | (-11.5,15,4); (11.5,15,4) | #F4E4C1 | 0,180,0 | yes |
| Roof | Gable_Wedge | WedgePart | 1 x 8 x 8 | 2 | (-11.5,15,-4); (11.5,15,-4) | #F4E4C1 | - | yes |
| Roof | Roof_Front | Part | 26 x 1 x 13.44 | 1 | (0,14.6,5.1) | #C8553D | 45,0,0 | no |
| Roof | Roof_Back | Part | 26 x 1 x 13.44 | 1 | (0,14.6,-5.1) | #C8553D | -45,0,0 | no |
| Roof | Ridge_Cap | Part | 26 x 1.5 x 1.5 | 1 | (0,19.7,0) | #A8442F | 45,0,0 | no |
| Roof | Gable_Ring | Cylinder | 0.4 x 3.8 x 3.8 | 2 | (-12.15,14.5,0); (12.15,14.5,0) | #7B4B2E | - | no |
| Roof | Gable_Window | Cylinder | 0.3 x 3 x 3 | 2 | (-12.25,14.5,0); (12.25,14.5,0) | #A9DDF2 T0.4 | - | no |
| Details | Door_Jamb | Part | 0.5 x 8 x 0.5 | 2 | (-3.25,5,8.25); (3.25,5,8.25) | #7B4B2E | - | no |
| Details | Door_Lintel | Part | 7 x 0.5 x 0.5 | 1 | (0,9.25,8.25) | #7B4B2E | - | no |
| Details | Window_Sill | Part | 7 x 0.5 x 1 | 2 | (-7.5,3.25,8.5); (7.5,3.25,8.5) | #7B4B2E | - | no |
| Details | Window_Side | Part | 0.5 x 4 x 0.5 | 4 | (-10.75,5.5,8.25); (-4.25,5.5,8.25); (4.25,5.5,8.25); (10.75,5.5,8.25) | #7B4B2E | - | no |
| Details | Window_Top | Part | 7 x 0.5 x 0.5 | 2 | (-7.5,7.75,8.25); (7.5,7.75,8.25) | #7B4B2E | - | no |
| Details | Mullion_V | Part | 0.3 x 4 x 0.3 | 2 | (-7.5,5.5,7.85); (7.5,5.5,7.85) | #7B4B2E | - | no |
| Details | Mullion_H | Part | 6 x 0.3 x 0.3 | 2 | (-7.5,5.5,7.85); (7.5,5.5,7.85) | #7B4B2E | - | no |
| Details | Glass | Part | 6 x 4 x 0.2 | 2 | (-7.5,5.5,7.5); (7.5,5.5,7.5) | #A9DDF2 T0.4 | - | no |
| Details | Shutter | Part | 0.9 x 4 x 0.3 | 4 | (-11.25,5.5,8.15); (-3.55,5.5,8.15); (3.55,5.5,8.15); (11.25,5.5,8.15) | #2E9E8F | - | no |
| Awning | Awning_Wedge | WedgePart | 2 x 1 x 3.5 | 5 | (-9,9,9.75); (-5,9,9.75); (-1,9,9.75); (3,9,9.75); (7,9,9.75) | #2E9E8F | 0,180,0 | no |
| Awning | Awning_Valance | Part | 2 x 0.8 x 0.3 | 5 | (-9,8.1,11.35); (-5,8.1,11.35); (-1,8.1,11.35); (3,8.1,11.35); (7,8.1,11.35) | #2E9E8F | - | no |
| Awning | Awning_Wedge | WedgePart | 2 x 1 x 3.5 | 5 | (-7,9,9.75); (-3,9,9.75); (1,9,9.75); (5,9,9.75); (9,9,9.75) | #FFF6E5 | 0,180,0 | no |
| Awning | Awning_Valance | Part | 2 x 0.8 x 0.3 | 5 | (-7,8.1,11.35); (-3,8.1,11.35); (1,8.1,11.35); (5,8.1,11.35); (9,8.1,11.35) | #FFF6E5 | - | no |
| Details | Sign_Arm | Part | 0.4 x 0.4 x 3 | 1 | (-11.25,9,9.5) | #7B4B2E | - | no |
| Details | Sign_Board | Part | 0.5 x 2.4 x 2.4 | 1 | (-11.25,7.4,10.2) | #F2B94B | - | no |
| Details | Back_Sill | Part | 5 x 0.5 x 1 | 1 | (0,4.75,-8.5) | #7B4B2E | - | no |
| Details | Back_Glass | Part | 4 x 4 x 0.2 | 1 | (0,7,-7.5) | #A9DDF2 T0.4 | - | no |
| Details | Back_Mullion_V | Part | 0.3 x 4 x 0.3 | 1 | (0,7,-7.85) | #7B4B2E | - | no |
| Details | Back_Mullion_H | Part | 4 x 0.3 x 0.3 | 1 | (0,7,-7.85) | #7B4B2E | - | no |
| Details | Chimney | Part | 3 x 21 x 3 | 1 | (7,12,-5.5) | #A04A36 | - | yes |
| Details | Chimney_Cap | Part | 3.6 x 0.5 x 3.6 | 1 | (7,22.75,-5.5) | #7A7470 | - | no |
| Props | Counter_Body | Part | 10 x 3.5 x 2.5 | 1 | (4,3.25,1.5) | #A8683C | - | yes |
| Props | Counter_Top | Part | 10.6 x 0.5 x 3.2 | 1 | (4,5.25,1.5) | #E6C48F | - | yes |
| Props | Shelf_Upright | Part | 0.4 x 6.4 x 1.2 | 2 | (-9,4.7,-6.4); (-3,4.7,-6.4) | #7B4B2E | - | no |
| Props | Shelf_Plank | Part | 6.4 x 0.4 x 1.2 | 3 | (-6,3,-6.4); (-6,5,-6.4); (-6,7,-6.4) | #7B4B2E | - | no |
| Props | Shelf_Item | Part | 1 x 1 x 1 | 2 | (-8,3.7,-6.4); (-5,5.7,-6.4) | #E04B3C | - | no |
| Props | Shelf_Item | Part | 1 x 1 x 1 | 2 | (-6,3.7,-6.4); (-6,7.7,-6.4) | #F2B94B | - | no |
| Props | Shelf_Item | Part | 1 x 1 x 1 | 2 | (-4,3.7,-6.4); (-7,5.7,-6.4) | #2E9E8F | - | no |
| Props | Planter | Part | 5 x 1 x 1.2 | 2 | (-7.5,1.5,8.8); (7.5,1.5,8.8) | #7B4B2E | - | no |
| Props | Bush | Ball | 1 x 1 x 1 | 6 | (-9,2.4,8.8); (-7.5,2.4,8.8); (-6,2.4,8.8); (6,2.4,8.8); (7.5,2.4,8.8); (9,2.4,8.8) | #5FBF58 | - | no |
| Props | Barrel | Cylinder | 2.6 x 2.2 x 2.2 | 2 | (-8,1.3,13); (-5.9,1.3,13.6) | #8B5A3C | 0,0,90 | yes |
| Props | Crate | Part | 2 x 2 x 2 | 1 | (9,1,13) | #B07A45 | - | yes |
| Props | Crate_Small | Part | 1.6 x 1.6 x 1.6 | 1 | (9.2,2.8,13) | #C88A52 | 0,25,0 | yes |

## Blender preview critique (headless Workbench, 3 renders)

Files: `C:\Users\Eriol\night-shift-practice\2026-11-26\studio-preview\preview_front.png`, `preview_back.png`, `preview_player_eye.png`, script `build_preview.py` and part data `parts.py` (the plan table is generated from `parts.py`, so they match). The preview builds each part as a convex hull from the same sizes, positions and rotations. Workbench lighting is flat and dark, so colours read muddier than Studio will.

What works: the gable geometry closes cleanly (wedge slopes line up with the 45 degree roof, no visible gap at the eave), the striped awning and teal shutters give the front a clear focal band, the chimney and hanging sign break the roofline, the planters and steps ground the base, and the scale dummy fits the door with room to spare.

What is wrong (be honest):
1. **Roof is too heavy.** In the front 3/4 view the roof is about 45% of the picture and nearly the same dark mass as the whole wall area. A 45 degree roof with 1.5 overhang over a 10 stud wall is steep for a one-storey shop. Fix: lower to about 35 degrees (rise 6.6) or cut wall height 10 -> 11 and eave overhang to 1; or keep 45 and make the roof two-tone (terracotta plus lighter shingle courses) to break the mass.
2. **Awning is swallowed by the eave.** The awning (top at 9.5) sits almost flush under the roof edge (9.5), so from the front it reads as one dark band. Raise the awning by 0.5-1 or shorten the overhang, and project it further than 3.5 so a shadow reads.
3. **Door is an empty black hole.** No leaf, no sign of "open for business". Add a door leaf or an OPEN board.
4. **Awning reads too high from player eye height** (8.5 above the ground, avatar 5). It looks like a ceiling instead of a canopy. Lower the front edge to about 7.5 (door opening is 8, so the valance would hang slightly in front of the door head, fine).
5. **Side/gable wall is a big blank cream rectangle** with one porthole. Add trim bands, a ladder or vine, or colour-block the gable (timber frame lines).
6. **Windows are too uniform and big** relative to the pier width; the facade is a flat plane with applied trim. Consider recessing the glass 0.5 and thickening the piers.
7. **Hanging sign** looks like an orange tab clipped to the corner, partly hidden behind the barrels in the oblique; move it toward the door side and make it bigger (3 x 3) with two chain parts.
8. **The preview dummy stands in the camera frame in the player-eye shot** (my camera mistake, not the build). Ignore it for judging the facade; remember the doorway is 6 wide and the avatar is 4 wide with arms.
9. **Plinth ledge and steps are the same grey as the ground shadow**, so the base disappears in Workbench; pick a lighter stone (#A9A49E) for the plinth.

Not verified: wedge orientation in actual Studio (assumed tall edge on +Z), real lighting appearance, phone readability.
