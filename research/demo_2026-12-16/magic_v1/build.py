import os, math, random, numpy as np
from PIL import Image
SRC=[r for r,_,f in os.walk('D:/Assets/04 Asset Library/VFX/CC0_Kenney_Particle_Pack/src') if 'circle_01.png' in f][0]
OUT=os.path.dirname(os.path.abspath(__file__)); W=512; NF=24; C=W/2; random.seed(7)
_c={}
def spr(n):
    if n not in _c:
        im=Image.open(f'{SRC}/{n}.png').convert('RGBA'); bg=Image.new('RGBA',im.size,(0,0,0,255)); bg.alpha_composite(im); _c[n]=bg.convert('L')
    return _c[n]
def eo(t): return 1-(1-min(max(t,0),1))**3
def ei(t): t=min(max(t,0),1); return t*t
STOPS=[(0,(.95,1,1)),(.25,(.45,.9,1)),(.55,(.5,.45,1)),(.8,(.55,.2,.9)),(1,(.15,.08,.4))]
def ramp(u):
    u=min(max(u,0),1)
    for (a,ca),(b,cb) in zip(STOPS,STOPS[1:]):
        if u<=b: k=(u-a)/(b-a); return np.array([ca[i]+(cb[i]-ca[i])*k for i in range(3)])
def place(cv,name,cx,cy,sw,sh,rot,tint,alpha):
    if alpha<=.004 or sw<2 or sh<2: return
    im=spr(name).resize((max(2,int(sw)),max(2,int(sh))),Image.BICUBIC)
    if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=True)
    a=np.asarray(im,np.float32)/255; h,w=a.shape; x0=int(cx-w/2); y0=int(cy-h/2)
    sx=max(0,-x0); sy=max(0,-y0); x1=min(W,x0+w); y1=min(W,y0+h)
    if x1<=x0+sx or y1<=y0+sy: return
    cv[max(y0,0):y1,max(x0,0):x1]+=a[sy:y1-y0,sx:x1-x0][...,None]*np.array(tint)*alpha
