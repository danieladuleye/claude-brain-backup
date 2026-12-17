import bpy, bmesh
for n in ("JF_Traced","PB_Traced"):
    o=bpy.data.objects.get(n)
    if not o: continue
    bm=bmesh.new(); bm.from_mesh(o.data); before=[f.normal.copy() for f in bm.faces]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
    flip=sum(1 for f,b in zip(bm.faces,before) if f.normal.dot(b)<0)
    print("DIAG2",n,flip,len(before))
