# 1:1 STUDY trace of one lot car, rebuilt part by part with our own topology (never shipped or exported).
# Every Studio part becomes its own object, built the way a modeller lays a patch on a reference:
#   keep the part's exact outline + its creases as fixed edges, fill the inside with a sparse grid,
#   triangulate (constrained Delaunay), lay every vertex on the reference surface, then refine any
#   triangle that sags more than TOL off the reference. Error is measured both ways per part.
# Run: blender -b --factory-startup --python trace_parts.py -- CAR_OBJ MTL OUT_DIR
import bpy, bmesh, sys, os, math, json
from mathutils import Vector, geometry
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

a = sys.argv[sys.argv.index("--") + 1:]; src, mtl, out = a[0], a[1], a[2]; os.makedirs(out, exist_ok=True)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import roblox_mats as rm
H3D, TOL, CREASE, ANG = 0.6, 0.01, math.radians(15), math.radians(60)
GRID = False   # interior points only where the surface needs them (adaptive refinement), so flat plates stay 2 tris

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=src, use_split_groups=True); rm.apply(mtl)
sc = bpy.context.scene
orig = [o for o in sc.objects if o.type == "MESH"]
srcc = bpy.data.collections.new("Source"); sc.collection.children.link(srcc)
for o in orig:
    o.name = "SRC_" + o.name
    for c in list(o.users_collection): c.objects.unlink(o)
    srcc.objects.link(o)
tc = bpy.data.collections.new("Trace"); sc.collection.children.link(tc)

def welded(o):
    bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    return bm

def smart_uv(t):
    bpy.ops.object.select_all(action="DESELECT"); t.select_set(True); bpy.context.view_layer.objects.active = t
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=ANG, island_margin=0.03, area_weight=0.0, correct_aspect=True, scale_to_bounds=False)
    bpy.ops.object.mode_set(mode="OBJECT")

