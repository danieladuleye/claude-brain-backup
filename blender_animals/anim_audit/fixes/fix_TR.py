# fix_TR.py - idempotent; exec inside a Blender file containing the animal. sets result.
import bpy
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
OBJS = "TR_Traced,TR_Traced_Walk".split(",")
result = []

# rigid knees/hocks/elbows: no 50/50 stretch ring (kneelib)
exec(open(D + "kneelib.py").read())
result += rigid_legs(OBJS)

# hind thighs pulled out of the hip: the bleg pivot sat ~0.95 below the thigh block's top, so the top corners
# swung out of the body. Move the bleg head up into the hip (0.35 below the block top, block centre depth). Idempotent.
from mathutils import Vector
for rn in {next(m.object for m in bpy.data.objects[n].modifiers if m.type == "ARMATURE").name for n in OBJS if n in bpy.data.objects}:
    rig = bpy.data.objects[rn]
    if rig.data.get("tr_hip_fixed"):
        result.append(dict(rig=rn, skipped="hip already fixed")); continue
    ob = next(bpy.data.objects[n] for n in OBJS if n in bpy.data.objects and any(m.type == "ARMATURE" and m.object == rig for m in bpy.data.objects[n].modifiers))
    M = rig.matrix_world.inverted() @ ob.matrix_world
    new = {}
    for b in ("bleg_L", "bleg_R"):
        g = ob.vertex_groups[b].index
        pts = [M @ v.co for v in ob.data.vertices if any(x.group == g and x.weight > 0.5 for x in v.groups)]
        top = max(p.y for p in pts); zs = [p.z for p in pts]
        h = rig.data.bones[b].head_local.copy()
        new[b] = Vector((h.x, top - 0.35, (min(zs) + max(zs)) / 2))
    prev = bpy.context.view_layer.objects.active
    hid = rig.hide_get(); rig.hide_set(False)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for b, h in new.items():
        rig.data.edit_bones[b].head = h
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.hide_set(hid); bpy.context.view_layer.objects.active = prev
    rig.data["tr_hip_fixed"] = 1
    result.append(dict(rig=rn, hip_heads={k: tuple(round(c, 3) for c in v) for k, v in new.items()}))