motes=[(random.uniform(0,6.28),random.uniform(25,120),random.uniform(0,6),random.uniform(1.5,4)) for _ in range(26)]
def frame(f):
    cv=np.zeros((W,W,3),np.float32); GY=C+120
    grow=eo(f/4); fade=1-ei((f-11)/9)
    # ground rune circles (flattened)
    for nm,sz,spd,al in (('magic_02',400,5,.95),('magic_01',300,-8,.8),('circle_02',380,0,.55),('magic_03',200,12,.7)):
        s=sz*(.15+.85*grow); place(cv,nm,C,GY,s,s*.42,0,ramp(.3),0) if False else None
        im_rot=f*spd
        # rotate before squash so runes spin on the ground plane
        im=spr(nm).resize((int(s),int(s)),Image.BICUBIC).rotate(im_rot,resample=Image.BICUBIC)
        sq=im.resize((int(s),max(2,int(s*.42))),Image.BICUBIC); a=np.asarray(sq,np.float32)/255; h,w=a.shape
        x0=int(C-w/2); y0=int(GY-h/2); x1=min(W,x0+w); y1=min(W,y0+h); sx=max(0,-x0); sy=max(0,-y0)
        if x1>x0+sx and y1>y0+sy: cv[max(y0,0):y1,max(x0,0):x1]+=a[sy:y1-y0,sx:x1-x0][...,None]*ramp(.3+.1*(f%3))*al*fade
    # light pillar
    if 1<=f<16:
        t=(f-1)/15; p=eo((f-1)/3)*(1-ei((f-9)/7))
        for nm,wd,al in (('star_05',70,1.0),('trace_06',50,.9),('trace_07',30,.8)):
            place(cv,nm,C,GY-150*p,wd*(1+.2*math.sin(f)),420*p+60,0,ramp(.1+t*.4),al*p)
    # charging orb then release
    if f<3:
        t=f/3; s=40+110*ei(t)
        place(cv,'circle_05',C,GY-70,s*1.8,s*1.8,0,ramp(.35),.9*t+.1)
        place(cv,'magic_05',C,GY-70,s*1.3,s*1.3,f*10,ramp(.1),1)
        place(cv,'star_08',C,GY-70,s*1.6,s*1.6,f*-12,ramp(.2),.9*t)
    # burst at 11
    if 3<=f<13:
        t=(f-3)/10
        place(cv,'star_09',C,GY-70,560*(.55+.45*eo(t)),560*(.55+.45*eo(t)),f*4,ramp(.05+t*.3),1.3*(1-t)**1.2)
        place(cv,'circle_03',C,GY-70,440*(.1+.9*eo(t)),440*(.1+.9*eo(t)),0,ramp(.3+t*.3),(1-t))
        place(cv,'magic_03',C,GY-70,330*(.3+.7*eo(t)),330*(.3+.7*eo(t)),45*t,ramp(.2),(1-t)*.9)
        for j in range(6):
            ang=j*60+f*3; r=math.radians(ang); d=40+170*eo(t)
            place(cv,'spark_0%d'%(1+j%2),C+math.cos(r)*d,GY-70+math.sin(r)*d*.8,170,170,-ang,ramp(.15+t*.4),(1-t)**1.5)
    # twirl swirls
    for j,nm in enumerate(('twirl_01','twirl_02','twirl_03')):
        if 1<=f<18:
            t=(f-1)/17; s=(140+200*eo(t))
            place(cv,nm,C,GY-70,s,s,f*(14+4*j)*(1 if j%2 else -1)+j*90,ramp(.2+.3*j/3+t*.3),(1-ei(t))*.8)
    # rising motes
    for (a,rad,delay,sp) in motes:
        ff=f-delay*.6-2
        if 0<=ff<18:
            t=ff/18; ang=a+ff*.3; x=C+math.cos(ang)*rad*(1-.3*t); y=GY-ff*sp*5+math.sin(ang)*rad*.3
            place(cv,'star_04' if int(a*10)%2 else 'circle_05',x,y,22*(1-t*.5),22*(1-t*.5),0,ramp(.1+t*.4),(1-t)*(0.4+.6*(math.sin(ff*1.3+a)**2)))
    yy,xx=np.mgrid[0:W,0:W]; r=np.hypot(xx-C+.5,yy-C+.5)/C; cv*=np.clip((.96-r)/.2,0,1)[...,None]
    return cv
bgy=np.linspace(0,1,W)[:,None,None]; BG=(np.array([.05,.05,.1])*(1-bgy)+np.array([.03,.03,.06])*bgy)*np.ones((W,W,3),np.float32); BG[int(W*.7):]*=1.4
fr=[frame(f) for f in range(NF)]
prev=[Image.fromarray((np.clip(BG+x,0,1)*255).astype(np.uint8)) for x in fr]
g=prev+[prev[-1]]*6; g[0].save(OUT+'/magic_v1.gif',save_all=True,append_images=g[1:],duration=45,loop=0)
st=Image.new('RGB',(256*8,256)); [st.paste(prev[i].resize((256,256)),(256*k,0)) for k,i in enumerate(range(0,NF,3))]; st.save(OUT+'/magic_v1_frames.png')
idx=[round(i*(NF-1)/15) for i in range(16)]; sheet=np.zeros((1024,1024,4),np.uint8)
for i,k in enumerate(idx):
    f_=np.asarray(Image.fromarray((np.clip(fr[k],0,1)*255).astype(np.uint8)).resize((256,256),Image.LANCZOS),np.float32)/255
    a=f_.max(-1,keepdims=True); rgb=np.where(a>0,f_/np.maximum(a,1e-6),0)
    sheet[(i//4)*256:(i//4+1)*256,(i%4)*256:(i%4+1)*256]=(np.concatenate([rgb,a],-1)*255).astype(np.uint8)
Image.fromarray(sheet).save(OUT+'/magic_v1_additive_flipbook.png'); print('ok')
