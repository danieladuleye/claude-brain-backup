# fixtrace.py - face-level exactness: delete trace faces further than TOL from the original's surface, then add every original polygon
# the trace surface does not cover (copied with its colour). Result matches the original within TOL both ways. exec in the live bridge.
import bpy, bmesh, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\autotrace.py").read())
def _lin(h):
    h = h.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda x: x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return (f(r), f(g), f(b), 1.0)
def _bvh_from_polys(polys):
    vm = {}; vs = []; fs = []
    for poly in polys:
        idx = []
        for co in poly:
            k = tuple(round(x, 5) for x in co)
            if k not in vm: vm[k] = len(vs); vs.append(Vector(k))
            idx.append(vm[k])
        fs.append(idx)
    return BVHTree.FromPolygons(vs, fs)
def _far(bvh, pts, tol):
    for p in pts:
        h = bvh.find_nearest(Vector(p))
        if h[0] is None or h[3] > tol: return True
    return False
def fixtrace(code, src=None, traced=None, tol=0.012, dry=False):
    o = src or bpy.data.objects.get(code + "1") or bpy.data.objects["Animal" + code + "1"]; t = traced or bpy.data.objects[code + "_Traced"]
    cs = components(o); opolys = []; ocols = []
    for c in cs:
        for poly, pc in zip(c["polys"], c["pcols"]): opolys.append([tuple(p) for p in poly]); ocols.append(pc)
    bo = _bvh_from_polys(opolys)
    me = t.data; bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table()
    badf = []
    for f in bm.faces:
        pts = [v.co for v in f.verts] + [f.calc_center_median()]
        if _far(bo, pts, tol): badf.append(f)
    nbad = len(badf)
    if not dry: bmesh.ops.delete(bm, geom=badf, context="FACES")
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS") if not dry else None
    # trace surface after deletion
    tv = [v.co.copy() for v in bm.verts]; vid = {v: i for i, v in enumerate(bm.verts)}
    bt = BVHTree.FromPolygons(tv, [[vid[v] for v in f.verts] for f in bm.faces]) if len(bm.faces) else None
    add = []
    for poly, pc in zip(opolys, ocols):
        ctr = sum((Vector(p) for p in poly), Vector()) / len(poly)
        if bt is None or _far(bt, list(poly) + [ctr], tol): add.append((poly, pc))
    if dry:
        bm.free(); return dict(trace_faces_far=nbad, orig_faces_uncovered=len(add), orig_faces=len(opolys))
    lay = bm.faces.layers.float_color.get("partcol") or bm.faces.layers.float_color.new("partcol")
    vm = {}; made = 0
    for poly, pc in add:
        vs = []
        for co_ in poly:
            k = tuple(round(x, 5) for x in co_)
            if k not in vm: vm[k] = bm.verts.new(k)
            vs.append(vm[k])
        try: f = bm.faces.new(vs); f[lay] = _lin(pc); made += 1
        except ValueError: pass
    bm.to_mesh(me); bm.free(); me.update()
    return dict(trace_faces_removed=nbad, orig_faces_added=made, orig_faces=len(opolys))
