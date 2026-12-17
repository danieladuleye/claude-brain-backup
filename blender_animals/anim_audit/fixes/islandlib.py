# islandlib.py - find parts (islands) that touch at rest and pull apart in the animation, and attach them.
import bpy
import numpy as np
from mathutils import kdtree


def islands(me, weld=0.003):
    n = len(me.vertices)
    co = np.empty(n * 3); me.vertices.foreach_get("co", co); co = co.reshape(n, 3)
    par = list(range(n))
    def f(i):
        while par[i] != i:
            par[i] = par[par[i]]; i = par[i]
        return i
    for e in me.edges:
        a, b = f(e.vertices[0]), f(e.vertices[1])
        if a != b: par[a] = b
    kd = kdtree.KDTree(n)
    for i, p in enumerate(co): kd.insert(p, i)
    kd.balance()
    for i, p in enumerate(co):
        for _, j, _ in kd.find_range(p, weld):
            a, b = f(i), f(j)
            if a != b: par[a] = b
    lab = np.array([f(i) for i in range(n)])
    ids = sorted(set(lab.tolist()))
    return [np.where(lab == r)[0] for r in ids], co


def _ev(ob):
    dg = bpy.context.evaluated_depsgraph_get(); me = ob.evaluated_get(dg).data
    n = len(me.vertices); a = np.empty(n * 3); me.vertices.foreach_get("co", a); return a.reshape(n, 3)


def _mind(P, A, B):
    a, b = P[A], P[B]
    if len(a) * len(b) > 4e6:
        a = a[:: max(1, len(a) // 1500)]
    return float(np.sqrt(((a[:, None, :] - b[None, :, :]) ** 2).sum(-1)).min())


def scan(ob, frames, touch=0.02, thr=0.04):
    G, co = islands(ob.data)
    # rest: pose rest
    rig = next(m.object for m in ob.modifiers if m.type == "ARMATURE")
    rig.data.pose_position = "REST"; bpy.context.view_layer.update()
    R = _ev(ob); rig.data.pose_position = "POSE"
    pairs = []
    cen = [R[g].mean(0) for g in G]; ext = [np.linalg.norm(R[g] - R[g].mean(0), axis=1).max() for g in G]
    for i in range(len(G)):
        for j in range(i + 1, len(G)):
            if np.linalg.norm(cen[i] - cen[j]) > ext[i] + ext[j] + touch: continue
            d0 = _mind(R, G[i], G[j])
            if d0 <= touch: pairs.append([i, j, d0, 0.0, None])
    scn = bpy.context.scene
    for f in frames:
        scn.frame_set(f); P = _ev(ob)
        for p in pairs:
            d = _mind(P, G[p[0]], G[p[1]]) - p[2]
            if d > p[3]: p[3], p[4] = d, f
    names = {g.index: g.name for g in ob.vertex_groups}
    def bones(g):
        c = {}
        for i in g:
            for x in ob.data.vertices[int(i)].groups:
                if x.weight > 0.01: c[names[x.group]] = c.get(names[x.group], 0) + 1
        return c
    out = [dict(a=p[0], b=p[1], na=len(G[p[0]]), nb=len(G[p[1]]), gap=round(p[3], 3), frame=p[4],
                ca=[round(x, 2) for x in cen[p[0]]], cb=[round(x, 2) for x in cen[p[1]]],
                bones_a=bones(G[p[0]]), bones_b=bones(G[p[1]])) for p in pairs if p[3] > thr]
    return out, G


def attach(ob, G, child, parent):
    """child island takes the weights of its nearest parent-island vertex (moves rigidly with that spot)."""
    me = ob.data
    co = np.array([v.co[:] for v in me.vertices])
    A, B = G[parent], G[child]
    d = ((co[B][:, None, :] - co[A][None, :, :]) ** 2).sum(-1)
    k = np.unravel_index(d.argmin(), d.shape)
    src = me.vertices[int(A[k[1]])]
    w = {x.group: x.weight for x in src.groups}
    for i in B:
        i = int(i); v = me.vertices[i]
        for gi in [x.group for x in v.groups]:
            if gi not in w: ob.vertex_groups[gi].remove([i])
        for gi, ww in w.items(): ob.vertex_groups[gi].add([i], ww, "REPLACE")
    me.update()
    return {ob.vertex_groups[g].name: round(x, 2) for g, x in w.items()}
