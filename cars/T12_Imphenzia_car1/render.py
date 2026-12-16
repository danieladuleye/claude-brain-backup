import bpy, math, sys, os
from mathutils import Vector
P = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else os.getcwd()
P = sys.argv[sys.argv.index('--') + 1]
sc = bpy.context.scene
for o in list(sc.objects):
    if o.name.startswith('REF_'): bpy.data.objects.remove(o)
sc.render.engine = 'CYCLES'; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
sc.render.resolution_x, sc.render.resolution_y = 1400, 900
w = bpy.data.worlds.new('w'); w.use_nodes = True; sc.world = w
bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (0.20, 0.21, 0.24, 1); bg.inputs[1].default_value = 1.0
sc.view_settings.view_transform = 'Standard'

# floor
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -0.001)); fl = bpy.context.object
m = bpy.data.materials.new('floor'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.12, 0.12, 0.14, 1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1.0
try: m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.0
except Exception: pass
fl.data.materials.append(m)
def light(name, kind, loc, rot, e):
    d = bpy.data.lights.new(name, kind); d.energy = e; o = bpy.data.objects.new(name, d); o.location = loc; o.rotation_euler = rot; sc.collection.objects.link(o); return o
l = light('sun', 'SUN', (0, 0, 8), (math.radians(50), math.radians(10), math.radians(-35)), 3.2); l.data.angle = math.radians(25)
light('fill', 'SUN', (0, 0, 8), (math.radians(60), 0, math.radians(150)), 1.1)
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co
def shot(name, loc, target, ortho=None, lens=50):
    co.location = loc
    co.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if ortho: cam.type = 'ORTHO'; cam.ortho_scale = ortho
    else: cam.type = 'PERSP'; cam.lens = lens
    sc.render.filepath = os.path.join(P, name); bpy.ops.render.render(write_still=True)
shot('hero_34.png', (-6.2, -7.0, 3.6), (0, 0, 0.95), lens=48)
shot('hero_rear34.png', (6.0, 6.8, 3.2), (0, 0, 0.95), lens=48)
sc.render.resolution_x, sc.render.resolution_y = 1400, 700
shot('side.png', (0, -20, 1.08), (0, 0, 1.08), ortho=5.0)
sc.render.resolution_x, sc.render.resolution_y = 900, 900
shot('front.png', (-20, 0, 1.08), (0, 0, 1.08), ortho=3.4)
shot('top.png', (0, 0, 20), (0, 0, 0), ortho=4.6)
