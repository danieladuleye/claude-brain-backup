import sys,json,cv2,numpy as np; sys.path.insert(0,'hc'); import comp
N=sys.argv[1]; ref=cv2.imread('ref_1920_hq.png'); box=(20,90,1010,330)
S={s['name']:s for s in json.load(open('shapes.json'))}
M=np.load('polish/masks.npy',allow_pickle=True).item(); blade=M['bref']>0
L=np.load('hc/labels.npy')
bs=S['Header_Blade']['svg']; lo,hi=comp.bbox(bs)
xs=[100,950]; u=lambda x:(x-lo[0])/(hi[0]-lo[0])
stops=[[0,'#F9F8FAFF'],[.24,'#F2E9F9FF'],[.5,'#F8DFF7FF'],[.61,'#F0B9F7FF'],[.82,'#DE85F7FF'],[.97,'#D046F3FF']]
base=dict(name='Blade',svg=bs,fill=json.load(open('hc/base_fill.json')) if len(sys.argv)>2 else dict(type='linear',x1=u(100),y1=.5,x2=u(950),y2=.5,stops=stops))
gl=[dict(name=n,svg=S[n]['svg'],fill='#FFFFFFFF') for n in ('Glimmer_L','Glimmer_M','Glimmer_R')]
lay=json.load(open('hc/hdr_layers.json'))
out=comp.render([base]+lay+gl,box,ref)
r=ref[box[1]:box[3],box[0]:box[2]]; d=comp.dE(r,out)
mk=blade[box[1]:box[3],box[0]:box[2]] & ~np.isin(L,[1,5])[box[1]:box[3],box[0]:box[2]]
print('hdr iter',N,'meanDE inside blade (excl text/dark)',round(float(d[mk].mean()),2),'median',round(float(np.median(d[mk])),2))
comp.side(r,out,d*mk,f'loop_hdr_{N}.png',3)
cv2.imwrite(f'hc/out_hdr_{N}.png',out)
