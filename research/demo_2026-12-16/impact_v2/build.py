import os, math, random, numpy as np
from PIL import Image
SRC=[r for r,_,f in os.walk('D:/Assets/04 Asset Library/VFX/CC0_Kenney_Particle_Pack/src') if 'circle_01.png' in f][0]
OUT=os.path.dirname(os.path.abspath(__file__))
W=512; NF=24; random.seed(20261216)
_c={}
def spr(n):
    if n not in _c:
        im=Image.open(f'{SRC}/{n}.png').convert('RGBA'); bg=Image.new('RGBA',im.size,(0,0,0,255)); bg.alpha_composite(im); _c[n]=bg.convert('L')
    return _c[n]
def ease_out(t): return 1-(1-min(max(t,0),1))**3
def ease_in(t): t=min(max(t,0),1); return t*t
STOPS=[(0,(1,1,.92)),(.22,(1,.86,.42)),(.5,(1,.5,.12)),(.78,(.75,.14,.04)),(1,(.28,.05,.02))]
def ramp(u):
    u=min(max(u,0),1)
    for (a,ca),(b,cb) in zip(STOPS,STOPS[1:]):
        if u<=b: k=(u-a)/(b-a); return np.array([ca[i]+(cb[i]-ca[i])*k for i in range(3)])
    return np.array(STOPS[-1][1])
def place(cv,name,cx,cy,size,rot,tint,alpha,add=True,aspect=1.0):
    if alpha<=0.004 or size<2: return
    im=spr(name).resize((max(2,int(size*aspect)),max(2,int(size))),Image.BICUBIC)
    if rot: im=im.rotate(rot,resample=Image.BICUBIC,expand=True)
    a=np.asarray(im,np.float32)/255; h,w=a.shape
    x0=int(cx-w/2); y0=int(cy-h/2)
    sx0=max(0,-x0); sy0=max(0,-y0); x1=min(W,x0+w); y1=min(W,y0+h)
    if x1<=sx0+x0 or y1<=sy0+y0: return
    m=a[sy0:y1-y0,sx0:x1-x0][...,None]; reg=cv[max(y0,0):y1,max(x0,0):x1]
    if add: reg+=m*np.array(tint)*alpha
    else:
        k=np.clip(m*alpha,0,1); reg[:]=reg*(1-k)+np.array(tint)*k
C=W/2
# particles
sparks=[]
for i in range(34):
    ang=random.uniform(0,2*math.pi); sp=random.uniform(9,26); sparks.append((ang,sp,random.uniform(10,20),random.uniform(0,2)))
def frame_add(f):
    cv=np.zeros((W,W,3),np.float32)
    # flash
    if f<7:
        k=1-f/7
        place(cv,'star_09',C,C,330*(0.5+0.8*ease_out(f/5)),f*9,(1,.95,.8),k)
        place(cv,'star_06',C,C,420*(0.4+0.9*ease_out(f/6)),45,(1,.8,.45),k*.9)
        place(cv,'flare_01',C,C,W*0.8,0,(1,.7,.3),k*.9,aspect=1.0)
    # shock rings
    for nm,sz,dur,tn,al in (('circle_03',400,13,(1,.72,.32),1.0),('circle_02',300,9,(1,.9,.6),.8)):
        if f<dur:
            t=f/dur; place(cv,nm,C,C,sz*(0.12+0.9*ease_out(t)),0,tn,al*(1-t)**1.2)
    # fireball
    seq=['scorch_01','fire_01','fire_02','scorch_02','fire_01','scorch_03']
    for j,nm in enumerate(seq[:4]):
        t=f/NF
        if f<17:
            s=(120+260*ease_out(t*1.4))*(1-0.12*j); u=min(1,t*1.15+.05*j)
            place(cv,nm,C+(j-1.5)*8,C-(j%2)*10,s,f*7*(1 if j%2 else -1)+j*60,ramp(u),min(1,1.5-t*1.2)*(0.9-0.1*j))
    # heat flames
    for j,nm in enumerate(('flame_01','flame_03')):
        if 1<=f<18:
            t=(f-1)/17; place(cv,nm,C,C-10,(180+240*ease_out(t))*(1+.15*j),f*5*(1 if j else -1),ramp(.3+t*.6),(1-t)*.7)
    # radial flame spikes
    for j in range(5):
        if 0<=f<9:
            ang=j*72+20; t=f/9; d=60+130*ease_out(t); r=math.radians(ang)
            place(cv,'muzzle_0%d'%(1+j%5),C+math.sin(r)*d,C-math.cos(r)*d,(60+80*ease_out(t))*(0.9+0.2*(j%3)),-ang+180,ramp(t*.6),.8*(1-t)**1.8,aspect=0.55)
    # slashes
    for j,(nm,rot,off) in enumerate((('slash_03',20,0),('slash_04',-30,2),('slash_01',150,3))):
        ff=f-off
        if 0<=ff<9:
            t=ff/9; place(cv,nm,C+math.cos(math.radians(rot))*20*t,C,260+250*ease_out(t),rot+40*t,(1,.92,.72),(1-t)**1.1)
    # spark streaks + dots
    for (ang,sp,life,delay) in sparks:
        ff=f-delay
        if 0<=ff<life:
            t=ff/life; d=sp*ff*(1-.03*ff); x=C+math.cos(ang)*d; y=C+math.sin(ang)*d+0.55*ff*ff
            vx=math.cos(ang)*sp; vy=math.sin(ang)*sp+1.1*ff; rotd=-math.degrees(math.atan2(vy,vx))+90
            col=ramp(t*.9)
            place(cv,'trace_06',x,y,18+sp*3.4,rotd,col,(1-t)**.8,aspect=0.5)
            place(cv,'star_05',x,y,16*(1-t*.6),0,(1,.95,.8),(1-t)*.9)
    # embers (dots floating up)
    for j in range(12):
        ff=f-2-j%4; 
        if 0<=ff<20:
            t=ff/20; a=j*2.4; x=C+math.cos(a)*(40+9*ff)+math.sin(ff*.5+j)*6; y=C+math.sin(a)*(30+6*ff)-ff*3
            place(cv,'circle_05',x,y,10*(1-t),0,ramp(.35+t*.5),(1-t))
    yy,xx=np.mgrid[0:W,0:W]; r=np.hypot(xx-C+.5,yy-C+.5)/C; cv*=np.clip((0.96-r)/0.2,0,1)[...,None]
    return cv
