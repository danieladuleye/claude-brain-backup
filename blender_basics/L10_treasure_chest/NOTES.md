# L10 notes - Grant Abbitt treasure chest + our hand-paint

Model follows his episode (shape only; he never colours it). Texture = L09 method, one 2048 map shared by base, lid, lock.

## Techniques learned/used (all from the video)
- Loop cuts -> extrude panel faces inward (recessed panels on all 4 sides of base and lid).
- Indentation between end straps by lowering the middle top verts (his E-up + GG slide), not an extrude -
  the extrude version left 5 hidden back-to-back face pairs on the lid's front/back edge (QA caught it).
- "More of a ball": base narrow at the floor, widest just under the seam; bottom edge rolled in.
- Lid separate (P), scaled bigger so it overlaps; sunk 5 cm into the base so no coplanar faces.
- Bevel weight on outside edges + Bevel modifier Limit Method = Weight, Clamp Overlap (only convex iron-iron edges get weight).
- Lock: cube, delete back face, taper bottom, mid loop pulled back, bevel all but the open loop, knife keyhole + extrude back.
- Apply bevel, THEN wobble (asymmetric) and notches (edge split + mid vert pushed in = his bevel/GG/auto-merge dink).

## Paint (ours, in L09 order)
Wood planks (gaps + lit lip, per-plank tone, tapered grain) in recesses; worn dark iron frame (Screen light on convex edges,
Multiply dark in creases, from per-texel distance to sharp edges computed in 3D); gold lock; rivets; top-lit value gradient.

## Rounds
1. Too boxy/squat, thin bands, shallow recesses, tiny lock, no wonk.
2. Fat bands, deep recesses, big lock. Lid ends still square; base bottom not rolled; a notch made a white glitch streak.
3. Lid ends chamfered in X, base rolled, more wobble. Lock sides washed beige (edge wear covered the narrow faces), crack-like notch.
4. Tight gold edge wear, shallower nicks, lid-strap rivets. QA pass (game): 0 errors; n-gons accepted (he keeps them); lock ~5% UV overlap (keyhole, harmless for a painted map).

## Grade: B
Shape reads as his chest from the 3/4 view and the texture is properly hand-painted, no flat Blender colours.
Still off: his lid is a touch taller and more lopsided; his keyhole is a zigzag, mine a rhombus; notches are subtler than his.
Tris ~1.1k total - inside the Roblox 2-3k prop budget.

## Scorer (render_score.py, image mode, round 4 front34 vs his final 3/4 viewport frame)
Silhouette IoU 0.396, edge F1 0.09, FAIL. Not 1:1. Part of the gap is setup: his frame is a viewport grab from a different
angle and zoom, and the scorer did not fit-scale the image. But the score does not support a "matches his shape" claim.
To score properly: render my chest from his exact camera (lower, more side-on, wider in frame), then re-score.
