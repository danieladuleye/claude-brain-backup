# audit.py - measure every armature-deformed pet mesh in a .blend for animation breakage.
# Run on a COPY:  blender -b study_copy.blend --python audit.py -- out.json [CODE_FILTER ...]
# For each mesh with an Armature modifier whose rig has an action (active or first NLA strip):
#   stretch : evaluated edge length / rest edge length (edges with rest > 0.005), every 2 frames -> max, p99, min
#   islands : welded parts touching (<0.01) at rest that end up > 0.05 apart at any frame (every 2 frames)
#   ground  : lowest world Z per frame minus rest lowest Z -> max sink (below) / max float (above);
#             also vs the world floor (rig['ground'] or 0): floor_sink / floor_float
#   jitter  : root bone world position 2nd difference per frame -> max accel and max/median ratio
#   loop    : max vertex distance between first and last frame of the action (loop pop)
# Skips collections named *_old / AG_old / StudioModels*, and the R6 reference rigs.
import bpy, sys, json, math
import numpy as np
from mathutils import kdtree, Vector
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "audit.json"
FILT = argv[1:]
scn = bpy.context.scene


def skip(o):
    for c in o.users_collection:
        n = c.name
        if n.endswith("_old") or n == "AG_old" or n.startswith("StudioModels"):
            return True
    return o.name.startswith("R6_")


def action_of(rig):
    ad = rig.animation_data
    if not ad:
        return None, None
    if ad.action:
        return ad.action, "active"
    for t in ad.nla_tracks:
        for s in t.strips:
            if s.action:
                return s.action, "nla"
    return None, None


def nla_info(rig):
    ad = rig.animation_data
    if not ad:
        return None
    r = []
    for t in ad.nla_tracks:
        for s in t.strips:
            r.append(dict(track=t.name, mute=t.mute, strip_mute=s.mute, start=s.frame_start, end=s.frame_end,
                          repeat=s.repeat, extrap=s.extrapolation, act=s.action.name if s.action else None))
    return r


# ---- collect targets
targets = []
noanim = []
for o in bpy.data.objects:
    if o.type != "MESH" or skip(o):
        continue
    if FILT and not any(o.name.startswith(f) for f in FILT):
        continue
    for m in o.modifiers:
        if m.type == "ARMATURE" and m.object:
            act, src = action_of(m.object)
            if act:
                targets.append(dict(o=o, rig=m.object, act=act, src=src))
            else:
                noanim.append(dict(obj=o.name, rig=m.object.name, action=None, nla=nla_info(m.object),
                                   problem="rig has no action (NLA strip empty or missing) - nothing plays"))
            break

# make visible, drive every rig by its action directly (NLA muted) so all frames are deterministic
for lc in bpy.context.view_layer.layer_collection.children:
    pass


def unexclude(lc):
    lc.exclude = False
    lc.hide_viewport = False
    for c in lc.children:
        unexclude(c)


unexclude(bpy.context.view_layer.layer_collection)
rigs_done = set()
for t in targets:
    o, rig, act = t["o"], t["rig"], t["act"]
    t["nla"] = nla_info(rig)
    for x in (o, rig):
        x.hide_viewport = False
        x.hide_set(False)
    if rig.name in rigs_done:
        continue
    rigs_done.add(rig.name)
    ad = rig.animation_data
    for tr in ad.nla_tracks:
        tr.mute = True
    ad.action = act
    if hasattr(ad, "action_slot") and ad.action_slot is None and len(getattr(act, "slots", [])):
        ad.action_slot = act.slots[0]


def world_verts(o):
    dg = bpy.context.evaluated_depsgraph_get()
    me = o.evaluated_get(dg).data
    n = len(me.vertices)
    a = np.empty(n * 3, dtype=np.float64)
    me.vertices.foreach_get("co", a)
    a = a.reshape(n, 3)
    M = np.array(o.matrix_world)
    return a @ M[:3, :3].T + M[:3, 3]


def island_bvh(P, g, faces):
    if not faces:
        return None
    return BVHTree.FromPolygons([Vector(p) for p in P], faces, all_triangles=False, epsilon=0.0)


