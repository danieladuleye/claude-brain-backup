# tracelib.py - generic quadruped pack trace: autotrace + own flat paint + rig + walk + idle. Run inside the live bridge.
# usage: CFG = dict(...); exec(open(tracelib.py).read()); sets `result`.
import bpy, sys, math, json, types
from mathutils import Vector
K = r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts"
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
OUT = r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces"
exec(open(K + r"\autotrace.py").read())
exec(open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\anim_audit\fixes\kneelib.py").read())
S = math.sin; P2 = 2 * math.pi
c = CFG; CODE = c["code"]; G = c["G"]
BONES = dict(c["bones"]); BONES["root"] = ((0, G, 0), (0, G + 1, 0), None)
for s, x in (("L", -c["LX"]), ("R", c["LX"])):
    BONES["fleg_" + s] = ((x, c["hip"], c["FZ"]), (x, G, c["FZ"]), "body")
    BONES["bleg_" + s] = ((x, c["hip"], c["BZ"]), (x, G, c["BZ"]), "body")
owner = c["owner"]
orig = bpy.data.objects[c["src"]]; COLL = c["coll"]
coll = bpy.data.collections.get(COLL)
if coll:
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
ob, comps = autotrace(orig, CODE + "_Traced", COLL, 4.5)
transfer_colours(ob, orig)
img = uv_and_paint(ob, CODE + "_Painted", size=c.get("tex", 1024), painted="flat", rim=True)   # OWN flat-tone paint, no projected pixels
img.filepath_raw = OUT + "\\" + CODE + "_Painted.png"; img.file_format = "PNG"; img.save(); img.pack()
err = measure(orig, ob)
B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in BONES.items()}
rig = build_quadruped(ob, ob.name, CODE + "_Rig", B, owner, {"fleg": c["knee"], "bleg": c["knee"]})
knees = rigid_legs([ob.name])
piv = {lo: pivot_report(ob, rig, up, lo) for up, lo in PAIRS[:4]}
rw = rig.copy(); rw.data = rig.data.copy(); rw.name = CODE + "_Rig_Walk"; coll = bpy.data.collections[COLL]; coll.objects.link(rw); rw.animation_data_clear()
for pb in rw.pose.bones:
    for cc in pb.constraints:
        if hasattr(cc, "target") and cc.target == rig: cc.target = rw
mw = ob.copy(); mw.data = ob.data.copy(); mw.name = CODE + "_Traced_Walk"; coll.objects.link(mw)
for m in mw.modifiers:
    if m.type == "ARMATURE": m.object = rw
M = rw.matrix_world.copy(); M.translation.x += 4.5; rw.matrix_world = M; mw.matrix_world = M.copy()
rig.animation_data_clear()
for r in (rig, rw): r["ground"] = 0.0
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
gait = {"LS": wns["LS"], "PACE": wns["PACE"], "TROT": wns["TROT"]}[c["gait"]]
wns["SPEC"][CODE] = (gait, c["N"], c["walk"], c["sig"](S, P2))
walk = wns["run"]([CODE])
ins = {}; exec(open(W + r"\idles.py").read(), ins)
ins["H"][CODE] = (c["idle_n"], c["idle_keys"], c["idle_fx"](ins))
idle = ins["run"]([CODE])
result = dict(code=CODE, comps=len(comps), err=err, walk=walk, idle=idle, tally=rig.get("tally"), knees=knees, pivots=piv,
              verts=len(ob.data.vertices), orig_verts=len(orig.data.vertices))
json.dump(result, open(OUT + "\\" + CODE + "_build.json", "w"), indent=1, default=str)
