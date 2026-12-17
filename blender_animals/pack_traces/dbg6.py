import bpy, json
from mathutils.bvhtree import BVHTree
om=bpy.data.objects["Animalpony1"].data; om.calc_loop_triangles()
ot=[(t.vertices[:],) for t in om.loop_triangles]
key=[tuple(round(c,3) for c in v.co) for v in om.vertices]
par={}
def find(a):
    while par.setdefault(a,a)!=a: a=par[a]
    return a
for t in om.loop_triangles:
    for b in t.vertices[1:]: par[find(key[b])]=find(key[t.vertices[0]])
groups={}
for i,t in enumerate(om.loop_triangles): groups.setdefault(find(key[t.vertices[0]]),[]).append(i)
otrees=[]
for k,idx in groups.items():
    vids=sorted({v for i in idx for v in ot[i][0]}); vm={v:j for j,v in enumerate(vids)}
    otrees.append((BVHTree.FromPolygons([om.vertices[v].co[:] for v in vids],[[vm[v] for v in ot[i][0]] for i in idx]),idx,[om.vertices[v].co.copy() for v in vids]))
me=bpy.data.objects["PY_Traced"].data; me.calc_loop_triangles()
par2={}
def f2(a):
    while par2.setdefault(a,a)!=a: a=par2[a]
    return a
for t in me.loop_triangles:
    for b in t.vertices[1:]: par2[f2(b)]=f2(t.vertices[0])
mg={}
for t in me.loop_triangles: mg.setdefault(f2(t.vertices[0]),[]).append(t)
out=[]
for k,tris in mg.items():
    vids=sorted({v for t in tris for v in t.vertices}); vm={v:j for j,v in enumerate(vids)}; pts=[me.vertices[v].co for v in vids]
    mt=BVHTree.FromPolygons([p[:] for p in pts],[[vm[v] for v in t.vertices] for t in tris])
    sc=[]
    for T in otrees:
        a=sum((T[0].find_nearest(p)[3] or 9) for p in pts)/len(pts); b=sum((mt.find_nearest(q)[3] or 9) for q in T[2])/len(T[2]); sc.append(round(a+b,3))
    bb=[round(min(p[i] for p in pts),2) for i in range(3)]+[round(max(p[i] for p in pts),2) for i in range(3)]
    out.append((bb,sorted(sc)[:3]))
print("DBG",json.dumps(out))
