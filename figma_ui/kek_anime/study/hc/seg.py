import cv2,numpy as np
M=np.load('polish/masks.npy',allow_pickle=True).item()
ref=cv2.imread('ref_1920_hq.png'); m=M['bref']>0
sm=cv2.bilateralFilter(cv2.medianBlur(ref,5),9,40,9)
lab=cv2.cvtColor(sm,cv2.COLOR_BGR2LAB).astype(np.float32)
X=lab[m]; K=7
_,lbl,C=cv2.kmeans(X,K,None,(3,30,0.5),5,cv2.KMEANS_PP_CENTERS)
L=np.full(m.shape,-1);L[m]=lbl[:,0]
o=np.argsort(C[:,0])[::-1]
cols=cv2.cvtColor(C[None].astype(np.uint8),cv2.COLOR_LAB2BGR)[0]
vis=np.zeros_like(ref)
for k in range(K): vis[L==k]=cols[k]; print(k,cols[k][::-1],(L==k).sum())
np.save('hc/labels.npy',L)
y0,y1,x0,x1=90,330,20,1010
cv2.imwrite('hc/seg.png',cv2.resize(np.vstack([sm[y0:y1,x0:x1],vis[y0:y1,x0:x1]]),None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST))
