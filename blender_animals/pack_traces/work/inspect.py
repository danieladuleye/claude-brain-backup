import bpy, json
out={}
for n in ("Animalpolarbear1","Animaljellyfish1","Animalbear1"):
    o=bpy.data.objects.get(n)
    if not o: out[n]=None; continue
    out[n]=dict(mw=[list(r) for r in o.matrix_world], dims=list(o.dimensions), nv=len(o.data.vertices), nf=len(o.data.polygons),
      bbox=[min(v.co[i] for v in o.data.vertices) for i in range(3)]+[max(v.co[i] for v in o.data.vertices) for i in range(3)],
      mats=[s.material.name for s in o.material_slots], imgs=[nd.image.name for s in o.material_slots for nd in s.material.node_tree.nodes if nd.type=="TEX_IMAGE" and nd.image],
      colls=[c.name for c in o.users_collection])
tr={}
for c in bpy.data.collections:
    if c.name.endswith("_Trace"):
        tr[c.name]=[(o.name,o.type,[round(x,2) for x in o.matrix_world.translation]) for o in c.objects]
out["traces"]=tr
json.dump(out,open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces\work\inspect.json","w"),indent=1)
