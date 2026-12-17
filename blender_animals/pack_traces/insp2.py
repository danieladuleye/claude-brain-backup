import bpy, json
out=[]
for o in bpy.data.objects:
    if o.type!="MESH": continue
    t=o.matrix_world.translation
    if abs(t.y-61.15)<6 or abs(t.y-140)<6: out.append((o.name,o.users_collection[0].name,round(t.x,1),round(t.y,1),[round(d,1) for d in o.dimensions]))
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\autotrace.py").read())
for n in ("Animalllama1","Animalpony1"):
    cs=components(bpy.data.objects[n])
    out.append((n,len(cs),[(len(c["pts"]),c["col"],[round(min(q[i] for q in c["pts"]),2) for i in range(3)],[round(max(q[i] for q in c["pts"]),2) for i in range(3)], bool(c["loop"]), convex_ok(c)) for c in cs]))
json.dump(out,open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces\insp2.json","w"),indent=0)
