# autorig.py - generic rigid-hierarchy rig + idle + walk for any traced pack character (brainrots, odd shapes).
# Every body part (welded island) is one rigid bone, parented through the part-contact tree, pivoting at the contact patch.
# Tiny details (eyes, brows, buttons) ride their parent. Roles (leg / arm / head / part) come from where a part sits.
# Animation = gaitlib.Gait (world-axis motions) + gaitlib.ground_lock. exec in the live bridge; call autorig(code).
import bpy, math, numpy as np, sys
from mathutils import Vector, kdtree
WF = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
exec(open(WF + r"\gaitlib.py").read(), globals())
exec(open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\anim_audit\fixes\islandlib.py").read().split("def scan")[0], globals())
S_ = math.sin; P2 = 2 * math.pi

def KD_(co):
    kd = kdtree.KDTree(len(co))
    for i, p in enumerate(co): kd.insert(p, i)
    kd.balance(); return kd

def analyse(ob):
    me = ob.data; G, co = islands(me)
    n = len(G); lab = np.zeros(len(me.vertices), int)
    for i, g in enumerate(G): lab[g] = i
    mn = np.array([co[g].min(0) for g in G]); mx = np.array([co[g].max(0) for g in G]); cen = np.array([co[g].mean(0) for g in G])
    vol = np.prod(np.maximum(mx - mn, 0.02), axis=1)
    kd = kdtree.KDTree(len(co))
    for i, p in enumerate(co): kd.insert(p, i)
    kd.balance()
    contact = {}                                          # (a,b) -> list of points (on a's side)
    for i, p in enumerate(co):
        for _, j, d in kd.find_range(p, 0.05):
            if lab[j] != lab[i]: contact.setdefault((lab[i], lab[j]), []).append(p)
    return G, co, lab, mn, mx, cen, vol, contact

def autorig(code, size_for_tiny=0.12):
    ob = bpy.data.objects[code + "_Traced"]
    G, co, lab, mn, mx, cen, vol, contact = analyse(ob)
    n = len(G); H = co[:, 1].max() - co[:, 1].min(); ymin = co[:, 1].min()
    kd = KD_(co)
    W = max(co[:, 0].max() - co[:, 0].min(), 0.1); xc = (co[:, 0].max() + co[:, 0].min()) / 2
    root_i = int(np.argmax(vol))
    ext = (mx - mn).max(1)
    tiny = [i for i in range(n) if i != root_i and ext[i] < size_for_tiny * max(H, W) and vol[i] < 0.004 * vol.sum()]
    # parent tree by contact weight (BFS from the root island)
    adj = {i: {} for i in range(n)}
    for (a, b), pts in contact.items(): adj[a][b] = adj[a].get(b, 0) + len(pts)
    par = {root_i: None}; order = [root_i]; q = [root_i]
    while q:
        a = q.pop(0)
        for b, w in sorted(adj[a].items(), key=lambda kv: -kv[1]):
            if b not in par: par[b] = a; order.append(b); q.append(b)
    float_pivot = {}
    for i in range(n):                                    # floaters: attach to the island with the nearest vertex
        if i not in par:
            best = (1e9, None, None)
            for v in G[i][::max(1, len(G[i]) // 200)]:
                for _, j, d in kd.find_n(co[int(v)], 12):
                    if lab[j] != i and lab[j] in par and d < best[0]: best = (d, int(lab[j]), co[int(v)])
            if best[1] is None:
                d = [(np.linalg.norm(cen[i] - cen[j]), j) for j in par]; best = (0, min(d)[1], cen[i])
            par[i] = best[1]; float_pivot[i] = best[2]; order.append(i)
    host = {}                                             # tiny details ride their parent's bone
    for i in order:
        host[i] = host[par[i]] if (i in tiny and par[i] is not None) else i
    # roles
    role = {}
    for i in order:
        if host[i] != i or i == root_i: continue
        yr = (cen[i][1] - ymin) / max(H, 1e-6); xs = (cen[i][0] - xc)
        low = (mn[i][1] - ymin) / max(H, 1e-6) < 0.12 and yr < 0.4
        if low and abs(xs) > 0.04 * W: role[i] = "leg_" + ("L" if xs < 0 else "R")
        elif low: role[i] = "foot"
        elif abs(xs) > 0.22 * W and 0.2 < yr < 0.9: role[i] = "arm_" + ("L" if xs < 0 else "R")
        elif yr > 0.72 and abs(xs) < 0.22 * W: role[i] = "head"
        else: role[i] = "part"
    # armature
    bpy.ops.object.select_all(action="DESELECT")
    arm = bpy.data.armatures.new(code + "_Rig"); rig = bpy.data.objects.new(code + "_Rig", arm)
    for c in ob.users_collection: c.objects.link(rig)
    rig.matrix_world = ob.matrix_world.copy()
    bpy.context.view_layer.objects.active = rig; rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.edit_bones
    r = eb.new("root"); r.head = (xc, ymin, cen[root_i][2]); r.tail = (xc, ymin + 0.3, cen[root_i][2])
    bone_of = {}; counts = {}
    def mk(i):
        nm = "body" if i == root_i else "%s%d" % (role[i], counts.setdefault(role[i], 0) + 1)
        if i != root_i: counts[role[i]] += 1
        e = eb.new(nm)
        if i == root_i:
            h = Vector((cen[i][0], mn[i][1] + 0.1 * (mx[i][1] - mn[i][1]), cen[i][2])); e.head = h; e.tail = h + Vector((0, max(0.2, 0.5 * (mx[i][1] - mn[i][1])), 0)); e.parent = r
        else:
            pts = contact.get((i, par[i])) or []
            if host[par[i]] != par[i]: pts = []
            piv = Vector(np.mean(pts, axis=0)) if pts else (Vector(float_pivot[i]) if i in float_pivot else Vector(cen[i]) + Vector((0, 0.5 * (mx[i][1] - mn[i][1]), 0)))
            d = Vector(cen[i]) - piv
            if d.length < 0.06: d = Vector((0, 0.3, 0))
            e.head = piv; e.tail = piv + d.normalized() * max(0.12, min(d.length * 1.2, 1.5))
            e.parent = eb[bone_of[host[par[i]]]]
        bone_of[i] = e.name
        return e
    for i in order:
        if host[i] == i: mk(i)
    bpy.ops.object.mode_set(mode="OBJECT")
    # weights: whole island -> its host bone
    ob.vertex_groups.clear()
    vgs = {nm: ob.vertex_groups.new(name=nm) for nm in bone_of.values()}
    for i in range(n):
        vgs[bone_of[host[i]]].add([int(v) for v in G[i]], 1.0, "REPLACE")
    BAND = 0.06 * max(H, W) * 0.5 + 0.03
    for i in order:
        if i == root_i or host[i] != i: continue
        pb_, cb_ = bone_of[host[par[i]]], bone_of[i]
        if pb_ == cb_: continue
        P = co[G[par[i]]]
        for v in G[i]:
            d = float(np.sqrt(((P - co[int(v)]) ** 2).sum(1)).min())
            if d < BAND:
                w = 0.5 + 0.5 * (d / BAND) ** 2          # at the seam 50/50, fading to pure child bone
                vgs[cb_].add([int(v)], w, "REPLACE"); vgs[pb_].add([int(v)], 1 - w, "REPLACE")
    for m in list(ob.modifiers):
        if m.type == "ARMATURE": ob.modifiers.remove(m)
    md = ob.modifiers.new("Armature", "ARMATURE"); md.object = rig
    ob.parent = None
    rig["ground"] = 0.0
    roles = {bone_of[i]: role[i] for i in bone_of if i != root_i}
    return ob, rig, roles, H

def make_walk_copy(ob, rig, code, dx=4.5):
    rw = rig.copy(); rw.data = rig.data.copy(); rw.name = code + "_Rig_Walk"
    for c in rig.users_collection: c.objects.link(rw)
    mw = ob.copy(); mw.data = ob.data.copy(); mw.name = code + "_Traced_Walk"
    for c in ob.users_collection: c.objects.link(mw)
    for m in mw.modifiers:
        if m.type == "ARMATURE": m.object = rw
    M = rw.matrix_world.copy(); M.translation.x += dx; rw.matrix_world = M; mw.matrix_world = M.copy(); rw["ground"] = 0.0
    return mw, rw

def animate(rig, roles, H, code):
    out = {}
    legs = [b for b, r in roles.items() if r.startswith("leg")]
    # ---- idle
    g = Gait(rig, 96); N = 96
    for f in range(N + 1):
        t = f / N
        g.move("body", f, (0, 0, 0.012 * H * S_(P2 * t))); g.rotate("body", f, 0.8 * S_(P2 * (t + 0.2)), "pitch")
        for k, (b, r) in enumerate(roles.items()):
            ph = (k * 0.137) % 1.0
            if r.startswith("arm"):
                s = 1 if r.endswith("L") else -1
                g.rotate(b, f, 3 * s * S_(P2 * (t + ph)), "pitch"); g.rotate(b, f, 2 * s * S_(P2 * t), "roll")
            elif r == "head":
                g.rotate(b, f, 2.5 * S_(P2 * (t - 0.15)), "pitch"); g.rotate(b, f, 5 * S_(P2 * (t + ph)), "yaw")
            elif r == "part":
                g.rotate(b, f, 3 * S_(P2 * (t - ph)), "pitch"); g.rotate(b, f, 3 * S_(P2 * (t - ph - 0.2)), "yaw")
    a = g.write(code + "_Idle"); install(rig, a, 480); out["idle"] = a.name
    return out

def animate_walk(rigw, roles, H, code, N=32):
    g = Gait(rigw, N); legs = [b for b, r in roles.items() if r.startswith("leg")]
    for f in range(N + 1):
        t = f / N
        g.move("body", f, (0, 0, 0.02 * H * abs(S_(P2 * t)))); g.rotate("body", f, 2.5 * S_(P2 * t), "roll"); g.rotate("body", f, 1.2 * S_(P2 * 2 * t), "pitch")
        for k, (b, r) in enumerate(roles.items()):
            ph = (k * 0.137) % 1.0
            if r.startswith("leg"):
                s = 1 if r.endswith("L") else -1
                g.rotate(b, f, 24 * s * S_(P2 * t), "pitch")
            elif r.startswith("arm"):
                s = 1 if r.endswith("L") else -1
                g.rotate(b, f, -18 * s * S_(P2 * t), "pitch"); g.rotate(b, f, 3 * s, "roll")
            elif r == "head":
                g.rotate(b, f, -1.5 * S_(P2 * 2 * t), "pitch"); g.rotate(b, f, -3 * S_(P2 * t), "yaw")
            elif r == "foot":
                g.rotate(b, f, 8 * S_(P2 * (t - 0.1)), "pitch")
            else:
                g.rotate(b, f, 6 * S_(P2 * (t - ph)), "pitch"); g.rotate(b, f, 4 * S_(P2 * (t - ph - 0.25)), "yaw")
    a = g.write(code + "_Walk")
    err = ground_lock(rigw, a, N) if legs else None
    install(rigw, a, 480)
    return a.name, err

def build(code):
    ob, rig, roles, H = autorig(code)
    mw, rw = make_walk_copy(ob, rig, code)
    animate(rig, roles, H, code)
    name, err = animate_walk(rw, roles, H, code)
    return dict(code=code, bones=len(roles) + 2, roles=sorted(set(roles.values())), legs=sum(r.startswith("leg") for r in roles.values()),
                arms=sum(r.startswith("arm") for r in roles.values()), ground_err=err)

def build_hop(code, ob=None):
    """bunny/rodent hop: all legs together, body arcs, no ground lock (feet planted on the landing frames)."""
    ob, rig, roles, H = autorig(code)
    mw, rw = make_walk_copy(ob, rig, code)
    animate(rig, roles, H, code)
    N = 24; g = Gait(rw, N)
    for f in range(N + 1):
        t = f / N; air = max(0.0, S_(P2 * t))
        g.move("body", f, (0, 0, 0.28 * H * air)); g.rotate("body", f, -10 * S_(P2 * t) * (1 if air > 0 else 0.4), "pitch")
        for k, (b, r) in enumerate(roles.items()):
            ph = (k * 0.137) % 1.0
            if r.startswith("leg"): g.rotate(b, f, 35 * air - 8 * max(0.0, -S_(P2 * t)), "pitch")
            elif r.startswith("arm"): g.rotate(b, f, -30 * air, "pitch")
            elif r == "head": g.rotate(b, f, 6 * S_(P2 * (t - 0.1)), "pitch")
            else: g.rotate(b, f, 8 * S_(P2 * (t - 0.15 - ph * 0.3)), "pitch")
    a = g.write(code + "_Hop"); install(rw, a, 480)
    return dict(code=code, bones=len(roles) + 2, roles=sorted(set(roles.values())), legs=sum(r.startswith("leg") for r in roles.values()), arms=sum(r.startswith("arm") for r in roles.values()))


def purge(code):
    for n in (code + "_Rig", code + "_Rig_Walk", code + "_Traced_Walk", code + "_Rig_Hop"):
        o = bpy.data.objects.get(n)
        if o: bpy.data.objects.remove(o, do_unlink=True)
    for a in list(bpy.data.actions):
        if a.name in (code + "_Idle", code + "_Walk", code + "_Hop"): bpy.data.actions.remove(a)
    ob = bpy.data.objects.get(code + "_Traced")
    if ob:
        for m in list(ob.modifiers):
            if m.type == "ARMATURE": ob.modifiers.remove(m)
        ob.vertex_groups.clear()
