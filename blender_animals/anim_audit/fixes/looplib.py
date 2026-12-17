# looplib.py - close an action's loop: the last frame equals the first (every fcurve), idempotent.
import bpy


def close_loop(act_name):
    act = bpy.data.actions.get(act_name)
    if not act:
        return dict(action=act_name, skipped="missing")
    f0, f1 = act.frame_range
    fcs = list(act.fcurves) if hasattr(act, "fcurves") and len(act.fcurves) else [fc for l in getattr(act, "layers", []) for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
    worst = 0.0
    for fc in fcs:
        v0 = fc.evaluate(f0)
        d = abs(fc.evaluate(f1) - v0); worst = max(worst, d)
        if d < 1e-6:
            continue
        k = next((k for k in fc.keyframe_points if abs(k.co.x - f1) < 1e-3), None)
        if k is None:
            k = fc.keyframe_points.insert(f1, v0)
        dv = v0 - k.co.y
        k.co.y = v0; k.handle_left.y += dv; k.handle_right.y += dv
        fc.update()
    return dict(action=act_name, max_pop_channel=round(worst, 4), frames=(f0, f1))
