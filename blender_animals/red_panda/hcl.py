# blender -b --factory-startup --python hcl.py -- blend prefix res focus obj...
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(a[0]) as (fr, to): to.objects = [n for n in fr.objects if n in a[4:]]
for o in to.objects:
    bpy.context.scene.collection.objects.link(o); o.location = (0 if o.name.startswith('RP2') else 30, 0, 0); o.parent = None
    for m in list(o.modifiers):
        if m.type == "ARMATURE": o.modifiers.remove(m)
bpy.context.view_layer.update()
sys.argv = ['x', '--'] + a[1:]
exec(open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\red_panda\closeup.py").read())