def trace(o):
    bm0 = welded(o); me = bpy.data.meshes.new("tmp"); bm0.to_mesh(me); bm0.free()
    t = bpy.data.objects.new("tmp", me); sc.collection.objects.link(t); smart_uv(t)
    bm = bmesh.new(); bm.from_mesh(me); bm.normal_update(); bm.faces.ensure_lookup_table()
    uvl = bm.loops.layers.uv.active
    ref2, ref3 = [], []
    for f in bm.faces:
        ls = list(f.loops)
        for i in range(1, len(ls) - 1):
            tri = (ls[0], ls[i], ls[i + 1])
            A2 = [Vector((l[uvl].uv.x, l[uvl].uv.y, 0.0)) for l in tri]
            if geometry.area_tri(*A2) < 1e-14: continue
            ref2.append(A2); ref3.append([l.vert.co.copy() for l in tri])
    tree = BVHTree.FromPolygons([p for tr in ref2 for p in tr], [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(len(ref2))], all_triangles=True)
    s = math.sqrt(sum(geometry.area_tri(*x) for x in ref3) / max(sum(geometry.area_tri(*x) for x in ref2), 1e-12))
    def inside(p):
        loc, nor, idx, d = tree.find_nearest(Vector((p[0], p[1], 0.0))); return idx is not None and d < 1e-7
    def to3d(p):
        loc, nor, idx, d = tree.find_nearest(Vector((p[0], p[1], 0.0)))
        A, B, C = ref2[idx]; return geometry.barycentric_transform(loc, A, B, C, *ref3[idx])
    # fixed edges: outline, UV-chart borders and creases
    K = {}; cv = []; ce = set()
    def vid(u):
        k = (round(u.x, 7), round(u.y, 7))
        if k not in K: K[k] = len(cv); cv.append(Vector((u.x, u.y)))
        return K[k]
    for f in bm.faces:
        for l in f.loops:
            e = l.edge; n = l.link_loop_next; u0, u1 = l[uvl].uv, n[uvl].uv
            fixed = len(e.link_faces) != 2
            if not fixed:
                ol = [x for x in e.link_loops if x.face != f][0]
                ou = {ol.vert: ol[uvl].uv, ol.link_loop_next.vert: ol.link_loop_next[uvl].uv}
                fixed = (ou[l.vert] - u0).length > 1e-6 or (ou[n.vert] - u1).length > 1e-6 or e.calc_face_angle(0) > CREASE
            if fixed:
                i, j = vid(u0), vid(u1)
                if i != j: ce.add((min(i, j), max(i, j)))
    # sparse interior grid, kept away from the fixed edges
    h = H3D / s; samp = []
    for i, j in ce:
        L = (cv[j] - cv[i]).length; n = max(1, int(L / (h / 4)))
        samp += [cv[i].lerp(cv[j], k / n) for k in range(n + 1)]
    kd = KDTree(max(1, len(samp)))
    for i, p in enumerate(samp): kd.insert((p.x, p.y, 0), i)
    kd.balance()
    us = [p.x for p in cv]; vs = [p.y for p in cv]; grid = []
    x = min(us)
    while x <= max(us):
        y = min(vs)
        while y <= max(vs):
            if inside((x, y)) and kd.find((x, y, 0))[2] > 0.35 * h: grid.append(Vector((x, y)))
            y += h
        x += h
    pts = cv + (grid if GRID else [])
    for it in range(6):
        vc, ed, fa, _, _, _ = geometry.delaunay_2d_cdt(pts, list(ce), [], 0, 1e-9)
        keep = [f for f in fa if inside(sum((vc[i] for i in f), Vector((0, 0))) / 3)]
        P3 = {i: to3d(vc[i]) for f in keep for i in f}
        add = []
        for f in keep:
            c2 = sum((vc[i] for i in f), Vector((0, 0))) / 3
            if (to3d(c2) - sum((P3[i] for i in f), Vector()) / 3).length > TOL: add.append(c2)
        if not add or it == 5: break
        pts = list(vc) + add
    # build, orient like the reference, weld across chart borders, pair triangles into quads
    srcbvh = BVHTree.FromBMesh(bm)
    nb = bmesh.new(); vm = {i: nb.verts.new(p) for i, p in P3.items()}
    for f in keep:
        try: nb.faces.new([vm[i] for i in f])
        except ValueError: pass
    nb.normal_update()
    for f in nb.faces:
        hit = srcbvh.find_nearest(f.calc_center_median())
        if hit[1] is not None and f.normal.dot(hit[1]) < 0: f.normal_flip()
    bmesh.ops.remove_doubles(nb, verts=nb.verts, dist=1e-4)
    # fill holes the triangulation left (dropped slivers): any open loop of ours whose edges are not on the reference outline
    sb = [((e.verts[0].co + e.verts[1].co) / 2) for e in bm.edges if len(e.link_faces) < 2]
    skd = KDTree(max(1, len(sb)))
    for i, p in enumerate(sb): skd.insert(p, i)
    skd.balance(); holes = 0
    for _ in range(3):
        bad = [e for e in nb.edges if e.is_boundary and (not sb or skd.find((e.verts[0].co + e.verts[1].co) / 2)[2] > 2e-3)]
        if not bad: break
        holes += len(bmesh.ops.holes_fill(nb, edges=bad, sides=12)["faces"])
    bmesh.ops.triangulate(nb, faces=[f for f in nb.faces if len(f.verts) > 4])
    bmesh.ops.join_triangles(nb, faces=nb.faces, angle_face_threshold=math.radians(4), angle_shape_threshold=math.radians(35))
    name = o.name[4:]; nme = bpy.data.meshes.new(name); nb.to_mesh(nme)
    ours = bpy.data.objects.new(name, nme); tc.objects.link(ours)
    for m in o.data.materials: nme.materials.append(m)
    if o.data.uv_layers:   # study renders only: borrow the source UVs so the overlay textures (tread, wheel face) line up
        nme.uv_layers.new(name=o.data.uv_layers.active.name)
        dt = ours.modifiers.new("uv", "DATA_TRANSFER"); dt.object = o; dt.use_loop_data = True
        dt.data_types_loops = {"UV"}; dt.loop_mapping = "POLYINTERP_NEAREST"
        bpy.context.view_layer.update()
        with bpy.context.temp_override(object=ours, active_object=ours, selected_objects=[ours]):
            bpy.ops.object.modifier_apply(modifier=dt.name)
    # error both ways
    obvh = BVHTree.FromBMesh(nb)
    d1 = sorted(srcbvh.find_nearest(v.co)[3] for v in nb.verts)
    d2 = sorted(obvh.find_nearest(p)[3] for p in [v.co for v in bm.verts] + [f.calc_center_median() for f in bm.faces])
    r = {"src_tris": sum(len(f.verts) - 2 for f in bm.faces), "our_tris": sum(len(f.verts) - 2 for f in nb.faces),
         "our_quads": sum(1 for f in nb.faces if len(f.verts) == 4), "fixed_edges": len(ce), "holes_filled": holes, "grid_pts": len(grid) if GRID else 0,
         "ours_to_src_mean": round(sum(d1) / len(d1), 4), "src_to_ours_mean": round(sum(d2) / len(d2), 4),
         "src_to_ours_max": round(d2[-1], 4)}
    nb.free(); bm.free(); bpy.data.objects.remove(t); bpy.data.meshes.remove(me)
    return r

res = {}
for o in orig:
    try:
        res[o.name[4:]] = r = trace(o)
    except Exception as e:
        res[o.name[4:]] = r = {"error": repr(e)[:200]}
        if bpy.context.object and bpy.context.object.mode != "OBJECT": bpy.ops.object.mode_set(mode="OBJECT")
    print("TRACE", o.name[4:], json.dumps(r))
ok = [r for r in res.values() if "error" not in r]
tot = {"parts": len(res), "failed": len(res) - len(ok), "src_tris": sum(r["src_tris"] for r in ok), "our_tris": sum(r["our_tris"] for r in ok),
       "worst_src_to_ours_max": max(r["src_to_ours_max"] for r in ok),
       "mean_src_to_ours": round(sum(r["src_to_ours_mean"] * r["src_tris"] for r in ok) / sum(r["src_tris"] for r in ok), 4)}
res["_total"] = tot; print("TOTAL", json.dumps(tot))
json.dump(res, open(os.path.join(out, "trace_parts.json"), "w"), indent=1)
srcc.hide_render = True; srcc.hide_viewport = True
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "trace.blend"))
print("SAVED")
