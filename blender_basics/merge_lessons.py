"""Merge each lesson's final .blend into ONE organised file: blender_basics/lessons.blend.
One collection per lesson (L01..L08), laid out in a row 60 m apart, plus a 'z_Lighting' collection with each lesson's lights kept inside its own collection."""
import bpy, os
root = os.path.dirname(os.path.abspath(__file__))
L = [('L01_10min_basics', 'l01.blend'), ('L02_beginner_basics_pine', 'pine.blend'), ('L03_quickstart_vase_scene', 'vase_scene.blend'),
     ('L04_blenderguru_2026_donut', 'p8_final.blend'), ('L05_lowpoly_barrel', 'barrel.blend'), ('L06_stylized_tree', 'tree.blend'),
     ('L07_lowpoly_rocks', 'rocks.blend'), ('L08_lowpoly_well', 'well_v2.blend'), ('L09_handpainted_plank', 'plank.blend')]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
for i, (d, f) in enumerate(L):
    path = os.path.join(root, d, 'out', f)
    with bpy.data.libraries.load(path, link=False) as (src, dst): dst.objects = [n for n in src.objects]
    col = bpy.data.collections.new(d); sc.collection.children.link(col)
    for o in dst.objects:
        if o is None or o.type == 'CAMERA': continue
        col.objects.link(o)
        if o.parent is None: o.location.x += i * 60
    print('MERGED', d, len(col.objects))
bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root, 'lessons.blend'), compress=True)
