# Local compositor: renders layer specs (svg path in build coords) and compares to ref_1920_hq.png
import cv2,numpy as np,re,json
SS=4
def parse(d):
    toks=re.findall(r'[MLCZ]|-?\d*\.?\d+',d); i=0; polys=[]; cur=[]; p=None; cmd=None
    while i<len(toks):
        t=toks[i]
        if t in 'MLCZ': cmd=t; i+=1
        if cmd=='Z':
            if cur: polys.append(np.array(cur)); cur=[]
            continue
        if cmd=='M':
            if cur: polys.append(np.array(cur))
            p=np.array([float(toks[i]),float(toks[i+1])]); cur=[p]; i+=2; cmd='L'
        elif cmd=='L':
            p=np.array([float(toks[i]),float(toks[i+1])]); cur.append(p); i+=2
        elif cmd=='C':
            c=[p]+[np.array([float(toks[i+2*k]),float(toks[i+2*k+1])]) for k in range(3)]; i+=6
            for tt in np.linspace(0,1,17)[1:]:
                cur.append((1-tt)**3*c[0]+3*(1-tt)**2*tt*c[1]+3*(1-tt)*tt*tt*c[2]+tt**3*c[3])
            p=c[3]
    if cur: polys.append(np.array(cur))
    return polys
def hexa(h):
    h=h.lstrip('#'); h=h+'FF' if len(h)==6 else h
    return np.array([int(h[k:k+2],16) for k in (0,2,4,6)],np.float32)/255
def cov(svg,box):
    x0,y0,x1,y1=box; W,H=(x1-x0)*SS,(y1-y0)*SS; m=np.zeros((H,W),np.uint8)
    pts=[np.round((P-[x0,y0])*SS).astype(np.int32) for P in parse(svg)]
    cv2.fillPoly(m,pts,255); return m.astype(np.float32)/255
def bbox(svg):
    P=np.vstack(parse(svg)); return P.min(0),P.max(0)
def fillimg(fill,svg,box):
    x0,y0,x1,y1=box; W,H=(x1-x0)*SS,(y1-y0)*SS
    if isinstance(fill,str): return np.broadcast_to(hexa(fill),(H,W,4)).copy()
    lo,hi=bbox(svg); sz=np.maximum(hi-lo,1e-3)
    X,Y=np.meshgrid((np.arange(W)+.5)/SS+x0,(np.arange(H)+.5)/SS+y0)
    u=(X-lo[0])/sz[0]; v=(Y-lo[1])/sz[1]
    dx,dy=fill['x2']-fill['x1'],fill['y2']-fill['y1']
    t=((u-fill['x1'])*dx+(v-fill['y1'])*dy)/max(dx*dx+dy*dy,1e-9)
    st=fill['stops']; o=np.array([s[0] for s in st]); C=np.array([hexa(s[1]) for s in st])
    t=np.clip(t,o[0],o[-1]); out=np.stack([np.interp(t,o,C[:,k]) for k in range(4)],-1)
    return out.astype(np.float32)
def render(layers,box,bg):
    x0,y0,x1,y1=box
    img=cv2.resize(bg[y0:y1,x0:x1].astype(np.float32)/255,None,fx=SS,fy=SS,interpolation=cv2.INTER_LINEAR)[...,::-1]
    for L in layers:
        if L.get('type')=='text':
            c=np.zeros(img.shape[:2],np.float32)
            s=L['size']; th=max(1,int(round(L['stroke_px']*SS)))
            cx,cy=(L['cx']-x0)*SS,(L['cy']-y0)*SS; h=s*SS/2
            for a,b in (((-h,-h),(h,h)),((-h,h),(h,-h))):
                cv2.line(c,(int(cx+a[0]),int(cy+a[1])),(int(cx+b[0]),int(cy+b[1])),1.0,th)
            col=np.broadcast_to(hexa(L['fill']),img.shape[:2]+(4,))
        else:
            c=cov(L['svg'],box); col=fillimg(L['fill'],L['svg'],box)
        a=c*col[...,3]*L.get('opacity',1)
        if L.get('blur',0)>0: a=cv2.GaussianBlur(a,(0,0),L['blur']*SS)
        rgb=col[...,:3]
        if L.get('blend','NORMAL')=='OVERLAY':
            rgb=np.where(img<.5,2*img*rgb,1-2*(1-img)*(1-rgb))
        img=img*(1-a[...,None])+rgb*a[...,None]
    img=cv2.resize(img,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
    return (np.clip(img[...,::-1],0,1)*255).astype(np.uint8)
def dE(a,b):
    la=cv2.cvtColor(a.astype(np.float32)/255,cv2.COLOR_BGR2LAB); lb=cv2.cvtColor(b.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
    return np.linalg.norm(la-lb,axis=2)
def side(ref,out,d,path,sc=3):
    hm=cv2.applyColorMap(np.clip(d*8,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO)
    im=np.vstack([ref,out,hm]) if ref.shape[1]>ref.shape[0]*2 else np.hstack([ref,out,hm])
    cv2.imwrite(path,cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC if sc<3 else cv2.INTER_NEAREST))
