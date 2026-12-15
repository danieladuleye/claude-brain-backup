import json, re, sys, collections
cl = json.load(open(sys.argv[1]))
def family(c):
    n = c['top_names'][0][0]
    n = re.sub(r'^Meshes', '', n); n = re.sub(r'(?i)(lod\d*|x\d+)$', '', n)
    for k, v in (('rock', 'Rocks'), ('Rock', 'Rocks'), ('tree', 'Trees'), ('Trunk', 'Trees'), ('Leaves', 'Trees'), ('Leaf', 'Trees'),
                 ('palm', 'Trees'), ('Grass', 'Plants'), ('Fern', 'Plants'), ('Flower', 'Plants'), ('bush', 'Plants'), ('Largestem', 'Plants'),
                 ('tower', 'Castle kit'), ('wall', 'Castle kit'), ('entrance', 'Castle kit'), ('Bridge', 'Bridges'),
                 ('St', 'Street props'), ('House', 'Houses'), ('Window', 'Houses'), ('Label', 'Showcase signage'), ('Assetpack', 'Showcase signage'),
                 ('Textpart', 'Showcase signage'), ('Meshest', 'Terrain cliffs (Megascans-style)'), ('asetrock', 'Terrain cliffs (Megascans-style)')):
        if k in c['top_names'][0][0]:
            return v
    return 'Other'
fam = collections.defaultdict(list)
for c in cl: fam[family(c)].append(c)
out = ["# Stylized exports 2026-12-14: reverse-engineering catalog", "",
       "Source: `D:\\Assets\\04 Asset Library\\Studio Stylized Exports\\2026-12-14 Showcase\\stylized exports.obj` (2,091 parts, 2.05M verts, 739 texture sets: diff / nmap / spec / emap).",
       "Clustered by bounding-box contact into 365 assets. Studs are Roblox units (1 stud = 0.28 m).", "",
       "Order of work: easiest family first. Inside a family, lowest face count first. Each one: isolate, measure, rebuild 1:1, texture, compare from front/side/back/top/3-4 until it matches.", ""]
order = ['Rocks', 'Plants', 'Street props', 'Bridges', 'Trees', 'Houses', 'Castle kit', 'Terrain cliffs (Megascans-style)', 'Other', 'Showcase signage']
for f in order:
    if f not in fam: continue
    items = sorted(fam[f], key=lambda c: c['faces'])
    out += [f"## {f} ({len(items)})", "", "| # | faces | parts | size (studs) | centre | names |", "|---|---|---|---|---|---|"]
    for i, c in enumerate(items, 1):
        names = ', '.join(f"{a} x{b}" for a, b in c['top_names'][:3])
        out.append(f"| {i} | {c['faces']} | {c['parts']} | {' x '.join(map(str, c['size']))} | {c['center']} | {names} |")
    out.append("")
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(out))
print({f: len(v) for f, v in fam.items()})
