import cv2,numpy as np,json,sys
sys.path.insert(0,'tools'); import bezfit as B
M=np.load('polish/masks.npy',allow_pickle=True).item()
def gsmooth(Q,s):
    if s<=0 or len(Q)<8: return Q
    n=len(Q); r=min(int(3*s),n-1)
    pre=2*Q[0]-Q[1:r+1][::-1]; post=2*Q[-1]-Q[-r-1:-1][::-1]
    X=np.vstack([pre,Q,post]); k=np.exp(-0.5*(np.arange(-r,r+1)/s)**2); k/=k.sum()
    Y=np.c_[np.convolve(X[:,0],k,'same'),np.convolve(X[:,1],k,'same')][r:r+n]
    Y[0]=Q[0];Y[-1]=Q[-1]; return Y
def fit(mask,sig=3,k=12,turn=55,maxd=7,extra=(),drop=(),smooth=6.0,tol=1.5,premorph=0):
    m=mask.copy()
    if premorph: 
        ke=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(premorph,premorph))
        m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,ke),cv2.MORPH_CLOSE,ke)
    P=B.contour_from_mask(m,sig=sig); n=len(P)
    ci,_=B.corners(P,k=k,turn_deg=turn)
    ci=[i for i in ci if all(np.linalg.norm(P[i]-np.array(d))>6 for d in drop)]
    for ex in extra:
        j=int(np.argmin(np.linalg.norm(P-np.array(ex),axis=1)))
        if all(min(abs(j-q),n-abs(j-q))>8 for q in ci): ci.append(j)
    ci=sorted(ci); cp={i:B.sharpen(P,i,k,maxd) for i in ci}
    runs=[]
    for a,b in zip(ci,ci[1:]+[ci[0]+n]):
        Q=P[np.arange(a,b+1)%n].copy(); Q[0]=cp[a]; Q[-1]=cp[b%n]
        Q=gsmooth(Q,smooth*4)       # 4 samples / px
        runs.append(B.fit_seg(Q,tol))
    return runs
def segs(runs): return [c for r in runs for c in r]
def rast(pts,shape,ss=4):
    H,W=shape; f=np.zeros((H*ss,W*ss),np.uint8); cv2.fillPoly(f,[np.round(pts*ss).astype(np.int32)],255)
    return cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA)
def iou(a,b): a=a>127;b=b>0; return float((a&b).sum()/max(1,(a|b).sum()))
def wiggles(runs,minlen=60,short=25):
    cnt=0
    for r in runs:
        t=np.linspace(0,1,200)[:,None]; pts=[];kap=[]
        for c in r:
            d1=3*(1-t)**2*(c[1]-c[0])+6*(1-t)*t*(c[2]-c[1])+3*t*t*(c[3]-c[2])
            d2=6*(1-t)*(c[2]-2*c[1]+c[0])+6*t*(c[3]-2*c[2]+c[1])
            kap.append((d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/(np.linalg.norm(d1,axis=1)**3+1e-9)); pts.append(B.bez(c,t[:,0]))
        p=np.vstack(pts); kk=np.concatenate(kap)
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
        if s[-1]<minlen: continue
        sg=np.sign(np.where(np.abs(kk)<2e-3,0,kk)); 
        # runs of constant nonzero sign
        idx=np.where(sg!=0)[0]; 
        if len(idx)<2: continue
        sv=sg[idx]; br=np.where(np.diff(sv)!=0)[0]
        starts=np.r_[0,br+1]; ends=np.r_[br,len(sv)-1]
        for j in range(1,len(starts)-1):
            L=s[idx[ends[j]]]-s[idx[starts[j]]]
            if L<short: cnt+=1
    return cnt
def svg(runs): return B.to_svg(segs(runs))
