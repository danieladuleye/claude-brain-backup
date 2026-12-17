import bpy, bmesh
from mathutils.bvhtree import BVHTree
o=bpy.data.objects["Animaljellyfish1"]; m=bpy.data.objects["JF_Traced"]
bm=bmesh.new(); bm.from_mesh(m.data); t=BVHTree.FromBMesh(bm)
bad=[(round(t.find_nearest(v.co)[3],3), tuple(round(c,2) for c in v.co)) for v in o.data.vertices]
bad.sort(reverse=True); print("DIAG", bad[:12])
