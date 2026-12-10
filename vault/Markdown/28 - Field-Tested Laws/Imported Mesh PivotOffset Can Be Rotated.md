---
tags: [roblox, blender, import, pivot, field-tested]
---

# Imported Mesh PivotOffset Can Be Rotated

Verified in Studio, 2026-11-13 (Open All the Presents, Present Room place).

**What happened:** an FBX exported from Blender (`axis_forward="-Z", axis_up="Y"`) was uploaded through Open Cloud and loaded with `InsertService:LoadAsset`. Every MeshPart had `Orientation = 0, 0, 0`, so it looked upright in Edit mode. The model's `PrimaryPart` was set to one of those parts. At runtime `model:PivotTo(CFrame.new(x, y, z))` laid every clone on its side.

**Why:** the importer stores the source axes in the part's `PivotOffset`, which can hold a 90 degree rotation while the part's CFrame is identity. A model with a PrimaryPart pivots on that part's pivot, so `PivotTo` lines the rotated pivot up with the target and turns the whole model.

**Fix:** after import, set the pivot on purpose:

```lua
base.PivotOffset = base.CFrame:ToObjectSpace(CFrame.new(0, 0, 0)) -- upright, at the model's foot
```

**Check:** read `part.PivotOffset` (not only `Orientation`) on anything imported before using `PivotTo`, `ScaleTo` or pivot-relative maths on it.

Related: [[Terrain Water Is a Separate Layer]]

## Camera-relative root CFrame versus model pivot

Confirmed by Edit geometry checks and read-only inspection of an already-running client on 2026-11-13: a cloned arm rig had a root PivotOffset at (0,-3,0). Its camera offset was measured to the root CFrame, but Model:PivotTo targeted the root pivot. This raised the entire arm rig by three studs. Normalizing only the camera clone's root PivotOffset to identity aligned its actual root with the intended camera-relative CFrame. Four pitch/yaw cases measured approximately 3 studs error before and 0 after. This does not prove the IK animation feels correct in play.

Keep the coordinate contract explicit. A present may deliberately use a floor pivot; a camera rig measured against its root CFrame needs a root-origin pivot or a compensating transform. Do not normalize every imported asset indiscriminately. Position a private rig before parenting it into the rendered world to avoid an initial flash at its saved transform.

Source: https://create.roblox.com/docs/reference/engine/classes/PVInstance#PivotTo
