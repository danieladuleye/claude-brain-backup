import bpy, bmesh, math, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
coll=bpy.data.collections.new('CAR'); bpy.context.scene.collection.children.link(coll)
def mat(n,c,rough=.6):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; return m
M={'paint':mat('Paint',(.75,.08,.06),.35),'dark':mat('Dark',(.08,.08,.09),.8),'grey':mat('Grey',(.45,.46,.5),.5),'glass':mat('Glass',(.45,.65,.8),.15),'tyre':mat('Tyre',(.04,.04,.045),.9),'wood':mat('Wood',(.55,.36,.18),.8),'chrome':mat('Chrome',(.8,.8,.85),.25)}
def mk(name,verts,faces,m,bevel=0.0):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update(); o=bpy.data.objects.new(name,me); coll.objects.link(o); o.data.materials.append(M[m])
    for p in me.polygons: p.use_smooth=False
    if bevel:
        b=o.modifiers.new('bev','BEVEL'); b.width=bevel; b.segments=2; b.limit_method='ANGLE'
    return o
def box(name,x0,x1,y0,y1,z0,z1,m,bevel=0.012):
    v=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; return mk(name,v,f,m,bevel)
def prism(name,prof,y0,y1,m,bevel=0.012):
    n=len(prof); v=[(x,y0,z) for x,z in prof]+[(x,y1,z) for x,z in prof]
    f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; return mk(name,v,f,m,bevel)
def cyl(name,cx,cy,cz,r,w,m,seg=10,bevel=0.01):
    v=[];f=[]
    for yy in (cy-w/2,cy+w/2):
        for i in range(seg):
            a=2*math.pi*i/seg; v.append((cx+r*math.cos(a),yy,cz+r*math.sin(a)))
    f=[tuple(range(seg))[::-1],tuple(range(seg,2*seg))]+[(i,(i+1)%seg,seg+(i+1)%seg,seg+i) for i in range(seg)]; return mk(name,v,f,m,bevel)
W=1.4; hw=W/2
# chassis + hood (side profile extruded)
prof=[(0.04,0.30),(0.0,0.38),(0.0,0.62),(0.10,0.80),(0.14,0.88),(0.98,0.90),(0.98,0.40),(0.30,0.40),(0.30,0.30)]
prism('Hood',[(0.04,0.38),(0.0,0.46),(0.02,0.70),(0.12,0.86),(0.20,0.90),(1.00,0.90),(1.00,0.40)],-hw,hw,'paint',0.03)
# fenders over wheels (front)
for s in (-1,1):
    box('FenderF%d'%s,0.22,0.92,s*0.62-0.09 if s<0 else s*0.62-0.09,s*0.62+0.09 if True else 0,0.55,0.62,'paint',0.02)
# cab: boxy with stepped shoulders
cab=[(0.92,0.90),(0.92,1.22),(1.06,1.30),(1.58,1.30),(1.68,0.98),(1.68,0.90)]
def hwz(z): return 0.65 if z<=1.12 else (0.60 if z<=1.22 else 0.50)
n=len(cab)
v=[(x,-hwz(z),z) for x,z in cab]+[(x,hwz(z),z) for x,z in cab]
f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
mk('Cab',v,f,'paint',0.012)
box('CabLower',0.92,1.68,-0.70,0.70,0.40,0.92,'paint',0.012)
# windows (thin glass slabs on cab sides + windscreen)
for s in (-1,1): box('WinSide%d'%s,1.14,1.52,(0.58 if s>0 else -0.61),(0.61 if s>0 else -0.58),1.0,1.24,'glass',0.0)
box('Windscreen',0.905,0.925,-0.50,0.50,1.0,1.22,'glass',0.0)
box('RearWin',1.60,1.66,-0.40,0.40,1.04,1.24,'glass',0.0)
# bed
box('BedFloor',1.68,2.38,-0.7,0.7,0.40,0.58,'paint'); box('BedFloorR',2.38,2.78,-0.66,0.66,0.52,0.58,'paint')
for s in (-1,1):
    box('BedSide%d'%s,1.70,2.74,s*0.66-0.04,s*0.66+0.04,0.58,0.80,'paint',0.01)
box('BedBack',2.72,2.78,-0.62,0.62,0.58,0.80,'paint',0.01); box('BedFront',1.68,1.76,-0.66,0.66,0.58,1.20,'paint',0.01)
# stake posts + rails
for px in (1.80,2.10,2.575):
    for s in (-1,1): box('Post',px-0.03,px+0.03,s*(0.665 if px<2.4 else 0.61)-0.03,s*(0.665 if px<2.4 else 0.61)+0.03,0.55,1.20 if px in (1.80,2.575) else 1.10,'wood',0.005)
for s in (-1,1):
    box('Rail',1.76,2.60,s*0.665-0.025,s*0.665+0.025,0.90,1.08,'wood',0.005)
# bumpers
box('BumperF',-0.0,0.12,-0.62,0.62,0.30,0.50,'grey',0.015); box('BumperR',2.74,2.80,-0.60,0.60,0.49,0.69,'grey',0.015)
# wheels
for cx in (0.53,2.07):
    for s in (-1,1):
        cyl('Wheel',cx,s*0.55,0.30,0.30,0.32,'tyre',8,0.015); cyl('Hub',cx,s*0.715,0.30,0.14,0.03,'chrome',8,0.004)
# grille + lights
box('Grille',-0.005,0.02,-0.30,0.30,0.52,0.74,'dark',0.0)
for s in (-1,1): box('Lamp',-0.01,0.03,s*0.45-0.07,s*0.45+0.07,0.62,0.76,'chrome',0.01)
# mirror
for s in (-1,1): box('Mirror',0.96,1.03,s*0.69-0.09,s*0.69+0.09,1.0,1.12,'dark',0.005)
import bmesh as _bm
for o in coll.objects:
    bm=_bm.new(); bm.from_mesh(o.data); _bm.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    o.location.x-=1.4
bpy.context.view_layer.objects.active=None
for o in coll.objects:
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=0.02); bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index('--')+1]); print('BUILT',len(coll.objects))
