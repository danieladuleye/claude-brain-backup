# kneelib.py - rigid knee/elbow joints for blocky pack pets (no stretch band).
# exec(open(".../fixes/kneelib.py").read()) inside Blender, then split_joint(ob, up, lo).
# Why: a single 50/50 ring between two blocks stretches 2-10x whenever the lower limb folds
# (outer fibre length = band + r*theta). The pack style is rigid blocks, so instead:
#   1. split the mesh between the upper and lower block (split_edges on the seam),
#   2. weight each piece 100% to its own bone (weights move, sums are kept, paw groups untouched),
#   3. extrude the lower block's open top UP into the upper block (an overlap cap, shrunk to fit
#      inside it) and cap both holes, so folding opens no gap and nothing stretches.
# The pivot (child bone head) is measured against the seam centre and reported.
# Idempotent: marks mesh['rigid_'+lo] and skips a joint it already split.
import bpy, bmesh
from mathutils import Vector


def _cap(bm, edges):
    if edges:
        r = bmesh.ops.holes_fill(bm, edges=edges, sides=0)
        if r["faces"]:
            bmesh.ops.recalc_face_normals(bm, faces=r["faces"])


def split_joint(ob, up, lo, overlap=1.0, shrink=0.9):
    me = ob.data
    key = "rigid_" + lo
    if me.get(key):
        return dict(obj=ob.name, joint=lo, skipped="already rigid")
    if up not in ob.vertex_groups or lo not in ob.vertex_groups:
        return dict(obj=ob.name, joint=lo, skipped="no groups")
    if me.shape_keys:
        return dict(obj=ob.name, joint=lo, skipped="shape keys")
    gu, gl = ob.vertex_groups[up].index, ob.vertex_groups[lo].index
    bm = bmesh.new(); bm.from_mesh(me); dl = bm.verts.layers.deform.verify()

    def cls(v):
        d = v[dl]; wu = d.get(gu, 0.0); wl = d.get(gl, 0.0)
        if wu <= 0 and wl <= 0:
            return None
        if wl > wu + 0.02:
            return "S"
        if wu > 0 and wl > 0 and abs(wu - wl) <= 0.02:
            return "R"
        return "L"

    C = {v: cls(v) for v in bm.verts}
    sfaces = [f for f in bm.faces if all(C[v] for v in f.verts) and any(C[v] == "S" for v in f.verts)]
    if not sfaces:
        bm.free(); return dict(obj=ob.name, joint=lo, skipped="no lower faces")
    sset = set(sfaces)
    seam = [e for e in {e for f in sfaces for e in f.edges} if any(lf not in sset for lf in e.link_faces)]
    # upper-piece reference: verts on the seam (before split) = top of the lower block
    seam_co = [v.co.copy() for v in {v for e in seam for v in e.verts}]
    if seam:
        bmesh.ops.split_edges(bm, edges=seam)
    sverts = {v for f in sfaces for v in f.verts}
    limb = [v for v in bm.verts if C.get(v) or (gu in v[dl] or gl in v[dl])]
    for v in limb:
        d = v[dl]; wu = d.get(gu, 0.0); wl = d.get(gl, 0.0); s = wu + wl
        if gu in d: del d[gu]
        if gl in d: del d[gl]
        d[gl if v in sverts else gu] = s
    # open top of the lower piece
    near = lambda co: any((co - q).length < 1e-4 for q in seam_co)
    sb = [e for e in {e for f in sfaces for e in f.edges} if e.is_boundary and all(near(v.co) for v in e.verts)]
    lverts = [v for v in limb if v not in sverts]
    lb = [e for e in {e for v in lverts for e in v.link_edges} if e.is_boundary and all(any((v.co - q).length < 1e-4 for q in seam_co) for v in e.verts)]
    info = dict(obj=ob.name, joint=lo, seam_edges=len(seam), lower_open=len(sb), upper_open=len(lb))
    if sb:
        bv = list({v for e in sb for v in e.verts})
        c = sum((v.co for v in bv), Vector()) / len(bv)
        # direction to the upper block: from the lower piece centroid towards the seam centre
        rig = next((m.object for m in ob.modifiers if m.type == "ARMATURE" and m.object), None)
        if rig and lo in rig.data.bones and up in rig.data.bones:
            Mi = (rig.matrix_world.inverted() @ ob.matrix_world).inverted()
            d = ((Mi @ rig.data.bones[up].head_local) - (Mi @ rig.data.bones[lo].head_local)).normalized()
        else:
            sc = sum((v.co for v in sverts), Vector()) / len(sverts)
            d = (c - sc).normalized()
        r = max((v.co - c - d * (v.co - c).dot(d)).length for v in bv)
        # upper block's cross-section radius right above the seam
        lc = [v.co for v in lverts if 0 <= (v.co - c).dot(d) <= 3 * r] or [v.co for v in lverts]
        ru = max(((p - c) - d * (p - c).dot(d)).length for p in lc) if lc else r
        ulen = max([(p - c).dot(d) for p in (v.co for v in lverts)] or [r])
        h = min(overlap * r, 0.45 * ulen)
        k = shrink * min(1.0, ru / max(r, 1e-6))
        ex = bmesh.ops.extrude_edge_only(bm, edges=sb)
        nv = [g for g in ex["geom"] if isinstance(g, bmesh.types.BMVert)]
        for v in nv:
            off = v.co - c; rad = off - d * off.dot(d)
            v.co = c + d * h + rad * k
            dd = v[dl]
            for gi in list(dd.keys()):
                del dd[gi]
            dd[gl] = 1.0
        ne = [g for g in ex["geom"] if isinstance(g, bmesh.types.BMEdge)]
        _cap(bm, [e for e in ne if e.is_boundary])
        info.update(overlap=round(h, 3), shrink=round(k, 3))
    _cap(bm, [e for e in lb if e.is_valid and e.is_boundary])
    bm.normal_update()
    bm.to_mesh(me); bm.free(); me.update()
    me[key] = 1
    return info


def pivot_report(ob, rig, up, lo):
    """distance (in the fold plane) between the child bone head and the seam centre, rig space"""
    if lo not in rig.data.bones or lo not in ob.vertex_groups:
        return None
    gl = ob.vertex_groups[lo].index; gu = ob.vertex_groups[up].index if up in ob.vertex_groups else -1
    M = rig.matrix_world.inverted() @ ob.matrix_world
    pts = [M @ v.co for v in ob.data.vertices if any(g.group == gl for g in v.groups)]
    if not pts:
        return None
    b = rig.data.bones[lo]
    top = max(pts, key=lambda p: (p - b.head_local).dot(-b.y_axis))
    ring = [p for p in pts if abs((p - b.head_local).dot(b.y_axis) - (top - b.head_local).dot(b.y_axis)) < 0.02]
    c = sum(ring, Vector()) / len(ring)
    off = c - b.head_local
    return round((off - b.x_axis * off.dot(b.x_axis)).length, 3)


PAIRS = [("fleg_L", "fshin_L"), ("fleg_R", "fshin_R"), ("bleg_L", "bshin_L"), ("bleg_R", "bshin_R"),
         ("FL_up", "FL_lo"), ("FR_up", "FR_lo"), ("BL_up", "BL_lo"), ("BR_up", "BR_lo")]


def rigid_legs(names, pairs=PAIRS):
    out = []
    for n in names:
        ob = bpy.data.objects.get(n)
        if not ob or ob.type != "MESH":
            out.append(dict(obj=n, skipped="missing")); continue
        for up, lo in pairs:
            if up in ob.vertex_groups and lo in ob.vertex_groups:
                out.append(split_joint(ob, up, lo))
    return out
