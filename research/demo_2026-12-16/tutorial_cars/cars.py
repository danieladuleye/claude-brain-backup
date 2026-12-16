"""Follows Imphenzia 'Let's Make 10 CARS in 10 MINUTES' (YALV3HqfdLY): cube -> scale to body -> subdivide -> extrude+taper cabin -> cylinder wheels ->
Boolean wheel arches -> Mirror/symmetry -> bumper + light blocks -> inset windows -> hub inset -> palette-texture colouring (UV per face on a swatch) -> duplicate + edit for variants."""
import bpy, bmesh, math, sys, os
from mathutils import Vector, Matrix
OUT=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
# ---- STEP 0 (0:52-1:03): palette texture. 8x3 swatches
PAL={'white':(0,0),'ltgrey':(1,0),'grey':(2,0),'dkgrey':(3,0),'charcoal':(4,0),'black':(5,0),'brown':(6,0),'tan':(7,0),
     'red':(0,1),'orange':(1,1),'yellow':(2,1),'lime':(3,1),'green':(4,1),'teal':(5,1),'cyan':(6,1),'blue':(7,1),
     'navy':(0,2),'purple':(1,2),'magenta':(2,2),'pink':(3,2),'salmon':(4,2),'cream':(5,2),'olive':(6,2),'maroon':(7,2),'glass':(7,1)}
RGB={'white':(.95,.95,.95),'ltgrey':(.72,.74,.78),'grey':(.5,.52,.56),'dkgrey':(.3,.31,.34),'charcoal':(.16,.17,.19),'black':(.05,.05,.06),'brown':(.4,.24,.12),'tan':(.76,.62,.4),
     'red':(.82,.1,.1),'orange':(.95,.5,.08),'yellow':(.98,.82,.12),'lime':(.55,.8,.15),'green':(.2,.55,.22),'teal':(.1,.55,.55),'cyan':(.2,.75,.9),'blue':(.45,.7,.9),
     'navy':(.1,.15,.45),'purple':(.5,.25,.7),'magenta':(.8,.2,.6),'pink':(.95,.55,.7),'salmon':(.95,.5,.45),'cream':(.96,.9,.72),'olive':(.45,.5,.15),'maroon':(.45,.08,.15)}
