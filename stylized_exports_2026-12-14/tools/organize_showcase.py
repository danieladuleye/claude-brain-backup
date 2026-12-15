# Turn the raw Studio OBJ export (2,091 loose parts) into a tidy .blend:
#   one object per asset (365), named and numbered like CATALOG.md, origin at its base,
#   in one collection per family, textures linked from D:, plus a "00 Work in progress"
#   collection where each reverse-engineered asset sits beside its original.
# blender --background --factory-startup --python organize_showcase.py -- export.obj clusters.json out.blend [Family:N=rebuild.obj ...]
import bpy, sys, os, re, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import roblox_mtl
from mathutils import Vector, Matrix

argv = sys.argv[sys.argv.index("--") + 1:]
SRC, CLUSTERS, OUT = argv[:3]
WORK = argv[3:]

FAMILIES = [("Rocks", "Rock"), ("Plants", "Plant"), ("Street props", "Prop"), ("Trees", "Tree"), ("Houses", "House"),
            ("Bridges", "Bridge"), ("Castle kit", "Castle"), ("Terrain cliffs", "Cliff"), ("Showcase signage", "Sign"),
            ("Other", "Misc")]


def family(top):   # same rules as CATALOG.md
    for k, v in (('rock', 'Rocks'), ('Rock', 'Rocks'), ('tree', 'Trees'), ('Trunk', 'Trees'), ('Leaves', 'Trees'), ('Leaf', 'Trees'),
                 ('palm', 'Trees'), ('Grass', 'Plants'), ('Fern', 'Plants'), ('Flower', 'Plants'), ('bush', 'Plants'), ('Largestem', 'Plants'),
                 ('tower', 'Castle kit'), ('wall', 'Castle kit'), ('entrance', 'Castle kit'), ('Bridge', 'Bridges'),
                 ('St', 'Street props'), ('House', 'Houses'), ('Window', 'Houses'), ('Label', 'Showcase signage'), ('Assetpack', 'Showcase signage'),
                 ('Textpart', 'Showcase signage'), ('Meshest', 'Terrain cliffs'), ('asetrock', 'Terrain cliffs')):
        if k in top:
            return v
    return 'Other'


def short(top):
    n = re.sub(r'^Meshes(70StylizedRocks)?', '', top)
    m = re.search(r'([a-z]+rock\d+|stylizedrock\d+)', n)
    if m:
        return m.group(1)
    return re.sub(r'\d+$', '', n)[:28] or "part"


for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
bpy.ops.wm.obj_import(filepath=SRC, use_split_groups=True, use_split_objects=True)
by_name = {o.name: o for o in bpy.context.scene.objects if o.type == 'MESH'}
print("IMPORTED", len(by_name), "tinted", roblox_mtl.fix_materials())

clusters = json.load(open(CLUSTERS))
fam = collections.defaultdict(list)
for c in clusters:
    fam[family(c['top_names'][0][0])].append(c)

scene = bpy.context.scene
root = bpy.data.collections.new("Stylized Showcase 2026-12-14")
scene.collection.children.link(root)
missing_parts = []
placed = {}
for i, (fname, pre) in enumerate(FAMILIES, 1):
    items = sorted(fam.get(fname, []), key=lambda c: (c['faces'], c['center']))
    if not items:
        continue
    col = bpy.data.collections.new(f"{i:02d} {fname} ({len(items)})")
    root.children.link(col)
    for n, c in enumerate(items, 1):
        obs = [by_name.get(m) or by_name.get(m[:63]) for m in c['members']]
        missing_parts += [m for m, o in zip(c['members'], obs) if o is None]
        obs = [o for o in obs if o]
        if not obs:
            continue
        for o in obs:                      # bake transforms so joins and pivots are exact
            o.data.transform(o.matrix_world)
            o.matrix_world = Matrix.Identity(4)
        head = obs[0]
        if len(obs) > 1:
            with bpy.context.temp_override(active_object=head, selected_editable_objects=obs, object=head):
                bpy.ops.object.join()
        name = f"{pre}_{n:03d}_{short(c['top_names'][0][0])}"
        head.name = head.data.name = name
        vs = [v.co for v in head.data.vertices]
        mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs)))
        mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
        piv = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z))
        head.data.transform(Matrix.Translation(-piv))
        head.location = piv
        for uc in list(head.users_collection):
            uc.objects.unlink(head)
        col.objects.link(head)
        head["catalog"] = f"{fname} #{n}"
        head["faces"] = c['faces']
        placed[(fname, n)] = head

