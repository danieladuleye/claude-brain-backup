import cv2,numpy as np,sys,json
D,S=sys.argv[1:3]
im=cv2.imread(D+'/ref_1920_hq.png');hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
Hh,Sa,V=[hsv[...,i].astype(int) for i in range(3)]
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(int)
k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))
def biggest(b):
    cs,_=cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);return max(cs,key=cv2.contourArea)
def fillc(c,shape):
    f=np.zeros(shape,np.uint8);cv2.fillPoly(f,[np.asarray(c,np.int32).reshape(-1,1,2)],255);return f
def polymask(pts,shape,ss=4):
    f=np.zeros((shape[0]*ss,shape[1]*ss),np.uint8)
    cv2.fillPoly(f,[np.round(np.asarray(pts)*ss).astype(np.int32)],255)
    return cv2.resize(f,(shape[1],shape[0]),interpolation=cv2.INTER_AREA)>127
def iou(a,b): a=a>0;b=b>0; return float((a&b).sum()/max(1,(a|b).sum()))
R={}
# ---------- BLADE
m=((V>170)|((Sa>90)&(V>60))).astype(np.uint8)*255
roi=np.zeros_like(m);roi[60:340,0:1060]=255;m&=roi
m[244:340,210:226]=0
for x in range(915,1062):            # thin panel-top-border rows
    col=m[180:225,x]>0
    ys=np.where(col)[0]
    # find runs
    runs=[];s=None
    for i,v in enumerate(list(col)+[False]):
        if v and s is None:s=i
        if not v and s is not None:runs.append((s,i));s=None
    for a,b in runs:
        if b-a<13 and 180+a>=193 and 180+b<=214: m[180+a:180+b,x]=0
