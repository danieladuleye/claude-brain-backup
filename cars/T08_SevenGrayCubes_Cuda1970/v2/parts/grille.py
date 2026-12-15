"""Front grille insert + headlights for the low-poly 1970 Plymouth Hemi 'Cuda (v2).

build(M, coll) -> [Grille, Headlight_L, Headlight_R]

Mount (supplied by the body): body front face y = -2.215, recessed opening
x in [-0.84, 0.84], z in [0.585, 0.785], black back face y = -2.175.
Everything here lives inside that box: back faces exactly on y = -2.175,
nothing in front of y = -2.212.

Headlight note: the brief asked for centre (0.755, 0.675) with bezel R 0.098,
but that pokes past the opening (x 0.853 > 0.84, z 0.577 < 0.585). The centre
and radii below are the largest that fit the opening while staying close to the
brief and to front_grid.png.
"""
import math
import bmesh

# --- mount -----------------------------------------------------------------
Y_BACK = -2.175          # opening back plane (black, body-provided)
Y_LIMIT = -2.212         # nothing may be further forward (more negative)
X_MAX = 0.84
Z_MIN, Z_MAX = 0.585, 0.785

# --- grille ----------------------------------------------------------------
FIN_HALF = 0.02          # centre fin half width (total 0.04)
FIN_FRONT = -2.205
PX0, PX1 = 0.03, 0.64    # panel |x| range (frame outer edge)
PZ0, PZ1 = 0.60, 0.77    # panel z range (frame outer edge)
FRAME_W = 0.012          # frame bar width
FRAME_FRONT = -2.204
SLATS = 10
SLAT_T = 0.0055          # slat thickness (z)
SLAT_FRONT = -2.200
VBARS = 3
VBAR_W = 0.004
VBAR_FRONT = -2.196      # set back behind slat fronts -> "faint"

# --- headlights ------------------------------------------------------------
HL_X = 0.745
HL_Z = 0.680
LENS_R = 0.077
BEZEL_R = 0.093
SEGS = 16
LENS_RIM_Y = -2.199      # lens edge (sits inside the bezel lip)
LENS_DOME_Y = -2.2055    # lens centre (front-most point of lens)
BEZEL_LIP_Y = -2.2085    # bezel crown (front-most point overall)


def _box(bm, x0, x1, y0, y1, z0, z1, mat):
    """Axis-aligned box; y0 front (more negative), y1 back."""
    v = [bm.verts.new(c) for c in (
        (x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1),
        (x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1))]
    faces = (
        (0, 1, 2, 3),  # front (-y); back face omitted: it sits on the black back plane
        (4, 0, 3, 7),  # -x
        (1, 5, 6, 2),  # +x
        (3, 2, 6, 7),  # top
        (4, 5, 1, 0),  # bottom
    )
    for f in faces:
        bm.faces.new([v[i] for i in f]).material_index = mat


def _new_obj(bpy, name, bm, mats, coll, smooth_faces=None):
    me = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    if smooth_faces is not None:
        for p in me.polygons:
            p.use_smooth = smooth_faces(p)
        try:
            me.set_sharp_from_angle(angle=math.radians(30))
        except Exception:
            pass
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    return ob


def _build_grille(bpy, M, coll):
    bm = bmesh.new()
    PAINT, CHROME = 0, 1

    # centre fin: full opening height, paint
    _box(bm, -FIN_HALF, FIN_HALF, FIN_FRONT, Y_BACK, Z_MIN, Z_MAX, PAINT)

    for s in (-1.0, 1.0):
        def X(a, b):
            return (min(s * a, s * b), max(s * a, s * b))

        # chrome surround frame (4 bars, mitred by overlap-free layout)
        x0, x1 = X(PX0, PX1)
        _box(bm, x0, x1, FRAME_FRONT, Y_BACK, PZ1 - FRAME_W, PZ1, CHROME)        # top
        _box(bm, x0, x1, FRAME_FRONT, Y_BACK, PZ0, PZ0 + FRAME_W, CHROME)        # bottom
        xa, xb = X(PX0, PX0 + FRAME_W)
        _box(bm, xa, xb, FRAME_FRONT, Y_BACK, PZ0 + FRAME_W, PZ1 - FRAME_W, CHROME)  # inner side
        xa, xb = X(PX1 - FRAME_W, PX1)
        _box(bm, xa, xb, FRAME_FRONT, Y_BACK, PZ0 + FRAME_W, PZ1 - FRAME_W, CHROME)  # outer side

        # horizontal slats: span frame side to frame side, run back to the back plane
        ix0, ix1 = PX0 + FRAME_W, PX1 - FRAME_W
        iz0, iz1 = PZ0 + FRAME_W, PZ1 - FRAME_W
        sx0, sx1 = X(ix0, ix1)
        pitch = (iz1 - iz0) / SLATS
        for i in range(SLATS):
            zc = iz0 + pitch * (i + 0.5)
            _box(bm, sx0, sx1, SLAT_FRONT, Y_BACK, zc - SLAT_T / 2, zc + SLAT_T / 2, CHROME)

        # faint vertical bars: top frame bar to bottom frame bar
        for j in range(VBARS):
            xc = ix0 + (ix1 - ix0) * (j + 1) / (VBARS + 1)
            vx0, vx1 = X(xc - VBAR_W / 2, xc + VBAR_W / 2)
            _box(bm, vx0, vx1, VBAR_FRONT, Y_BACK, iz0, iz1, CHROME)

    return _new_obj(bpy, "Grille", bm, [M["paint"], M["chrome"]], coll)


