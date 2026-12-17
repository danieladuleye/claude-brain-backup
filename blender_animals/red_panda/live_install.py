# live: build + paint + rig RP2 into Custom_RedPanda (x=7,y=560); walk copy at x=12.5. never touches Custom_Sheep / RedPanda.
import bpy, sys, types, math
from mathutils import Vector
D = r"C:\Users\Eriol\claude-brain-backup\blender_animals\red_panda"; W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
ns = {}; exec(open(D + r"\rp_build.py").read(), ns); G = ns["G"]
coll = bpy.data.collections.get("Custom_RedPanda") or bpy.data.collections.new("Custom_RedPanda")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
for n in ("RP2_Rig", "RP2_Rig_Walk", "RP2_Model_Walk", "RP2_Model"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
M = bpy.data.objects["Animalcat1"].matrix_world.copy(); M.translation = (7, 560, -G)
ob = ns["build"](coll, M, "RP2_Model")
img = ns["paint"](ob, "RP2_Painted"); img.filepath_raw = D + r"\RP2_Painted.png"; img.file_format = "PNG"; img.save(); img.pack()
B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in ns["BONES"].items()}
rig = ns["build_quadruped"](ob, "RP2_Model", "RP2_Rig", B, ns["owner"], ns["CUTS"]); ns["rigid_knees"](ob)
rw = rig.copy(); rw.data = rig.data.copy(); rw.name = "RP2_Rig_Walk"; coll.objects.link(rw); rw.animation_data_clear()
for pb in rw.pose.bones:
    for c in pb.constraints:
        if hasattr(c, "target") and c.target == rig: c.target = rw
mw = ob.copy(); mw.data = ob.data.copy(); mw.name = "RP2_Model_Walk"; coll.objects.link(mw)
for m in mw.modifiers:
    if m.type == "ARMATURE": m.object = rw
MM = rw.matrix_world.copy(); MM.translation.x = 12.5; rw.matrix_world = MM; mw.matrix_world = MM.copy()
rig.animation_data_clear()
for r in (rig, rw): r["ground"] = 0.0
S = math.sin; P = 2 * math.pi
TB = ["tail_%d" % i for i in range(1, 7)]
# ---- walk: quick fk trot; tail an S-wave travelling to the tip, ears swivel, head steady
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
def rp_walk(g, f, t):
    for i, b in enumerate(TB):
        g.rotate(b, f, (5 + 1.4 * i) * S(P * (t - 0.09 * i)), "yaw")
        g.rotate(b, f, 2.5 * S(2 * P * (t - 0.07 * i)), "pitch")
    g.rotate("ear_L", f, 7 * S(P * t), "yaw"); g.rotate("ear_R", f, -7 * S(P * (t - 0.3)), "yaw")
wns["SPEC"]["RP2"] = (wns["TROT"], 18, dict(amp=21, fold=(58, 48), stance=0.56, roll=1.5, sway=2, neck=(3, 0.06), head=(2, 0.1), tail=(0, 0, 0.2), ears=0), rp_walk)
walk = wns["run"](["RP2"])
# ---- idle: look around -> threat pose up on hind legs, forelegs spread, tiny hiss -> drop -> washes face with right paw -> tail curl
ins = {}; exec(open(W + r"\idles.py").read(), ins)
LOOK = {"head": {"yaw": 26, "pitch": 4}, "neck": {"yaw": 8}}
REAR = {"body": {"pitch": 58}, "bleg_L": {"pitch": -58}, "bleg_R": {"pitch": -58}, "neck": {"pitch": -26}, "head": {"pitch": -24},
        "fleg_L": {"pitch": 35, "roll": 48}, "fleg_R": {"pitch": 35, "roll": -48}, "fshin_L": {"pitch": 25}, "fshin_R": {"pitch": 25},
        "tail_1": {"pitch": -38}, "tail_2": {"pitch": -12}, "ear_L": {"roll": -10}, "ear_R": {"roll": 10}, "jaw": {"pitch": -7}}
WASH = {"body": {"pitch": 10}, "bleg_L": {"pitch": -10}, "bleg_R": {"pitch": -10}, "neck": {"pitch": -8}, "head": {"pitch": -14, "yaw": -12, "roll": -8},
        "fleg_R": {"pitch": 82, "roll": 12}, "fshin_R": {"pitch": 70}}
def extra(g, f, t):
    if 158 <= f <= 196:                                     # rubbing strokes over the face
        k = S(P * (f - 158) / 9); g.rotate("fleg_R", f, 9 * k, "pitch"); g.rotate("head", f, 4 * k, "roll")
    env = max(0.0, S(math.pi * (f - 196) / 44)) if 196 <= f <= 240 else 0.0   # slow tail curl round to the side
    for i, b in enumerate(TB): g.rotate(b, f, env * (6 + 3 * i), "yaw")
    for i, b in enumerate(TB): g.rotate(b, f, 3 * S(P * (t * 2 - 0.06 * i)), "yaw")   # tail never fully still
ins["H"]["RP2"] = (240, [(0, {}), (18, LOOK), (42, LOOK), (56, {}), (78, REAR), (118, REAR), (138, {}), (152, WASH), (198, WASH), (212, {}), (240, {})],
                   ins["both"](extra, ins["flicks"]([30, 205], "ear_L", "yaw", 16), ins["flicks"]([60, 222], "ear_R", "yaw", -16)))
idle = ins["run"](["RP2"])
result = {"walk": walk, "idle": idle, "tally": rig.get("tally"), "faces": len(ob.data.polygons)}
