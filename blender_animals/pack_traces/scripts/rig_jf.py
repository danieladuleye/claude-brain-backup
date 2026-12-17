# Jellyfish rig + pulse swim + idle drift. exec AFTER trace_build.py (JF_Traced exists). Floats: root raised, never ground-locked.
# Bones: root, bell (scales for the pulse), 8 tentacles x 3 segments with smooth positional blends so they bend in an S.
import bpy, bmesh, math, importlib.util, sys
from mathutils import Vector, Quaternion
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
_s = importlib.util.spec_from_file_location("gaitlib", W + r"\gaitlib.py"); gl = importlib.util.module_from_spec(_s); _s.loader.exec_module(gl)
coll = bpy.data.collections["Jellyfish_Trace"]
for n in ("JF_Rig", "JF_Rig_Swim", "JF_Traced_Swim"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
ob = bpy.data.objects["JF_Traced"]
for m in list(ob.modifiers): ob.modifiers.remove(m)
for g in list(ob.vertex_groups): ob.vertex_groups.remove(g)
ob.parent = None
me = ob.data; LOW = min(v.co.y for v in me.vertices)
# islands
bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); seen = set(); isl = []
for v in bm.verts:
    if v.index in seen: continue
    I = [v.index]; st = [v]; seen.add(v.index)
    while st:
        g = st.pop()
        for e in g.link_edges:
            w = e.other_vert(g)
            if w.index not in seen: seen.add(w.index); I.append(w.index); st.append(w)
    isl.append(I)
bm.free()
tent = [I for I in isl if min(me.vertices[i].co.y for i in I) < -2.0]
rest = [i for I in isl if I not in tent for i in I]          # bell + eyes: 100% bell
J = [0.7, -0.45, -1.5, LOW]                                   # segment joints along the tentacle (local Y)
def centre(I, y, band=0.25):
    P = [me.vertices[i].co for i in I if abs(me.vertices[i].co.y - y) < band] or [me.vertices[i].co for i in I]
    return Vector((sum(p.x for p in P) / len(P), y, sum(p.z for p in P) / len(P)))
tent.sort(key=lambda I: math.atan2(centre(I, 0.5).z, centre(I, 0.5).x))
arm = bpy.data.armatures.new("JF_Rig"); rig = bpy.data.objects.new("JF_Rig", arm); coll.objects.link(rig); rig.matrix_world = ob.matrix_world.copy()
for x in bpy.context.selected_objects: x.select_set(False)
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT"); eb = arm.edit_bones
def nb(n, h, t, p=None):
    b = eb.new(n); b.head = h; b.tail = t; b.roll = 0
    if p: b.parent = eb[p]
    return b
nb("root", Vector((0, LOW, 0)), Vector((0, LOW + 0.6, 0)))
nb("bell", Vector((0, 0.55, 0)), Vector((0, 2.5, 0)), "root")
for k, I in enumerate(tent):
    for s in range(3):
        b = nb(f"t{k}_{s+1}", centre(I, J[s]), centre(I, J[s + 1]) if s < 2 else centre(I, J[3] + 0.05), "bell" if s == 0 else f"t{k}_{s}")
        if s == 0: b.inherit_scale = "NONE"          # tentacle tops ride the pulsing bell but are not squashed by it
