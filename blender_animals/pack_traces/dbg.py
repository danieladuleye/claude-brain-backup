import bpy, numpy as np, json
from mathutils.bvhtree import BVHTree
out={}
for code,src in (("PY","Animalpony1"),("LM","Animalllama1")):
    om=bpy.data.objects[src].data; om.calc_loop_triangles()
    key=[tuple(round(c,3) for c in v.co) for v in om.vertices]
    par={}
    def find(a):
        while par.setdefault(a,a)!=a: a=par[a]
        return a
    for t in om.loop_triangles:
        for b in t.vertices[1:]: par[find(key[b])]=find(key[t.vertices[0]])
    G={}
    for t in om.loop_triangles: G.setdefault(find(key[t.vertices[0]]),set()).update(t.vertices)
    out[code+"_orig_groups"]=[(len(g),[round(min(om.vertices[v].co[i] for v in g),2) for i in range(3)],[round(max(om.vertices[v].co[i] for v in g),2) for i in range(3)]) for g in G.values()]
json.dump(out,open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces\dbg.json","w"))
