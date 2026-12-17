# L07: Grant Abbitt, low-poly rocks (1H2YaRPfpdM, 2:54, Blender 3.4)

**Result:** `build_rocks.py`, his hand edits done as seeded bmesh ops:
- an icosphere at subdivision 1, scaled 1.592 in Z;
- vertex bevels at 0.356, segments 1;
- auto-merge slides (pointmerge onto a neighbour);
- one edge bevelled at 0.08 with one end merged into a crack.

His outro cluster is rebuilt: a big boulder with shoulder rocks, plus a low pair. The comparison is `out/cmp.png`.
- blender-asset-qa (roblox profile) passes: 60 tris per rock, UV mapped, 0 n-gons, scale applied.
- One warning is accepted: the rocks sit 0.6 m below z=0, because rocks are meant to be sunk into the ground, as he does.

**Grade: C+.**
- Close: the facet style, the overall cluster, the warm palette.
- Off: his big boulder is rounder and more faceted (he slides many more vertices by eye), and mine is more angular.
- Off: my colour is slightly greener than his.

**Lessons:**
- **Blender 4.x renders with the AgX view transform by default, which desaturates bright colours.** Tutorials from 3.x used Filmic.
  - To match an old tutorial's colours, set `view_settings.view_transform` to the one it used.
  - Standard is the true-to-hex choice for UI or flat colour work.
- **Hex values sampled from a render have the lighting baked in.** They are a starting point; tune the base colour by comparing renders.
- **Object scale must be applied before QA and export.** Apply the transform per rock right after placing it.
- **A modelling-by-eye video can't be copied value for value.** Copy the operations and the measured values (subdivisions 1, Z 1.592, bevel 0.356), then judge the shape against his renders.
