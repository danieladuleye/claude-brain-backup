STUDIED 2026-12-14

# Rigging Blender Grease Pencil Shapes with Geometry Nodes & Bone Drivers — `15:20, 24 fps, Blender`

## What the frames show
- `00:30.7–04:36.1`: Demos a 2D/3D hybrid rig where a Grease Pencil eye dynamically swaps expressions (`brow height`, `eyelid height`, `emotion`) via armature bones. Builds the core **`Geometry Switcher` Node Group** (`01:01.3–04:36.1`): chains `1..10` branches of **`Delete Geometry` (set to `Instance` mode!)** driven by `Math (Compare == N)` inverted through **`Boolean Math -> NOT`**, merges outputs in `Join Geometry`, and exposes an integer `Value` (`1..10`) + `1..10` Geometry sockets (`Object Info -> As Instance` mandatory for GP objects!).
- `05:06.7–10:13.5`: Builds a 3-tier combinatorial selector tree (`05:06–09:42`): `3` **Brow Height** states wired into `3` **Eyelid Height** switchers, wired into `3` **Emotion** switchers (`3 x 3 x 3 = 27` eye drawings!) exposing 3 clean integer inputs (`Brow`, `Eyelid`, `Emotion`) on the Modifier tab (`warns of combinatorial explosion if adding too many axes!`).
- `10:44.1–14:49.5`: Adds an Armature with control bones (`Brow`, `Eyelid`, `Emotion`), binds **Scripted Expression Drivers** (`Local Space`, `X Location`) using clamped integer range math like **`min(max(var * 50 + 1, 1), 3)`** (`10:44.1–12:17.5`, stops bones moved too far from hiding the eye!), adds scale drivers, and styles bone handles with the **`Bone Widget`** add-on (`13:48.2–14:49.5`).

## Technique (my words)
1. **Wrap `Delete Geometry (Instance)` + `Compare` + `NOT` inside a reusable `Geometry Switcher` GN group:** Because Grease Pencil objects act as instances in Geometry Nodes, toggling `As Instance` on `Object Info` and `Delete Geometry` enables clean integer-driven sprite/cel swapping.
2. **Always clamp bone-driven switcher expressions (`min(max(expr, 1), maxIdx)`):** Unclamped driver values below `1` or above `N` fail every `Compare == k` check, causing the rigged cel to vanish completely when dragged past slider bounds.
3. **Avoid deep Cartesian nesting (`N^k`) where independent layer toggles work:** Only nest combinatorially for parts whose silhouettes fuse (`eyelids + iris + brow line`); keep decoupled eyebrows/mouths on separate switchers (`3+3+3` instead of `27`).

## What I take / fix
- Reuse this `Geometry Switcher` (`Compare -> NOT -> Delete Geometry [Instance]`) pattern whenever rigging 2D mouth/hand/eye cutout replacements in Blender — and remember **every socket must be `As Instance`**.
- Separate independent facial sub-layers (`separate Brows switcher + Eyelids switcher`) to avoid the `N^3` asset explosion noted in the tutorial (`27` drawings for `3x3x3`).
