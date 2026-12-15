"""Recover 3D vertex positions from vertex dots seen in three calibrated ortho frames (top, front, side).
For each top dot (X,Y) pick the front dot (X',Z1) and side dot (Y',Z2) minimising |X-X'|+|Y-Y'|+|Z1-Z2|.
Usage: tri3.py EPDIR top.txt front.txt side.txt OUT.json  (calibrations below)"""
import sys, json, os, itertools
import numpy as np
E = sys.argv[1]
def load(p):
    r = []
    for ln in open(os.path.join(E, p)):
        i, x, y, a = ln.split(); r.append((int(i), float(x), float(y)))
    return r
CAL = json.load(open(os.path.join(E, 'bp', 'stage_cal.json')))
def mm(view, x, y):
    c = CAL[view]; return (x - c['x0']) * c['ka'], (y - c['y0']) * c['kb']
top = [(i, *mm('top', x, y)) for i, x, y in load(sys.argv[2])]      # (i, X, Y)
fr = [(i, *mm('front', x, y)) for i, x, y in load(sys.argv[3])]     # (i, X, Z)
sd = [(i, *mm('side', x, y)) for i, x, y in load(sys.argv[4])]      # (i, Y, Z)
fr = [p for p in fr if p[1] > -30]; top = [p for p in top if p[1] > -30]
out = []
for ti, X, Y in top:
    best = None
    for fi, Xf, Zf in fr:
        if abs(Xf - X) > 60: continue
        for si, Ys, Zs in sd:
            if abs(Ys - Y) > 60: continue
            cst = abs(Xf - X) + abs(Ys - Y) + 1.5 * abs(Zf - Zs)
            if best is None or cst < best[0]: best = (cst, fi, si, Xf, Zf, Ys, Zs)
    if best:
        c, fi, si, Xf, Zf, Ys, Zs = best
        out.append(dict(t=ti, f=fi, s=si, X=round(X, 1), Y=round(Y, 1), Z=round((Zf + Zs) / 2, 1), dX=round(Xf - X, 1), dY=round(Ys - Y, 1), dZ=round(Zf - Zs, 1)))
    else:
        out.append(dict(t=ti, X=round(X, 1), Y=round(Y, 1), Z=None))
json.dump(out, open(sys.argv[5], 'w'), indent=0)
for o in out: print(o)
