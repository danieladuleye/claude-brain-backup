# Polar bear rig + walk + idle. exec AFTER trace_build.py (same globals: petlib/autotrace loaded, PB_Traced exists).
# Joints are RIGID SPLITS with an overlap cap (no skinned band): the lower block is cut off at a straight section of the leg,
# its top is pushed 0.14 up inside the upper block, pivot = centre of the cut ring. edges never stretch; the hinge stays closed.
import bpy, bmesh, sys, types, math
from mathutils import Vector
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
coll = bpy.data.collections["PolarBear_Trace"]
for n in ("PB_Rig", "PB_Rig_Walk", "PB_Traced_Walk"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
ob = bpy.data.objects["PB_Traced"]
for m in list(ob.modifiers): ob.modifiers.remove(m)
ob.parent = None
G = -3.62

def rigid_joint(ob, rig, parent_bone, child_bone, cut_y, blend=None, cap=0.14):
    gp = ob.vertex_groups[parent_bone]; gc = ob.vertex_groups.get(child_bone) or ob.vertex_groups.new(name=child_bone)
    bm = bmesh.new(); bm.from_mesh(ob.data); dl = bm.verts.layers.deform.verify()
    limb = [v for v in bm.verts if gp.index in v[dl] and v[dl][gp.index] > 0.5]
    # only the island that actually crosses the cut (the paw below is its own island)
    cross = set()
    seen = set()
    for v in limb:
        if v in seen: continue
        I = [v]; st = [v]; seen.add(v)
        while st:
            g = st.pop()
            for e in g.link_edges:
                w = e.other_vert(g)
                if w not in seen: seen.add(w); I.append(w); st.append(w)
        if min(q.co.y for q in I) < cut_y < max(q.co.y for q in I): cross |= set(I)
    faces = list({f for v in cross for f in v.link_faces}); edges = list({e for f in faces for e in f.edges})
    res = bmesh.ops.bisect_plane(bm, geom=faces + edges + list(cross), plane_co=(0, cut_y, 0), plane_no=(0, 1, 0))
    ring_e = [g for g in res["geom_cut"] if isinstance(g, bmesh.types.BMEdge)]
    ring_v = [g for g in res["geom_cut"] if isinstance(g, bmesh.types.BMVert)]
    knee = Vector((sum(v.co.x for v in ring_v) / len(ring_v), cut_y, sum(v.co.z for v in ring_v) / len(ring_v)))
    bmesh.ops.split_edges(bm, edges=ring_e)
    bm.verts.ensure_lookup_table()
    # the two halves are now separate islands: fill both open rings
    bnd = [e for e in bm.edges if e.is_boundary and abs(e.verts[0].co.y - cut_y) < 1e-4 and abs(e.verts[1].co.y - cut_y) < 1e-4]
    r = bmesh.ops.holes_fill(bm, edges=bnd, sides=0)
    low_cap = []
    for f in r["faces"]:
        # a cap belongs to the lower half if its neighbours lie below the cut
        nb = {e.other_vert(v) for v in f.verts for e in v.link_edges} - set(f.verts)
        if nb and sum(q.co.y for q in nb) / len(nb) < cut_y: low_cap.append(f)
    bmesh.ops.recalc_face_normals(bm, faces=list({f for v in bm.verts for f in v.link_faces if abs(v.co.y - cut_y) < 1e-4}))
    for v in {v for f in low_cap for v in f.verts}: v.co.y += cap        # overlap cap hides the hinge wedge
    lower = set(); st = [v for f in low_cap for v in f.verts]; lower |= set(st)
    while st:
        g = st.pop()
        for e in g.link_edges:
            w = e.other_vert(g)
            if w not in lower: lower.add(w); st.append(w)
    for v in lower:
        for gi in list(v[dl].keys()): del v[dl][gi]
        v[dl][gc.index] = 1.0
    low = min(v.co.y for v in lower)
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    if child_bone not in rig.data.bones:
        for o in bpy.context.selected_objects: o.select_set(False)
        bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT")
        eb = rig.data.edit_bones; p = eb[parent_bone]; knee.x = p.head.x
        c = eb.new(child_bone); c.head = knee; c.tail = Vector((knee.x, low, knee.z)); c.roll = 0; p.roll = 0
        p.tail = knee; c.parent = p; c.use_connect = False
        bpy.ops.object.mode_set(mode="OBJECT")
    return knee
add_joint = rigid_joint            # build_quadruped looks it up at call time

BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, 0.0, 2.6), (0, 0.0, -1.6), "root"),
    "head": ((0, 1.0, -1.4), (0, 2.6, -1.4), "body"),
    "ear_L": ((-1.1, 2.4, -2.6), (-1.6, 3.4, -2.6), "head"),
    "ear_R": ((1.1, 2.4, -2.6), (1.6, 3.4, -2.6), "head"),
    "tail": ((0, -0.6, 3.0), (0, -0.6, 4.4), "body"),
    "fleg_L": ((-1.95, -0.6, -1.0), (-1.95, G, -1.0), "body"),
    "fleg_R": ((1.95, -0.6, -1.0), (1.95, G, -1.0), "body"),
    "bleg_L": ((-2.0, 0.0, 2.15), (-2.0, G, 2.15), "body"),
    "bleg_R": ((2.0, 0.0, 2.15), (2.0, G, 2.15), "body"),
}
CUTS = {"fleg": -2.05, "bleg": -1.75}       # both inside the straight lower block, below the flare step (-1.786 / -1.587)
def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; side = "L" if c[0] < 0 else "R"
    if abs(c[0]) > 1.2 and mn[1] < -3.0:
        return ("fleg_" if c[2] < 0.6 else "bleg_") + side          # legs, thighs and paws
    if mn[2] > 2.8 and mx[0] - mn[0] < 1.6: return "tail"
    if mn[1] > 1.6 and abs(c[0]) > 0.6 and mx[2] < -2.2 and mx[0] - mn[0] < 2.1: return "ear_" + side
    if c[2] < -2.0: return "head"                                    # head block, eyes, pupils, muzzle, nose: ALL 100% head
    return "body"
