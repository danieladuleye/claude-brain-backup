# fix_BT.py - bat: hover loop closed; wing hinge moved onto the wing's inner edge so the wings stop pulling off the shoulders.
import bpy
from mathutils import Vector
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
exec(open(D + "riglib.py").read()); exec(open(D + "looplib.py").read())
result = [close_loop("BT_Hover"), close_loop("BT_Fly")]
for n in ("BT_Traced", "BT_Traced_Fly"):
    ob = bpy.data.objects.get(n); rig = rig_of(n)
    if not ob: continue
    M = rig.matrix_world.inverted() @ ob.matrix_world; heads = {}
    for s in ("L", "R"):
        g = {ob.vertex_groups[x].index for x in ("wing1." + s, "wing2." + s) if x in ob.vertex_groups}
        pts = [M @ v.co for v in ob.data.vertices if any(x.group in g and x.weight > 0.01 for x in v.groups)]
        b = rig.data.bones["wing1." + s]; h = b.head_local.copy()
        inner = min(pts, key=lambda p: abs(p.x)).x
        heads["wing1." + s] = Vector((inner, h.y, h.z))
    result.append(move_heads(rig, heads, "bt_hinge_fixed"))
