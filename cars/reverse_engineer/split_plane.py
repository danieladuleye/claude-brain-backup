# Split one OBJ into two by part centre along an axis; recentre each half like split_obj.py does.
import sys
src, axis, cut, outa, outb = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
head=[];V=[];VT=[];VN=[];G=[];cur=None
for line in open(src,encoding='utf-8'):
    t=line[:2]
    if t=='v ': V.append(tuple(map(float,line.split()[1:4])))
    elif t=='vt': VT.append(line)
    elif t=='vn': VN.append(line)
    elif line.startswith('mtllib'): head.append(line)
    elif t=='g ': cur={'n':line,'body':[]};G.append(cur)
    else: cur['body'].append(line)
def centre(g):
    vs=set()
    for l in g['body']:
        if l.startswith('f '):
            for tok in l.split()[1:]: vs.add(int(tok.split('/')[0])-1)
    cs=[V[i][axis] for i in vs]; return (min(cs)+max(cs))/2, vs
for out, side in ((outa, True), (outb, False)):
    mem=[g for g in G if (centre(g)[0] < cut) == side]
    allv=set().union(*[centre(g)[1] for g in mem])
    mn=[min(V[i][k] for i in allv) for k in range(3)]; mx=[max(V[i][k] for i in allv) for k in range(3)]
    cx=(mn[0]+mx[0])/2; cz=(mn[2]+mx[2])/2; by=mn[1]
    vmap={};tmap={};nmap={};vo=[];to=[];no=[];body=[]
    for g in mem:
        body.append(g['n'])
        for l in g['body']:
            if not l.startswith('f '): body.append(l); continue
            toks=[]
            for tok in l.split()[1:]:
                p=tok.split('/'); vi=int(p[0])-1
                if vi not in vmap:
                    x,y,z=V[vi]; vmap[vi]=len(vo)+1; vo.append('v %.5f %.5f %.5f\n'%(x-cx,y-by,z-cz))
                s=str(vmap[vi])
                if len(p)>1 and p[1]:
                    ti=int(p[1])-1
                    if ti not in tmap: tmap[ti]=len(to)+1; to.append(VT[ti])
                    s+='/'+str(tmap[ti])
                elif len(p)>2: s+='/'
                if len(p)>2 and p[2]:
                    ni=int(p[2])-1
                    if ni not in nmap: nmap[ni]=len(no)+1; no.append(VN[ni])
                    s+='/'+str(nmap[ni])
                toks.append(s)
            body.append('f '+' '.join(toks)+'\n')
    open(out,'w',encoding='utf-8').writelines(head+vo+to+no+body)
    print(out, len(mem),'parts', [round(mx[k]-mn[k],2) for k in range(3)])
