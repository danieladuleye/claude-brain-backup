# pose-to-pose keying helpers for the R6 rigs in brainrot_study.blend
# angles are degrees. limbs are relative to the torso. loc = (x, up, forward) in studs
import bpy, math
R = math.radians
BONES = ['Root', 'Head', 'RArm', 'LArm', 'RLeg', 'LLeg']


def fcurves(act):
    if hasattr(act, 'fcurves') and len(act.fcurves):
        return list(act.fcurves)
    out = []
    for L in getattr(act, 'layers', []):
        for s in L.strips:
            for cb in s.channelbags:
                out += list(cb.fcurves)
    return out


def split(v):
    return v if isinstance(v[0], (tuple, list)) else (v, (0, 0, 0))


def build(name, keys, linear=()):
    ar = bpy.data.objects['R6Arm_' + name]
    ar.animation_data_clear()
    act = bpy.data.actions.new('R6_' + name + '_v2')
    ar.animation_data_create(); ar.animation_data.action = act
    for b in ar.pose.bones:
        b.rotation_mode = 'XYZ'
    for f, pose in sorted(keys.items()):
        for bn in BONES:
            rot, loc = split(pose.get(bn, (0, 0, 0)))
            pb = ar.pose.bones[bn]
            pb.rotation_euler = tuple(R(a) for a in rot)
            pb.location = (loc[0], loc[1], -loc[2])
            pb.keyframe_insert('rotation_euler', frame=f)
            pb.keyframe_insert('location', frame=f)
    for fc in fcurves(act):
        bn = fc.data_path.split('"')[1]
        for k in fc.keyframe_points:
            k.interpolation = 'LINEAR' if bn in linear else 'BEZIER'
            k.handle_left_type = k.handle_right_type = 'AUTO_CLAMPED'
        fc.update()
    return act


def mirror(p):
    sw = {'RArm': 'LArm', 'LArm': 'RArm', 'RLeg': 'LLeg', 'LLeg': 'RLeg'}
    out = {}
    for bn, v in p.items():
        rot, loc = split(v)
        out[sw.get(bn, bn)] = ((rot[0], -rot[1], -rot[2]), (-loc[0], loc[1], loc[2]))
    return out


def part_low(name, group):
    ob = bpy.data.objects['R6_' + name]
    dg = bpy.context.evaluated_depsgraph_get(); e = ob.evaluated_get(dg); me = e.to_mesh()
    gi = ob.vertex_groups[group].index
    z = min((e.matrix_world @ v.co).z for v in me.vertices
            if any(g.group == gi for g in ob.data.vertices[v.index].groups))
    e.to_mesh_clear()
    return z


def plant(name, frame, legs, passes=3):
    """nudge each named leg up/down at a key so its lowest corner sits on the floor"""
    ar = bpy.data.objects['R6Arm_' + name]; sc = bpy.context.scene
    for _ in range(passes):
        sc.frame_set(frame)
        for leg in legs:
            z = part_low(name, leg)
            pb = ar.pose.bones[leg]; l = list(pb.location); l[1] -= z; pb.location = l
            pb.keyframe_insert('location', frame=frame)


def lows(name, f0, f1):
    sc = bpy.context.scene; out = []
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        out.append(round(min(part_low(name, 'RLeg'), part_low(name, 'LLeg')), 3))
    return out