bpy.ops.object.mode_set(mode="OBJECT")
VG = {b.name: ob.vertex_groups.new(name=b.name) for b in arm.bones if b.name != "root"}
VG["bell"].add(rest, 1.0, "REPLACE")
def ss(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
BL = 0.45                                                     # wide smooth blend at each tentacle joint: no stretch band
for k, I in enumerate(tent):
    for i in I:
        y = me.vertices[i].co.y
        a = ss((J[1] + BL - y) / (2 * BL))                    # 0 above joint 1, 1 below
        b = ss((J[2] + BL - y) / (2 * BL))
        w = {f"t{k}_1": 1 - a, f"t{k}_2": a * (1 - b), f"t{k}_3": a * b}
        for n, x in w.items():
            if x > 1e-3: VG[n].add([i], x, "REPLACE")
ob.modifiers.new("Armature", "ARMATURE").object = rig
ob.parent = rig; ob.matrix_parent_inverse = rig.matrix_world.inverted()
rw = rig.copy(); rw.data = rig.data.copy(); rw.name = "JF_Rig_Swim"; coll.objects.link(rw)
mw = ob.copy(); mw.data = ob.data.copy(); mw.name = "JF_Traced_Swim"; coll.objects.link(mw)
for m in mw.modifiers: m.object = rw
MM = rw.matrix_world.copy(); MM.translation.x = 12.5; rw.matrix_world = MM; mw.parent = rw; mw.matrix_parent_inverse = rw.matrix_world.inverted(); mw.matrix_world = MM.copy()
for r in (rig, rw): r["ground"] = 0.0; r["floats"] = 1

TC = {}
for k, I in enumerate(tent):
    c = centre(I, 0.5); TC[k] = (rig.matrix_world.to_3x3() @ Vector((c.x, 0, c.z))).normalized()   # outward direction, world
DOWN = Vector((0, 0, -1)); UPW = Vector((0, 0, 1))
def rot(g, bone, f, deg, axis):
    if abs(deg) < 1e-6: return
    q = Quaternion(axis, math.radians(deg)); g.rot[(bone, f)] = q @ g.rot.get((bone, f), Quaternion())
def flare(g, f, k, s, deg):     # +deg swings the tentacle segment's tip OUTWARD from the bell axis
    rot(g, f"t{k}_{s}", f, deg, DOWN.cross(TC[k]).normalized())
def sideways(g, f, k, s, deg):
    rot(g, f"t{k}_{s}", f, deg, TC[k])
def ease(x): return x * x * (3 - 2 * x)
def squeeze(t):                 # bell contraction 0..1: quick squeeze (first 25%), slow refill
    t %= 1.0
    return ease(t / 0.25) if t < 0.25 else 1 - ease((t - 0.25) / 0.75)
def write(rg, name, N, frame_fn, scale_fn):
    g = gl.Gait(rg, N)
    for f in range(N + 1): frame_fn(g, f, f / N)
    a = g.write(name); pb = rg.pose.bones["bell"]
    for f in range(N + 1):
        sx, sy = scale_fn(f / N); pb.scale = (sx, sy, sx); pb.keyframe_insert("scale", frame=f)
    for fc in gl.fcurves_of(a):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    pb.scale = (1, 1, 1); gl.install(rg, a); return a
HOVER = 1.25                    # tentacle tips clear the floor
# ---- move: pulse swim. squeeze -> body shoots up, tentacles snap inward and trail; refill -> slow sink, tentacles flare and
# the S-wave rolls down them (each lower segment lags the one above).
NS = 48
def swim(g, f, t):
    c = squeeze(t)
    rise = 0.6 * ease(min(1.0, t / 0.35)) if t < 0.35 else 0.6 * (1 - ease((t - 0.35) / 0.65))
    g.move("root", f, (0, 0, HOVER + rise))
    rot(g, "bell", f, 2.5 * math.sin(2 * math.pi * (t - 0.1)), Vector((1, 0, 0)))
    for k in TC:
        for s in (1, 2, 3):
            cl = squeeze(t - 0.09 * s)                         # lag down the tentacle
            flare(g, f, k, s, (5 + 3 * s) * (0.4 - cl) * (1 if s != 2 else -0.6))   # middle segment counter-bends: the S
            sideways(g, f, k, s, (2 + 1.5 * s) * math.sin(2 * math.pi * (t - 0.11 * s) + k * 0.8))
swim_a = write(rw, "JF_Swim", NS, swim, lambda t: (1 - 0.15 * squeeze(t), 1 + 0.10 * squeeze(t)))
# ---- idle: slow drift and bob, gentle breathing pulse, tentacles sway in a lazy travelling wave
NI = 192
def drift(g, f, t):
    w = 2 * math.pi * t
    g.move("root", f, (0.12 * math.sin(w), 0.08 * math.sin(2 * w + 0.7), HOVER + 0.18 * math.sin(w - 1.2)))
    rot(g, "bell", f, 3 * math.sin(w), Vector((0, 1, 0))); rot(g, "bell", f, 2 * math.sin(2 * w + 1), Vector((1, 0, 0)))
    for k in TC:
        for s in (1, 2, 3):
            sideways(g, f, k, s, (2 + 2 * s) * math.sin(2 * w - 0.9 * s + k * 0.785))
            flare(g, f, k, s, (1.5 + s) * math.sin(4 * w - 0.8 * s) * (1 if s != 2 else -0.6) + 2 * math.sin(w - 1.2 - 0.5 * s))
idle_a = write(rig, "JF_Idle", NI, drift, lambda t: (1 - 0.05 * squeeze(4 * t), 1 + 0.035 * squeeze(4 * t)))
result = dict(result or {}, swim=swim_a.name, idle=idle_a.name, tentacles=len(tent), bones=len(arm.bones))
