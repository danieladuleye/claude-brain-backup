# live: rig the sheep (SH_Model -> SH_Rig idle, SH_Model_Walk -> SH_Rig_Walk), walk + idle actions, ground-locked
import bpy, sys, types, math
from mathutils import Vector
D = r"C:\Users\Eriol\claude-brain-backup\blender_animals\sheep"; W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
ns = {}; exec(open(D + r"\sheep_build.py").read(), ns); G = ns["G"]
coll = bpy.data.collections["Custom_Sheep"]
for n in ("SH_Rig", "SH_Rig_Walk", "SH_Model_Walk"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
ob = bpy.data.objects["SH_Model"]
BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.2, 1.3), (0, -0.2, -1.2), "root"),
    "neck": ((0, -0.2, -1.2), (0, 0.55, -1.95), "body"),
    "head": ((0, 0.55, -1.95), (0, 1.45, -1.95), "neck"),
    "jaw": ((0, 0.3, -2.85), (0, 0.3, -3.38), "head"),
    "ear_L": ((-0.48, 1.1, -2.15), (-1.2, 0.86, -2.2), "head"),
    "ear_R": ((0.48, 1.1, -2.15), (1.2, 0.86, -2.2), "head"),
    "tail": ((0, 0.0, 1.62), (0, 0.0, 2.0), "body"),
    "fleg_L": ((-0.52, -0.7, -0.92), (-0.52, G, -0.92), "body"),
    "fleg_R": ((0.52, -0.7, -0.92), (0.52, G, -0.92), "body"),
    "bleg_L": ((-0.52, -0.7, 1.06), (-0.52, G, 1.06), "body"),
    "bleg_R": ((0.52, -0.7, 1.06), (0.52, G, 1.06), "body"),
}
CUTS = {"fleg": -1.4, "bleg": -1.4}
def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; side = "L" if c[0] < 0 else "R"
    if mx[1] < G + 0.25 or (abs(c[0]) > 0.25 and mx[1] < -0.6 and mn[1] < -1.3 and mx[0] - mn[0] < 0.5):
        return ("fleg_" if c[2] < 0 else "bleg_") + side
    if abs(c[0]) > 0.75 and c[1] > 0.7 and c[2] < -1.9: return "ear_" + side
    if mn[2] > 1.5 and mx[0] - mn[0] < 0.5: return "tail"
    if mx[1] < 0.4 and mn[1] < 0.1 and c[2] < -1.9 and mn[2] < -3.0: return "jaw"
    if mx[0] - mn[0] < 0.8 and mn[2] > -2.2 and mx[2] < -1.2 and mn[1] > -0.1 and mx[1] < 1.0: return "neck"
    if c[2] < -1.8 and mn[1] > -0.1: return "head"
    return "body"
B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in BONES.items()}
rig = ns["build_quadruped"](ob, "SH_Model", "SH_Rig", B, owner, CUTS)
rw = rig.copy(); rw.data = rig.data.copy(); rw.name = "SH_Rig_Walk"; coll.objects.link(rw); rw.animation_data_clear()
for pb in rw.pose.bones:
    for c in pb.constraints:
        if hasattr(c, "target") and c.target == rig: c.target = rw
mw = ob.copy(); mw.data = ob.data.copy(); mw.name = "SH_Model_Walk"; coll.objects.link(mw)
for m in mw.modifiers:
    if m.type == "ARMATURE": m.object = rw
MM = rw.matrix_world.copy(); MM.translation.x = 12.5; rw.matrix_world = MM; mw.matrix_world = MM.copy()
rig.animation_data_clear()
for r in (rig, rw): r["ground"] = 0.0
# walk: lateral sequence, short quick steps on stubby legs; tail wags fast, ears flop with each step, head bobs
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
S = math.sin; P = 2 * math.pi
def sheep_walk(g, f, t):
    g.rotate("tail", f, 18 * S(4 * P * t), "yaw")
    g.rotate("ear_L", f, 8 * S(2 * P * (t - 0.15)), "roll"); g.rotate("ear_R", f, -8 * S(2 * P * (t - 0.15)), "roll")
wns["SPEC"]["SH"] = (wns["LS"], 20, dict(amp=20, fold=(50, 45), roll=2.5, sway=2, neck=(3, 0.06), head=(4, 0.1), tail=(0, 0, 0.2), ears=0), sheep_walk)
walk = wns["run"](["SH"])
# idle: grazes (head down, chewing), looks up chewing, ear flick, then BAAs (head up, jaw open), settles
ins = {}; exec(open(W + r"\idles.py").read(), ins)
GRAZE = {"neck": {"pitch": -38}, "head": {"pitch": -22}, "body": {"pitch": -4}, "ear_L": {"roll": -10}, "ear_R": {"roll": 10}}
BAA = {"neck": {"pitch": 14}, "head": {"pitch": 18}, "jaw": {"pitch": -12}}
def chew(g, f, t):
    k = 0.0
    if 18 <= f <= 80 or 92 <= f <= 120: k = max(0.0, S(P * f / 7))
    g.rotate("jaw", f, -6 * k, "pitch"); g.rotate("jaw", f, 2 * S(P * f / 7) if k else 0, "yaw")
ins["H"]["SH"] = (220, [(0, {}), (16, GRAZE), (82, GRAZE), (92, {"head": {"yaw": 14}}), (120, {"head": {"yaw": 14}}),
                        (132, {}), (146, BAA), (170, BAA), (182, {}), (220, {})],
                  ins["both"](chew, ins["flicks"]([60, 128], "ear_L", "roll", 18), ins["flicks"]([104], "ear_R", "roll", -18),
                              ins["flicks"]([40, 150, 196], "tail", "yaw", 20, dur=6)))
idle = ins["run"](["SH"])
result = {"walk": walk, "idle": idle, "tally": rig.get("tally")}
