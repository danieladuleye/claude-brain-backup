# Render any OBJ (reference or rebuild) from the same 5 cameras plus a wireframe,
# so the reference and my rebuild can be compared view for view.
# blender --background --factory-startup --python ref_views.py -- in.obj out_dir tag [frame_size]
import bpy, sys, os, math, bmesh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import roblox_mtl
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
src, out, tag = argv[0], argv[1], argv[2]
size = float(argv[3]) if len(argv) > 3 else 0.0
os.makedirs(out, exist_ok=True)

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
if src.endswith(".blend"):
    with bpy.data.libraries.load(src) as (a, b):
        b.objects = [n for n in a.objects]
    for o in b.objects:
        if o and o.type == 'MESH':
            bpy.context.scene.collection.objects.link(o)
else:
    bpy.ops.wm.obj_import(filepath=src)
obs = [o for o in bpy.context.scene.objects if o.type == 'MESH']

# centre on the ground at the origin (Roblox Y-up already converted to Z-up by the importer)
dg = bpy.context.evaluated_depsgraph_get()
pts = [o.matrix_world @ v.co for o in obs for v in o.data.vertices]
mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
shift = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))
for o in obs:
    o.location -= shift
dims = mx - mn
frame = size or max(dims) * 1.25

sc = bpy.context.scene
# EEVEE, so the Studio-style colour x texture tint shows (Workbench would show the raw texture)
roblox_mtl.fix_materials()
sc.render.engine = 'BLENDER_EEVEE'
sc.eevee.taa_render_samples = 16
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", 'SUN'))
sun.data.energy = 3.0; sun.rotation_euler = (math.radians(50), 0, math.radians(35))
sc.collection.objects.link(sun)
sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x = sc.render.resolution_y = 640
sc.render.film_transparent = False
sc.world = bpy.data.worlds.new("w") if not sc.world else sc.world
sc.world.use_nodes = True
bg = sc.world.node_tree.nodes.get("Background")
bg.inputs[0].default_value = (0.45, 0.47, 0.5, 1); bg.inputs[1].default_value = 0.9
for img in bpy.data.images:
    img.reload()
for m in bpy.data.materials:            # match Studio's filtering
    if m.node_tree:
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE':
                n.interpolation = 'Linear'   # Roblox filters bilinearly

cam_d = bpy.data.cameras.new("c")
cam_d.type = 'ORTHO'
cam_d.ortho_scale = frame
cam = bpy.data.objects.new("c", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam
cz = dims.z / 2
views = {
    "front": ((0, -50, cz), (0, 0, cz)),
    "side": ((50, 0, cz), (0, 0, cz)),
    "back": ((0, 50, cz), (0, 0, cz)),
    "top": ((0, 0, 50), (0, 0, 0)),
    "persp": ((30, -30, 30 + cz), (0, 0, cz)),
}


def aim(loc, tgt):
    cam.location = loc
    d = Vector(tgt) - Vector(loc)
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if loc[2] == 50:
        cam.rotation_euler = (0, 0, 0)


for name, (loc, tgt) in views.items():
    aim(loc, tgt)
    sc.render.filepath = os.path.join(out, f"{tag}_{name}.png")
    bpy.ops.render.render(write_still=True)

# wireframe on the 3/4 view: flat grey + wire overlay via a wireframe modifier copy
sc.render.engine = 'BLENDER_WORKBENCH'
sc.display.shading.light = 'STUDIO'
sc.display.shading.color_type = 'SINGLE'
sc.display.shading.single_color = (0.6, 0.6, 0.62)
for o in obs:
    w = o.copy(); w.data = o.data.copy(); sc.collection.objects.link(w)
    mod = w.modifiers.new("w", 'WIREFRAME'); mod.thickness = frame * 0.004; mod.use_replace = True
    w.color = (0, 0, 0, 1)
sc.display.shading.color_type = 'OBJECT'
for o in obs:
    o.color = (0.62, 0.62, 0.64, 1)
aim(*views["persp"])
sc.render.filepath = os.path.join(out, f"{tag}_wire.png")
bpy.ops.render.render(write_still=True)

# numbers for the notes
me = obs[0].data
print("REPORT", tag, "dims", [round(d, 3) for d in dims], "faces", sum(len(o.data.polygons) for o in obs),
      "verts", sum(len(o.data.vertices) for o in obs), "frame", round(frame, 3))
