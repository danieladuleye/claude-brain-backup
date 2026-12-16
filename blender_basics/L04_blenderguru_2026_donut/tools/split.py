import json,re,sys
R=sys.argv[1]; out=sys.argv[2]
ch=json.load(open(R+'/status.json'))['chapters']
lines=open(R+'/transcript.txt',encoding='utf-8').read().splitlines()
def t(l):
    m=re.match(r'\[(\d+):(\d+)(?::(\d+))?\.(\d)\]',l)
    if not m: return None
    a=[int(x) for x in m.groups()[:3] if x is not None]
    return a[0]*3600+a[1]*60+a[2] if len(a)==3 else a[0]*60+a[1]
bounds=[c[0] for c in ch]+[10**9]
files=[open(f'{out}/p{i+1}.txt','w',encoding='utf-8') for i in range(len(ch))]
cur=0
for l in lines:
    s=t(l)
    if s is not None:
        while s>=bounds[cur+1]: cur+=1
    # compress: join into paragraphs w/ timestamp every line kept short
    files[cur].write(l+'\n')
