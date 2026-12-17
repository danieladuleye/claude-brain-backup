import sys,json,cv2,numpy as np
sys.path.insert(0,'polish'); sys.path.insert(0,'hc')
from polish import fit,segs,svg as tosvg,rast,iou,wiggles,B
import comp
N=sys.argv[1]; sm_=float(sys.argv[2]) if len(sys.argv)>2 else 6
ref=cv2.imread('ref_1920_hq.png'); box=(1120,120,1300,290); x0,y0,x1,y1=box
H,W=ref.shape[:2]
hsv=cv2.cvtColor(cv2.medianBlur(ref,3),cv2.COLOR_BGR2HSV).astype(int)
win=np.zeros((H,W),bool); win[135:285,1150:1285]=True
red=win&(hsv[...,1]>110)&(hsv[...,2]>150)&((hsv[...,0]>135)|(hsv[...,0]<8))
red=cv2.morphologyEx(red.astype(np.uint8)*255,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
n,cc,st,_=cv2.connectedComponentsWithStats(red); i=1+np.argmax(st[1:,4]); red=(cc==i).astype(np.uint8)*255
body=red.copy(); cs,_=cv2.findContours(red,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(body,cs,-1,255,-1)
xm=(body>0)&(red==0)&(hsv[...,2]>200)   # X pixels
wht=win&(hsv[...,1]<70)&(hsv[...,2]>205)&(body==0)
wht=wht.astype(np.uint8)*255
n,cc,st,_=cv2.connectedComponentsWithStats(cv2.dilate(body,np.ones((5,5)))|wht)
lab=cc[body>0][0]; wsil=((cc==lab)&((wht>0)|(body>0))).astype(np.uint8)*255
wsil=cv2.morphologyEx(wsil,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
out=[];st_=[]
for nm,m in (('Close_White',wsil),('Close_Red',body)):
    ys,xs=np.nonzero(m); ex=[(xs.min(),ys[xs.argmin()]),(xs.max(),ys[xs.argmax()]),(xs[ys.argmin()],ys.min())]
    runs=fit(m,extra=ex,sig=2,k=8,turn=50,maxd=4,smooth=sm_/3,tol=0.8)
    sv=tosvg(runs); r=rast(B.flatten(segs(runs)),m.shape); st_.append((nm,len(segs(runs)),round(iou(r,m),3),wiggles(runs,minlen=20,short=6)))
    out.append(dict(name=nm,svg=sv,fill='#FFFFFFFF',opacity=1,blur=0,blend='NORMAL'))
# gradient on red, sampled excluding X
lo,hi=comp.bbox(out[1]['svg']); ys,xs=np.nonzero((red>0)); v=(ys-lo[1])/(hi[1]-lo[1]); u=(xs-lo[0])/(hi[0]-lo[0])
c=ref[ys,xs][:,::-1].astype(float); stops=[]
A=np.c_[np.ones_like(u),u,v]; co,*_=np.linalg.lstsq(A,c,rcond=None); _,_,vt=np.linalg.svd(co[1:].T); d=vt[0]*np.sign(vt[0][1]); t=u*d[0]+v*d[1]; t0,t1=np.percentile(t,1),np.percentile(t,99); tt=(t-t0)/(t1-t0)
for o in (0,.33,.66,1):
    s=np.abs(tt-o)<.12; m_=np.median(c[s],0); stops.append([o,'#%02X%02X%02XFF'%tuple(int(x) for x in m_)])
cu,cv=u.mean(),v.mean(); tc=cu*d[0]+cv*d[1]
p1=np.array([cu,cv])+(t0-tc)*d; p2=np.array([cu,cv])+(t1-tc)*d
out[1]['fill']=dict(type='linear',x1=round(p1[0],3),y1=round(p1[1],3),x2=round(p2[0],3),y2=round(p2[1],3),stops=stops)
ys,xs=np.nonzero(xm); bx=(xs.min(),ys.min(),xs.max(),ys.max())
X=dict(name='Close_X',type='text',text='X',font='Montserrat ExtraBold',fill='#FFFFFFFF',cx=float((bx[0]+bx[2]+1)/2),cy=float((bx[1]+bx[3]+1)/2),
       size=float(max(bx[2]-bx[0],bx[3]-bx[1])+1)*float(sys.argv[4]) if len(sys.argv)>4 else 0.82,stroke_px=float(sys.argv[3]) if len(sys.argv)>3 else 6.5,
       glyph_box=[int(bx[0]),int(bx[1]),int(bx[2]-bx[0]+1),int(bx[3]-bx[1]+1)],font_size_est=round((bx[3]-bx[1]+1)/0.72,1),opacity=1,blur=0,blend='NORMAL')
out.append(X)
r=comp.render(out,box,ref*0+np.array([70,70,70],np.uint8)) # neutral bg
# metric inside silhouette, composite over ref outside to compare visually
rr=ref[y0:y1,x0:x1]; msk=(wsil>0)[y0:y1,x0:x1]
r=np.where(msk[...,None],r,rr); d=comp.dE(rr,r)
print('close',N,st_,'meanDE in shapes',round(float(d[msk].mean()),2),'red-only',round(float(d[(body>0)[y0:y1,x0:x1]].mean()),2))
comp.side(rr,r,d*msk,f'loop_close_{N}.png',3)
json.dump(out,open('hc/close_layers.json','w'),indent=1)
