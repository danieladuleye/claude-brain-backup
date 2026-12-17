# fix_OS.py - ostrich peck: neck pivot moved up to the neck block's base (it sat 0.13 below, inside the chest, so the
# 113 deg peck swung the base out of the chest) and the peck depth reduced to 75%.
import bpy
from mathutils import Vector
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
exec(open(D + "riglib.py").read())
result = []
for n in ("OS_Traced", "OS_Traced_Walk"):
    ob = bpy.data.objects.get(n); rig = rig_of(n)
    if not ob: continue
    M = rig.matrix_world.inverted() @ ob.matrix_world; gi = ob.vertex_groups["neck"].index
    pts = [M @ v.co for v in ob.data.vertices if any(x.group == gi and x.weight > 0.5 for x in v.groups)]
    h = rig.data.bones["neck"].head_local.copy()
    base = min(p.y for p in pts)
    if base > h.y:
        result.append(move_heads(rig, {"neck": Vector((h.x, base, h.z))}, "os_neck_fixed"))
act = action_of(rig_of("OS_Traced"))
if act: result.append(scale_channel(act, 'pose.bones["neck"].rotation_euler', 0, 0.75, 0.0, "os_peck_scaled"))