def surf_gap(P, groups, bv, i, j, cap):
    """0 if surfaces intersect, else min vertex-to-surface distance (both ways), capped search at cap"""
    if bv[i].overlap(bv[j]):
        return 0.0
    best = 1e9
    for a, b in ((i, j), (j, i)):
        for v in groups[a]:
            hit = bv[b].find_nearest(Vector(P[v]), cap)
            if hit[0] is not None and hit[3] < best:
                best = hit[3]
                if best < 1e-4:
                    return best
    return best


# ---- rest state (pose_position REST)
for t in targets:
    t["rig"].data.pose_position = "REST"
scn.frame_set(0)
for t in targets:
    o = t["o"]
    dg = bpy.context.evaluated_depsgraph_get()
    me = o.evaluated_get(dg).data
    ne = len(me.edges)
    e = np.empty(ne * 2, dtype=np.int64)
    me.edges.foreach_get("vertices", e)
    e = e.reshape(ne, 2)
    R = world_verts(o)
    L = np.linalg.norm(R[e[:, 0]] - R[e[:, 1]], axis=1)
    keep = L > 0.005
    t["edges"], t["restL"], t["rest"] = e[keep], L[keep], R
    t["restlow"] = float(R[:, 2].min())
    t["height"] = float(R[:, 2].max() - R[:, 2].min())
    # islands: union-find over edges + verts welded within 0.003
    n = len(R)
    par = list(range(n))

    def f(i):
        while par[i] != i:
            par[i] = par[par[i]]
            i = par[i]
        return i

    def u(a, b):
        a, b = f(a), f(b)
        if a != b:
            par[a] = b

    for a, b in e:
        u(int(a), int(b))
    kd = kdtree.KDTree(n)
    for i, p in enumerate(R):
        kd.insert(p, i)
    kd.balance()
    for i, p in enumerate(R):
        for _, j, _ in kd.find_range(p, 0.003):
            u(i, j)
    lab = np.array([f(i) for i in range(n)])
    ids = {r: k for k, r in enumerate(sorted(set(lab.tolist())))}
    lab = np.array([ids[x] for x in lab])
    groups = [np.where(lab == k)[0] for k in range(len(ids))]
    # faces per island (for surface contact tests)
    nf = len(me.polygons)
    t["polys"] = [list(p.vertices) for p in me.polygons]
    fi = [[] for _ in groups]
    for p in t["polys"]:
        fi[lab[p[0]]].append(p)
    t["fi"] = fi
    t["lab"] = lab
    bv = [island_bvh(R, g, fi[k]) for k, g in enumerate(groups)]
    pairs = []
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            if bv[i] is None or bv[j] is None:
                continue
            if surf_gap(R, groups, bv, i, j, 0.01) <= 0.01:
                pairs.append((i, j))
    t["groups"], t["pairs"], t["nisl"] = groups, pairs, len(groups)
    t["bones"] = len(t["rig"].data.bones)
    # root bone: parentless bone with most descendants
    roots = [b for b in t["rig"].data.bones if b.parent is None]
    t["rootb"] = max(roots, key=lambda b: len(b.children_recursive)).name if roots else None
for t in targets:
    t["rig"].data.pose_position = "POSE"


def island_name(t, k):
    g = t["groups"][k]
    c = t["rest"][g].mean(axis=0)
    return "isl%d(n%d @ %.2f,%.2f,%.2f)" % (k, len(g), c[0], c[1], c[2])


for t in targets:
    a, b = t["act"].frame_range
    t["f0"], t["f1"] = int(round(a)), int(round(b))
    t["ratios"] = []
    t["sep"] = {}
    t["low"] = []
    t["root"] = []
    t["first"] = t["last"] = None
    t["gref"] = float(t["rig"].get("ground", 0.0))  # world floor; gaitlib falls back to rig origin Z (bug source)

