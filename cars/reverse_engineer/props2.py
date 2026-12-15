import sys, os, glob, json, numpy as np
d = sys.argv[1]; res = {}
for f in sorted(glob.glob(os.path.join(d, "car_*.obj"))):
    V = []; parts = []; cur = None
    with open(f, encoding="utf-8") as fh:
        for line in fh:
            c = line[:2]
            if c == "v ": V.append(line[2:].split())
            elif c == "g ": cur = [line[2:].strip(), []]; parts.append(cur)
            elif c == "f ": cur[1].extend(int(t.split("/", 1)[0]) - 1 for t in line[2:].split())
    V = np.array(V, dtype=float)
    P = []
    for n, idx in parts:
        if not idx: continue
        ix = np.unique(np.array(idx)); c = V[ix]; mn = c.min(0); mx = c.max(0)
        P.append({"n": n, "ix": ix, "mn": mn, "mx": mx, "dim": mx - mn})
    amn = V.min(0); amx = V.max(0)
    La = 0 if amx[0] - amn[0] > amx[2] - amn[2] else 2; Wa = 2 - La
    wh = []
    for p in P:
        dm = p["dim"]; dia = max(dm[1], dm[La])
        if abs(dm[1] - dm[La]) < .12 * dia and dia > 1.6 and dm[Wa] < .7 * dia and p["mn"][1] < .4: wh.append(p)
    name = os.path.basename(f)
    if len(wh) < 4: res[name] = {"skip": len(wh)}; print(name, "skip", len(wh), flush=True); continue
    whid = set(id(w) for w in wh)
    bix = np.unique(np.concatenate([p["ix"] for p in P if id(p) not in whid])); B = V[bix]
    H = np.percentile(B[:, 1], 99.5); Ls = B[:, La]; lo, hi = Ls.min(), Ls.max(); L = hi - lo
    Ws = B[:, Wa]; W = Ws.max() - Ws.min(); wc = (Ws.max() + Ws.min()) / 2
    cl = [ (w["mn"][La] + w["mx"][La]) / 2 for w in wh ]; front, rear = min(cl), max(cl)
    dia = max(max(w["dim"][1], w["dim"][La]) for w in wh); tw = max(w["dim"][Wa] for w in wh)
    bins = np.minimum(19, ((Ls - lo) / L * 20).astype(int)); prof = [float(B[bins == b, 1].max()) if (bins == b).any() else 0 for b in range(20)]
    mid = B[np.abs(Ls - (lo + L / 2)) < L * .15]; hk = np.round(mid[:, 1] / H * 20).astype(int)
    hw = {k: float(np.abs(mid[hk == k, Wa] - wc).max()) for k in np.unique(hk)}
    mw = max(hw.values()); belt = min((k for k, w in hw.items() if k > 8 and w < .8 * mw), default=None)
    # sort front/rear so front = end nearer the smaller overhang? keep raw
    res[name] = {"L": round(L, 2), "W/L": round(W / L, 3), "H/L": round(H / L, 3), "WB/L": round((rear - front) / L, 3),
        "D/L": round(dia / L, 3), "D/H": round(dia / H, 3), "OH1/L": round((front - lo) / L, 3), "OH2/L": round((hi - rear) / L, 3),
        "tyreW/D": round(tw / dia, 3), "clear/H": round(float(B[:, 1].min()) / H, 3), "belt/H": round(belt / 20, 2) if belt else None,
        "roof": [round(x / H, 2) for x in prof], "nw": len(wh)}
    print(name, "ok", flush=True)
json.dump(res, open(os.path.join(d, "proportions.json"), "w"), indent=1)
keys = ["L", "W/L", "H/L", "WB/L", "D/L", "D/H", "OH1/L", "OH2/L", "tyreW/D", "clear/H", "belt/H", "nw"]
print("car    " + " ".join(f"{k:>8}" for k in keys))
for k, v in res.items():
    if "skip" in v: continue
    print(k[:6] + " " + " ".join(f"{str(v[x]):>8}" for x in keys))
