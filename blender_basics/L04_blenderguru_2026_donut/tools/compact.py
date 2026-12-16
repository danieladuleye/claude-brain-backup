import re,sys
for i in range(1,9):
    L=open(f'p{i}.txt',encoding='utf-8').read().splitlines()
    out=[];buf=[];last=-99
    for l in L:
        m=re.match(r'\[(\d+):(\d+)\.\d\]\s*(.*)',l)
        if not m: continue
        s=int(m[1])*60+int(m[2])
        if s-last>=30:
            if buf: out.append(' '.join(buf))
            buf=[f'[{s//60}:{s%60:02d}]']; last=s
        buf.append(m[3])
    out.append(' '.join(buf))
    open(f'c{i}.txt','w',encoding='utf-8').write('\n'.join(out))