leftover = [o for o in scene.collection.objects if o.type == 'MESH']
if leftover:
    col = bpy.data.collections.new(f"{len(FAMILIES) + 1:02d} Unsorted ({len(leftover)})")
    root.children.link(col)
    for o in leftover:
        scene.collection.objects.unlink(o)
        col.objects.link(o)

# glowing parts: Roblox Neon has no texture, it's an emissive colour
for m in bpy.data.materials:
    if m.name.startswith(("Neonedge", "Light")) and m.node_tree:
        b = m.node_tree.nodes.get("Principled BSDF")
        if b:
            b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value
            b.inputs["Emission Strength"].default_value = 2.0

# work area: each rebuild next to a copy of its original, clear of the showcase
allpts = [o.location for o in placed.values()]
wx = max(p.x for p in allpts) + 60
work = bpy.data.collections.new("00 Work in progress")
scene.collection.children.link(work)
for k, spec in enumerate(WORK):
    key, path = spec.split("=", 1)                                   # e.g. Trees:1=...\R02_Tree01\rebuild\SM_Tree01.obj
    fname, num = key.rsplit(":", 1)
    tag = os.path.basename(os.path.dirname(os.path.dirname(path)))  # e.g. R02_Tree01
    orig = placed.get((fname, int(num)))
    before = set(bpy.data.objects)
    bpy.ops.wm.obj_import(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    roblox_mtl.fix_materials([s for o in new for s in o.data.materials])
    y = k * 30
    for o in new:
        for uc in list(o.users_collection):
            uc.objects.unlink(o)
        work.objects.link(o)
        o.name = f"{tag}_rebuild" + ("" if len(new) == 1 else "_" + o.name.split("_")[-1])
        o.location = (wx + 10, y, 0)
    if orig:
        ref = orig.copy()                  # linked duplicate: same mesh, so it can't drift
        ref.name = f"{tag}_original"
        work.objects.link(ref)
        ref.location = (wx - 10, y, 0)

# images: report anything not found, keep Roblox-like bilinear filtering
missing_img = [im.filepath for im in bpy.data.images if im.source == 'FILE' and not os.path.exists(bpy.path.abspath(im.filepath))]

# open on textured solid view, far clip big enough for a 1,000-stud scene, looking at the work area
for scr in bpy.data.screens:
    for a in scr.areas:
        if a.type == 'VIEW_3D':
            sp = a.spaces.active
            sp.shading.type = 'MATERIAL'          # texture x part colour, like Studio
            sp.shading.color_type = 'MATERIAL'    # if you flip to Solid: flat part colours
            sp.clip_end = 20000
            sp.clip_start = 0.1
            r3 = sp.region_3d
            r3.view_location = (wx, 10, 0)
            r3.view_distance = 45
scene.unit_settings.system = 'NONE'        # 1 unit = 1 stud

bpy.ops.wm.save_as_mainfile(filepath=OUT, relative_remap=True)
bpy.ops.file.make_paths_relative()
bpy.ops.wm.save_mainfile()
print("ORGANIZED objects", len(placed), "unsorted", len(leftover), "missing parts", len(missing_parts),
      "images", len(bpy.data.images), "missing images", len(missing_img), missing_img[:5])
for c in root.children:
    print("COL", c.name, len(c.objects))
