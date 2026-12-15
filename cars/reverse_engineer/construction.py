# How is each panel of a lot car actually built? Topology, edge returns (lips), real gaps, layering.
# Run: blender -b --factory-startup --python construction.py -- CAR_OBJ OUT_JSON
import bpy, bmesh, sys, json, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
a = sys.argv[sys.argv.index("--") + 1:]; src, outp = a[0], a[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=src, use_split_groups=True)
P = {}
for o in bpy.context.scene.objects:
    if o.type != "MESH": continue
    bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.normal_update()
    P[o.name.rstrip("0123456789")] = P.get(o.name.rstrip("0123456789"), []) + [(o.name, bm)]

def loops(bm):
    be = [e for e in bm.edges if e.is_boundary]; used = set(); out = []
    for e in be:
        if e.index in used: continue
        loop = [e]; used.add(e.index); v = e.verts[1]; start = e.verts[0]
        while v != start:
            nxt = [f for f in v.link_edges if f.is_boundary and f.index not in used]
            if not nxt: break
            loop.append(nxt[0]); used.add(nxt[0].index); v = nxt[0].other_vert(v)
        out.append(loop)
    return out

def info(name, bm):
    tri = sum(len(f.verts) - 2 for f in bm.faces)
    c = bm.copy(); bmesh.ops.triangulate(c, faces=c.faces)
    bmesh.ops.join_triangles(c, faces=c.faces, angle_face_threshold=math.radians(2), angle_shape_threshold=math.radians(60))
    quads = sum(1 for f in c.faces if len(f.verts) == 4); tris_left = sum(1 for f in c.faces if len(f.verts) == 3); c.free()
    area = sum(f.calc_area() for f in bm.faces)
    nrm = Vector(); [nrm.__iadd__(f.normal * f.calc_area()) for f in bm.faces]
    ls = loops(bm)
    # lip: faces near a boundary whose normal turns > 60 deg away from the panel's main normal
    main = nrm.normalized() if nrm.length > 1e-6 else Vector((0, 0, 1))
    lip = [f for f in bm.faces if any(e.is_boundary for e in f.edges) and f.normal.dot(main) < 0.5]
    lipd = []
    for f in lip:
        ds = [(v.co - f.calc_center_median()).dot(-main) for v in f.verts]
        lipd.append(max(ds) - min(ds))
    lipd.sort()
    mn = Vector([min(v.co[k] for v in bm.verts) for k in range(3)]); mx = Vector([max(v.co[k] for v in bm.verts) for k in range(3)])
    return {"obj": name, "tris": tri, "quads_after_join": quads, "tris_after_join": tris_left, "area": round(area, 2),
            "main_normal": [round(x, 2) for x in main], "flatness": round(nrm.length / max(area, 1e-9), 3),
            "boundary_loops": [len(l) for l in ls], "lip_faces": len(lip), "lip_depth_med": round(lipd[len(lipd) // 2], 3) if lipd else 0,
            "min": [round(x, 2) for x in mn], "max": [round(x, 2) for x in mx]}

res = {"parts": {}}
for k, lst in P.items():
    res["parts"][k] = [info(n, bm) for n, bm in lst]
    print("PART", k, json.dumps(res["parts"][k][0]))

def first(k): return P[k][0][1] if k in P else None
# gaps: from each boundary vertex of a door / bumper / hood panel to the nearest OTHER paint-panel boundary vertex
paint = ["Roofhood", "Lfdoor", "Rfdoor", "Lrdoor", "Rrdoor", "Bumperfront", "Bumperback"]
kd = {}
for k in paint:
    bm = first(k)
    if not bm: continue
    vs = [v for v in bm.verts if v.is_boundary]; t = KDTree(len(vs))
    for i, v in enumerate(vs): t.insert(v.co, i)
    t.balance(); kd[k] = (t, vs)
gaps = {}
for k in paint:
    if k not in kd: continue
    d = []
    for v in kd[k][1]:
        best = min((kd[o][0].find(v.co)[2] for o in kd if o != k), default=None)
        if best is not None and best < 0.5: d.append(best)
    d.sort()
    gaps[k] = {"n": len(d), "p10": round(d[len(d) // 10], 3) if d else None, "med": round(d[len(d) // 2], 3) if d else None,
               "p90": round(d[int(len(d) * 0.9)], 3) if d else None}
res["gaps_to_nearest_panel_edge"] = gaps
print("GAPS", json.dumps(gaps))
# layering: shoot rays inward from the outside of the front-left door; what is behind it, at what depth?
door = first("Lfdoor") or first("Rfdoor")
trees = {k: BVHTree.FromBMesh(P[k][0][1]) for k in P}
lay = {}
if door:
    cx = sum(v.co.x for v in door.verts) / len(door.verts)
    inward = Vector((-1 if cx > 0 else 1, 0, 0))
    for f in list(door.faces)[::3]:
        if abs(f.normal.x) < 0.7: continue
        c = f.calc_center_median()
        hits = []
        for k, t in trees.items():
            h = t.ray_cast(c + inward * 0.001, inward, 3.0)
            if h[0] is not None and k not in ("Lfdoor", "Rfdoor"): hits.append((round(h[3], 2), k))
        hits.sort()
        for dpt, k in hits[:2]: lay.setdefault(k, []).append(dpt)
    lay = {k: {"n": len(v), "med_depth": sorted(v)[len(v) // 2]} for k, v in lay.items()}
res["behind_front_door"] = lay
print("BEHIND", json.dumps(lay))
# mirror check: is the right door the mirror of the left one?
if first("Lfdoor") and first("Rfdoor"):
    t = BVHTree.FromBMesh(first("Rfdoor")); d = []
    for v in first("Lfdoor").verts:
        h = t.find_nearest(Vector((-v.co.x, v.co.y, v.co.z)))
        if h[0] is not None: d.append(h[3])
    res["door_mirror_err"] = round(max(d), 4); print("MIRROR", res["door_mirror_err"])
json.dump(res, open(outp, "w"), indent=1)