def _ring(bm, cx, cz, r, y):
    out = []
    for k in range(SEGS):
        a = 2 * math.pi * k / SEGS
        out.append(bm.verts.new((cx + r * math.cos(a), y, cz + r * math.sin(a))))
    return out


def _bridge(bm, ra, rb, mat, flip=False):
    """Quad band between two rings. Rings run CCW seen from the front (-y), so
    unflipped: ra outer -> rb inner faces -y; ra front -> rb back faces inward."""
    n = len(ra)
    for k in range(n):
        k2 = (k + 1) % n
        q = [ra[k], ra[k2], rb[k2], rb[k]]
        if flip:
            q.reverse()
        bm.faces.new(q).material_index = mat


def _fan(bm, ring, centre, mat, flip=False):
    n = len(ring)
    for k in range(n):
        t = [centre, ring[k], ring[(k + 1) % n]]
        if flip:
            t.reverse()
        bm.faces.new(t).material_index = mat


def _build_headlight(bpy, M, coll, side):
    name = "Headlight_R" if side > 0 else "Headlight_L"
    cx, cz = side * HL_X, HL_Z
    bm = bmesh.new()
    LAMP, CHROME, BLACK = 0, 1, 2

    # bezel: lathe profile (radius, y) from the lens edge out to the back plane
    prof = [
        (LENS_R, LENS_RIM_Y),
        (LENS_R, -2.2065),
        (LENS_R + 0.007, BEZEL_LIP_Y),
        (BEZEL_R - 0.004, -2.2075),
        (BEZEL_R, -2.2040),
        (BEZEL_R, Y_BACK),
    ]
    rings = [_ring(bm, cx, cz, r, y) for r, y in prof]
    for a, b in zip(rings, rings[1:]):
        _bridge(bm, a, b, CHROME, flip=True)   # inner->outer: flipped = forward/outward

    # black cup behind the lens (inside the bezel), closed at the back plane
    c0 = _ring(bm, cx, cz, LENS_R - 0.001, LENS_RIM_Y + 0.0008)
    c1 = _ring(bm, cx, cz, 0.055, Y_BACK)
    _bridge(bm, c1, c0, BLACK, flip=True)      # faces inward/forward
    _fan(bm, c1, bm.verts.new((cx, Y_BACK, cz)), BLACK)

    # domed lens: rim shared with the bezel's inner edge, 2 rings + centre fan
    lr = [rings[0]]
    for t in (0.66, 0.33):
        r = LENS_R * t
        y = LENS_RIM_Y + (LENS_DOME_Y - LENS_RIM_Y) * (1 - t * t)
        lr.append(_ring(bm, cx, cz, r, y))
    for a, b in zip(lr, lr[1:]):
        _bridge(bm, a, b, LAMP)                # outer->inner: faces forward
    _fan(bm, lr[-1], bm.verts.new((cx, LENS_DOME_Y, cz)), LAMP)

    ob = _new_obj(bpy, name, bm, [M["lamp"], M["chrome"], M["black"]], coll,
                  smooth_faces=lambda p: True)
    return ob


def build(M, coll):
    import bpy
    objs = [_build_grille(bpy, M, coll)]
    objs.append(_build_headlight(bpy, M, coll, -1))
    objs.append(_build_headlight(bpy, M, coll, +1))
    return objs


def check_bounds(objs, eps=1e-6):
    """Return list of violation strings (empty == OK)."""
    bad = []
    for ob in objs:
        mw = ob.matrix_world
        ymax = -1e9
        for v in ob.data.vertices:
            p = mw @ v.co
            ymax = max(ymax, p.y)
            if abs(p.x) > X_MAX + eps:
                bad.append(f"{ob.name}: x {p.x:.4f}")
            if p.z < Z_MIN - eps or p.z > Z_MAX + eps:
                bad.append(f"{ob.name}: z {p.z:.4f}")
            if p.y < Y_LIMIT - eps or p.y > Y_BACK + eps:
                bad.append(f"{ob.name}: y {p.y:.4f}")
        if abs(ymax - Y_BACK) > eps:
            bad.append(f"{ob.name}: back not on y={Y_BACK} (max y {ymax:.4f})")
    return bad
