import bpy, json, numpy as np
o=bpy.data.objects["Animalpony1"]; me=o.data; uv=me.uv_layers.active.data
img=[n.image for n in o.material_slots[0].material.node_tree.nodes if n.type=="TEX_IMAGE"][0]
px=np.array(img.pixels[:]).reshape(img.size[1],img.size[0],4)
S={}
for p in me.polygons:
    c=p.center
    if abs(c.x)<0.37 and c.y>1.6 and c.z>-2.4 and c.z<-0.5:
        k=frozenset(tuple(round(x,3) for x in me.vertices[v].co) for v in p.vertices)
        cu=sum(uv[l].uv.x for l in p.loop_indices)/p.loop_total; cv=sum(uv[l].uv.y for l in p.loop_indices)/p.loop_total
        col=px[int((cv%1)*1024)%1024,int((cu%1)*1024)%1024,:3]
        S.setdefault(k,[]).append((p.index,[round(x,2) for x in p.normal],"#%02x%02x%02x"%tuple(int(x*255) for x in col)))
r=[v for v in S.values()][:15]
print("DBG",len(S),sum(len(v)>1 for v in S.values()),json.dumps(r))
