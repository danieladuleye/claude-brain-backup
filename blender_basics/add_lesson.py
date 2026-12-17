"""Append one lesson's .blend into the shared lessons.blend as its own collection (replacing it if present), then save.
blender -b lessons.blend --python add_lesson.py -- <LessonFolderName> <path/to/lesson.blend> <slot_index>"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; name, path, slot = a[0], a[1], int(a[2])
old = bpy.data.collections.get(name)
if old:
    for o in list(old.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(old)
with bpy.data.libraries.load(path, link=False) as (src, dst): dst.objects = list(src.objects)
col = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(col)
for o in dst.objects:
    if o is None or o.type == 'CAMERA': continue
    col.objects.link(o)
    if o.parent is None: o.location.x += slot * 60
for im in bpy.data.images:
    if im.source == 'FILE' and not im.packed_file and im.has_data: im.pack()
bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.ops.wm.save_mainfile(compress=True); print('ADDED', name, len(col.objects))
