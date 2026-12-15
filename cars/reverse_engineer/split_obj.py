# Split Daniel's Studio OBJ export into one OBJ per car by clustering part bounding boxes (pure data parsing).
import sys, os, json, math
src = sys.argv[1]; outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)
V=[]; VT=[]; VN=[]; groups=[]; cur=None
with open(src, encoding="utf-8", errors="replace") as fh:
    for line in fh:
        t = line[:2]
        if t == "v ": V.append(line)
        elif t == "vt": VT.append(line)
        elif t == "vn": VN.append(line)
        elif t == "f ":
            cur["f"].append((cur["mtl"], line))
        elif t == "g ":
            cur = {"name": line[2:].strip(), "f": [], "mtl": None, "v0": len(V)}; groups.append(cur)
        elif line.startswith("usemtl"):
            cur["mtl"] = line.split(None, 1)[1].strip()
print("verts", len(V), "groups", len(groups))
def vco(i): p = V[i].split(); return float(p[1]), float(p[2]), float(p[3])
for g in groups:
    idx = set()
    for _, l in g["f"]:
        for tok in l.split()[1:]: idx.add(int(tok.split("/")[0]) - 1)
    g["vi"] = idx
    if idx:
        cs = [vco(i) for i in idx]
        g["mn"] = [min(c[k] for c in cs) for k in range(3)]; g["mx"] = [max(c[k] for c in cs) for k in range(3)]
# union-find on boxes that touch within a gap
n = len(groups); par = list(range(n))
def find(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
GAP = 1.0
items = [i for i, g in enumerate(groups) if g["vi"]]
items.sort(key=lambda i: groups[i]["mn"][0])
for a_i, a in enumerate(items):
    A = groups[a]
    for b in items[a_i + 1:]:
        Bg = groups[b]
        if Bg["mn"][0] > A["mx"][0] + GAP: break
        if all(Bg["mn"][k] <= A["mx"][k] + GAP and A["mn"][k] <= Bg["mx"][k] + GAP for k in range(3)):
            ra, rb = find(a), find(b)
            if ra != rb: par[ra] = rb
cl = {}
for i in items: cl.setdefault(find(i), []).append(i)
cars = sorted(cl.values(), key=lambda m: -sum(len(groups[i]["f"]) for i in m))
summary = []
for k, mem in enumerate(cars):
    mn = [min(groups[i]["mn"][a] for i in mem) for a in range(3)]; mx = [max(groups[i]["mx"][a] for i in mem) for a in range(3)]
    nf = sum(len(groups[i]["f"]) for i in mem)
    names = {}
    for i in mem: names[groups[i]["name"]] = names.get(groups[i]["name"], 0) + 1
    summary.append({"car": k, "parts": len(mem), "faces": nf, "min": [round(x, 2) for x in mn], "max": [round(x, 2) for x in mx],
                    "size": [round(mx[a] - mn[a], 2) for a in range(3)], "names": sorted(names.items(), key=lambda x: -x[1])[:25]})
    if nf < 200: continue
    # write subset OBJ, recentred, reindexed
    cx = (mn[0] + mx[0]) / 2; cz = (mn[2] + mx[2]) / 2; by = mn[1]
    vmap = {}; tmap = {}; nmap = {}; vo = []; to = []; no = []; body = []
    for i in mem:
        g = groups[i]; body.append("g %s\n" % g["name"]); last = None
        for m, l in g["f"]:
            if m != last: body.append("usemtl %s\n" % m); last = m
            toks = []
            for tok in l.split()[1:]:
                p = tok.split("/"); vi = int(p[0]) - 1
                if vi not in vmap:
                    x, y, z = vco(vi); vmap[vi] = len(vo) + 1; vo.append("v %.5f %.5f %.5f\n" % (x - cx, y - by, z - cz))
                s = str(vmap[vi])
                if len(p) > 1 and p[1]:
                    ti = int(p[1]) - 1
                    if ti not in tmap: tmap[ti] = len(to) + 1; to.append(VT[ti])
                    s += "/" + str(tmap[ti])
                elif len(p) > 2: s += "/"
                if len(p) > 2 and p[2]:
                    ni = int(p[2]) - 1
                    if ni not in nmap: nmap[ni] = len(no) + 1; no.append(VN[ni])
                    s += "/" + str(nmap[ni])
                toks.append(s)
            body.append("f " + " ".join(toks) + "\n")
    with open(os.path.join(outdir, "car_%02d.obj" % k), "w", encoding="utf-8") as fo:
        fo.write("mtllib ../cars reverse engineer.mtl\n"); fo.writelines(vo); fo.writelines(to); fo.writelines(no); fo.writelines(body)
json.dump(summary, open(os.path.join(outdir, "clusters.json"), "w"), indent=1)
for s_ in summary[:40]: print(s_["car"], s_["parts"], s_["faces"], s_["size"], s_["names"][:6])
print("clusters", len(summary))
