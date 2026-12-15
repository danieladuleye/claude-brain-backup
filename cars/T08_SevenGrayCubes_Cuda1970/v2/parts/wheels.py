"""Cuda 1970 v2 - wheels (tyre + Rallye rim), low-poly.

build(M, coll) -> list of objects.
Each wheel: Tyre_XX (rubber, 16 segs, a vertex straight down -> min z = 0)
            Rim_XX  (chrome lip, rim face with 12 dark trapezoid slots,
                     5 hex lug nuts, raised chrome centre cap, dark back disc).
Objects have their origin at the wheel centre; axis along X; outer face
points away from the car (+X right, -X left).
"""
import math
import bmesh
import bpy
from mathutils import Vector

WHEELS = {
    "FL": (-0.80, -1.396, 0.335),
    "FR": (0.80, -1.396, 0.335),
    "RL": (-0.80, 1.42, 0.335),
    "RR": (0.80, 1.42, 0.335),
}

SEG = 16                      # tyre / bead segments
BEAD_R = 0.205
BEAD_X = 0.104                # local |x| of tyre bead rings
HALF_W = 0.1175               # tyre half width (0.235)
TYRE_R = 0.335

# tyre profile (x outward, r), outer bead -> tread -> inner bead (closed by
# an inner cylinder at the bead radius)
_TYRE_HALF = [
    (BEAD_X, BEAD_R),
    (HALF_W, 0.245),          # sidewall bulge
    (HALF_W, 0.310),          # shoulder start
    (HALF_W - 0.025, TYRE_R), # shoulder chamfer -> flat tread
]
TYRE_PROFILE = _TYRE_HALF + [(-x, r) for (x, r) in reversed(_TYRE_HALF)]

# rim
FACE_X = 0.090                # rim face plane (0.0275 inboard of tyre plane)
SLOT_DEPTH = 0.015
LIP = [(BEAD_X, BEAD_R), (0.107, 0.193), (0.101, 0.183), (FACE_X, 0.180)]
R_FACE_A = 0.170              # 24-loop just inside the lip
R_SLOT_O = 0.160
R_SLOT_I = 0.112
HUB_X, R_HUB = 0.097, 0.098
CAP = [(HUB_X, 0.046), (0.106, 0.044), (0.112, 0.029)]
CAP_TIP_X = 0.1145
CAP_SEG = 12
N_SLOTS = 12
SLOT_HALF_O = 11.0            # slot half-angle at outer edge (trapezoid:
SLOT_HALF_I = 8.0             # wider outside, spokes wider inside)
LUG_R, LUG_SIZE, N_LUGS = 0.068, 0.0105, 5
LUG_X0, LUG_X1 = HUB_X - 0.003, 0.109


def _ang16(k):
    return math.radians(-90.0 + k * 360.0 / SEG)   # vertex k=0 straight down


def _ring(bm, x, r, angs):
    return [bm.verts.new((x, r * math.cos(a), r * math.sin(a))) for a in angs]


def _band(bm, a, b, mat):
    n = len(a)
    out = []
    for i in range(n):
        j = (i + 1) % n
        f = bm.faces.new((a[i], a[j], b[j], b[i]))
        f.material_index = mat
        out.append(f)
    return out


def _zipper(bm, A, angA, B, angB, mat):
    """Triangulate the flat annulus between loops of different counts."""
    two_pi = 2 * math.pi
    a0 = angA[0]
    relA = [((t - a0) % two_pi) for t in angA]
    relB = [((t - a0) % two_pi) for t in angB]
    order = sorted(range(len(B)), key=lambda k: relB[k])
    B = [B[k] for k in order]
    relB = [relB[k] for k in order]
    n, m = len(A), len(B)
    i = j = 0
    while i < n or j < m:
        na = relA[i + 1] if i + 1 < n else two_pi
        nb = relB[j + 1] if j + 1 < m else relB[0] + two_pi
        if j >= m or (i < n and na <= nb):
            f = bm.faces.new((A[i % n], A[(i + 1) % n], B[j % m]))
            i += 1
        else:
            f = bm.faces.new((A[i % n], B[(j + 1) % m], B[j % m]))
            j += 1
        f.material_index = mat


def _orient(bm, sign_by_comp):
    """Make normals consistent, then per connected component make the
    area-weighted normal x point the requested way (+1 / -1)."""
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    seen = set()
    for f0 in bm.faces:
        if f0.index in seen:
            continue
        comp, stack = [], [f0]
        seen.add(f0.index)
        while stack:
            f = stack.pop()
            comp.append(f)
            for e in f.edges:
                for g in e.link_faces:
                    if g.index not in seen:
                        seen.add(g.index)
                        stack.append(g)
        want = sign_by_comp(comp)
        sx = sum(f.normal.x * f.calc_area() for f in comp)
        if sx * want < 0:
            bmesh.ops.reverse_faces(bm, faces=comp)