B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in BONES.items()}
rig = build_quadruped(ob, "PB_Traced", "PB_Rig", B, owner, CUTS)
ob.parent = rig; ob.matrix_parent_inverse = rig.matrix_world.inverted()
rw = rig.copy(); rw.data = rig.data.copy(); rw.name = "PB_Rig_Walk"; coll.objects.link(rw); rw.animation_data_clear()
for pb in rw.pose.bones:
    for c in pb.constraints:
        if hasattr(c, "target") and c.target == rig: c.target = rw
mw = ob.copy(); mw.data = ob.data.copy(); mw.name = "PB_Traced_Walk"; coll.objects.link(mw)
for m in mw.modifiers:
    if m.type == "ARMATURE": m.object = rw
MM = rw.matrix_world.copy(); MM.translation.x = 12.5; rw.matrix_world = MM; mw.parent = rw; mw.matrix_parent_inverse = rw.matrix_world.inverted(); mw.matrix_world = MM.copy()
rig.animation_data_clear()
for r in (rig, rw):
    for pb in r.pose.bones:
        if pb.name.startswith("ik_"): pb.rotation_mode = "XYZ"     # gaitlib keys euler on ik_ bones but never switches them off quaternion -> paw curl/tilt silently ignored
for r in (rig, rw): r["ground"] = 0.0          # world floor, NOT the rig origin (the 16-animal float bug)

# ---- walk: heavy lateral-sequence lumber. long slow cycle, short hip swing, small folds (big hind haunch), deep shoulder
# roll over the planted side, and the polar bear's low head swinging side to side like a pendulum.
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
S = math.sin; P = 2 * math.pi
def polar_walk(g, f, t):
    g.rotate("head", f, 7 * S(P * (t - 0.12)), "yaw")            # pendulum head sway, lags the shoulders
    g.rotate("head", f, -3, "pitch")                              # carried low
    g.rotate("head", f, 2.5 * S(P * (t - 0.2)), "roll")
    g.rotate("ear_L", f, 5 * S(2 * P * (t - 0.3)), "pitch"); g.rotate("ear_R", f, 5 * S(2 * P * (t - 0.35)), "pitch")
wns["SPEC"]["PB"] = (wns["LS"], 40, dict(amp=13, fold=(38, 26), roll=4.5, sway=3.5, pitch=1.2, neck=(0, 0), head=(2.5, 0.12),
                                         tail=(5, 2, 0.25), ears=0), polar_walk)
walk = wns["run"](["PB"])
# ---- idle: rears up on its hind legs, sniffs the air (quick nose twitches, head turning to find the scent), drops down heavy.
ins = {}; exec(open(W + r"\idles.py").read(), ins)
REAR = {"body": {"pitch": 48}, "bleg_L": {"pitch": -48}, "bleg_R": {"pitch": -48}, "bshin_L": {"pitch": 6}, "bshin_R": {"pitch": 6},
        "fleg_L": {"pitch": -30}, "fleg_R": {"pitch": -30}, "fshin_L": {"pitch": 22}, "fshin_R": {"pitch": 22},
        "head": {"pitch": -30}, "tail": {"pitch": -20},
        "ik_fleg_L": {"pitch": 40}, "ik_fleg_R": {"pitch": 40}}     # front paws follow the lifted shins (level-paw lock would leave them sticking out flat)
def with_(d, **kw):
    o = {k: dict(v) for k, v in d.items()}
    for b, ax in kw.items(): o.setdefault(b, {}).update(ax)
    return o
CROUCH = {"body": {"pitch": -4}, "bleg_L": {"pitch": 4}, "bleg_R": {"pitch": 4}, "head": {"pitch": -6}}
def sniff(g, f, t):
    if 60 <= f <= 150:
        k = max(0.0, S(P * f / 6)) ** 2
        g.rotate("head", f, 3.5 * k, "pitch")                      # nose twitches up in quick sniffs
    for b, s in (("ear_L", 1), ("ear_R", -1)):
        if 52 <= f <= 160: g.rotate(b, f, -10, "pitch")             # ears prick back while it scents
ins["H"]["PB"] = (240, [(0, {}), (24, CROUCH), (34, CROUCH),                 # load up
                        (58, REAR), (90, with_(REAR, head={"pitch": -24, "yaw": 22})), (118, with_(REAR, head={"pitch": -24, "yaw": -22})),
                        (150, REAR), (176, {"body": {"pitch": -3}, "head": {"pitch": -8}, "fleg_L": {"pitch": 4}, "fleg_R": {"pitch": 4}}),   # drops down heavy
                        (186, {}), (212, {"head": {"yaw": 10}}), (240, {})],
                  ins["both"](sniff, ins["flicks"]([200], "ear_R", "pitch", 14, dur=6), ins["flicks"]([214], "tail", "yaw", 16, dur=8)))
idle = ins["run"](["PB"])
result = dict(result or {}, walk=walk, idle=idle, tally=rig.get("tally"))
