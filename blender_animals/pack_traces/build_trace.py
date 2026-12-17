# build_trace.py - faithful study trace of a pack quadruped: autotrace (hulls / own polygons), colours + projected
# paint (study only), rig (per-island rigid weights, knee pivot at ring centre, rigid split knees), walk + idle.
# headless: blender -b _packtrace_work.blend --python build_trace.py -- LM|PY
import bpy, sys, math, json, types
from mathutils import Vector
K = r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts"
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
OUT = r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces"
exec(open(K + r"\autotrace.py").read())          # brings petlib too
exec(open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\anim_audit\fixes\kneelib.py").read())
CODE = sys.argv[sys.argv.index("--") + 1]
S = math.sin; P2 = 2 * math.pi

if CODE == "LM":
    SRC, COLL, G, KNEE = "Animalllama1", "Llama_Trace", -2.72, -2.2
    FZ, BZ, LX = -0.645, 1.085, 0.53
    BONES = {
        "root": ((0, G, 0), (0, G + 1, 0), None),
        "body": ((0, -1.1, 1.5), (0, -1.1, -1.2), "root"),
        "neck": ((0, -0.9, -1.1), (0, 1.0, -1.2), "body"),
        "head": ((0, 1.0, -1.25), (0, 2.0, -1.25), "neck"),
        "jaw": ((0, 1.0, -1.85), (0, 1.0, -2.5), "head"),
        "ear_L": ((-0.25, 1.85, -1.28), (-0.8, 2.6, -1.28), "head"),
        "ear_R": ((0.25, 1.85, -1.28), (0.8, 2.6, -1.28), "head"),
        "tail": ((0, -0.7, 1.45), (0, -1.6, 2.4), "body"),
    }
    def owner(mn, mx):
        c = [(a + b) / 2 for a, b in zip(mn, mx)]; side = "L" if c[0] < 0 else "R"
        if mx[1] < -1.1 and abs(c[0]) > 0.25: return ("fleg_" if c[2] < 0 else "bleg_") + side
        if mn[1] > 1.7 and abs(c[0]) > 0.3 and mx[0] - mn[0] > 0.5: return "ear_" + side
        if mn[1] > 0.9 and mx[1] < 1.1 and c[2] < -1.8: return "jaw"
        if mn[1] > 0.85: return "head"
        if mx[1] > 1.0 and mn[1] < 0: return "neck"
        if mn[2] > 1.2: return "tail"
        return "body"
else:
    SRC, COLL, G, KNEE = "Animalpony1", "Pony_Trace", -2.66, -2.15
    FZ, BZ, LX = -1.075, 1.15, 0.76
    BONES = {
        "root": ((0, G, 0), (0, G + 1, 0), None),
        "body": ((0, -1.0, 1.5), (0, -1.0, -1.5), "root"),
        "neck": ((0, -0.7, -1.4), (0, 0.6, -2.4), "body"),
        "head": ((0, 0.6, -2.4), (0, 1.6, -2.4), "neck"),
        "ear_L": ((-0.6, 1.2, -2.07), (-0.6, 2.2, -2.07), "head"),
        "ear_R": ((0.6, 1.2, -2.07), (0.6, 2.2, -2.07), "head"),
        "tail": ((0, -0.6, 1.6), (0, -1.8, 2.6), "body"),
    }
    def owner(mn, mx):
        c = [(a + b) / 2 for a, b in zip(mn, mx)]; side = "L" if c[0] < 0 else "R"
        if mx[1] < -0.55 and abs(c[0]) > 0.3: return ("fleg_" if c[2] < 0 else "bleg_") + side
        if mn[1] > 1.0 and abs(c[0]) > 0.3: return "ear_" + side
        if mn[2] > 0.9 and abs(c[0]) < 0.3: return "tail"
        # neck block, mane (one island over neck AND head), head, muzzle, eyes: ONE rigid unit on the head bone
        if mx[2] < -0.05 and (mn[2] < -2.5 or mx[1] > 0.6) and abs(c[0]) < 0.6: return "head"
        return "body"
for s, x in (("L", -LX), ("R", LX)):
    BONES["fleg_" + s] = ((x, -1.2, FZ), (x, G, FZ), "body")
    BONES["bleg_" + s] = ((x, -1.2, BZ), (x, G, BZ), "body")

orig = bpy.data.objects[SRC]
coll = bpy.data.collections.get(COLL)
if coll:
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
# 1. trace
ob, comps = autotrace(orig, CODE + "_Traced", COLL, 4.5)
transfer_colours(ob, orig)
img = uv_and_paint(ob, CODE + "_Painted", size=512, painted="flat", rim=True)
project_texture(ob, orig, CODE + "_Painted", S=512, rim=False)   # their texture already carries its rims
img.filepath_raw = OUT + "\\" + CODE + "_Painted.png"; img.file_format = "PNG"; img.save(); img.pack()
err = measure(orig, ob)
# 2. rig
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
# 3. walk
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
if CODE == "LM":
    def sig(g, f, t):   # pace: the body rocks over the planted same-side pair, neck stays upright, ears swivel
        g.rotate("ear_L", f, 16 * S(P2 * t), "yaw"); g.rotate("ear_R", f, -16 * S(P2 * (t - 0.3)), "yaw")
        g.rotate("head", f, -3 * S(P2 * (t + 0.1)), "roll")              # head stays level against the body rock
        g.rotate("tail", f, -6, "pitch")
    wns["SPEC"]["LM"] = (wns["PACE"], 32, dict(amp=16, fold=(46, 40), roll=4, sway=2, pitch=0.5, neck=(2, 0.1), head=(2, 0.16), tail=(8, 3, 0.25), ears=0), sig)
else:
    def sig(g, f, t):   # bouncy: double nod with lag through the neck unit, tail S lags the hips, ears swivel
        g.rotate("ear_L", f, 12 * S(P2 * t), "yaw"); g.rotate("ear_R", f, -12 * S(P2 * (t - 0.35)), "yaw")
        g.rotate("body", f, 1.5 * S(2 * P2 * (t - 0.05)), "pitch")
    wns["SPEC"]["PY"] = (wns["LS"], 24, dict(amp=20, fold=(55, 48), stance=0.58, roll=2, sway=2.5, pitch=2.5, neck=(6, 0.12), head=(0, 0), tail=(14, 8, 0.3), ears=0), sig)
walk = wns["run"]([CODE])
# 4. idle
ins = {}; exec(open(W + r"\idles.py").read(), ins)
if CODE == "LM":
    # chews (jaw grinds), ears flick, ALERT (neck/head up tall, ears forward, hold), then SPIT (head pulls back, snaps forward, jaw open)
    ALERT = {"neck": {"pitch": 6}, "head": {"pitch": 10, "yaw": 12}, "ear_L": {"pitch": 14}, "ear_R": {"pitch": 14}}
    WIND = {"neck": {"pitch": 8}, "head": {"pitch": 16}, "jaw": {"pitch": 0}}
    SPIT = {"neck": {"pitch": -6}, "head": {"pitch": -6}, "jaw": {"pitch": -5}}
    def chew(g, f, t):
        if 8 <= f <= 64 or 168 <= f <= 200:
            g.rotate("jaw", f, -2.5 * max(0.0, S(P2 * f / 8)), "pitch"); g.rotate("jaw", f, 3 * S(P2 * f / 8), "yaw")
    ins["H"]["LM"] = (240, [(0, {}), (64, {}), (76, ALERT), (112, ALERT), (124, {}), (136, WIND), (146, WIND), (150, SPIT), (158, SPIT), (172, {}), (240, {})],
                      ins["both"](chew, ins["flicks"]([30, 190], "ear_L", "yaw", 22), ins["flicks"]([44], "ear_R", "yaw", -22), ins["flicks"]([100, 200], "tail", "yaw", 18, dur=8)))
else:
    # paws the ground twice with the front right hoof, stomps, tosses the head (mane follows the whole neck unit), tail swish
    PAW = {"fleg_R": {"pitch": 22}, "fshin_R": {"pitch": -55}}
    SCRAPE = {"fleg_R": {"pitch": -8}, "fshin_R": {"pitch": -12}}
    ins["H"]["PY"] = (180, [(0, {}), (12, PAW), (20, SCRAPE), (30, PAW), (38, SCRAPE), (46, {}), (64, {}),
                             (74, {"neck": {"pitch": -10}}), (82, {"neck": {"pitch": 14, "roll": 6}}), (90, {"neck": {"pitch": 4, "roll": -4}}), (100, {}),
                             (120, {"neck": {"yaw": 12}}), (150, {"neck": {"yaw": 12}}), (166, {}), (180, {})],
                      ins["both"](ins["flicks"]([60, 130, 166], "tail", "yaw", 26, dur=10), ins["flicks"]([84], "tail", "pitch", 12, dur=12),
                                  ins["flicks"]([20, 110], "ear_L", "yaw", 20), ins["flicks"]([70, 140], "ear_R", "yaw", -20)))
idle = ins["run"]([CODE])
res = dict(code=CODE, comps=len(comps), err=err, walk=walk, idle=idle, tally=rig.get("tally"), knees=knees, pivots=piv,
           verts=len(ob.data.vertices), orig_verts=len(orig.data.vertices))
json.dump(res, open(OUT + "\\" + CODE + "_build.json", "w"), indent=1, default=str)
bpy.ops.wm.save_mainfile()
print("RESULT", json.dumps(res, default=str))
