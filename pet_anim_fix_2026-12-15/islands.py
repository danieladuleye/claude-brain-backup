# list islands of a deformed mesh with bbox (local) and weight split per group
import bpy, bmesh, sys
a = sys.argv[sys.argv.index("--") + 1:]
o = bpy.data.objects[a[0]]; me = o.data
bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); seen = set()
names = {g.index: g.name for g in o.vertex_groups}
rig = o.find_armature(); print("RIG", rig.name if rig else None, "bones", [b.name for b in rig.data.bones] if rig else None)
for v in bm.verts:
    if v in seen: continue
    I = [v]; st = [v]; seen.add(v)
    while st:
        g = st.pop()
        for e in g.link_edges:
            w = e.other_vert(g)
            if w not in seen: seen.add(w); I.append(w); st.append(w)
    mn = [round(min(x.co[i] for x in I), 2) for i in range(3)]; mx = [round(max(x.co[i] for x in I), 2) for i in range(3)]
    tot = {}
    for x in I:
        for ge in me.vertices[x.index].groups: tot[names[ge.group]] = tot.get(names[ge.group], 0) + ge.weight
    s = sum(tot.values()) or 1
    print("ISL", len(I), mn, mx, {k: round(v / s, 2) for k, v in sorted(tot.items(), key=lambda kv: -kv[1])[:4]})
