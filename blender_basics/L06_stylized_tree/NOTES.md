# L06: Polygon Runway, stylised tree (jNDYp8aqiyw)

**Result:** `build_tree.py` builds it headless in Blender 4.5. Renders and `tree.blend` are in `out/`; front, 3/4 and side against his final shot are in `out/cmp.png`.
- The trunk is a vertex chain with a Y fork, converted to a curve: bevel Round 0.366, resolution 2, tapered by point radius.
- The canopy is 4 joined icospheres, used only as a volume.
- Leaves come from geometry nodes:
  - Mesh to Volume, then Distribute Points in Volume at 79.51, then Instance on Points with random rotation and scale 0.84–0.91. That gives 955 leaves.
  - The canopy normal is sampled and stored on each instance as "normals".
- Toon shader: Diffuse with Instancer "normals" as its normal, then Shader to RGB, then Map Range (from -0.42), then a 4-stop Constant ramp.

**Grade: C+.**
- **Matches him:** a dense painterly canopy, lit yellow on top and dark green underneath, the trunk colours, and the overall proportions.
- **Off:** his trunk leans in a diagonal curve; mine is upright. To fix, offset the chain points in X as z rises.
- **Off:** his lit area is bigger and more patchy. Try more ambient light or a lower first ramp stop.
- **Not done:** the Roblox route. That means applying the geometry nodes, capping the leaves at about 250, converting the curve to a mesh, and vertex-painting the three tones in place of the toon shader. Do it before using this in Roblox.

**Lessons:**
- **Leaf size and density belong together.** I lowered the density while the leaves were too small and got a sparse, speckled canopy. His density only works at his leaf scale. Measure the leaf size against the canopy in his frames before tuning density.
- **The speckling wasn't a broken attribute.** The stored "normals" were there on every instance (checked with `evaluated_geometry().instances_pointcloud().attributes`). Sparse leaves were shadowing each other at random. Check the data before rewriting the setup.
- **Geometry-node socket names change between versions.** Pick sockets by type and `enabled`, not by index. Distribute in Volume uses the `Density` and `Seed` inputs.
- **The operator panel was collapsed for the whole video,** so the transforms are judged by eye from frames. The bevel, the geometry-node values and the ramp stops were read off the screen.
