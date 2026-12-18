# live bridge: build the custom TIGER (v2, on the lion's construction) into brainrot_study.blend, in the Custom Animals block.
# STAGE = "model" (build + paint only) or "all" (+ rig, walk, idle).
import bpy, math
from mathutils import Vector
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
STAGE = globals().get("STAGE", "all")
POS = (136.0, -45.0); WALK_DX = 10.0          # under the Custom Animals block (see live/reorg_scene.py layout)
ns = {}; exec(open(W + r"\tiger_build.py").read(), ns)
coll = bpy.data.collections.get("Custom_Tiger")
if coll is None:
    coll = bpy.data.collections.new("Custom_Tiger")
    par = bpy.data.collections.get("02_Custom_Animals") or bpy.context.scene.collection
    par.children.link(coll)
for n in ("TG_Model", "TG_Model_Walk", "TG_Rig", "TG_Rig_Walk"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
M = bpy.data.objects["LN_Traced"].matrix_world.copy(); M.translation = (POS[0], POS[1], -ns["G"])
ob = ns["build"](coll, M, "TG_Model")
img = ns["paint"](ob, "TG_Painted"); img.filepath_raw = W + r"\TG_Painted.png"; img.file_format = "PNG"; img.save(); img.pack()
lab = bpy.data.collections.get("00_Labels")
if lab and not bpy.data.objects.get("LBL_Tiger"):
    cu = bpy.data.curves.new("LBL_Tiger", "FONT"); cu.body = "Tiger"; cu.size = 1.2
    m = bpy.data.materials.get("LBL_White")
    if m: cu.materials.append(m)
    t = bpy.data.objects.new("LBL_Tiger", cu); lab.objects.link(t); t.location = (POS[0] - 2, POS[1] + 7.5, 0); t.hide_select = True
out = dict(verts=len(ob.data.vertices), faces=len(ob.data.polygons))
if STAGE == "all":
    B = {k: (Vector(h), Vector(t), p) for k, (h, t, p) in ns["BONES"].items()}
    rig = ns["build_quadruped"](ob, "TG_Model", "TG_Rig", B, ns["owner"], ns["CUTS"])
    ns["clean"](ob)
    rw = rig.copy(); rw.data = rig.data.copy(); rw.name = "TG_Rig_Walk"; coll.objects.link(rw); rw.animation_data_clear()
    for pb in rw.pose.bones:
        for c in pb.constraints:
            if hasattr(c, "target") and c.target == rig: c.target = rw
    mw = ob.copy(); mw.data = ob.data.copy(); mw.name = "TG_Model_Walk"; coll.objects.link(mw)
    for m in mw.modifiers:
        if m.type == "ARMATURE": m.object = rw
    MM = rw.matrix_world.copy(); MM.translation.x += WALK_DX; rw.matrix_world = MM; mw.matrix_world = MM.copy()
    rig.animation_data_clear()
    for r in (rig, rw): r["ground"] = 0.0
    exec(open(W + r"\tiger_anim.py").read())
    out.update(tally=rig.get("tally"), walk=WALK_ERR, idle=IDLE_ERR, walk_level=WALK_LEVEL, idle_level=IDLE_LEVEL)
result = out
