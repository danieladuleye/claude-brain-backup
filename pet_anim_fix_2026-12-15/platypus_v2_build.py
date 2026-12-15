# Platypus v2 - replaces Antigravity's shoebox. Pack grammar: chamfered two-shell body, big head block with the eyes on
# the front face, a real duck bill with a jaw gap, splayed stubby legs with split webbed feet, flat beaver paddle tail.
# Pet frame: local Y up, -Z forward, X sideways (left = -X). Ground at Y = G.
import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())

G = -1.3
FUR = "#8a5a36"; BELLY = "#caa07a"; BACK = "#6b4326"; BILL = "#3d424b"; MOUTH = "#5a2a1c"; FEET = "#4b505a"
WHITE = "#f4f4f4"; PUPIL = "#16120f"; TAIL = "#5c3a22"


def sym(pts):
    return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]


def build(coll, matrix, name):
    p = Pet()
    # body: low wide barrel, rounded with chamfers, belly lighter by knife
    p.prism_x([(-0.85, -1.2), (-1.0, -0.9), (-1.0, 1.05), (-0.8, 1.35), (0.05, 1.4), (0.3, 1.1), (0.35, -0.9), (0.1, -1.25)], -0.98, 0.98, FUR)
    p.last = [f for f in p.bm.faces]
    p.knife(p.last, [((0, -0.72, 0), (0, 1, 0))], lambda c: BELLY if c.y < -0.72 else FUR)
    p.hull(sym([(0.78, 0.25, -0.95), (0.78, 0.25, 1.25), (0.6, 0.52, -0.75), (0.6, 0.55, 1.05)]), BACK)        # back saddle shell
    # head: big block, narrower on top, sunk into the body front
    p.hull(sym([(0.86, -0.95, -2.3), (0.86, -0.95, -0.95), (0.74, 0.45, -2.2), (0.74, 0.45, -1.05)]), FUR)
    # bill: wide rounded upper bill overhanging a narrower lower bill, dark mouth line between (real jaw gap)
    up = [(0.6, -0.5, -2.25), (0.6, -0.22, -2.25), (0.66, -0.52, -2.9), (0.66, -0.3, -2.9), (0.52, -0.55, -3.35), (0.5, -0.36, -3.35), (0.25, -0.57, -3.55), (0.25, -0.4, -3.55)]
    p.hull(sym(up), BILL)
    for f in p.last:
        if f.normal.y < -0.8: p._tag([f], MOUTH)
    p.hull(sym([(0.48, -0.82, -2.25), (0.48, -0.6, -2.25), (0.5, -0.8, -3.0), (0.5, -0.62, -3.05), (0.3, -0.78, -3.3), (0.3, -0.62, -3.32)]), BILL)
    for f in p.last:
        if f.normal.y > 0.8: p._tag([f], MOUTH)
    p.box((0.12, 0.24), (-0.22, -0.19), (-3.2, -3.06), PUPIL, mirror=True)                                    # nostrils on top of the bill
    # eyes: on the head front above the bill, slanted inward, pupil inset with an even border
    for s in (1, -1):
        p.hull([(s * 0.18, -0.05, -2.3), (s * 0.66, 0.02, -2.3), (s * 0.62, 0.36, -2.3), (s * 0.2, 0.28, -2.3),
                (s * 0.18, -0.05, -2.34), (s * 0.66, 0.02, -2.34), (s * 0.62, 0.36, -2.34), (s * 0.2, 0.28, -2.34)], WHITE)
        p.hull([(s * 0.28, 0.02, -2.34), (s * 0.56, 0.07, -2.34), (s * 0.53, 0.29, -2.34), (s * 0.29, 0.23, -2.34),
                (s * 0.28, 0.02, -2.37), (s * 0.56, 0.07, -2.37), (s * 0.53, 0.29, -2.37), (s * 0.29, 0.23, -2.37)], PUPIL)
    # legs: stubby, splayed out to the sides, webbed feet split into three toes
    for z0, z1 in ((-1.05, -0.55), (0.6, 1.1)):
        for s in (1, -1):
            p.box((s * 0.62, s * 1.12), (G + 0.16, -0.75), (z0, z1), FUR)
            for i, (a, b) in enumerate(((0.55, 0.78), (0.82, 1.02), (1.06, 1.28))):
                p.box((s * a, s * b), (G, G + 0.18), (z0 - 0.35 + 0.05 * (i == 1) * -1, z1 - 0.05), FEET)
    # tail: flat beaver paddle, root runs INTO the body, broad then rounded end
    p.hull(sym([(0.6, -0.75, 1.0), (0.6, -0.05, 1.0), (0.8, -0.78, 2.2), (0.8, -0.25, 2.2)]), TAIL)
    p.hull(sym([(0.8, -0.78, 2.1), (0.8, -0.27, 2.1), (0.9, -0.82, 2.9), (0.9, -0.38, 2.9), (0.55, -0.84, 3.5), (0.55, -0.45, 3.5)]), TAIL)
    return p.build(name, coll, matrix)


BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.3, 0.3), (0, -0.3, -0.9), "root"),
    "head": ((0, -0.3, -1.1), (0, 0.5, -1.1), "body"),
    "jaw": ((0, -0.7, -2.25), (0, -0.7, -3.0), "head"),
    "tail_1": ((0, -0.45, 1.15), (0, -0.5, 2.2), "body"),
    "tail_2": ((0, -0.5, 2.2), (0, -0.62, 3.4), "tail_1"),
    "fleg_L": ((-0.87, -0.6, -0.8), (-0.87, G, -0.8), "body"),
    "fleg_R": ((0.87, -0.6, -0.8), (0.87, G, -0.8), "body"),
    "bleg_L": ((-0.87, -0.6, 0.85), (-0.87, G, 0.85), "body"),
    "bleg_R": ((0.87, -0.6, 0.85), (0.87, G, 0.85), "body"),
}


def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]
    if mx[1] < -0.7 and abs(c[0]) > 0.5 and mn[1] < -1.0:
        return ("fleg_" if c[2] < 0 else "bleg_") + ("L" if c[0] < 0 else "R")
    if c[2] > 2.15: return "tail_2"
    if c[2] > 1.4: return "tail_1"
    if mx[1] < -0.55 and c[2] < -2.2: return "jaw"
    if c[2] < -2.0 or (c[2] < -1.0 and mn[1] > -1.0 and mx[1] > 0.4): return "head"
    return "body"
