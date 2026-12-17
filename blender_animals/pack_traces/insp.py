import bpy, json
out={}
for cn in ("Goat_Trace","Horse_Trace","Camel_Trace"):
    c=bpy.data.collections.get(cn)
    if not c: out[cn]=None; continue
    out[cn]=[(o.name,o.type,[round(x,2) for x in o.matrix_world.translation],[round(x,2) for x in o.matrix_world.to_euler()], o.parent.name if o.parent else None, len(o.data.vertices) if o.type=="MESH" else len(o.data.bones) if o.type=="ARMATURE" else 0, [m.type for m in o.modifiers], o.data.get("built_by") if o.type=="MESH" else None, [vg.name for vg in o.vertex_groups][:40] if o.type=="MESH" else None) for o in c.objects]
for n in ("Animalllama1","Animalpony1","Animalgoat1","Animalhorse1"):
    o=bpy.data.objects.get(n)
    out[n]=(o.users_collection[0].name,[round(x,2) for x in o.matrix_world.translation],[round(x,3) for x in o.matrix_world.to_euler()],[round(x,3) for x in o.matrix_world.to_scale()],len(o.data.vertices),[s.material.name for s in o.material_slots], [n.image.name for s in o.material_slots for n in s.material.node_tree.nodes if n.type=="TEX_IMAGE" and n.image]) if o else None
out["trace_cols"]=[(c.name,) for c in bpy.data.collections if c.name.endswith("_Trace")]
for c in bpy.data.collections:
    if c.name.endswith("_Trace"):
        ms=[o for o in c.objects if o.type=="MESH" and "Traced" in o.name and "Walk" not in o.name]
        if ms: out.setdefault("pos",[]).append((c.name, ms[0].name, [round(x,1) for x in ms[0].matrix_world.translation]))
json.dump(out,open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces\insp.json","w"),indent=1)
