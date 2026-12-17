# fix_BR.py - idempotent; exec inside a Blender file containing the animal. sets result.
import bpy
from mathutils import Vector
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
OBJS = "BR_Traced,BR_Traced_Walk".split(",")
result = []

# rigid knees/hocks/elbows: no 50/50 stretch ring (kneelib)
exec(open(D + "kneelib.py").read())
result += rigid_legs(OBJS)

# walk: hind shin+paw swung almost flat at peak lift. Runtime SPEC override: IK foot lift scaled to 55% (planted
# frames untouched, so the feet still sit on the floor). Once per action.
exec(open(D + "riglib.py").read())
rig = rig_of("BR_Traced_Walk"); act = action_of(rig)
if act and not act.get("br_lift_scaled"):
    sc = bpy.context.scene
    for leg in ("ik_fleg_L", "ik_fleg_R", "ik_bleg_L", "ik_bleg_R"):
        pb = rig.pose.bones.get(leg)
        if not pb: continue
        Mi = (rig.matrix_world.to_3x3() @ pb.bone.matrix_local.to_3x3()).inverted()
        up = (Mi @ Vector((0, 0, 1))).normalized()
        fcs = [fc for fc in fcurves(act) if fc.data_path == 'pose.bones["%s"].location' % leg]
        if len(fcs) != 3: continue
        fcs.sort(key=lambda f: f.array_index)
        frames = sorted({round(k.co.x, 3) for fc in fcs for k in fc.keyframe_points})
        L = {f: Vector([fc.evaluate(f) for fc in fcs]) for f in frames}
        umin = min(L[f].dot(up) for f in frames)
        for f in frames:
            new = L[f] - up * (L[f].dot(up) - umin) * 0.45
            for i, fc in enumerate(fcs):
                kp = next((k for k in fc.keyframe_points if abs(k.co.x - f) < 1e-3), None)
                if kp is None:
                    fc.keyframe_points.insert(f, new[i])
                else:
                    d = new[i] - kp.co.y; kp.co.y = new[i]; kp.handle_left.y += d; kp.handle_right.y += d
            for fc in fcs: fc.update()
    act["br_lift_scaled"] = 1
    result.append(dict(action=act.name, foot_lift="x0.55"))
