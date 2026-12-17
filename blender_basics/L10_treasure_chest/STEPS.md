# L10 - Grant Abbitt "Treasure Chest Tutorial | Blender 2.8" (h_SkyfhyKek, 18:46)
Modelling-only episode (no colours; he says he'll shade the keyhole darker "in a moment" but never does).
Texture is ours: L09 hand-paint method applied to his model.

1. Default cube, scale X out slightly. Auto Mirror (N panel > Edit) on X, then Y (negative orientation); merge into one Mirror (X+Y, clipping).
2. Ctrl R: 2 loop cuts (wheel up) vertical, 1 horizontal in middle, 1 low -> square front panel. Face mode: E, extrude front panel INWARD; same for side panel.
3. Top: E up a touch on top faces, G Z raise middle pair, GG edge-slide -> arched top. Select 3 top faces, E + S inward, S X back out -> indentation between end straps. G Y / G Shift X to even the depth.
4. K knife on the upper front (vertex to vertex) to cut the lid panel, E inward.
5. Proportional edit: pull edges/faces out, Alt-click loops, scale bottom loops in -> "more of a ball".
6. Wireframe, box-select top faces, P separate -> lid object. Lid: extrude/scale bottom edges in, E up in Z, E Y twice, F F to fill (lazy grid fill, no hollow).
7. Base: delete top faces, E out in Y for wood thickness, Alt M merge at centre, F fills (chunky walls).
8. Scale lid up slightly so it overlaps the base.
9. Join (Ctrl J), select outside edges (Ctrl-click shortest path), Item > Mean Bevel Weight = 1. Bevel modifier, Limit Method = Weight, Clamp Overlap ON, tune offset.
10. Lock: Shift A cube in front view, scale down, delete back face, taper bottom, G Y into the chest, loop cut middle and pull that section back, Ctrl B bevel all but the back edge loop. K knife a keyhole on the front, J to join verts into quads, Ctrl X dissolve, E extrude keyhole back.
11. Apply Mirror then Bevel (destructive), proportional-edit wobble ("wibbly-wobbly ... more character").
12. Notches: Ctrl B an edge with a mid cut, GG slide the side verts into the middle with Auto Merge on (Alt M merge by distance first), scatter them asymmetrically, back side too, and on the lock; snap verts to tidy, push lock verts off-kilter.