o=cv2.morphologyEx(m,cv2.MORPH_OPEN,k(7))
n,l,st,_=cv2.connectedComponentsWithStats(o);i=1+np.argmax(st[1:,4]);b=(l==i).astype(np.uint8)*255
for _ in range(14): b=cv2.dilate(b,k(3))&m
b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,k(5))
c=biggest(b);bref=fillc(c[:,0,:],b.shape)
ap=cv2.approxPolyDP(c,1.1,True)[:,0,:].astype(float).tolist()
# hand fix: restore sharp spike tip near (564,141)
j=min(range(len(ap)),key=lambda q:(ap[q][0]-584)**2+(ap[q][1]-146)**2)
ap.insert(j,[563,141])
blade=ap
R['Header_Blade']=(blade,bref)
# ---------- SHADOW: visible dark claw pieces (local-contrast mask) unioned with the blade (hidden part sits under it)
gf=g.astype(np.float32);gg=gf.copy();gg[bref>0]=70;bgb=cv2.GaussianBlur(gg,(0,0),25)
dsh=((bgb-gf)>6.5)&(bref==0);dsh[186:,205:]=0;dsh[:,1000:]=0;dsh[:60]=0;dsh[330:]=0
dsh=cv2.morphologyEx(dsh.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
n2,l2,st2,_=cv2.connectedComponentsWithStats(dsh)
keep=np.zeros_like(dsh)
for q in range(1,n2):
    if st2[q,4]>=25: keep[l2==q]=1
# only pieces touching the blade (within 4px)
near=cv2.dilate(bref,k(9))>0
n3,l3,_,_=cv2.connectedComponentsWithStats(keep)
k2=np.zeros_like(keep)
for q in range(1,n3):
    if (near&(l3==q)).any(): k2[l3==q]=255
uni=cv2.morphologyEx(k2|bref,cv2.MORPH_CLOSE,k(5))
csh=biggest(uni);shref=fillc(csh[:,0,:],uni.shape)
shadow=cv2.approxPolyDP(csh,1.1,True)[:,0,:].astype(float).tolist()
visr=(bref==0);visr[186:,205:]=0
R['Header_Shadow']=(shadow,shref);sc=float(((polymask(shadow,g.shape)&visr)&(k2>0)).sum()/max(1,((polymask(shadow,g.shape)&visr)|(k2>0)).sum()));dx=dy=None
print('shadow visible-part IoU',round(sc,3))
# ---------- SPLAT
pink=(((Hh>=150)|(Hh<=8))&(Sa>110)&(V>110)).astype(np.uint8)*255
r2=np.zeros_like(pink);r2[110:300,1130:1310]=255;pink&=r2
pink=cv2.morphologyEx(pink,cv2.MORPH_CLOSE,k(9))
n,l,st,_=cv2.connectedComponentsWithStats(pink);i=1+np.argmax(st[1:,4]);sp=(l==i).astype(np.uint8)*255
sp=fillc(biggest(sp)[:,0,:],sp.shape)
white=((V>150)&(Sa<90)).astype(np.uint8)*255&r2
white[193:209,1100:1150]=0;white[262:300,1234:1252]=0
for _ in range(35): sp=cv2.dilate(sp,k(3))&(sp|white|pink)
sp=cv2.morphologyEx(sp,cv2.MORPH_CLOSE,k(5))
cs=biggest(sp);spref=fillc(cs[:,0,:],sp.shape)
splat=cv2.approxPolyDP(cs,0.9,True)[:,0,:].astype(float).tolist()
R['Close_Splat']=(splat,spref)
# ---------- PANEL (white stroke centreline, r=8)
L,T,Rr,B,rad=218.5,200.5,1242.5,913.0,8
pan=[]
for cx,cy,a0 in [(Rr-rad,T+rad,-90),(Rr-rad,B-rad,0),(L+rad,B-rad,90),(L+rad,T+rad,180)]:
    for t in np.linspace(a0,a0+90,7): pan.append([round(cx+rad*np.cos(np.radians(t)),2),round(cy+rad*np.sin(np.radians(t)),2)])
R['Main_Panel']=(pan,None)
# ---------- GLIMMERS: measured spindles
wm=(g>228)&(Sa<38)
gl={'Glimmer_L':((756,136),(660,248)),'Glimmer_M':((803,134),(718,295)),'Glimmer_R':((837,150),(813,263))}
ginfo={}
for nm,(p0,p1) in gl.items():
    p0=np.array(p0,float);p1=np.array(p1,float);d=p1-p0;Ln=np.linalg.norm(d);u=d/Ln;nrm=np.array([-u[1],u[0]])
    # refine tips: extend along axis while white
    ws=[];cen=[]
    N=24
    for t in np.linspace(0,1,N+1):
        c0=p0+d*t;prof=[]
        for s in np.arange(-8,8.01,0.5):
            q=c0+nrm*s;x,y=int(round(q[0])),int(round(q[1]))
            prof.append((s,wm[y,x]))
        on=[s for s,v in prof if v]
        if on and 0<t<1:
            # contiguous run nearest 0
            ss=[s for s,v in prof];vv=[v for s,v in prof];ci=min(range(len(ss)),key=lambda q:abs(ss[q]) if vv[q] else 99)
            if not vv[ci] or abs(ss[ci])>3: w,cc=0,0
            else:
                a=ci;b2=ci
                while a>0 and vv[a-1]:a-=1
                while b2<len(vv)-1 and vv[b2+1]:b2+=1
                w=ss[b2]-ss[a]+0.5;cc=(ss[a]+ss[b2])/2
        else: w,cc=0,0
        ws.append(min(w,9));cen.append(cc)
    ws=np.array(ws);
    # smooth & enforce spindle (0 at tips)
    ws=np.convolve(np.pad(ws,2,mode='edge'),np.ones(5)/5,'valid');ws[0]=ws[-1]=0
    left=[];right=[]
    for t,w in zip(np.linspace(0,1,N+1),ws):
        c0=p0+d*t
        left.append((c0+nrm*w/2).round(2).tolist());right.append((c0-nrm*w/2).round(2).tolist())
    poly=left+right[::-1][1:-1]
    ang=np.degrees(np.arctan2(-(p0[1]-p1[1]),(p0[0]-p1[0])))
    ginfo[nm]=dict(length=round(Ln,1),max_width=round(float(ws.max()),1),angle_deg_from_horizontal=round(float(np.degrees(np.arctan2(p1[1]-p0[1],p0[0]-p1[0]))),1),top=p0.tolist(),bottom=p1.tolist())
    band=np.zeros(g.shape,np.uint8);cv2.line(band,tuple(p0.astype(int)),tuple(p1.astype(int)),255,12)
    ref=wm&(band>0)
    R[nm]=(poly,(ref*255).astype(np.uint8))
print(json.dumps(ginfo))
# ---------- IoU
out={}
for nm,vv in R.items():
    if nm.startswith("_"):continue
    pts,ref=vv
    out[nm]={'points':len(pts),'iou':round(iou(polymask(pts,g.shape),ref),4) if ref is not None else None}
print(json.dumps(out,indent=0))
# ---------- gradient sampling
inner=cv2.erode(bref,k(9))>0
txt=(g<60)
stops=[]
for x in range(90,960,10):
    ys=np.where(inner[:,x]&~txt[:,x])[0]
    if len(ys)<5:continue
    col=np.median(im[ys,x].reshape(-1,3),0)[::-1].astype(int);stops.append((x,'#%02X%02X%02X'%tuple(col)))
print(stops)
tipm=(bref>0)&(cv2.erode(bref,k(5))>0);tipm[:, 110:]=False;tip=np.median(im[tipm].reshape(-1,3),0)[::-1].astype(int);print('tip','#%02X%02X%02X'%tuple(tip))
json.dump({k2:[v[0]] for k2,v in R.items() if not k2.startswith('_')},open(S+'/traced.json','w'))
json.dump({'ginfo':ginfo,'iou':out,'stops':stops,'shadow':[dx,dy,sc]},open(S+'/meta.json','w'),default=str)