def _finish(bm, name, mats, M, coll, loc, side):
    if side < 0:
        for v in bm.verts:
            v.co.x = -v.co.x
        bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    bm.normal_update()
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for k in mats:
        me.materials.append(M[k])
    me.shade_smooth()
    me.set_sharp_from_angle(angle=math.radians(30.0))
    ob = bpy.data.objects.new(name, me)
    ob.location = loc
    coll.objects.link(ob)
    return ob


def _tyre_bm():
    bm = bmesh.new()
    angs = [_ang16(k) for k in range(SEG)]
    rings = [_ring(bm, x, r, angs) for (x, r) in TYRE_PROFILE]
    for a, b in zip(rings, rings[1:] + rings[:1]):
        _band(bm, a, b, 0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])  # closed solid
    return bm


def _rim_bm():
    CHROME, RIM, DARK = 0, 1, 2
    bm = bmesh.new()
    a16 = [_ang16(k) for k in range(SEG)]
    lip = [_ring(bm, x, r, a16) for (x, r) in LIP]
    for a, b in zip(lip, lip[1:]):
        _band(bm, a, b, CHROME)
    f16 = lip[-1]

    # 24-vertex loops: slot i centred on 30*i deg (+15 so a spoke is on top)
    def slot_angs(half):
        out = []
        for i in range(N_SLOTS):
            c = 15.0 + i * 360.0 / N_SLOTS
            out += [math.radians(c - half), math.radians(c + half)]
        return out

    a24 = slot_angs(SLOT_HALF_O)
    LA = _ring(bm, FACE_X, R_FACE_A, a24)
    _zipper(bm, f16, a16, LA, a24, RIM)
    LB = _ring(bm, FACE_X, R_SLOT_O, a24)
    _band(bm, LA, LB, RIM)
    a24 = slot_angs(SLOT_HALF_I)
    LC = _ring(bm, FACE_X, R_SLOT_I, a24)
    n = len(a24)
    for k in range(n):
        k1 = (k + 1) % n
        if k % 2 == 1:          # spoke between slots
            f = bm.faces.new((LB[k], LB[k1], LC[k1], LC[k]))
            f.material_index = RIM
            continue
        # slot: trapezoid pocket pushed in
        q = [LB[k], LB[k1], LC[k1], LC[k]]
        d = [bm.verts.new(v.co - Vector((SLOT_DEPTH, 0, 0))) for v in q]
        for e in range(4):
            e1 = (e + 1) % 4
            f = bm.faces.new((q[e], q[e1], d[e1], d[e]))
            f.material_index = DARK
        f = bm.faces.new(d)
        f.material_index = DARK
    LD = _ring(bm, HUB_X, R_HUB, a24)
    _band(bm, LC, LD, RIM)
    a12 = [math.radians(15.0 + k * 30.0) for k in range(CAP_SEG)]
    cap = [_ring(bm, x, r, a12) for (x, r) in CAP]
    _zipper(bm, LD, a24, cap[0], a12, RIM)
    for a, b in zip(cap, cap[1:]):
        _band(bm, a, b, CHROME)
    tip = bm.verts.new((CAP_TIP_X, 0.0, 0.0))
    for k in range(CAP_SEG):
        f = bm.faces.new((cap[-1][k], cap[-1][(k + 1) % CAP_SEG], tip))
        f.material_index = CHROME

    # 5 hex lug nuts, base sunk 3 mm into the hub
    for i in range(N_LUGS):
        t = math.radians(90.0 + i * 360.0 / N_LUGS)
        cy, cz = LUG_R * math.cos(t), LUG_R * math.sin(t)
        hs = [math.radians(30.0 + 60.0 * h) + t for h in range(6)]
        lo = [bm.verts.new((LUG_X0, cy + LUG_SIZE * math.cos(h), cz + LUG_SIZE * math.sin(h))) for h in hs]
        hi = [bm.verts.new((LUG_X1, cy + LUG_SIZE * 0.8 * math.cos(h), cz + LUG_SIZE * 0.8 * math.sin(h))) for h in hs]
        _band(bm, lo, hi, CHROME)
        f = bm.faces.new(hi)
        f.material_index = CHROME

    # back disc closing against the inner tyre bead
    back = _ring(bm, -BEAD_X, BEAD_R, a16)
    c = bm.verts.new((-BEAD_X, 0.0, 0.0))
    for k in range(SEG):
        f = bm.faces.new((back[k], back[(k + 1) % SEG], c))
        f.material_index = DARK

    bm.faces.index_update()
    _orient(bm, lambda comp: -1 if all(abs(v.co.x + BEAD_X) < 1e-6 for f in comp for v in f.verts) else 1)
    return bm


def build(M, coll):
    objs = []
    for tag, (x, y, z) in WHEELS.items():
        side = 1 if x > 0 else -1
        objs.append(_finish(_tyre_bm(), "Tyre_" + tag, ["rubber"], M, coll, (x, y, z), side))
        objs.append(_finish(_rim_bm(), "Rim_" + tag, ["chrome", "rim", "dark"], M, coll, (x, y, z), side))
    return objs
