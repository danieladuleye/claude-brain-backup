import sys;sys.path.insert(0,'polish'); from polish import *
im=cv2.imread('ref_1920_hq.png')
def panel(S,box,Z=3,out=None,col=(0,255,0),under=None):
    x0,y0,x1,y1=box; ref=cv2.resize(im[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)
    H,W=(y1-y0)*Z,(x1-x0)*Z; ss=4
    f=np.zeros((H*ss,W*ss),np.uint8)
    for sg,v in ([(under,120)] if under is not None else [])+[(S,255)]:
        P=(B.flatten(list(sg),48)-[x0,y0])*Z*ss; cv2.fillPoly(f,[np.round(P).astype(np.int32)],v)
    f=cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA); fill=cv2.cvtColor(f,cv2.COLOR_GRAY2BGR)
    ov=ref.copy(); P=(B.flatten(list(S),48)-[x0,y0])*Z
    cv2.polylines(ov,[np.round(P*8).astype(np.int32)],True,col,1,cv2.LINE_AA,shift=3)
    for c in S: cv2.circle(ov,tuple(np.round((c[0]-[x0,y0])*Z).astype(int)),3,(0,0,255),-1)
    return np.hstack([ref,fill,ov])
if __name__=='__main__':
    S=np.load('polish/Header_Blade.npy',allow_pickle=True); Sh=np.load('polish/Header_Shadow.npy',allow_pickle=True) if len(sys.argv)>1 else None
    for nm,b in [('left',(30,90,290,300)),('mid',(280,120,620,280)),('mid2',(600,130,860,290)),('right',(840,130,1010,300))]:
        cv2.imwrite(f'polish/polish_{nm}.png',panel(S,b,3 if nm!='right' else 4,under=Sh))
