# riglib.py - small idempotent rig/anim helpers for the pack fixes.
import bpy
from mathutils import Vector

GL = None
def gaitlib():
    global GL
    if GL is None:
        import importlib.util, sys
        p = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix\gaitlib.py"
        s = importlib.util.spec_from_file_location("gaitlib", p); GL = importlib.util.module_from_spec(s); s.loader.exec_module(GL)
        sys.modules["gaitlib"] = GL
    return GL


def rig_of(n):
    o = bpy.data.objects.get(n)
    return o and next((m.object for m in o.modifiers if m.type == "ARMATURE" and m.object), None)


def action_of(rig):
    ad = rig.animation_data
    return ad and (ad.action or next((s.action for t in ad.nla_tracks for s in t.strips if s.action), None))


def fcurves(act):
    if hasattr(act, "fcurves") and len(act.fcurves):
        return list(act.fcurves)
    return [fc for l in getattr(act, "layers", []) for s in l.strips for cb in s.channelbags for fc in cb.fcurves]


def move_heads(rig, heads, flag):
    """heads {bone: Vector rig-local}; done once per rig (rig.data[flag])."""
    if rig.data.get(flag):
        return dict(rig=rig.name, skipped=flag)
    prev = bpy.context.view_layer.objects.active; hid = rig.hide_get(); rig.hide_set(False)
    for o in bpy.context.view_layer.objects:
        if o.mode != "OBJECT":
            bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode="OBJECT")
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for b, h in heads.items():
        rig.data.edit_bones[b].head = h
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.hide_set(hid); bpy.context.view_layer.objects.active = prev
    rig.data[flag] = 1
    return dict(rig=rig.name, moved={b: tuple(round(c, 3) for c in h) for b, h in heads.items()})


def scale_channel(act, path_sub, index, k, about, flag):
    """v -> about + (v - about) * k for one channel; once per action (act[flag])."""
    if act.get(flag):
        return dict(action=act.name, skipped=flag)
    n = 0
    for fc in fcurves(act):
        if path_sub in fc.data_path and fc.array_index == index:
            for kp in fc.keyframe_points:
                for p in (kp.co, kp.handle_left, kp.handle_right):
                    p.y = about + (p.y - about) * k
            fc.update(); n += 1
    act[flag] = 1
    return dict(action=act.name, scaled=n, path=path_sub, index=index, k=k)


def rest_lowest(objs):
    rigs = {rig_of(n) for n in objs}
    for r in rigs: r.data.pose_position = "REST"
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get(); low = 1e9
    for n in objs:
        o = bpy.data.objects[n]; me = o.evaluated_get(dg).data
        low = min(low, min((o.matrix_world @ v.co).z for v in me.vertices))
    for r in rigs: r.data.pose_position = "POSE"
    bpy.context.view_layer.update()
    return low
