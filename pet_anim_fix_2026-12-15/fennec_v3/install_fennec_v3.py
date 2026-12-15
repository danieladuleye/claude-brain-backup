# headless: swap fennec v3 into brainrot_study.blend (v2 parked hidden in AG_old), rig idle + walk, animate, save.
import bpy, sys, types
from mathutils import Vector
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
old = bpy.data.collections.get("AG_old")
for n in ("FF_Model", "FF_Model_Walk", "FF_Rig", "FF_Rig_Walk"):
    o = bpy.data.objects.get(n)
    if o:
        o.name = n + "_v2_old"
        for c in list(o.users_collection): c.objects.unlink(o)
        old.objects.link(o)
ns = {}; exec(open(W + r"\fennec_v3_build.py").read(), ns)
coll = bpy.data.collections["Custom_FennecFox"]
M = bpy.data.objects["WF_Traced"].matrix_world.copy(); M.translation = (7, 504, -ns["G"])
ob = ns["build"](coll, M, "FF_Model")
img = ns["uv_and_paint"](ob, "FF_Painted_v3"); img.filepath_raw = W + r"\FF_Painted_v3.png"; img.file_format = "PNG"; img.save(); img.pack()
B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in ns["BONES"].items()}
rig = ns["build_quadruped"](ob, "FF_Model", "FF_Rig", B, ns["owner"], {"fleg": -1.25, "bleg": -1.3})
rw = rig.copy(); rw.data = rig.data.copy(); rw.name = "FF_Rig_Walk"; coll.objects.link(rw); rw.animation_data_clear()
for pb in rw.pose.bones:
    for c in pb.constraints:
        if hasattr(c, "target") and c.target == rig: c.target = rw
mw = ob.copy(); mw.data = ob.data.copy(); mw.name = "FF_Model_Walk"; coll.objects.link(mw)
for m in mw.modifiers:
    if m.type == "ARMATURE": m.object = rw
MM = rw.matrix_world.copy(); MM.translation.x = 12.5; rw.matrix_world = MM; mw.matrix_world = MM.copy()
rig.animation_data_clear()
for r in (rig, rw): r["ground"] = 0.0
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
print("WALK", wns["run"](["FF"]))
ins = {}; exec(open(W + r"\idles.py").read(), ins)
print("IDLE", ins["run"](["FF"]))
print("TALLY", rig.get("tally"))
bpy.ops.wm.save_mainfile()
