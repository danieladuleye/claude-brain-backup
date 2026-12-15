# R03 - stylized mushroom ("Largestem" + "Largestop", Plants #4 in CATALOG.md).
# Rebuilt from measurements of the reference (measured.json), not imported.
#
# What the reference taught me:
#   - Stem = a 4-sided post in 3 sections (4 rings, 16 points, 28 tris) that bends and pinches:
#     ~0.5 studs at the ground, 0.25 at 3.6 up, flaring to 0.45 under the cap at 5.5.
#   - Cap = a hand-shaped lumpy dome, 72 points / 140 tris (closed), 3 studs wide, 2.5-6 up,
#     with a small nub on top. No clean rings: it was pushed around point by point.
#   - Both are Roblox Plastic: the same grey 4-section sheet as tree #1, tinted by the part Color
#     (stem beige 0.50/0.49/0.38, cap red 0.39/0.12/0.08). UVs ~0.12 per stud.
#
# Runs headless or live (paste into Blender's Text Editor and Run):
#   blender --background --factory-startup --python build_plant04.py
import bpy, bmesh, os, sys, json
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() and __file__ else \
    r"D:\Assets\04 Asset Library\Studio Stylized Exports\Reverse Engineered\R03_Plant04"
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import roblox_mtl

OUT = os.path.join(HERE, "rebuild")
SHEET = os.path.join(HERE, "..", "R02_Tree01", "rebuild")       # my painted Plastic sheet, reused
M = json.load(open(os.path.join(HERE, "measured.json")))
UV_PER_STUD = 0.12
PARTS = {   # name: (measured key, part Color, Ks)
    "SM_Plant04_Stem": ("Stem11Mtl", (0.5, 0.488, 0.379, 1), (0.03, 0.03, 0.025)),
    "SM_Plant04_Cap": ("Largestop1Mtl", (0.394, 0.117, 0.082, 1), (0.03, 0.01, 0.005)),
}


def plastic(name, kd):
    m = bpy.data.materials.new(name)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = kd
    b.inputs["Roughness"].default_value = 1.0
    b.inputs["Specular IOR Level"].default_value = 0.05
    t = nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(os.path.join(SHEET, "T_Tree01_Leaf_diff.png"), check_existing=True)
    tn = nt.nodes.new('ShaderNodeTexImage')
    tn.image = bpy.data.images.load(os.path.join(SHEET, "T_Tree01_Leaf_nmap.png"), check_existing=True)
    tn.image.colorspace_settings.name = 'Non-Color'
    nm = nt.nodes.new('ShaderNodeNormalMap')
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(tn.outputs['Color'], nm.inputs['Color'])
    nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m


def build_part(name, key, kd, collection, offset=Vector()):
    data = M["parts"][key]
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in data["pts"]]
    for f in data["faces"]:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    # UVs measured per face corner: the original parks each part in the plain gap between the
    # Plastic sheet's squares, so the mushroom reads as flat colour. Placement matters more than density.
    uv = bm.loops.layers.uv.new("UVMap")
    by_face = {tuple(f): u for f, u in zip(data["faces"], data["uvs"])}
    for f in bm.faces:
        corners = by_face[tuple(v.index for v in f.verts)] if tuple(v.index for v in f.verts) in by_face else None
        if corners is None:                       # recalc_face_normals flipped the winding
            key = next(k for k in by_face if sorted(k) == sorted(v.index for v in f.verts))
            corners = [by_face[key][key.index(v.index)] for v in f.verts]
        for l, c in zip(f.loops, corners):
            l[uv].uv = c
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    me.materials.append(plastic("M_" + name[3:], kd))
    ob = bpy.data.objects.new(name, me)
    ob.location = offset
    collection.objects.link(ob)
    return ob


def build(collection=None, offset=Vector(), save=True):
    if collection is None:
        for o in list(bpy.data.objects):
            bpy.data.objects.remove(o)
        collection = bpy.context.scene.collection
    obs = [build_part(n, k, kd, collection, offset) for n, (k, kd, ks) in PARTS.items()]
    if save:
        os.makedirs(OUT, exist_ok=True)
        for o in bpy.context.selected_objects:
            o.select_set(False)
        for o in obs:
            o.select_set(True)
        bpy.ops.wm.obj_export(filepath=os.path.join(OUT, "SM_Plant04.obj"), export_selected_objects=True,
                              export_materials=True, path_mode='COPY', forward_axis='NEGATIVE_Z', up_axis='Y')
        roblox_mtl.write_kd(os.path.join(OUT, "SM_Plant04.mtl"), {"M_" + n[3:]: kd for n, (k, kd, ks) in PARTS.items()},
                            {"M_" + n[3:]: ks for n, (k, kd, ks) in PARTS.items()})
    roblox_mtl.fix_materials([o.data.materials[0] for o in obs])
    return obs


if __name__ == "__main__" and bpy.app.background:
    build()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "R03_Plant04.blend"))
    print("BUILT")
