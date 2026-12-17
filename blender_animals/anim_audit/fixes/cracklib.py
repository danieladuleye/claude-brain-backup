# cracklib.py - find and fix "parts break apart" in face-soup meshes (Antigravity models).
# Many traced meshes (HR, ZB ...) are a soup of loose quads: every face has its own verts. Where two
# faces meet, their coincident verts carry DIFFERENT weights (neck 0.5 on one, head 1.0 on the other),
# so the faces shear apart when the neck and head rotate: the head/mane "opens up".
# crack_scan(ob): max spread of coincident (rest dist < 1e-4) verts over the action, every 2 frames.
# weld_weights(ob): give every coincident vertex cluster the same weights (their average), so the soup
# moves like one welded surface. Geometry, UVs and normals are untouched. Idempotent.
# Seams made on purpose (kneelib rigid joints) are kept: clusters that span a rigid_<bone> seam are skipped.
import bpy
import numpy as np
from mathutils import kdtree


def clusters(me, eps=1e-4):
    n = len(me.vertices)
    co = np.empty(n * 3); me.vertices.foreach_get("co", co); co = co.reshape(n, 3)
    kd = kdtree.KDTree(n)
    for i, p in enumerate(co):
        kd.insert(p, i)
    kd.balance()
    seen = np.zeros(n, bool); out = []
    for i, p in enumerate(co):
        if seen[i]:
            continue
        c = [j for _, j, _ in kd.find_range(p, eps)]
        for j in c:
            seen[j] = True
        if len(c) > 1:
            out.append(c)
    return out


def _evco(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    me = ob.evaluated_get(dg).data
    n = len(me.vertices); a = np.empty(n * 3); me.vertices.foreach_get("co", a)
    M = np.array(ob.matrix_world)
    return a.reshape(n, 3) @ M[:3, :3].T + M[:3, 3]


def action_range(ob):
    rig = next((m.object for m in ob.modifiers if m.type == "ARMATURE" and m.object), None)
    ad = rig and rig.animation_data
    if not ad:
        return None
    act = ad.action or next((s.action for t in ad.nla_tracks for s in t.strips if s.action), None)
    if not act:
        return None
    a, b = act.frame_range
    return int(a), int(b)


def crack_scan(ob, step=2):
    fr = action_range(ob)
    cl = clusters(ob.data)
    if not fr or not cl:
        return dict(obj=ob.name, crack=0.0, clusters=len(cl))
    scn = bpy.context.scene; f0 = scn.frame_current
    worst, wf, wi = 0.0, None, None
    for f in range(fr[0], fr[1] + 1, step):
        scn.frame_set(f)
        P = _evco(ob)
        for k, c in enumerate(cl):
            q = P[c]; s = float(np.linalg.norm(q - q.mean(0), axis=1).max()) * 2
            if s > worst:
                worst, wf, wi = s, f, k
    scn.frame_set(f0)
    names = {g.index: g.name for g in ob.vertex_groups}
    bones = sorted({names[g.group] for i in cl[wi] for g in ob.data.vertices[i].groups if g.weight > 0.01}) if wi is not None else []
    return dict(obj=ob.name, crack=round(worst, 3), frame=wf, clusters=len(cl), bones=bones)


def weld_weights(ob):
    me = ob.data
    rigid = {k[6:] for k in me.keys() if k.startswith("rigid_")}
    rig_ids = {ob.vertex_groups[b].index for b in rigid if b in ob.vertex_groups}
    n = 0
    for c in clusters(me):
        ws = [{g.group: g.weight for g in me.vertices[i].groups} for i in c]
        if all(w == ws[0] for w in ws):
            continue
        if rig_ids and any(any(g in w for g in rig_ids) for w in ws) and not all(set(w) == set(ws[0]) for w in ws):
            continue  # deliberate rigid-joint seam
        keys = set().union(*ws)
        avg = {g: sum(w.get(g, 0.0) for w in ws) / len(ws) for g in keys}
        for i in c:
            v = me.vertices[i]
            for g in [g.group for g in v.groups]:
                if g not in avg:
                    ob.vertex_groups[g].remove([i])
            for g, w in avg.items():
                ob.vertex_groups[g].add([i], w, "REPLACE")
        n += 1
    me.update()
    return dict(obj=ob.name, welded_clusters=n)


SKIP_COLS = ("Custom_Sheep", "Custom_RedPanda", "Llama_Trace", "Pony_Trace", "PolarBear_Trace", "Jellyfish_Trace")


def anim_meshes():
    for o in bpy.data.objects:
        if o.type != "MESH" or o.name.startswith("R6_"):
            continue
        cols = [c.name for c in o.users_collection]
        if any(c in SKIP_COLS or c.endswith("_old") or c == "AG_old" or c.startswith("StudioModels") for c in cols):
            continue
        if action_range(o):
            yield o
