# fix_HH.py - hedgehog idle: the head nod pulled the face pieces off the body (gap 0.17 @f100) -> head rotation halved;
# idle re-ground-locked to z=0 (feet sank 0.115). Once per action (flags on the action).
import bpy
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
exec(open(D + "riglib.py").read())
result = []
rig = rig_of("Hedgehog"); act = action_of(rig)
if act:
    for i in range(3):
        result.append(scale_channel(act, 'pose.bones["head"].rotation_euler', i, 0.5, 0.0, "hh_nod%d" % i))
    if not act.get("hh_grounded"):
        gl = gaitlib(); rig["ground"] = 0.0
        gl.ground_lock(rig, act, int(act.frame_range[1])); gl.install(rig, act); act["hh_grounded"] = 1
        result.append(dict(action=act.name, grounded=True))
