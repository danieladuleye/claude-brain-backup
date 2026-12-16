import bpy, math, sys
from mathutils import Vector
P=sys.argv[sys.argv.index('--')+1]; sc=bpy.context.scene
try: sc.render.engine='BLENDER_EEVEE'
except Exception: sc.render.engine='BLENDER_EEVEE_NEXT'
sc.view_settings.view_transform='Standard'; sc.eevee.taa_render_samples=24
w=bpy.data.worlds.new('W'); w.use_nodes=True; sc.world=w; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.6,.66,.74,1); b.inputs[1].default_value=.6
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,4.5,-0.005)); g=bpy.context.object; gm=bpy.data.materials.new('G'); gm.use_nodes=True; gm.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.36,.38,.34,1); g.data.materials.append(gm)
s=bpy.data.lights.new('S','SUN'); s.energy=3; so=bpy.data.objects.new('S',s); sc.collection.objects.link(so); so.rotation_euler=(math.radians(50),math.radians(10),math.radians(-35))
f=bpy.data.lights.new('F','AREA'); f.energy=400; f.size=8; fo=bpy.data.objects.new('F',f); sc.collection.objects.link(fo); fo.location=(-6,-3,5); fo.rotation_euler=(math.radians(55),0,math.radians(-120))
cam=bpy.data.cameras.new('C'); cam.lens=45; co=bpy.data.objects.new('C',cam); sc.collection.objects.link(co); sc.camera=co
def shot(loc,tgt,name,rx=1200,ry=700):
    sc.render.resolution_x=rx; sc.render.resolution_y=ry; co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=P+'/'+name; bpy.ops.render.render(write_still=True)
shot((-8.5,-7,4.6),(0,4.5,.6),'lineup.png')
shot((-5.2,-4.6,2.4),(0,0,.7),'sedan_hero.png',960,640)
shot((0,-9,1.2),(0,4.5,.7),'side_lineup.png',1400,420)
print('RENDERED')