F0 = min(t["f0"] for t in targets)
F1 = max(t["f1"] for t in targets)
for fr in range(F0, F1 + 1):
    act_t = [t for t in targets if t["f0"] <= fr <= t["f1"]]
    if not act_t:
        continue
    scn.frame_set(fr)
    for t in act_t:
        P = world_verts(t["o"])
        t["low"].append(float(P[:, 2].min()) - t["restlow"])
        if t["rootb"]:
            pb = t["rig"].pose.bones[t["rootb"]]
            t["root"].append(list(t["rig"].matrix_world @ pb.head))
        if fr == t["f0"]:
            t["first"] = P
        if fr == t["f1"]:
            t["last"] = P
        if (fr - t["f0"]) % 2 == 0 or fr == t["f1"]:
            e = t["edges"]
            L = np.linalg.norm(P[e[:, 0]] - P[e[:, 1]], axis=1)
            r = L / t["restL"]
            t["ratios"].append(r)
            if t["pairs"]:
                bv = [island_bvh(P, g, t["fi"][k]) for k, g in enumerate(t["groups"])]
                for (i, j) in t["pairs"]:
                    d = surf_gap(P, t["groups"], bv, i, j, 0.5)
                    if d > 0.05:
                        k = (i, j)
                        if k not in t["sep"] or d > t["sep"][k][0]:
                            t["sep"][k] = (float(min(d, 0.5)), fr)
    print("frame", fr, len(act_t), flush=True)

res = []
for t in targets:
    R = np.stack(t["ratios"]) if t["ratios"] else np.ones((1, 1))
    mx = R.max(axis=0)                      # per-edge worst over time
    worst_frame = int(t["f0"] + 2 * np.unravel_index(R.argmax(), R.shape)[0])
    we = t["edges"][int(np.unravel_index(R.argmax(), R.shape)[1])]
    wp = t["rest"][we[0]]
    root = np.array(t["root"]) if t["root"] else np.zeros((3, 3))
    acc = np.linalg.norm(root[2:] - 2 * root[1:-1] + root[:-2], axis=1) if len(root) > 2 else np.zeros(1)
    med = float(np.median(acc)) if len(acc) else 0
    loop = float(np.linalg.norm(t["first"] - t["last"], axis=1).max()) if t["first"] is not None and t["last"] is not None else None
    seps = sorted(t["sep"].items(), key=lambda kv: -kv[1][0])
    res.append(dict(
        obj=t["o"].name, rig=t["rig"].name, action=t["act"].name, src=t["src"], frames=[t["f0"], t["f1"]],
        bones=t["bones"], verts=len(t["rest"]), islands=t["nisl"], touching_pairs=len(t["pairs"]),
        height=round(t["height"], 3), rest_low=round(t["restlow"], 4),
        stretch_max=round(float(R.max()), 3), stretch_p99=round(float(np.percentile(R, 99)), 3),
        stretch_min=round(float(R.min()), 3), edges_over_1_5=int((mx > 1.5).sum()), edges_total=int(len(mx)),
        worst_edge_frame=worst_frame, worst_edge_rest_pos=[round(float(x), 2) for x in wp],
        separations=len(seps),
        sep_list=[dict(a=island_name(t, i), b=island_name(t, j), gap=round(g, 3), frame=f) for (i, j), (g, f) in seps[:6]],
        sink=round(float(-min(0, min(t["low"]))), 4), float_=round(float(max(0, max(t["low"]))), 4),
        ground_ref=t["gref"], low_world_min=round(min(t["low"]) + t["restlow"], 4), low_world_max=round(max(t["low"]) + t["restlow"], 4),
        floor_sink=round(max(0.0, t["gref"] - (min(t["low"]) + t["restlow"])), 4),
        floor_float=round(max(0.0, (max(t["low"]) + t["restlow"]) - t["gref"]), 4),
        jitter_max=round(float(acc.max()), 5), jitter_ratio=round(float(acc.max() / med), 1) if med > 1e-7 else None,
        loop_pop=round(loop, 4) if loop is not None else None, nla=t["nla"]))
res += noanim
json.dump(res, open(OUT, "w"), indent=1)
print("WROTE", OUT, len(res))
