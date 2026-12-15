# Fennec v2 - replaces Antigravity's shoebox fennec. Own design in the pack grammar, built on the wolf's construction.
# Pet frame: local Y up, -Z forward, X sideways (left = -X). Ground at Y = G.
import bpy, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())

G = -2.0
FUR = "#e2b06c"; BACK = "#c98e4c"; CREAM = "#f6e7c9"; PINK = "#eea29a"; NOSE = "#2b1d16"; MOUTH = "#5a2a1c"
WHITE = "#f4f4f4"; PUPIL = "#16120f"; TIP = "#4a2f1d"; PAW = "#f1dcb4"


def sym(pts):
    return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]


def build(coll, matrix, name):
    p = Pet()
    # ---- body: chamfered barrel, chest pushed forward low, lighter belly by knife cut
    p.prism_x([(-0.85, -1.5), (-1.05, -1.2), (-1.05, 1.3), (-0.85, 1.6), (0.15, 1.6), (0.35, 1.35), (0.35, -1.15), (0.1, -1.55)], -0.8, 0.8, FUR)
    p.last = [f for f in p.bm.faces]
    p.knife(p.last, [((0, -0.7, 0), (0, 1, 0))], lambda c: CREAM if c.y < -0.7 else FUR)
    # second shell: darker saddle over the back
    p.hull(sym([(0.62, 0.25, -1.05), (0.62, 0.25, 1.35), (0.5, 0.52, -0.85), (0.5, 0.52, 1.15)]), BACK)
    # cream chest bib: one smooth chunky shell (a zig-zag prism read as a striped ladder from the front)
    p.hull(sym([(0.6, -0.95, -1.4), (0.6, 0.22, -1.45), (0.48, -0.8, -1.78), (0.45, 0.05, -1.72)]), CREAM)
    # shoulder + hip shells (the wolf's chunky leg tops) so the legs grow out of real mass, not sticks
    p.hull(sym([(0.88, -0.95, -1.3), (0.88, 0.05, -1.15), (0.88, -0.95, -0.55), (0.88, 0.0, -0.65), (0.66, -0.95, -1.3), (0.66, 0.1, -1.15), (0.66, -0.95, -0.55), (0.66, 0.1, -0.65)]), BACK)
    p.hull(sym([(0.9, -0.95, 0.7), (0.9, 0.1, 0.8), (0.9, -0.95, 1.45), (0.9, 0.0, 1.35), (0.66, -0.95, 0.7), (0.66, 0.15, 0.8), (0.66, -0.95, 1.45), (0.66, 0.1, 1.35)]), BACK)
    # ---- head: big block, tapered (narrower at the top), cheek fluff zig-zags
    p.hull(sym([(0.98, 0.3, -2.62), (0.98, 0.3, -1.0), (0.86, 1.85, -2.5), (0.86, 1.85, -1.1)]), FUR)
    p.prism_x([(0.3, -2.4), (0.75, -2.62), (0.6, -2.2), (0.85, -1.95), (0.55, -1.6), (0.75, -1.3), (0.3, -1.15)], 0.9, 1.08, CREAM, mirror=True)
    # ---- muzzle: protruding upper snout with the mouth line on its underside, separate lower jaw = real jaw gap
    p.hull(sym([(0.46, 0.66, -2.6), (0.46, 1.08, -2.6), (0.38, 0.7, -3.3), (0.36, 0.98, -3.3)]), CREAM)
    for f in p.last:
        if f.normal.y < -0.8: p._tag([f], MOUTH)
    p.hull(sym([(0.4, 0.4, -2.6), (0.4, 0.6, -2.6), (0.28, 0.46, -3.08), (0.28, 0.6, -3.1)]), CREAM)
    for f in p.last:
        if f.normal.y > 0.8: p._tag([f], MOUTH)
    p.hull(sym([(0.16, 0.86, -3.36), (0.16, 1.02, -3.36), (0.13, 0.86, -3.26), (0.13, 1.04, -3.24)]), NOSE)
    # ---- eyes: slanted alert fox eyes, flush plate on the head front, pupil inset by an even border, no glint
    for s in (1, -1):
        p.hull([(s * 0.2, 1.02, -2.62), (s * 0.7, 1.16, -2.62), (s * 0.68, 1.58, -2.62), (s * 0.24, 1.38, -2.62),
                (s * 0.2, 1.02, -2.66), (s * 0.7, 1.16, -2.66), (s * 0.68, 1.58, -2.66), (s * 0.24, 1.38, -2.66)], WHITE)
        p.hull([(s * 0.3, 1.1, -2.66), (s * 0.6, 1.2, -2.66), (s * 0.59, 1.48, -2.66), (s * 0.33, 1.32, -2.66),
                (s * 0.3, 1.1, -2.69), (s * 0.6, 1.2, -2.69), (s * 0.59, 1.48, -2.69), (s * 0.33, 1.32, -2.69)], PUPIL)
    # ---- ears: huge cupped leaves rooted wide in the skull, flared outward, pink bowl recessed into the front face
    for s in (1, -1):
        p.hull([(s * 0.18, 1.7, -2.05), (s * 0.95, 1.7, -2.05), (s * 0.18, 1.7, -1.3), (s * 0.95, 1.7, -1.3),
                (s * 0.85, 3.45, -1.78), (s * 1.12, 3.45, -1.78), (s * 0.85, 3.45, -1.58), (s * 1.12, 3.45, -1.58),
                (s * 0.4, 2.6, -1.95), (s * 1.08, 2.6, -1.95)], FUR)
        front = [f for f in p.last if f.normal.z < -0.6]
        if front:
            p.inset(front, 0.11, -0.07, PINK, FUR)
    # ---- legs: chunky blocks (knee ring cut later by the rig), split-toe paws sticking forward
    for z0, z1 in ((-1.25, -0.72), (0.82, 1.35)):
        for s in (1, -1):
            p.box((s * 0.2, s * 0.78), (G + 0.18, -0.72), (z0 - 0.03, z1 + 0.03), FUR)
            p.box((s * 0.18, s * 0.47), (G, G + 0.26), (z0 - 0.2, z1 + 0.03), PAW)
            p.box((s * 0.51, s * 0.8), (G, G + 0.26), (z0 - 0.2, z1 + 0.03), PAW)
    # ---- tail: bushy, runs up and back then droops, INTO a dark tip
    secs = [(1.45, -0.05, 0.45, 0.32), (2.3, -0.15, 0.72, 0.44), (3.05, -0.55, 0.38, 0.4), (3.3, -0.85, 0.05, 0.34)]
    for (z0, b0, t0, w0), (z1, b1, t1, w1) in zip(secs, secs[1:]):
        col = TIP if z0 >= 3.0 else FUR
        p.hull(sym([(w0, b0, z0), (w0, t0, z0), (w1, b1, z1), (w1, t1, z1)]), col)
    p.hull(sym([(0.36, -0.75, 3.0), (0.36, 0.15, 3.0), (0.3, -0.95, 3.55), (0.3, -0.2, 3.55)]), TIP)
    return p.build(name, coll, matrix)


BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.3, 0.3), (0, -0.3, -1.0), "root"),
    "neck": ((0, 0.15, -1.3), (0, 0.6, -1.8), "body"),
    "head": ((0, 0.6, -1.8), (0, 1.8, -1.8), "neck"),
    "jaw": ((0, 0.55, -2.6), (0, 0.5, -3.1), "head"),
    "ear_L": ((-0.55, 1.75, -1.68), (-0.98, 3.4, -1.68), "head"),
    "ear_R": ((0.55, 1.75, -1.68), (0.98, 3.4, -1.68), "head"),
    "tail_1": ((0, 0.2, 1.45), (0, 0.3, 2.3), "body"),
    "tail_2": ((0, 0.3, 2.3), (0, -0.3, 3.4), "tail_1"),
    "fleg_L": ((-0.47, -0.8, -0.98), (-0.47, G, -0.98), "body"),
    "fleg_R": ((0.47, -0.8, -0.98), (0.47, G, -0.98), "body"),
    "bleg_L": ((-0.47, -0.8, 1.08), (-0.47, G, 1.08), "body"),
    "bleg_R": ((0.47, -0.8, 1.08), (0.47, G, 1.08), "body"),
}


def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]
    if mx[1] < -0.6 and mn[1] < -1.2:                     # leg block or paw
        return ("fleg_" if c[2] < 0 else "bleg_") + ("L" if c[0] < 0 else "R")
    if c[1] > 2.0 and abs(c[0]) > 0.3:
        return "ear_L" if c[0] < 0 else "ear_R"
    if c[2] > 2.55:
        return "tail_2"
    if c[2] > 1.4 and c[1] > -0.6:
        return "tail_1"
    if mx[1] < 0.62 and c[2] < -2.6:
        return "jaw"
    if c[2] < -1.0 and c[1] > 0.25 and mn[1] > 0.2:
        return "head"
    return "body"
