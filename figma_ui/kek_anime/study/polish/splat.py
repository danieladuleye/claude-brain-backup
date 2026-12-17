import sys;sys.path.insert(0,'polish'); from polish import *
from scipy.optimize import minimize
import json
m776=cv2.imread('btnx_mask776.png',0); red=M['red']; sp=M['sp']
runs=fit(m776,sig=10,k=40,turn=50,maxd=30,smooth=30,tol=7.0)
S=segs(runs); F=B.flatten(S); c0=F.mean(0)
print('776 anchors',len(S),'corners',len(runs),'wig@776',wiggles(runs,minlen=240,short=110))
def R(a): a=np.deg2rad(a); return np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
def sim(p,v): return ((p-c0)*v[0])@R(v[1]).T+v[2:4]
def Tw(p,v,c): return ((p-c)*v[1])@R(v[0]).T+c+v[2:4]
def jl(v):
    PR=sim(F,v[:4]); mr=rast(PR,red.shape,2)>127; PW=Tw(PR,v[4:],v[2:4])
    return (1-iou(mr*255,red))+(1-iou((mr|(rast(PW,red.shape,2)>127))*255,sp))
ry,rx=np.where(red>0); best=None
for a0 in (-2,2,6):
    r=minimize(jl,[0.2223,a0,rx.mean(),ry.mean(),-5,1.02,-3,3],method='Nelder-Mead',options=dict(maxiter=2500,xatol=0.01,fatol=1e-6))
    if best is None or r.fun<best.fun: best=r
v=best.x; c=v[2:4]
SR=[sim(q,v[:4]) for q in S]; SW=[Tw(q,v[4:],c) for q in SR]
PR=B.flatten(SR); mr=rast(PR,red.shape)
vis=(sp>0)  # red visible region = red mask; IoU vs red mask
print('map',v.round(4),'IoU red',round(iou(mr,red),4),'union',round(iou(np.maximum(mr,rast(B.flatten(SW),red.shape)),sp),4))
np.save('polish/splat.npy',{'R':SR,'W':SW,'v':v,'iou_red':iou(mr,red),'iou_union':iou(np.maximum(mr,rast(B.flatten(SW),red.shape)),sp),'anchors':len(S),'wig':wiggles(runs,minlen=240,short=110)},allow_pickle=True)
sys.argv=['x']; from view import panel
cv2.imwrite('polish/polish_splat.png',panel(np.array(SR),(1140,130,1290,290),4,under=np.array(SW)))
