import bpy, bmesh, math, sys
import numpy as np
from mathutils import Vector
OUT=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
ZS=-0.875; SL=1.05; HEM=0.07; HEMH=0.17
FOLDS=[('-y',0.1,-0.4375,0.32,0.34,0.12),('x',-0.1,-0.3125,0.32,0.30,0.11),('+y',-0.1,-0.5,0.3,0.28,-0.07)]
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def lens(u,u0,w): return np.clip(1-((u-u0)/w)**2,0,1)
def fold_prof(z,zf,h):
    up=np.clip(1-(z-zf)/h,0,1)**2; dn=np.clip(1-(zf-z)/0.03,0,1)
    return np.where(z>=zf,up,dn)
def deform(x0,y0,z0,s,stage):
    x,y,z=x0,y0,z0
    if stage>=2 and z0>=ZS-1e-6:
        f=SL
        if stage>=3:
            t=(z0-ZS)/HEMH
            if t<1: f+=HEM*(1-t)
        x*=f; y*=f
    if stage>=4 and z0>ZS+0.2:
        for side,u0,zf,w,h,amp in FOLDS:
            if side=='-y' and y0<-0.49: u=x0; d=lens(u,u0*s,w)*fold_prof(z0,zf,h)*amp; y-=d
            elif side=='+y' and y0>0.49: u=x0; d=lens(u,u0*s,w)*fold_prof(z0,zf,h)*amp; y+=d
            elif side=='x' and s*x0>0.49: u=y0; d=lens(u,u0,w)*fold_prof(z0,zf,h)*amp; x+=s*d
    return x,y,z
def build_arm(stage,s,name):
    bm=bmesh.new(); r=bmesh.ops.create_cube(bm,size=1.0); bmesh.ops.scale(bm,vec=(1,1,2),verts=r['verts'],space=__import__('mathutils').Matrix.Identity(4)); bmesh.ops.translate(bm,vec=(0,0,-1),verts=r['verts'])
    planes=[((i*0.1-0.5,0,0),(1,0,0)) for i in range(1,10)]+[((0,i*0.1-0.5,0),(0,1,0)) for i in range(1,10)]+[((0,0,-2+i/32),(0,0,1)) for i in range(1,64)]+[((0,0,ZS-0.012),(0,0,1))]
    for co,no in planes: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co,plane_no=no,dist=1e-5)
    # S1 inflate along normals (alt+S): corners round off with the bevel below
    bm.normal_update()
    if stage>=1:
        for v in bm.verts: v.co+=v.normal*0.03
    for v in bm.verts:
        x,y,z=v.co.x,v.co.y,v.co.z
        v.co.x,v.co.y,v.co.z=deform(x,y,z,s,stage)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new(name,me); sc.collection.objects.link(ob); return ob
def apply_bevel(ob,width,seg,ang=50):
    md=ob.modifiers.new('bev','BEVEL'); md.width=width; md.segments=seg; md.limit_method='ANGLE'; md.angle_limit=math.radians(ang)
    bpy.context.view_layer.objects.active=ob; ob.select_set(True); bpy.ops.object.modifier_apply(modifier=md.name); ob.select_set(False)
def shade(ob,angle=None):
    bpy.context.view_layer.objects.active=ob; ob.select_set(True)
    if angle is None: bpy.ops.object.shade_smooth()
    else: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(angle))
    ob.select_set(False)
def uv(ob):
    bpy.context.view_layer.objects.active=ob; ob.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=0.012); bpy.ops.object.mode_set(mode='OBJECT'); ob.select_set(False)
def mat_flat(name,c):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.75; return m
CREAM=(0.9,0.89,0.86); GREY=(0.66,0.67,0.71)
def color_fn(P,s):
    x=P[:,0]*s; y=P[:,1]; z=P[:,2]
    sleeve=z>=ZS-0.006
    col=np.where(sleeve[:,None],np.array(GREY)[None,:],np.array(CREAM)[None,:]).astype(np.float64)
    dark=np.zeros(len(z)); light=np.zeros(len(z))
    dark+=0.12*ss(0.15,-0.55,x)*sleeve                       # soft side shading (inner side)
    dark+=0.10*ss(-1.4,-2.0,z)*(~sleeve)*0                    # (kept off: forearm stays clean)
    for side,u0,zf,w,h,amp in FOLDS:
        if side=='-y': on=y<-0.48; u=P[:,0]*s; uu0=u0
        elif side=='+y': on=y>0.48; u=P[:,0]*s; uu0=-u0 if False else u0
        else: on=x>0.48; u=y; uu0=u0
        if side in('-y','+y'): u=P[:,0]; uu0=u0*s
        L=lens(u,uu0,w)*on*sleeve
        under=L*ss(zf-0.22,zf-0.01,z)*(z<zf+0.01)
        dark+=(0.6 if amp>0 else 0.35)*under
        light+=0.10*L*((z>=zf+0.01)&(z<zf+h*0.55))*(1-(z-zf)/(h*0.55)).clip(0,1)
    dark+=0.55*((z<ZS+0.012)&(z>ZS-0.012))                   # dark groove under the hem ledge
    light+=0.12*ss(ZS+0.16,ZS+0.19,z)*(1-ss(ZS+0.24,ZS+0.30,z))*sleeve   # lighter right before the seam
    dark+=0.2*ss(ZS-0.14,ZS,z)*(z<ZS-0.006)                  # contact shadow below hem
    edge=np.maximum(0.53-abs(x),0.53-abs(y))
    chip=(1-ss(0.0,0.07,edge))*sleeve
    n=(np.sin(37*x+5*y)+np.sin(31*y-9*z)+np.sin(23*z+13*x))/3
    light+=0.10*chip*(0.6+0.4*n)
    g=0.035*n
    out=col*(1-np.clip(dark,0,0.85))[:,None]+light[:,None]+g[:,None]*sleeve[:,None]
    return np.clip(out,0,1)
