"""Cuda 1970 v2 - tail panel parts: taillights, licence plate, fuel cap.

build(M, coll) -> [Taillight_L, Taillight_R, Plate, FuelCap]

Mount: recessed tail panel opening x[-0.90, 0.90], z[0.555, 0.775], black
back face on y = 2.455, body tail face y = 2.485 (car front toward -Y).
Every part has its back face exactly on y = 2.455 and stays below y = 2.482.
Mirror-symmetric except the fuel cap, which sits at x = -0.52 (image-right in
the rear view, next to the 'cudo badge; viewed from behind, image right = -X).
"""
import math

import bmesh
import bpy

Y0 = 2.455          # black back face of the recess
Y_FRAME = 2.478     # chrome taillight surround front
Y_DIV = 2.4765      # chrome divider strips front
Y_LENS = 2.475      # red lens front
Y_REV = 2.4745      # white reverse lens front
Y_PLATE = 2.468     # plate face
Y_PFRAME = 2.471    # plate frame front
Y_CAP = 2.470       # fuel cap rim front
Y_CAP_C = 2.474     # fuel cap raised centre front

# taillight layout (positive-x side, mirrored for the other)
TX0, TX1 = 0.57, 0.88       # outer box x
TZ0, TZ1 = 0.585, 0.745     # outer box z
RIM = 0.012                 # chrome surround width
REV_X1 = 0.635              # reverse column ends here (inner end)
VDIV = 0.008                # vertical divider width (reverse | red)
HDIV = 0.008                # horizontal divider height
LENS_TILT = 0.005           # red lens top edge set back by this much


def _box(bm, x0, x1, y0, y1, z0, z1, mat):
    """Axis-aligned box, 6 quads, all with material index mat."""
    vs = [bm.verts.new(c) for c in (
        (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
    quads = ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
             (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))
    for q in quads:
        f = bm.faces.new([vs[i] for i in q])
        f.material_index = mat
        f.smooth = False
    return vs


def _frame(bm, x0, x1, z0, z1, w, y0, y1, mat):
    """Rectangular ring (picture frame) of width w, as 4 boxes."""
    _box(bm, x0, x1, y0, y1, z1 - w, z1, mat)          # top
    _box(bm, x0, x1, y0, y1, z0, z0 + w, mat)          # bottom
    _box(bm, x0, x0 + w, y0, y1, z0 + w, z1 - w, mat)  # one side
    _box(bm, x1 - w, x1, y0, y1, z0 + w, z1 - w, mat)  # other side


def _disc(bm, cx, cz, r, y0, y1, segs, mat):
    """Cylinder along +Y: smooth sides, flat triangle-fan caps, sharp rims."""
    back, front = [], []
    for i in range(segs):
        a = 2.0 * math.pi * i / segs
        x, z = cx + r * math.cos(a), cz + r * math.sin(a)
        back.append(bm.verts.new((x, y0, z)))
        front.append(bm.verts.new((x, y1, z)))
    cb = bm.verts.new((cx, y0, cz))
    cf = bm.verts.new((cx, y1, cz))
    for i in range(segs):
        j = (i + 1) % segs
        # winding chosen so normals point outward (no recalc needed)
        s = bm.faces.new((back[i], front[i], front[j], back[j]))
        s.material_index, s.smooth = mat, True
        fb = bm.faces.new((cb, back[i], back[j]))
        ff = bm.faces.new((cf, front[j], front[i]))
        for f in (fb, ff):
            f.material_index, f.smooth = mat, True
    bm.edges.ensure_lookup_table()
    rim = set(back) | set(front)
    for e in bm.edges:
        a, b = e.verts
        if a in rim and b in rim and abs(a.co.y - b.co.y) < 1e-9:
            e.smooth = False   # sharp cap rims
    return cb, cf


def _finish(bm, name, mats, coll):
    bm.normal_update()
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    return ob


def _taillight(name, side, M, coll):
    """side = +1 or -1. Materials: 0 chrome, 1 red, 2 white."""
    bm = bmesh.new()
    s = side

    def X(a, b):
        return (min(s * a, s * b), max(s * a, s * b))

    # chrome surround
    ix0, ix1 = TX0 + RIM, TX1 - RIM
    iz0, iz1 = TZ0 + RIM, TZ1 - RIM
    for (a, b, c, d) in (
            (TX0, TX1, TZ1 - RIM, TZ1), (TX0, TX1, TZ0, TZ0 + RIM),
            (TX0, TX0 + RIM, iz0, iz1), (TX1 - RIM, TX1, iz0, iz1)):
        xa, xb = X(a, b)
        _box(bm, xa, xb, Y0, Y_FRAME, c, d, 0)

    # rows: 3 bands separated by 2 horizontal dividers
    bh = (iz1 - iz0 - 2 * HDIV) / 3.0
    rows = []
    z = iz0
    for i in range(3):
        rows.append((z, z + bh))
        z += bh
        if i < 2:
            xa, xb = X(ix0, ix1)
            _box(bm, xa, xb, Y0, Y_DIV, z, z + HDIV, 0)   # chrome divider
            z += HDIV

    # vertical chrome divider between reverse column and red bands
    xa, xb = X(REV_X1, REV_X1 + VDIV)
    _box(bm, xa, xb, Y0, Y_DIV, iz0, iz1, 0)

    for (z0, z1) in rows:
        xa, xb = X(ix0, REV_X1)
        _box(bm, xa, xb, Y0, Y_REV, z0, z1, 2)                 # white reverse cell
        xa, xb = X(REV_X1 + VDIV, ix1)
        vs = _box(bm, xa, xb, Y0, Y_LENS, z0, z1, 1)           # red band
        # tilt the lens face slightly downward (top edge set back) so each
        # band catches light like the ribbed 1970 lens; stays a planar quad
        for v in (vs[6], vs[7]):
            v.co.y -= LENS_TILT

    return _finish(bm, name, (M['chrome'], M['red'], M['white']), coll)


def _plate(M, coll):
    """Materials: 0 white plate, 1 chrome frame."""
    bm = bmesh.new()
    W, Z0, Z1, F = 0.16, 0.585, 0.705, 0.008
    _box(bm, -W + F, W - F, Y0, Y_PLATE, Z0 + F, Z1 - F, 0)
    _frame(bm, -W, W, Z0, Z1, F, Y0, Y_PFRAME, 1)
    return _finish(bm, 'Plate', (M['white'], M['chrome']), coll)


def _fuel_cap(M, coll):
    """Round chrome cap at x = -0.52 (badge side), r 0.028, with raised centre."""
    bm = bmesh.new()
    cx, cz = -0.52, 0.638
    _disc(bm, cx, cz, 0.028, Y0, Y_CAP, 16, 0)
    cb, _ = _disc(bm, cx, cz, 0.016, Y_CAP, Y_CAP_C, 12, 0)
    # the raised centre's back cap is hidden against the rim front: remove it
    bmesh.ops.delete(bm, geom=[cb], context='VERTS')
    return _finish(bm, 'FuelCap', (M['chrome'],), coll)


def build(M, coll):
    objs = [
        _taillight('Taillight_L', -1, M, coll),
        _taillight('Taillight_R', +1, M, coll),
        _plate(M, coll),
        _fuel_cap(M, coll),
    ]
    return objs
