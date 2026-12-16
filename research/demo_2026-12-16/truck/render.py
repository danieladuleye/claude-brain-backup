import bpy, math, sys, os
from mathutils import Vector
P=os.path.dirname(os.path.abspath(sys.argv[0])) if False else sys.argv[sys.argv.index('--')+1]
sc=bpy.context.scene
for o in list(bpy.data.objects):
    if o.name.startswith(('REF','Ref')) or o.type=='EMPTY': pass
if 'REF' in bpy.data.collections:
    for o in list(bpy.data.collections['REF'].objects): bpy.data.objects.remove(o)
try: sc.render.engine='BLENDER_EEVEE'
except Exception: sc.render.engine='BLENDER_EEVEE_NEXT'
sc.render.resolution_x=960; sc.render.resolution_y=640; sc.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('W'); w.use_nodes=True; sc.world=w; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.55,.62,.72,1); bg.inputs[1].default_value=.6
bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,-0.002)); g=bpy.context.object; gm=bpy.data.materials.new('G'); gm.use_nodes=True; gm.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.32,.34,.3,1); gm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.95; g.data.materials.append(gm)
sun=bpy.data.lights.new('S','SUN'); sun.energy=3; so=bpy.data.objects.new('S',sun); sc.collection.objects.link(so); so.rotation_euler=(math.radians(50),math.radians(10),math.radians(-35))
fill=bpy.data.lights.new('F','AREA'); fill.energy=300; fill.size=6; fo=bpy.data.objects.new('F',fill); sc.collection.objects.link(fo); fo.location=(-4,4,3); fo.rotation_euler=(math.radians(60),0,math.radians(-140))
cam=bpy.data.cameras.new('C'); cam.lens=50; co=bpy.data.objects.new('C',cam); sc.collection.objects.link(co); sc.camera=co
tgt=Vector((0,0,0.6))
def aim(ang,dist=5.0,h=1.5):
    co.location=(math.cos(ang)*dist,math.sin(ang)*dist,h); d=tgt-co.location; co.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
sc.eevee.taa_render_samples=24
aim(math.radians(-125)); sc.render.filepath=P+'/truck_hero.png'; bpy.ops.render.render(write_still=True)
aim(math.radians(-45)); sc.render.filepath=P+'/truck_hero2.png'; bpy.ops.render.render(write_still=True)
sc.render.resolution_x=480; sc.render.resolution_y=320; sc.eevee.taa_render_samples=8
for i in range(36):
    aim(math.radians(-125+i*10)); sc.render.filepath=P+f'/tt_{i:02d}.png'; bpy.ops.render.render(write_still=True)
print('RENDERED')
