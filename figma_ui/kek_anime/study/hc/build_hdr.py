import sys,json,cv2,numpy as np
sys.path.insert(0,'polish'); sys.path.insert(0,'hc')
from polish import fit,segs,svg as tosvg,rast,iou,wiggles,B
import comp
P=json.load(open('hc/params_hdr.json'))
S={s['name']:s for s in json.load(open('shapes.json'))}
M=np.load('polish/masks.npy',allow_pickle=True).item(); blade=M['bref']>0
L=np.load('hc/labels.npy'); ref=cv2.imread('ref_1920_hq.png')
dark=(L==1)|(L==5)
def grad_fit(sv,region):
    lo,hi=comp.bbox(sv); sz=np.maximum(hi-lo,1)
    ys,xs=np.nonzero(region); u=(xs-lo[0])/sz[0]; v=(ys-lo[1])/sz[1]
    c=ref[ys,xs][:,::-1].astype(float)
    A=np.c_[np.ones_like(u),u,v]; co,*_=np.linalg.lstsq(A,c,rcond=None)
    G=co[1:].T; _,_,vt=np.linalg.svd(G); d=vt[0]
    if d[0]<0: d=-d
    t=u*d[0]+v*d[1]; t0,t1=np.percentile(t,2),np.percentile(t,98)
    tt=(t-t0)/max(t1-t0,1e-6); A=np.c_[np.ones_like(tt),tt]; co,*_=np.linalg.lstsq(A,c,rcond=None)
    # project bbox-unit endpoints: point where t=t0 / t1 along d through centroid
    cu,cv=u.mean(),v.mean(); tc=cu*d[0]+cv*d[1]
    p1=np.array([cu,cv])+(t0-tc)*d; p2=np.array([cu,cv])+(t1-tc)*d
    hx=lambda c:'#%02X%02X%02XFF'%tuple(int(np.clip(round(x),0,255)) for x in c)
    return dict(type='linear',x1=round(p1[0],3),y1=round(p1[1],3),x2=round(p2[0],3),y2=round(p2[1],3),
                stops=[[0,hx(co[0])],[1,hx(co[0]+co[1])]])
out=[]; stats=[]
known=~dark
for lay in P['layers']:
    m=np.isin(L,lay['labels']).astype(np.uint8)*255
    m[dark & blade]=0
    # fill text/glimmer holes by closing within blade
    k=lay.get('close',9); ke=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,ke)
    ko=lay.get('open',5); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(ko,ko)))
    m[~blade]=0
    n,cc,st,_=cv2.connectedComponentsWithStats(m)
    for i in sorted(range(1,n),key=lambda i:-st[i,4]):
        if st[i,4]<lay.get('minarea',150): continue
        mi=(cc==i).astype(np.uint8)*255
        ys,xs=np.nonzero(mi); ex=[(xs.min(),ys[xs.argmin()]),(xs.max(),ys[xs.argmax()])]
        runs=fit(mi,extra=ex,sig=3,k=12,turn=lay.get('turn',60),maxd=6,smooth=lay.get('smooth',6),tol=lay.get('tol',1.5))
        sv=tosvg(runs); r=rast(B.flatten(segs(runs)),mi.shape)
        excl=(mi>0)&known
        for hi in lay.get('above',[]): pass
        fl=grad_fit(sv,excl & np.isin(L,lay['own']))
        nm=f"{lay['name']}_{len([o for o in out if o['name'].startswith(lay['name'])])+1}"
        out.append(dict(name=nm,svg=sv,fill=fl,opacity=lay.get('opacity',1),blur=lay.get('blur',0),blend='NORMAL'))
        stats.append((nm,len(segs(runs)),round(iou(r,mi),3),wiggles(runs)))
json.dump(out,open('hc/hdr_layers.json','w'),indent=1)
for s in stats: print(s)
