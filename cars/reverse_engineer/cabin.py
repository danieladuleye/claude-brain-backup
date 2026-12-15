# Interior estimate: parts whose whole box sits inside the cabin volume (inset from the body sides, middle of the length, between sill and roof)
import sys, json, os
res = {}
for f in sys.argv[1:]:
    V=[];G=[];cur=None
    for line in open(f,encoding='utf-8'):
        if line.startswith('v '): V.append(tuple(map(float,line.split()[1:4])))
        elif line.startswith('g '): cur={'n':line[2:].strip(),'vi':set(),'f':0};G.append(cur)
        elif line.startswith('f '):
            cur['f']+=1
            for t in line.split()[1:]: cur['vi'].add(int(t.split('/')[0])-1)
    B=[]
    for g in G:
        cs=[V[i] for i in g['vi']]; B.append((g, [min(c[k] for c in cs) for k in range(3)], [max(c[k] for c in cs) for k in range(3)]))
    mn=[min(b[1][k] for b in B) for k in range(3)]; mx=[max(b[2][k] for b in B) for k in range(3)]
    sz=[mx[k]-mn[k] for k in range(3)]; L=0 if sz[0]>sz[2] else 2; W=2-L
    def inside(lo,hi):
        return (lo[W]>mn[W]+.12*sz[W] and hi[W]<mx[W]-.12*sz[W] and lo[L]>mn[L]+.2*sz[L] and hi[L]<mx[L]-.2*sz[L]
                and lo[1]>mn[1]+.15*sz[1] and hi[1]<mn[1]+.85*sz[1])
    ins=[(g['n'],g['f']) for g,lo,hi in B if inside(lo,hi)]
    tot=sum(g['f'] for g,_,_ in B)
    res[os.path.basename(f)[:-4]]={'cabin_parts':len(ins),'cabin_tris':sum(x[1] for x in ins),'total_tris':tot}
    print(os.path.basename(f)[:-4], len(ins), 'parts', sum(x[1] for x in ins), 'of', tot, 'tris')
json.dump(res, open(os.path.join(os.path.dirname(sys.argv[1]),'interiors.json'),'w'), indent=1)
