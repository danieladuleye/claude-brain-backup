# live: build the sheep into brainrot_study.blend (collection Custom_Sheep), frame it in the viewport
import bpy
D = r"C:\Users\Eriol\claude-brain-backup\blender_animals\sheep"
ns = {}; exec(open(D + r"\sheep_build.py").read(), ns)
coll = bpy.data.collections.get("Custom_Sheep") or bpy.data.collections.new("Custom_Sheep")
if coll.name not in bpy.context.scene.collection.children: bpy.context.scene.collection.children.link(coll)
for o in list(coll.objects):
    if o.name.startswith("SH_Model"): bpy.data.objects.remove(o, do_unlink=True)
M = bpy.data.objects["Animalgoat1"].matrix_world.copy(); M.translation = (7, 552, -ns["G"])
ob = ns["build"](coll, M, "SH_Model")
img = ns["paint"](ob, "SH_Painted"); img.filepath_raw = D + r"\SH_Painted.png"; img.file_format = "PNG"; img.save(); img.pack()
# frame it for Daniel
for o in bpy.context.selected_objects: o.select_set(False)
ob.select_set(True); bpy.context.view_layer.objects.active = ob
win = bpy.context.window_manager.windows[0]
for area in win.screen.areas:
    if area.type == 'VIEW_3D':
        reg = next(r for r in area.regions if r.type == 'WINDOW')
        area.spaces[0].shading.type = 'MATERIAL'
        with bpy.context.temp_override(window=win, area=area, region=reg): bpy.ops.view3d.view_selected()
result = {'faces': len(ob.data.polygons), 'dims': [round(d, 2) for d in ob.dimensions]}
