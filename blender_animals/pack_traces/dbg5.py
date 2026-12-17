import bpy, json, numpy as np
o=bpy.data.objects["PY_Traced"]; me=o.data; uv=me.uv_layers.active.data
img=bpy.data.images["PY_Painted"]; n=img.size[0]
px=np.array(img.pixels[:]).reshape(img.size[1],n,4)
r=[]
pc=me.attributes["partcol"].data
for p in me.polygons:
    c=p.center
    if abs(c.x)<0.37 and c.y>1.6 and c.z>-2.4 and c.z<-0.5:
        cu=sum(uv[l].uv.x for l in p.loop_indices)/p.loop_total; cv=sum(uv[l].uv.y for l in p.loop_indices)/p.loop_total
        col=px[int(cv*n)%n,int(cu*n)%n,:3]
        r.append((p.index,[round(x,2) for x in p.normal],"#%02x%02x%02x"%tuple(int(x*255) for x in col),[round(x,2) for x in pc[p.index].color[:3]]))
m=[mm for mm in o.data.materials]; nodes=[(nd.type,nd.image.name if getattr(nd,'image',None) else None) for nd in m[0].node_tree.nodes]
print("DBG",img.colorspace_settings.name,img.is_float,nodes,json.dumps(r))
