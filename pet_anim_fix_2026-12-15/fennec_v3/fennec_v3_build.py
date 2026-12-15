# Fennec v3 - built on MEASURED pack wolf/kitsune proportions (wf_parts.json / kt_parts.json), own fennec design on top.
# Pack frame: local Y up, -Z forward, X sideways (left = -X). Ground Y = G (same as the pack wolf).
# Measured wolf: head cube 1.56w x 1.34h x 1.34d (34% of height, wider than the body), eyes = white frame 0.12 proud with a
# pupil filling it to a 0.05 border, muzzle box + nose block on top + chin under a dark gap with fangs, ears thick 0.3 leaves
# rooted into the head top, ruff = tilted chunky slabs, body 1.46w, legs only 23% of height, paws 0.55w x 0.9 long sticking forward.
# Fennec changes (our design): ears 1.8x taller and flared, bigger eyes with a dark tear line, cream face + white chest,
# sandy palette, one huge bushy tail with a dark tip, slightly smaller muzzle.
import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())

G = -1.98
SAND = "#e6bd85"; BACK = "#c7975a"; CREAM = "#f6e6c9"; WHITE = "#fbf6ee"; EAR_IN = "#e8a89c"; EYE = "#f4f4f4"
PUPIL = "#16120f"; NOSE = "#2a1f1a"; MOUTH = "#5a2a1c"; TIP = "#3b2a20"; TEAR = "#8a5e3c"; FANG = "#f7f2e4"; PAW = "#f1dcb6"


def sym(pts):
    return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]


def cbox(p, x0, x1, y0, y1, z0, z1, col, c=0.08, mirror=False):
    """box with every edge chamfered by c - the pack's soft-cornered block"""
    pts = []
    for x in (x0, x1):
        for y in (y0, y1):
            for z in (z0, z1):
                sx = c if x == x0 else -c; sy = c if y == y0 else -c; sz = c if z == z0 else -c
                pts += [(x + sx, y, z + sz), (x, y + sy, z + sz), (x + sx, y + sy, z)]
    p.hull(pts, col, mirror)


def build(coll, matrix, name):
    p = Pet()
    # ---------------- head: big chamfered cube, faceted crown, cream lower face by knife cut
    hx, hy0, hy1, hz0, hz1 = 0.82, -0.2, 1.12, -2.25, -0.93
    p.hull(sym([(hx, hy0, hz0 + 0.1), (hx, hy0, hz1 - 0.05), (hx - 0.08, hy0 - 0.06, hz0 + 0.18), (hx - 0.08, hy0 - 0.06, hz1 - 0.12),
                (hx, 0.85, hz0), (hx, 0.85, hz1), (0.6, hy1, hz0 + 0.18), (0.6, hy1, hz1 - 0.12), (0.3, hy1 + 0.08, -1.55)]), SAND)
    head = p.last
    p.knife(head, [((0, 0.28, 0), (0, 1, 0))], lambda c: CREAM if (c.y < 0.28 and c.z < -1.35) else SAND)
    # ---------------- eyes: big slanted frames flush on the head front, pupil fills to an even border, dark tear line under
    for s in (1, -1):
        fr = [(s * 0.1, 0.36), (s * 0.6, 0.4), (s * 0.6, 0.96), (s * 0.12, 0.88)]
        pu = [(s * 0.16, 0.42), (s * 0.54, 0.46), (s * 0.54, 0.9), (s * 0.18, 0.83)]
        p.hull([(x, y, z) for x, y in fr for z in (hz0, hz0 - 0.05)], EYE)
        p.hull([(x, y, z) for x, y in pu for z in (hz0 - 0.05, hz0 - 0.08)], PUPIL)
        p.hull([(x, y, z) for x, y in [(s * 0.1, 0.3), (s * 0.2, 0.32), (s * 0.3, 0.05), (s * 0.22, 0.03)] for z in (hz0, hz0 - 0.03)], TEAR)
    # ---------------- muzzle (wolf construction, a touch finer): snout box, nose block on top, chin under a dark gap, fangs
    cbox(p, -0.33, 0.33, -0.12, 0.3, -2.82, -2.1, CREAM, c=0.06)
    for f in p.last:
        if f.normal.y < -0.8: p._tag([f], MOUTH)
    cbox(p, -0.12, 0.12, 0.16, 0.38, -2.92, -2.64, NOSE, c=0.04)
    cbox(p, -0.27, 0.27, -0.4, -0.18, -2.6, -2.1, CREAM, c=0.05)
    for f in p.last:
        if f.normal.y > 0.8: p._tag([f], MOUTH)
    p.box((0.18, 0.26), (-0.3, -0.1), (-2.62, -2.55), FANG, mirror=True)
    # ---------------- ears: the fennec signature - tall thick leaves rooted INTO the head top, flared out, chamfered tip,
    #                  pink bowl recessed into the front face
    for s in (1, -1):
        p.hull([(s * 0.16, 0.8, -1.72), (s * 0.84, 0.8, -1.72), (s * 0.16, 0.8, -1.38), (s * 0.84, 0.8, -1.38),
                (s * 0.95, 1.9, -1.66), (s * 0.95, 1.9, -1.4), (s * 0.3, 1.9, -1.66), (s * 0.3, 1.9, -1.4),
                (s * 0.92, 2.78, -1.6), (s * 1.16, 2.78, -1.6), (s * 0.92, 2.78, -1.44), (s * 1.16, 2.78, -1.44)], SAND)
        front = [f for f in p.last if f.normal.z < -0.7]
        if front: p.inset(front, 0.1, -0.08, EAR_IN, SAND)
    # ---------------- ruff: chunky tilted slabs (wolf), white, wrapping the neck under the head
    cbox(p, -0.6, 0.6, -1.0, -0.05, -2.02, -1.3, WHITE, c=0.16)          # chunky chest fluff, pokes out under the chin
    cbox(p, -0.45, 0.45, -1.22, -0.7, -1.85, -1.3, WHITE, c=0.12)        # second step lower = layered fur, not a flat bib
    # ---------------- body: compact chamfered barrel + darker saddle shell
    p.prism_x([(-0.9, -1.62), (-1.07, -1.4), (-1.07, 0.85), (-0.9, 1.02), (0.25, 1.02), (0.4, 0.85), (0.4, -1.35), (0.25, -1.62)], -0.72, 0.72, SAND)
    body = p.last
    p.knife(body, [((0, -0.8, 0), (0, 1, 0))], lambda c: CREAM if c.y < -0.8 else SAND)
    p.hull(sym([(0.6, 0.3, -1.3), (0.6, 0.3, 0.85), (0.48, 0.52, -1.1), (0.48, 0.52, 0.7)]), BACK)
    # ---------------- legs: short thick columns (23% of height), front straight, hind with a chunky thigh shell
    for s in (1, -1):
        cbox(p, s * 0.4 if s > 0 else -0.78, 0.78 if s > 0 else -0.4, -1.8, -0.62, -1.32, -0.62, SAND, c=0.05)
        cbox(p, s * 0.3 if s > 0 else -0.88, 0.88 if s > 0 else -0.3, -1.0, 0.15, 0.05, 0.95, SAND, c=0.12)
        cbox(p, s * 0.38 if s > 0 else -0.8, 0.8 if s > 0 else -0.38, -1.8, -0.85, 0.28, 0.86, SAND, c=0.05)
        # paws: wide flat slabs sticking forward (wolf: 0.55 x 0.23 x 0.9)
        cbox(p, s * 0.31 if s > 0 else -0.86, 0.86 if s > 0 else -0.31, G, G + 0.23, -1.65, -0.74, PAW, c=0.05)
        cbox(p, s * 0.31 if s > 0 else -0.86, 0.86 if s > 0 else -0.31, G, G + 0.23, -0.08, 0.82, PAW, c=0.05)
    # ---------------- tail: one huge bushy fennec tail, thick bent segments running INTO a dark tip
    secs = [(0.85, 0.05, 0.75, 0.36), (1.75, 0.0, 1.0, 0.5), (2.6, -0.25, 0.8, 0.48), (3.15, -0.6, 0.35, 0.38)]
    for (z0, b0, t0, w0), (z1, b1, t1, w1) in zip(secs, secs[1:]):
        p.hull(sym([(w0, b0, z0), (w0, t0, z0), (w1, b1, z1), (w1, t1, z1)]), SAND)
    p.hull(sym([(0.4, -0.72, 2.95), (0.4, 0.42, 2.95), (0.3, -0.85, 3.55), (0.3, -0.1, 3.6), (0.12, -0.6, 3.75)]), TIP)
    return p.build(name, coll, matrix)


BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.35, 0.4), (0, -0.35, -0.9), "root"),
    "neck": ((0, 0.0, -1.1), (0, 0.35, -1.5), "body"),
    "head": ((0, 0.35, -1.5), (0, 1.2, -1.5), "neck"),
    "jaw": ((0, -0.28, -2.1), (0, -0.28, -2.6), "head"),
    "ear_L": ((-0.5, 0.9, -1.55), (-1.0, 2.75, -1.55), "head"),
    "ear_R": ((0.5, 0.9, -1.55), (1.0, 2.75, -1.55), "head"),
    "tail_1": ((0, 0.4, 0.85), (0, 0.5, 1.75), "body"),
    "tail_2": ((0, 0.5, 1.75), (0, 0.1, 3.2), "tail_1"),
    "fleg_L": ((-0.59, -0.75, -0.97), (-0.59, G, -0.97), "body"),
    "fleg_R": ((0.59, -0.75, -0.97), (0.59, G, -0.97), "body"),
    "bleg_L": ((-0.59, -0.55, 0.55), (-0.59, G, 0.55), "body"),
    "bleg_R": ((0.59, -0.55, 0.55), (0.59, G, 0.55), "body"),
}


def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]
    if mn[1] < -1.7 or (mx[1] < -0.55 and abs(c[0]) > 0.3 and mn[1] < -1.5):   # paws, lower legs
        return ("fleg_" if c[2] < -0.3 else "bleg_") + ("L" if c[0] < 0 else "R")
    if abs(c[0]) > 0.3 and -1.05 < mn[1] < -0.9 and mx[1] > 0.1 and c[2] > 0:  # hind thigh shell
        return "bleg_" + ("L" if c[0] < 0 else "R")
    if c[1] > 1.5 and abs(c[0]) > 0.3: return "ear_L" if c[0] < 0 else "ear_R"
    if c[2] > 2.4: return "tail_2"
    if c[2] > 1.1 and c[1] > -0.2: return "tail_1"
    if mx[1] < -0.15 and c[2] < -2.1: return "jaw"
    if c[2] < -1.0 and mn[1] > -0.45 and mx[1] > 0.3: return "head"
    if c[2] < -2.05: return "head"                                            # eyes, nose, tear lines, fangs
    return "body"
