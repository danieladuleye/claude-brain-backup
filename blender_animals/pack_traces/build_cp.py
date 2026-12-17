# build_cp.py - faithful study trace of the pack CAPYBARA (low waddler): same pipeline as build_trace.py LM/PY.
# run in the live bridge: exec(open(this).read()); sets `result`.
import bpy, sys, math, json, types
from mathutils import Vector
K = r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts"
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
OUT = r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces"
exec(open(K + r"\autotrace.py").read())
exec(open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\anim_audit\fixes\kneelib.py").read())
CODE = "CP"; S = math.sin; P2 = 2 * math.pi
SRC, COLL, G, KNEE = "Animalcapybara1", "Capybara_Traced_Study", -1.78, -1.35
FZ, BZ, LX = -0.45, 1.465, 0.655
BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.4, 1.95), (0, -0.4, -0.3), "root"),
    "head": ((0, 0.2, 0.2), (0, 0.6, -1.2), "body"),
    "ear_L": ((-0.7, 1.2, 0.07), (-0.7, 1.78, 0.07), "head"),
    "ear_R": ((0.7, 1.2, 0.07), (0.7, 1.78, 0.07), "head"),
}
def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; side = "L" if c[0] < 0 else "R"
    if mx[1] < -0.05 and mn[1] < -1.3 and abs(c[0]) > 0.3: return ("fleg_" if c[2] < 0.5 else "bleg_") + side
    if mn[1] > 1.1 and abs(c[0]) > 0.3: return "ear_" + side
    if c[1] > 0.1 and mx[2] < 0.4: return "head"
    return "body"
for s, x in (("L", -LX), ("R", LX)):
    BONES["fleg_" + s] = ((x, -0.8, FZ), (x, G, FZ), "body")
    BONES["bleg_" + s] = ((x, -0.8, BZ), (x, G, BZ), "body")
orig = bpy.data.objects[SRC]
coll = bpy.data.collections.get(COLL)
if coll:
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
ob, comps = autotrace(orig, CODE + "_Traced", COLL, 4.5)
transfer_colours(ob, orig)
img = uv_and_paint(ob, CODE + "_Painted", size=512, painted="flat", rim=True)
project_texture(ob, orig, CODE + "_Painted", S=512, rim=False)
img.filepath_raw = OUT + "\\" + CODE + "_Painted.png"; img.file_format = "PNG"; img.save(); img.pack()
err = measure(orig, ob)
B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in BONES.items()}
rig = build_quadruped(ob, ob.name, CODE + "_Rig", B, owner, {"fleg": KNEE, "bleg": KNEE})
knees = rigid_legs([ob.name])
piv = {lo: pivot_report(ob, rig, up, lo) for up, lo in PAIRS[:4]}
rw = rig.copy(); rw.data = rig.data.copy(); rw.name = CODE + "_Rig_Walk"; coll = bpy.data.collections[COLL]; coll.objects.link(rw); rw.animation_data_clear()
for pb in rw.pose.bones:
    for c in pb.constraints:
        if hasattr(c, "target") and c.target == rig: c.target = rw
mw = ob.copy(); mw.data = ob.data.copy(); mw.name = CODE + "_Traced_Walk"; coll.objects.link(mw)
for m in mw.modifiers:
    if m.type == "ARMATURE": m.object = rw
M = rw.matrix_world.copy(); M.translation.x += 4.5; rw.matrix_world = M; mw.matrix_world = M.copy()
rig.animation_data_clear()
for r in (rig, rw): r["ground"] = 0.0
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
def sig(g, f, t):   # slow waddle: body rolls over each planted side, head steady, ears twitch
    g.rotate("ear_L", f, 8 * S(P2 * t), "yaw"); g.rotate("ear_R", f, -8 * S(P2 * (t - 0.3)), "yaw")
    g.rotate("head", f, -2 * S(P2 * (t + 0.1)), "roll")
wns["SPEC"]["CP"] = (wns["LS"], 36, dict(amp=18, fold=(26, 22), stance=0.62, roll=3, sway=2, pitch=0.8, neck=(0, 0), head=(2, 0.1), tail=(0, 0, 0), ears=0), sig)
walk = wns["run"]([CODE])
ins = {}; exec(open(W + r"\idles.py").read(), ins)
SNIFF = {"head": {"pitch": 10, "yaw": 8}}; LOOK = {"head": {"yaw": -14, "pitch": 3}}; DOWN = {"head": {"pitch": -12}}
ins["H"]["CP"] = (210, [(0, {}), (30, SNIFF), (46, SNIFF), (60, {}), (90, LOOK), (120, LOOK), (136, {}), (156, DOWN), (172, DOWN), (190, {}), (210, {})],
                  ins["both"](ins["flicks"]([20, 100, 170], "ear_L", "yaw", 22), ins["flicks"]([60, 140], "ear_R", "yaw", -22)))
idle = ins["run"]([CODE])
result = dict(code=CODE, comps=len(comps), err=err, walk=walk, idle=idle, tally=rig.get("tally"), knees=knees, pivots=piv,
              verts=len(ob.data.vertices), orig_verts=len(orig.data.vertices))
json.dump(result, open(OUT + "\\" + CODE + "_build.json", "w"), indent=1, default=str)
