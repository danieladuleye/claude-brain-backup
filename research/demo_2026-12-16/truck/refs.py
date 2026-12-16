import bpy, sys, os, math, json
from mathutils import Vector
P=os.path.dirname(os.path.abspath(__file__)); GLB=sys.argv[sys.argv.index('--')+1]; FLIP=int(sys.argv[sys.argv.index('--')+2]) if len(sys.argv)>sys.argv.index('--')+2 else 0
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=GLB)
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
def bbox():
    pts=[o.matrix_world@Vector(c) for o in objs for c in o.bound_box]
    return Vector((min(p.x for p in pts),min(p.y for p in pts),min(p.z for p in pts))),Vector((max(p.x for p in pts),max(p.y for p in pts),max(p.z for p in pts)))
lo,hi=bbox(); d=hi-lo; print('RAWDIMS',[round(v,3) for v in d])
# parent all under an empty to transform
root=bpy.data.objects.new('R',None); bpy.context.scene.collection.objects.link(root)
for o in objs:
    if o.parent is None: o.parent=root
bpy.context.view_layer.update()
if d.y>d.x: root.rotation_euler.z=math.pi/2
if FLIP: root.rotation_euler.z+=math.pi
bpy.context.view_layer.update(); lo,hi=bbox(); c=(lo+hi)/2
root.location=Vector((-c.x,-c.y,-lo.z)); bpy.context.view_layer.update(); lo,hi=bbox(); d=hi-lo
print('DIMS',[round(v,3) for v in d]); json.dump({'L':d.x,'W':d.y,'H':d.z},open(P+'/refdims.json','w'))
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=1200
sc.display.shading.light='FLAT'; sc.display.shading.color_type='SINGLE'; sc.display.shading.single_color=(1,1,1); sc.view_settings.view_transform='Standard'
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
cam.ortho_scale=max(d.x,d.y,d.z)*1.15; cz=d.z/2
views={'side':((0,-20,cz),(math.pi/2,0,0)),'front':((-20,0,cz),(math.pi/2,0,-math.pi/2)),'back':((20,0,cz),(math.pi/2,0,math.pi/2)),'top':((0,0,20),(0,0,math.pi/2*0))}
for n,(loc,rot) in views.items():
    co.location=loc; co.rotation_euler=rot; sc.render.filepath=P+f'/ref_{n}.png'; bpy.ops.render.render(write_still=True)
# colour preview
sc.display.shading.color_type='MATERIAL'; sc.display.shading.light='STUDIO'; sc.render.film_transparent=False
co.type if False else None
cam.type='PERSP'; cam.lens=45; co.location=(d.x*1.1,-d.x*1.3,d.z*1.1); 
co.rotation_euler=(math.radians(68),0,math.radians(40)); sc.render.filepath=P+'/ref_persp.png'; bpy.ops.render.render(write_still=True)
