# fix_PL.py - face-soup crack fix: coincident verts get identical weights (head/mane/tail no longer shear apart).
# Idempotent. exec inside a Blender file containing the animal; sets result.
import bpy
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
exec(open(D + "cracklib.py").read())
result = []
for n in "PL_Model,PL_Model_Walk".split(","):
    o = bpy.data.objects.get(n)
    result.append(weld_weights(o) if o else dict(obj=n, skipped="missing"))
OBJS = "PL_Model,PL_Model_Walk".split(",")

# rigid knees/hocks/elbows: no 50/50 stretch ring (kneelib)
exec(open(D + "kneelib.py").read())
result += rigid_legs(OBJS)
