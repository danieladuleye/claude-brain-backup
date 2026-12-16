# T01 Zander: layered clothing for Roblox (t2oo2j88Qt8), study only

"How to create layered clothing for Roblox | Roblox UGC Tutorial 2026", 40:45.
Read at 1 fps from 0:00 to 13:27, plus the whole whisper transcript.

**Status:** skipped on 2026-12-15. Daniel: this type of rig (R15 mannequin with layered clothing cages) is not common in
Roblox games, so learn from it but don't build it. Next: #6 "Speed Modeling Gpo Submitted Clothing #1" (jV44iTDneUI).

Data lives in `D:/Assets/05 Guides and Research/Stylized Modelling Videos/t2oo2j88Qt8/` (sheets, transcript, frames).
Official template: `D:/Assets/06 Libraries/Roblox/Layered Clothing Templates (official)/Combined_Templates/`.

## His process
1. **Start from the cage.** RBX Toolbox > Layered Cloth > Cages (Default Mannequin) spawns `_InnerCage` and `_OuterCage`
   (1,358 v / 2,719 e / 1,360 f, UV `map1`). The same cage ships in Roblox's own `Combined-Template.blend`, so the add-on
   isn't needed.
2. **Base garment = a copy of the inner cage.** Shift+D, Alt+P "Clear and Keep Transformation", remove the `colorSet1`
   colour attribute and the `lambert2` material.
3. **Cut what the garment doesn't cover:** head and collar (leave a crew neck), feet and ankles, and hands (he forgot them
   and went back at 9:22).
4. **Split shirt from pants with the cage's own UV islands.** The top of the LowerTorso island is the waistband. Select it
   and everything below, then P > By Selection. The cage already has clean loops at the waist, wrists and neck.
5. **Inflate:** Alt+S (Shrink/Fatten) 0.015, Multires subdivide, Alt+S again on the base so it clears the body.
6. **Face sets from seams.**
   - Pants: waistband loop plus a split down the front and back centre lines and the inseam.
   - Shirt: neck ring, shoulders/armholes and cuffs.
   - Clear sharp edges, then Sculpt > Face Sets > Initialize > By UV Seams. You get one colour per panel.
7. **Folds** with the Grab Planar Cloth brush, Auto-masking = Face Sets so each panel moves on its own:
   - Drag across the leg for twisted diagonal folds. They stack at ankles, knees, inner thigh and crotch.
   - On the shirt: horizontal pulls across the chest and waist, long diagonals from armpit to hip, stacked folds at the
     elbows and wrists.
   - Smooth brush between passes to kill pinches. Smooth the armpit hard, because it pinches first.
   - The body pokes through in spots; smooth or pull those back out.
   - At the end he swaps to a Cloth brush in Push mode on the waistband to wrinkle it in.
8. **No retopology** if the result is under 4,000 tris. The pants were about 668 tris before Multires. Apply Multires at a
   low level.
9. **UVs** along real garment seams: under the arm, the shirt sides, the shoulders, the pants inseam and mid seam. Pack
   (UVPackmaster), optionally straighten.
10. **Caps:** at each opening E, S 0, merge, then Alt+S inward, so the mesh is closed.
11. **Cages:** one inner/outer pair per item, renamed `Shirt_InnerCage` / `Shirt_OuterCage` and so on.
    - Edit only the outer cage: loop select, Alt+S until every garment vertex is inside; proportional G at the armpits.
    - Never change vertex count, order or UVs. If you edge slide, turn Correct UVs off.
12. **Weights:**
    - Ctrl+P > With Automatic Weights.
    - Weights > Limit Total 4, then Weights > Smooth with more iterations.
    - Paint at strength 0.5 to clean the collar, back, waist and crotch. Test in pose mode with mirror on.
13. **Export and Studio:** one FBX per item (armature + item + its two cages). Studio > Avatar > Accessory Fitting Tool,
    type T-Shirt/Pants, Generate MeshPart Accessory.

## Lessons worth keeping (they apply to any clothing)
- **Start the garment from the body's own topology** (a copy of the body or cage), not from primitives. The loops already
  sit at the joints and openings, so it deforms well and splits cleanly.
- **Use the body's UV islands to choose cut lines.** It's the fastest clean way to find the waistband or cuff loops.
- **Face sets per panel plus face-set auto-masking** is what keeps folds crisp at seams instead of smearing across them.
- **Folds come in families:**
  - twisted diagonals on limbs, stacked rings at the bends (elbow, knee, wrist, ankle)
  - armpit-to-hip diagonals on the torso
  - compression at the waistband
- **Smooth often.** Pinches and body poke-through are the two failure modes he fixes all the time.
- **Inflate in two steps** (before and after subdividing) so the subdivided surface doesn't sink back into the body.
