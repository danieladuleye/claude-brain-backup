# per-car construction breakdown from the split OBJs: parts, faces per part, materials, wheel/glass/light counts
import sys, os, glob, json, re, collections
d = sys.argv[1]; out = {}
mtl = {}
cur = None
for line in open(os.path.join(os.path.dirname(d.rstrip("/")), "cars reverse engineer.mtl"), encoding="utf-8", errors="replace"):
    if line.startswith("newmtl"): cur = line.split()[1]; mtl[cur] = {}
    elif line.startswith("Kd") and cur: mtl[cur]["Kd"] = [round(float(x), 3) for x in line.split()[1:4]]
    elif line.startswith("map_Kd") and cur: mtl[cur]["map"] = line.split(None, 1)[1].strip()
for f in sorted(glob.glob(os.path.join(d, "car_*.obj"))):
    parts = []; g = None
    for line in open(f, encoding="utf-8"):
        if line.startswith("g "): g = {"name": line[2:].strip(), "faces": 0, "tris": 0, "mtl": collections.Counter()}; parts.append(g); m = None
        elif line.startswith("usemtl"): m = line.split()[1]
        elif line.startswith("f "):
            n = len(line.split()) - 1; g["faces"] += 1; g["tris"] += n - 2; g["mtl"][m] += 1
    cat = collections.Counter()
    def kind(nm):
        n = nm.lower()
        for k, keys in (("wheel", ("wheel", "rim", "tire", "tyre", "lm", "center", "lip", "spoke", "brake", "rotor", "caliper")),
                        ("glass", ("glass", "window", "windshield")), ("light", ("light", "lamp", "reflect", "led")),
                        ("interior", ("interior", "seat", "dash", "steer", "int")), ("engine", ("engine", "block", "head", "cover", "oil", "gearbox", "intake", "exhaust", "turbo")),
                        ("aero", ("spoiler", "wing", "splitter", "diffuser", "skirt", "lip")), ("body", ("paint", "body", "color", "hood", "door", "fender", "bumper", "trunk", "roof"))):
            if any(x in n for x in keys): return k
        return "other"
    for p in parts: cat[kind(re.sub(r"\d+$", "", p["name"]))] += p["tris"]
    tot = sum(p["tris"] for p in parts)
    big = sorted(parts, key=lambda p: -p["tris"])[:12]
    out[os.path.basename(f)] = {"parts": len(parts), "tris": tot, "by_kind": dict(cat),
        "biggest": [(p["name"], p["tris"], [(k, mtl.get(k, {}).get("map", ""), mtl.get(k, {}).get("Kd")) for k in p["mtl"]][:2]) for p in big]}
json.dump(out, open(os.path.join(d, "construction.json"), "w"), indent=1)
for k, v in out.items(): print(k, v["parts"], v["tris"], v["by_kind"])
