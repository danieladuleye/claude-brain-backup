import bpy, json
o=bpy.data.objects["Animalpony1"]; me=o.data; uv=me.uv_layers.active.data; r=[]
img=[n.image for n in o.material_slots[0].material.node_tree.nodes if n.type=="TEX_IMAGE"][0]
ex=[n.extension for n in o.material_slots[0].material.node_tree.nodes if n.type=="TEX_IMAGE"]
for p in me.polygons:
    c=p.center
    if abs(c.x)<0.37 and c.y>1.6 and c.z>-2.0:   # mane top/back region
        r.append([round(c.y,2),round(c.z,2),[tuple(round(x,3) for x in uv[l].uv) for l in p.loop_indices], round(p.normal.y,2)])
print("DBG",img.size[:],ex,len(me.uv_layers),[u.name for u in me.uv_layers],json.dumps(r[:12]))
