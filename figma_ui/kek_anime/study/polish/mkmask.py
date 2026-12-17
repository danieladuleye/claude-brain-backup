import cv2,numpy as np,sys
src=open('trace_hq.py').read().split('# ---------- PANEL')[0]
sys.argv=['x','.','.']; exec(src)
def k(n): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
red=(((Hh>=145)|(Hh<=10))&(Sa>95)&(V>90)).astype(np.uint8)*255
rr=np.zeros_like(red);rr[110:300,1130:1310]=255;red&=rr
red=cv2.morphologyEx(red,cv2.MORPH_CLOSE,k(5))
n,l,st,_=cv2.connectedComponentsWithStats(red);i=1+np.argmax(st[1:,4])
red=fillc(biggest(((l==i)*255).astype(np.uint8))[:,0,:],red.shape)
np.save('polish/masks.npy',{'red':red,'sp':sp,'bref':bref,'shref':shref},allow_pickle=True)
im=cv2.imread('ref_1920_hq.png'); cv2.imwrite('polish/ref_hdr.png',im[60:340,20:1280])
cv2.imwrite('polish/masks.png',np.vstack([bref[60:340,20:1280],shref[60:340,20:1280]]))
cv2.imwrite('polish/splat.png',cv2.resize(np.hstack([im[120:300,1120:1300],cv2.cvtColor(np.maximum(red,sp//2),cv2.COLOR_GRAY2BGR)[120:300,1120:1300]]),None,fx=3,fy=3))
