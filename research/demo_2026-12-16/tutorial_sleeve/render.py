import bpy, math, sys
from mathutils import Vector
P=sys.argv[sys.argv.index('--')+1]; sc=bpy.context.scene
try: sc.render.engine='BLENDER_EEVEE'
except Exception: sc.render.engine='BLENDER_EEVEE_NEXT'
sc.view_settings.view_transform='Standard'; sc.eevee.taa_render_samples=32
w=bpy.data.worlds.new('W'); w.use_nodes=True; sc.world=w; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.22,.23,.25,1); b.inputs[1].default_value=.55
s=bpy.data.lights.new('S','SUN'); s.energy=2.0; so=bpy.data.objects.new('S',s); sc.collection.objects.link(so); so.rotation_euler=(math.radians(55),math.radians(15),math.radians(-30))
f=bpy.data.lights.new('F','AREA'); f.energy=250; f.size=10; fo=bpy.data.objects.new('F',f); sc.collection.objects.link(fo); fo.location=(-6,-8,3); fo.rotation_euler=(math.radians(80),0,math.radians(-35))
cam=bpy.data.cameras.new('C'); co=bpy.data.objects.new('C',cam); sc.collection.objects.link(co); sc.camera=co
def shot(loc,tgt,name,rx,ry,lens=60):
    cam.lens=lens; sc.render.resolution_x=rx; sc.render.resolution_y=ry; co.location=loc; co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=P+'/'+name; bpy.ops.render.render(write_still=True)
def vis(names,show):
    for o in bpy.data.objects:
        if o.type=='MESH': o.hide_render = not (o.name in names) if show else False
stages=[o.name for o in bpy.data.objects if o.name.startswith('Arm_S')]
body=['Torso','Head','LegL','LegR','ArmR','ArmL']
vis(stages,True); shot((5.7,-30,-1.0),(5.7,0,-1.0),'steps_strip.png',2100,560,70)
vis(body,True)
shot((4.5,-10,3.4),(0,0,2.6),'hero_34.png',1000,1000,55)
shot((0,-9,3.1),(0,0,3.0),'hero_front.png',1000,1000,60)
shot((3.9,-3.6,3.0),(1.57,0,3.2),'closeup_sleeve.png',1000,800,55)
vis([],False)
print('RENDERED')
