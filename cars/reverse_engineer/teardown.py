# Teardown of one lot car: per-part construction numbers + exploded renders (material and wireframe).
# Run: blender -b --factory-startup --python teardown.py -- CAR_OBJ MTL OUT_DIR
import bpy, bmesh, sys, os, math, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index("--") + 1:]; src, mtl, out = a[0], a[1], a[2]; os.makedirs(out, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import roblox_mats as rm
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=src, use_split_groups=True)   # one object per Studio part
rm.apply(mtl)
sc = bpy.context.scene
obs = [o for o in sc.objects if o.type == "MESH"]
stats = {}
for o in obs:
    bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bm.faces.ensure_lookup_table()
    open_e = sum(1 for e in bm.edges if e.is_boundary)
    nonman = sum(1 for e in bm.edges if not e.is_manifold and not e.is_boundary)
    # islands
    seen = set(); isl = 0
    for f in bm.faces:
        if f.index in seen: continue
        isl += 1; stack = [f]
        while stack:
            g = stack.pop()
            if g.index in seen: continue
            seen.add(g.index)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in seen: stack.append(h)
    # thickness: from each face centre, ray inward along -normal, first hit on the same part
    bvh = BVHTree.FromBMesh(bm); th = []
    for f in list(bm.faces)[:: max(1, len(bm.faces) // 200)]:
        c = f.calc_center_median(); n = f.normal
        hit = bvh.ray_cast(c - n * 1e-3, -n, 5.0)
        if hit[0] is not None: th.append(round(hit[3], 3))
    th.sort()
    mn = Vector([min(v.co[k] for v in bm.verts) for k in range(3)]); mx = Vector([max(v.co[k] for v in bm.verts) for k in range(3)])
    stats[o.name] = {"tris": sum(len(f.verts) - 2 for f in bm.faces), "verts": len(bm.verts), "islands": isl, "open_edges": open_e,
                     "nonmanifold": nonman, "closed": open_e == 0, "thick_med": th[len(th) // 2] if th else None,
                     "thick_hits": f"{len(th)}/{min(len(bm.faces), 200)}", "size": [round(x, 2) for x in (mx - mn)],
                     "center": [round(x, 2) for x in (mx + mn) / 2], "mat": o.data.materials[0].name if o.data.materials else None}
    bm.free()
json.dump(stats, open(os.path.join(out, "parts.json"), "w"), indent=1)
for k, v in sorted(stats.items(), key=lambda kv: -kv[1]["tris"]):
    print("PART", k, v["tris"], "isl", v["islands"], "open", v["open_edges"], "closed" if v["closed"] else "OPEN", "thick", v["thick_med"], v["thick_hits"], "size", v["size"])

# renders: assembled, exploded (parts pushed out from the car centre), each with material and wire
mnA = Vector((1e9,) * 3); mxA = Vector((-1e9,) * 3)
for o in obs:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); mnA = Vector(map(min, mnA, w)); mxA = Vector(map(max, mxA, w))
ctr = (mnA + mxA) / 2; size = mxA - mnA
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 1400; sc.render.resolution_y = 900
sc.view_settings.view_transform = "AgX"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.8, .82, .85, 1)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(30))); bpy.context.object.data.energy = 3
cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co
def shoot(name, d, dist=1.25):
    d = Vector(d).normalized(); R = size.length
    co.location = ctr + d * R * dist; co.rotation_euler = (ctr - co.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(out, name); bpy.ops.render.render(write_still=True)
L_ax = 0 if size.x > size.y else 1
side = (0, -1, .15) if L_ax == 0 else (1, 0, .15)
shoot("assembled_q.png", (1, -1, .5))
base = {o.name: o.location.copy() for o in obs}
for o in obs:
    c = Vector(stats[o.name]["center"]) - ctr
    o.location = base[o.name] + Vector((c.x * 0.9, c.y * 0.9, c.z * 1.4 + 0.0))
shoot("exploded_q.png", (1, -1, .6), 1.6); shoot("exploded_side.png", side, 1.6)
for o in obs: o.location = base[o.name]
# wire overlay pass: workbench wireframe of everything
sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "FLAT"; sc.display.shading.color_type = "MATERIAL"
sc.display.shading.show_xray = False
for o in obs:
    m = o.modifiers.new("w", "WIREFRAME"); m.thickness = 0.015; m.use_replace = False
shoot("wire_q.png", (1, -1, .5)); shoot("wire_side.png", side)
print("DONE", len(obs))