def frame_smoke(f):
    cv=np.zeros((W,W,3),np.float32); al=np.zeros((W,W,1),np.float32)
    # build smoke as premultiplied rgb + alpha for normal blending
    tmp=np.zeros((W,W,3),np.float32); amask=np.zeros((W,W,3),np.float32)
    for j,nm in enumerate(('smoke_04','smoke_07','smoke_09','smoke_05','smoke_10')):
        ff=f-5-j
        if 0<=ff<NF-5:
            t=ff/(NF-6); sz=(150+270*ease_out(t))*(0.85+0.1*j); a=ease_in(min(1,ff/7))*(1-ease_in(t))*.75
            ang=j*70; ox=math.cos(math.radians(ang))*60*ease_out(t); oy=math.sin(math.radians(ang))*50*ease_out(t)-40*t
            col=np.array([.2,.17,.15])*(1-t)+np.array([.32,.3,.3])*t
            col=col+ (1-min(1,t*3))*np.array([.22,.08,.02])
            place(tmp,nm,C+ox,C+oy,sz,f*2*(1 if j%2 else -1)+j*50,col,a,add=False)
            place(amask,nm,C+ox,C+oy,sz,f*2*(1 if j%2 else -1)+j*50,(1,1,1),a,add=False)
    # debris
    for j,nm in enumerate(('dirt_01','dirt_02')):
        if 0<=f-1<14:
            t=(f-1)/14; place(tmp,nm,C,C+20*t,(180+300*ease_out(t)),j*40,(.22,.17,.12),(1-t)*.5,add=False); place(amask,nm,C,C+20*t,(180+300*ease_out(t)),j*40,(1,1,1),(1-t)*.5,add=False)
    return tmp, np.clip(amask[...,:1],0,1)
bgy=np.linspace(0,1,W)[:,None,None]; BG=(np.array([.06,.07,.12])*(1-bgy)+np.array([.03,.03,.05])*bgy)*np.ones((W,W,3),np.float32)
BG[int(W*.82):]*=1.3
adds=[frame_add(f) for f in range(NF)]; smk=[frame_smoke(f) for f in range(NF)]
prev=[]
for f in range(NF):
    sm,a=smk[f]; img=BG*(1-a)+sm   # smoke tmp already blended in "color*alpha" style
    img=np.clip(img+adds[f],0,1); prev.append(Image.fromarray((img*255).astype(np.uint8)))
g=prev+[prev[-1]]*6
g[0].save(OUT+'/impact_v2.gif',save_all=True,append_images=g[1:],duration=45,loop=0)
S=[prev[i].resize((256,256)) for i in range(0,NF,3)]
st=Image.new('RGB',(256*8,256)); [st.paste(im,(256*i,0)) for i,im in enumerate(S)]; st.save(OUT+'/impact_v2_frames.png')
# game-ready flipbooks: additive 4x4, 256 cells, frames 0..15 (stretched over 24)
idx=[round(i*(NF-1)/15) for i in range(16)]
sheet=np.zeros((1024,1024,4),np.uint8)
for i,k in enumerate(idx):
    fr=np.clip(adds[k],0,1); fr=np.asarray(Image.fromarray((fr*255).astype(np.uint8)).resize((256,256),Image.LANCZOS),np.float32)/255
    a=fr.max(-1,keepdims=True); rgb=np.where(a>0,fr/np.maximum(a,1e-6),0)
    sheet[(i//4)*256:(i//4+1)*256,(i%4)*256:(i%4+1)*256]=(np.concatenate([rgb,a],-1)*255).astype(np.uint8)
Image.fromarray(sheet).save(OUT+'/impact_v2_additive_flipbook.png'); print('ok')
