# blender -b brainrot_study.blend --python try_build.py -- build_script.py ObjName out_tmp.blend paint(0/1)
# builds the pet next to nothing (world origin far away from the rows), paints it, saves a TEMP copy for close-up renders.
import bpy, sys
a = sys.argv[sys.argv.index("--") + 1:]
ns = {}
exec(open(a[0]).read(), ns)
coll = bpy.data.collections.get("_try") or bpy.data.collections.new("_try")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
M = bpy.data.objects[a[4] if len(a) > 4 else "WF_OriginalRef"].matrix_world.copy(); M.translation = (-40, 0, -ns["G"])
ob = ns["build"](coll, M, a[1])
if a[3] == "1":
    img = (ns["paint"] if "paint" in ns else ns["uv_and_paint"])(ob, a[1] + "_Painted"); img.pack()
print("BUILT", len(ob.data.vertices), len(ob.data.polygons), [round(x, 2) for x in ob.dimensions])
bpy.ops.wm.save_as_mainfile(filepath=a[2], copy=True)
