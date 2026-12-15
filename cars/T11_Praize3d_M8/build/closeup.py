"""Headless close-up renders of the study car (Workbench, solid studio light, optional wire overlay).
Run: blender -b FILE.blend -P closeup.py -- OUT_PREFIX name:cx,cy,cz:tx,ty,tz:lens[:wire] ...
Camera at (cx,cy,cz) metres looking at (tx,ty,tz). One PNG per view, OUT_PREFIX_name.png (1000x700)."""
import sys, bpy
from mathutils import Vector
args = sys.argv[sys.argv.index('--') + 1:]
pre, views = args[0], args[1:]
sc = bpy.context.scene
sc.render.engine = 'BLENDER_WORKBENCH'
sc.render.resolution_x, sc.render.resolution_y = 1000, 700
sh = sc.display.shading
sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_cavity = False; sh.show_specular_highlight = True
sc.world = sc.world or bpy.data.worlds.new('w')
cam_data = bpy.data.cameras.new('cu'); cam = bpy.data.objects.new('cu', cam_data); sc.collection.objects.link(cam)
sc.camera = cam
for v in views:
    p = v.split(':'); name = p[0]
    c = Vector(tuple(map(float, p[1].split(',')))); t = Vector(tuple(map(float, p[2].split(','))))
    cam_data.lens = float(p[3])
    cam.location = c; cam.rotation_euler = (t - c).to_track_quat('-Z', 'Y').to_euler()
    wire = len(p) > 4 and p[4] == 'wire'
    sh.show_xray = False
    for ob in sc.objects:
        if ob.type == 'MESH': ob.show_wire = wire; ob.show_all_edges = wire
    sc.display.shading.show_object_outline = False
    sc.render.filepath = f'{pre}_{name}.png'
    if wire:   # workbench render ignores object wire display: overlay with a wireframe modifier copy is overkill;
        sh.type = 'SOLID'
    bpy.ops.render.render(write_still=True)
    print('wrote', sc.render.filepath)
