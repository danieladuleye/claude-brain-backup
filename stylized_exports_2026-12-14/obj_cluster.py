import sys, json, re, collections
path, out = sys.argv[1], sys.argv[2]
groups = []; cur = None
with open(path, 'r', encoding='utf-8', errors='replace') as f:
    for line in f:
        t = line[:2]
        if t == 'v ':
            x, y, z = map(float, line.split()[1:4])
            if cur is None:
                cur = {'name': '_root', 'faces': 0, 'mat': None, 'mn': [1e9]*3, 'mx': [-1e9]*3}; groups.append(cur)
            for i, c in enumerate((x, y, z)):
                if c < cur['mn'][i]: cur['mn'][i] = c
                if c > cur['mx'][i]: cur['mx'][i] = c
        elif t in ('o ', 'g '):
            cur = {'name': line[2:].strip(), 'faces': 0, 'mat': None, 'mn': [1e9]*3, 'mx': [-1e9]*3}; groups.append(cur)
        elif t == 'f ':
            cur['faces'] += 1
        elif line.startswith('usemtl'):
            cur['mat'] = line.split(None, 1)[1].strip()
groups = [g for g in groups if g['mn'][0] < 1e8]
# cluster: union parts whose boxes (grown by 1 stud-ish margin) overlap
pad = 0.5
n = len(groups); parent = list(range(n))
def find(a):
    while parent[a] != a:
        parent[a] = parent[parent[a]]; a = parent[a]
    return a
order = sorted(range(n), key=lambda i: groups[i]['mn'][0])
active = []
for i in order:
    gi = groups[i]
    active = [j for j in active if groups[j]['mx'][0] + pad >= gi['mn'][0] - pad]
    for j in active:
        gj = groups[j]
        if all(gi['mn'][k] - pad <= gj['mx'][k] + pad and gj['mn'][k] - pad <= gi['mx'][k] + pad for k in range(3)):
            parent[find(i)] = find(j)
    active.append(i)
cl = collections.defaultdict(list)
for i in range(n): cl[find(i)].append(i)
res = []
for root, idx in cl.items():
    mn = [min(groups[i]['mn'][k] for i in idx) for k in range(3)]
    mx = [max(groups[i]['mx'][k] for i in idx) for k in range(3)]
    names = collections.Counter(re.sub(r'\d+$', '', groups[i]['name']) for i in idx)
    res.append({'parts': len(idx), 'faces': sum(groups[i]['faces'] for i in idx),
                'size': [round(mx[k]-mn[k], 1) for k in range(3)], 'center': [round((mx[k]+mn[k])/2, 1) for k in range(3)],
                'top_names': names.most_common(6), 'members': [groups[i]['name'] for i in idx]})
res.sort(key=lambda r: r['faces'])
json.dump(res, open(out, 'w'), indent=1)
print('clusters', len(res))
for r in res:
    print(f"{r['faces']:7d}f {r['parts']:4d}p size {r['size']} @ {r['center']}  {', '.join(f'{a}x{b}' for a,b in r['top_names'][:4])}")
