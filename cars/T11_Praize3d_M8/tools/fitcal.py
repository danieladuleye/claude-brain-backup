"""Fit a frame's ortho calibration (scale k, offsets) by matching its dot coordinates against dots of
already-calibrated views along the shared axis.
Usage: fitcal.py EPDIR new_dots.txt axis_new(x|y) sign ref_dots.txt ref_axis(x|y) ref_x0 ref_k kmin kmax
Prints best k and offset p0 so that mm = (p - p0) * k * sign."""
import sys, os, numpy as np
E = sys.argv[1]
ld = lambda p: np.array([[float(t) for t in l.split()[1:3]] for l in open(os.path.join(E, p))])
N = ld(sys.argv[2]); an = 0 if sys.argv[3] == 'x' else 1; sg = float(sys.argv[4])
R = ld(sys.argv[5]); ar = 0 if sys.argv[6] == 'x' else 1; rx0, rk = float(sys.argv[7]), float(sys.argv[8])
kmin, kmax = float(sys.argv[9]), float(sys.argv[10])
fix = float(sys.argv[11]) if len(sys.argv) > 11 else None
ref = (R[:, ar] - rx0) * rk
best = None
for k in np.arange(kmin, kmax, (kmax - kmin) / 200):
    v = N[:, an] * k * sg
    # offset search: align so that mm = v - off
    offs = [fix * k * sg] if fix is not None else np.arange(v.min() - ref.max() - 50, v.max() - ref.min() + 50, 2.0)
    for off in offs:
        d = np.abs((v - off)[:, None] - ref[None, :]).min(1); s = np.minimum(d, 30).sum()
        if best is None or s < best[0]: best = (s, k, off)
s, k, off = best
# refine offset
for o in ([] if fix is not None else None) or np.arange(off - 3, off + 3, 0.25):
    v = N[:, an] * k * sg; d = np.abs((v - o)[:, None] - ref[None, :]).min(1); ss = np.minimum(d, 30).sum()
    if ss < s: s, off = ss, o
print(f'k={k:.4f} p0={off / (k * sg):.2f} mean_resid={s / len(N):.2f}')
