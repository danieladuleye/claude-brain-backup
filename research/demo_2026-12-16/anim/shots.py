import bpy,sys
out=sys.argv[sys.argv.index('--')+1]
sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sc.render.resolution_x=240; sc.render.resolution_y=360
sc.display.shading.light='STUDIO'; sc.display.shading.color_type='OBJECT'
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=2.2; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co)
co.location=(6,0.0,0.85); co.rotation_euler=(1.5708,0,1.5708); sc.camera=co
for n,col in (('Foot',(.9,.3,.2,1)),):pass
for i,f in enumerate((1,4,7,10,13,16,19,22)):
    sc.frame_set(f); sc.render.filepath=f'{out}_{i}.png'; bpy.ops.render.render(write_still=True)