img=bpy.data.images.new('Palette',64,24,alpha=False); px=[]
cells={v:RGB[k] for k,v in PAL.items() if k in RGB and k!='glass'}
for y in range(24):
    for x in range(64):
        c=cells.get((x//8,y//8),(0,0,0)); px+= [c[0],c[1],c[2],1]
img.pixels=px; img.pack(); img.colorspace_settings.name='sRGB'
mat=bpy.data.materials.new('PaletteMat'); mat.use_nodes=True; nt=mat.node_tree; bsdf=nt.nodes['Principled BSDF']
tex=nt.nodes.new('ShaderNodeTexImage'); tex.image=img; tex.interpolation='Closest'; nt.links.new(tex.outputs['Color'],bsdf.inputs['Base Color']); bsdf.inputs['Roughness'].default_value=.7
def swatch_uv(name): c,r=PAL[name]; return ((c+.5)/8,(r+.5)/3)
def box_bm(bm,cx,cy,cz,sx,sy,sz):
    r=bmesh.ops.create_cube(bm,size=1.0); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=r['verts'],space=Matrix.Identity(4)); bmesh.ops.translate(bm,vec=(cx,cy,cz),verts=r['verts']); return r['verts']
def tag(faces,lay,name):
    for f in faces: f[lay]=PAL_IDX[name]
PAL_IDX={k:i for i,k in enumerate(PAL)}; IDX_PAL={i:k for k,i in PAL_IDX.items()}
def cylinder(bm,cx,cy,cz,r,depth,seg=12):
    res=bmesh.ops.create_cone(bm,cap_ends=True,cap_tris=False,segments=seg,radius1=r,radius2=r,depth=depth)
    verts=res['verts']; bmesh.ops.rotate(bm,cent=(0,0,0),matrix=Matrix.Rotation(math.pi/2,3,'X'),verts=verts)  # axis -> Y
    bmesh.ops.translate(bm,vec=(cx,cy,cz),verts=verts); return verts
def build_car(name,L=4.2,W=1.8,H=0.62,z0=0.34,cab=(-0.2,1.0),cab_h=0.62,taper=(0.66,0.78),body='red',wheel_r=0.4,wheel_x=1.3,pickup=False,wagon_col=None):
    log=[]
    # STEP 1 (0:35 cube, 0:52-1:03): cube scaled into the body block
    bm=bmesh.new(); lay=bm.faces.layers.int.new('col')
    verts=box_bm(bm,0,0,z0+H/2,L,W,H); log.append('1 cube -> body block %.1f x %.1f x %.2f'%(L,W,H))
    # STEP 2 (1:03-1:12 'subdivide the edges'): cut loops where the cabin starts and ends, extrude the middle top up, scale the top to taper
    for x in cab: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(x,0,0),plane_no=(1,0,0))
    top=[f for f in bm.faces if f.normal.z>.9 and cab[0]-1e-4<=f.calc_center_median().x<=cab[1]+1e-4]
    ext=bmesh.ops.extrude_face_region(bm,geom=top); nv=[v for v in ext['geom'] if isinstance(v,bmesh.types.BMVert)]
    bmesh.ops.translate(bm,vec=(0,0,cab_h),verts=nv); cx=(cab[0]+cab[1])/2
    for v in nv: v.co.x=cx+(v.co.x-cx)*taper[0]; v.co.y*=taper[1]
    bmesh.ops.delete(bm,geom=top,context='FACES_ONLY'); bm.normal_update(); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    log.append('2 loops at cabin ends, top face extruded +%.2f and tapered'%cab_h)
    me=bpy.data.meshes.new(name+'_body'); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new(name+'_body',me); sc.collection.objects.link(ob)
    # STEP 3 (1:12-1:44): wheel cylinders -> Boolean difference makes the arches
    cutters=bmesh.new(); 
    for sx in (-1,1):
        for sy in (-1,1): cylinder(cutters,sx*wheel_x,sy*(W/2-0.05),wheel_r,wheel_r+0.1,0.5)
    cme=bpy.data.meshes.new('cut'); cutters.to_mesh(cme); cutters.free(); co=bpy.data.objects.new('cut',cme); sc.collection.objects.link(co)
    if pickup:
        c2=bmesh.new(); box_bm(c2,cab[1]+0.35+(L/2-cab[1])/2,0,z0+H-0.02+0.35,L/2-cab[1]-0.5,W-0.36,0.7); m2=bpy.data.meshes.new('bed'); c2.to_mesh(m2); c2.free(); bo=bpy.data.objects.new('bed',m2); sc.collection.objects.link(bo)
    for cutter in ([co]+([bo] if pickup else [])):
        md=ob.modifiers.new('bool','BOOLEAN'); md.operation='DIFFERENCE'; md.object=cutter; md.solver='EXACT'
        bpy.context.view_layer.objects.active=ob; ob.select_set(True); bpy.ops.object.modifier_apply(modifier=md.name)
    log.append('3 boolean arches (wheel-size cutters)'+(' + pickup bed cut' if pickup else ''))
    bm=bmesh.new(); bm.from_mesh(ob.data); lay=bm.faces.layers.int.new('col')
    for f in bm.faces: f[lay]=PAL_IDX[body]
    for f in bm.faces:   # arch interior + bed interior = dark
        c=f.calc_center_median()
        for sx in (-1,1):
            for sy in (-1,1):
                if math.hypot(c.x-sx*wheel_x,c.z-wheel_r)<wheel_r+0.12 and abs(c.y-sy*(W/2-0.05))<0.3 and abs(f.normal.y)<0.9: f[lay]=PAL_IDX['charcoal']
        if pickup and c.x>cab[1]+0.3 and c.z>z0+H-0.1 and f.normal.z>.8 : f[lay]=PAL_IDX['dkgrey']
    # STEP 4 (2:00-3:00): bumper blocks + light quads (separate bricks, joined)
    def brick(cx,cy,cz,sx,sy,sz,col):
        vs=box_bm(bm,cx,cy,cz,sx,sy,sz); fs=list({f for v in vs for f in v.link_faces}); tag(fs,lay,col)
    brick(-L/2-0.05,0,z0+0.04,0.16,W-0.1,0.2,'ltgrey'); brick(L/2+0.05,0,z0+0.04,0.16,W-0.1,0.2,'ltgrey')
    for sy in (-1,1):
        brick(-L/2-0.01,sy*(W/2-0.22),z0+H-0.18,0.06,0.3,0.16,'yellow'); brick(L/2+0.01,sy*(W/2-0.22),z0+H-0.18,0.06,0.3,0.16,'red')
        brick(cab[0]+0.1,sy*(W/2*taper[1]+0.09),z0+H+cab_h*0.55,0.2,0.12,0.09,'dkgrey')   # side mirror
    brick(L/2+0.02,0,z0+H-0.16,0.04,0.4,0.12,'cream')   # plate
    log.append('4 bumper bricks, head/tail light quads, mirror, plate')
    # STEP 5 (2:48 'blue window'): inset cabin faces -> windows
    cabf=[f for f in bm.faces if f[lay]==PAL_IDX[body] and abs(f.normal.z)<.75 and f.calc_center_median().z>z0+H+0.05 and cab[0]-0.3<f.calc_center_median().x<cab[1]+0.3]
    ins=bmesh.ops.inset_individual(bm,faces=cabf,thickness=0.07,depth=0.0)
    for f in cabf: f[lay]=PAL_IDX['glass']
    log.append('5 windows: %d cabin faces inset and set to blue'%len(cabf))
    # STEP 6: wheels = cylinders; (3:35-3:46) inset hub, extrude, colour
    wheel_faces=[]
    for sx in (-1,1):
        for sy in (-1,1):
            vs=cylinder(bm,sx*wheel_x,sy*(W/2-0.12),wheel_r,wheel_r,0.4,12); fs=list({f for v in vs for f in v.link_faces}); tag(fs,lay,'charcoal')
            cap=[f for f in fs if abs(f.normal.y)>.9 and f.normal.y*sy>0][0]
            r1=bmesh.ops.inset_individual(bm,faces=[cap],thickness=wheel_r*0.22,depth=0.0)
            for f in r1['faces']: f[lay]=PAL_IDX['charcoal']
            cap[lay]=PAL_IDX['ltgrey']
            r2=bmesh.ops.inset_individual(bm,faces=[cap],thickness=wheel_r*0.18,depth=-0.05)
            for f in r2['faces']: f[lay]=PAL_IDX['grey']
            cap[lay]=PAL_IDX['dkgrey']
    log.append('6 wheel cylinders, hub inset x2, colours')
    # ---- colour pass (UV on swatch centre) + normals
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    uv=bm.loops.layers.uv.new('UVMap')
    for f in bm.faces:
        u,v=swatch_uv(IDX_PAL[f[lay]])
        n=len(f.loops)
        for i,l in enumerate(f.loops): l[uv].uv=(u+0.03*math.cos(2*math.pi*i/n),v+0.03*math.sin(2*math.pi*i/n))
    me2=bpy.data.meshes.new(name); bm.to_mesh(me2); bm.free(); o=bpy.data.objects.new(name,me2); sc.collection.objects.link(o); o.data.materials.append(mat)
    bpy.data.objects.remove(ob); bpy.data.objects.remove(co); 
    if pickup: bpy.data.objects.remove(bo)
    for p in o.data.polygons: p.use_smooth=False
    return o,log
cars=[('Sedan',dict(body='green')),('Hatch',dict(L=3.7,cab=(-0.5,1.4),cab_h=0.58,taper=(0.82,0.8),body='orange',wheel_x=1.1)),
      ('Wagon',dict(L=4.7,cab=(-0.3,2.0),cab_h=0.55,taper=(0.88,0.82),body='purple',wheel_x=1.45)),
      ('Pickup',dict(L=4.5,cab=(-0.9,0.2),cab_h=0.7,taper=(0.7,0.8),body='red',wheel_x=1.4,wheel_r=0.46,H=0.66,z0=0.42,pickup=True))]
allog={}
for i,(n,p) in enumerate(cars):
    o,log=build_car(n,**p); o.location=(0,i*3.0,0); allog[n]=log
sc.render.resolution_x=1200; sc.render.resolution_y=700
import json; json.dump(allog,open(OUT+'/steps.json','w'),indent=1)
bpy.ops.wm.save_as_mainfile(filepath=OUT+'/cars.blend'); print('BUILT',[o.name for o in sc.objects])