def paint(ob,s,N=1024):
    me=ob.data; me.calc_loop_triangles(); uvl=me.uv_layers.active.data
    xs_all=[];ys_all=[];P_all=[]
    for t in me.loop_triangles:
        uvs=np.array([uvl[i].uv[:] for i in t.loops])*N
        Ps=np.array([me.vertices[v].co[:] for v in t.vertices])
        mn=np.floor(uvs.min(0)).astype(int)-1; mx=np.ceil(uvs.max(0)).astype(int)+1
        mn=np.clip(mn,0,N-1); mx=np.clip(mx,0,N-1)
        gx,gy=np.meshgrid(np.arange(mn[0],mx[0]+1),np.arange(mn[1],mx[1]+1)); px=gx.ravel()+0.5; py=gy.ravel()+0.5
        a,b,c=uvs; d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9: continue
        l1=((b[1]-c[1])*(px-c[0])+(c[0]-b[0])*(py-c[1]))/d; l2=((c[1]-a[1])*(px-c[0])+(a[0]-c[0])*(py-c[1]))/d; l3=1-l1-l2
        m=(l1>=-0.03)&(l2>=-0.03)&(l3>=-0.03)
        if not m.any(): continue
        xs_all.append(gx.ravel()[m]); ys_all.append(gy.ravel()[m]); P_all.append(np.outer(l1[m],Ps[0])+np.outer(l2[m],Ps[1])+np.outer(l3[m],Ps[2]))
    xs=np.concatenate(xs_all); ys=np.concatenate(ys_all); P=np.concatenate(P_all)
    img=np.zeros((N,N,3)); mask=np.zeros((N,N),bool); img[ys,xs]=color_fn(P,s); mask[ys,xs]=True
    for _ in range(4):
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            sh=np.roll(mask,(dy,dx),(0,1)); shi=np.roll(img,(dy,dx),(0,1)); fill=(~mask)&sh; img[fill]=shi[fill]; mask=mask|fill
    im=bpy.data.images.new('Tex_'+ob.name,N,N,alpha=False); rgba=np.ones((N,N,4)); rgba[:,:,:3]=img; im.pixels=rgba.ravel().tolist(); im.pack()
    im.save_render(OUT+'/tex_%s.png'%ob.name,scene=sc)
    m=bpy.data.materials.new('M_'+ob.name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.links.new(t.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.8
    ob.data.materials.clear(); ob.data.materials.append(m)
def block(name,cx,cy,cz,sx,sy,sz,bw,seg,mat):
    bm=bmesh.new(); r=bmesh.ops.create_cube(bm,size=1.0); bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=r['verts'],space=__import__('mathutils').Matrix.Identity(4)); bmesh.ops.translate(bm,vec=(cx,cy,cz),verts=r['verts'])
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob=bpy.data.objects.new(name,me); sc.collection.objects.link(ob); apply_bevel(ob,bw,seg,40); shade(ob,40); uv(ob); ob.data.materials.append(mat); return ob
STAGES=[(0,'0 block'),(1,'1 inflate'),(2,'2 sleeve'),(3,'3 loops + hem'),(4,'4 folds'),(5,'5 mark sharp'),(6,'6 UV + paint')]
creamM=mat_flat('cream',CREAM)
arms={}
for i,(st,label) in enumerate(STAGES):
    ob=build_arm(min(st,5),1,'Arm_S%d'%st); ob.location=(i*1.9,0,0)
    apply_bevel(ob,0.045,3,80)
    shade(ob,None if st<5 else 35)
    uv(ob)
    if st>=6: paint(ob,1)
    else: ob.data.materials.append(creamM)
    arms[st]=ob
# full character: textured sleeves (stage 6) on both arms
bodyM=creamM
torso=block('Torso',0,0,3.0,2,1,2,0.07,3,bodyM); head=block('Head',0,0,4.57,1.15,1.15,1.15,0.24,4,bodyM)
legL=block('LegL',-0.5,0,1.0,1,1,2,0.06,3,bodyM); legR=block('LegR',0.5,0,1.0,1,1,2,0.06,3,bodyM)
cm=[]
for s,nm in((1,'ArmR'),(-1,'ArmL')):
    ob=build_arm(5,s,nm); ob.location=(s*1.57,0,4.0); apply_bevel(ob,0.045,3,80); shade(ob,35); uv(ob); paint(ob,s); cm.append(ob)
sc.render.resolution_percentage=100
bpy.ops.wm.save_as_mainfile(filepath=OUT+'/sleeve.blend'); print('BUILT')
