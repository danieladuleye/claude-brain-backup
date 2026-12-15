import bpy, os, math, importlib.util
from mathutils import Vector

base = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\car_curriculum\05_fbgJKel2i0E"
out_dir = os.path.join(base, "renders")
spec = importlib.util.spec_from_file_location("hood", os.path.join(base, "05_enpix_mustang_hood.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

for st in (1, 2, 3):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE_NEXT'
    sc.render.resolution_x = 960
    sc.render.resolution_y = 540
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    bg = nt.nodes.new('ShaderNodeBackground'); env = nt.nodes.new('ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(r"D:\Assets\04 Asset Library\CC0_HDRIs\studio_small_08_2k.hdr")
    o = nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(env.outputs['Color'], bg.inputs['Color']); nt.links.new(bg.outputs['Background'], o.inputs['Surface'])
    col = bpy.data.collections.new("C"); sc.collection.children.link(col)
    mod.build_hood(col, stage=st)
    cam_d = bpy.data.cameras.new("Cam"); cam = bpy.data.objects.new("Cam", cam_d)
    sc.collection.objects.link(cam); sc.camera = cam
    def snap(name, loc, tgt=(0, 0.65, 0.78), lens=40):
        cam_d.lens = lens
        cam.location = Vector(loc)
        cam.rotation_euler = (Vector(tgt) - cam.location).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(out_dir, name)
        bpy.ops.render.render(write_still=True)
    snap(f"s{st}_persp.png", (2.6, -2.2, 2.0), lens=38)
    snap(f"s{st}_top.png", (0, 0.65, 3.2), tgt=(0, 0.65, 0.8), lens=35)

