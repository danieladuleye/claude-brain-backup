# fix_RH.py - idempotent; exec inside a Blender file containing the animal. sets result.
import bpy
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
OBJS = "Rhino,Rhino_Walk".split(",")
result = []

# rigid knees/hocks/elbows: no 50/50 stretch ring (kneelib)
exec(open(D + "kneelib.py").read())
result += rigid_legs(OBJS)

# resting above the floor: drop the rigs so the lowest rest-pose vertex sits on z=0 (meshes are parented, they follow)
exec(open(D + "riglib.py").read())
low = rest_lowest(["Rhino", "Rhino_Walk"])
if abs(low) > 0.005:
    for r in {rig_of("Rhino"), rig_of("Rhino_Walk")}:
        r.location.z -= low; r["ground"] = 0.0
    bpy.context.view_layer.update()
result.append(dict(rest_low_before=round(low, 4)))
# the idle's root keys were locked against the old height: re-lock it to z=0 (once)
gl = gaitlib()
for r in {rig_of(OBJS[0])}:
    a = action_of(r)
    if a and not a.get("relocked0"):
        r["ground"] = 0.0; gl.ground_lock(r, a, int(a.frame_range[1])); gl.install(r, a); a["relocked0"] = 1
        result.append(dict(action=a.name, relocked=True))
