# fix_FR.py - frog: jaw no longer stretches (its Y scale went to 2.4: now max ~1.25); blink pivots at the eye base so the
# eyes squash onto the head instead of lifting off it.
import bpy
from mathutils import Vector
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
exec(open(D + "riglib.py").read())
result = []
for n in ("FR_Traced", "FR_Traced_Hop"):
    rig = rig_of(n); act = action_of(rig); ob = bpy.data.objects.get(n)
    if not ob: continue
    if act:
        result.append(scale_channel(act, 'pose.bones["jaw"].scale', 1, 0.18, 1.0, "fr_jaw_y"))
        result.append(scale_channel(act, 'pose.bones["jaw"].scale', 0, 0.5, 1.0, "fr_jaw_x"))
    if "eyes" in rig.data.bones and "eyes" in ob.vertex_groups:
        M = rig.matrix_world.inverted() @ ob.matrix_world; gi = ob.vertex_groups["eyes"].index
        pts = [M @ v.co for v in ob.data.vertices if any(x.group == gi and x.weight > 0.5 for x in v.groups)]
        h = rig.data.bones["eyes"].head_local.copy()
        result.append(move_heads(rig, {"eyes": Vector((h.x, min(p.y for p in pts), h.z))}, "fr_eyes_fixed"))
    if act:   # blink squash kept shallower (0.12 -> 0.56) so the eyes never pull off the head
        result.append(scale_channel(act, 'pose.bones["eyes"].scale', 1, 0.5, 1.0, "fr_blink"))
