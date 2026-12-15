# headless generic installer: blender -b study.blend --python install_pet.py -- build.py PREFIX collection suffix_for_old
# parks the old PREFIX_Model/_Model_Walk/_Rig/_Rig_Walk in AG_old (renamed + suffix), builds the new model at the old model's
# matrix, paints, rigs (idle + walk copies at the old walk position), runs walks.run + idles.run for PREFIX, saves.
import bpy, sys, types
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]
src, P, cname, suf = a[0], a[1], a[2], a[3]
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
old = bpy.data.collections.get("AG_old")
Mi = bpy.data.objects[P + "_Model"].matrix_world.copy(); Mw = bpy.data.objects[P + "_Model_Walk"].matrix_world.copy()
for n in (P + "_Model", P + "_Model_Walk", P + "_Rig", P + "_Rig_Walk"):
    o = bpy.data.objects.get(n)
    if o:
        o.name = n + suf
        for c in list(o.users_collection): c.objects.unlink(o)
        old.objects.link(o)
ns = {}; exec(open(src).read(), ns)
coll = bpy.data.collections[cname]
ob = ns["build"](coll, Mi, P + "_Model")
img = ns["paint"](ob, P + "_Painted" + suf.replace("_old", "_new"))
img.filepath_raw = W + "\\" + P + "_Painted_new.png"; img.file_format = "PNG"; img.save(); img.pack()
B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in ns["BONES"].items()}
rig = ns["build_quadruped"](ob, P + "_Model", P + "_Rig", B, ns["owner"], ns["CUTS"])
rw = rig.copy(); rw.data = rig.data.copy(); rw.name = P + "_Rig_Walk"; coll.objects.link(rw); rw.animation_data_clear()
for pb in rw.pose.bones:
    for c in pb.constraints:
        if hasattr(c, "target") and c.target == rig: c.target = rw
mw = ob.copy(); mw.data = ob.data.copy(); mw.name = P + "_Model_Walk"; coll.objects.link(mw)
for m in mw.modifiers:
    if m.type == "ARMATURE": m.object = rw
rw.matrix_world = Mw; mw.matrix_world = Mw.copy()
rig.animation_data_clear()
for r in (rig, rw): r["ground"] = 0.0
wns = {}; exec(open(W + r"\walks.py").read(), wns)
m = types.ModuleType("walks_mod"); m.__dict__.update(wns); sys.modules["walks_mod"] = m
print("WALK", wns["run"]([P]))
ins = {}; exec(open(W + r"\idles.py").read(), ins)
print("IDLE", ins["run"]([P]))
print("TALLY", rig.get("tally"))
bpy.ops.wm.save_mainfile()
