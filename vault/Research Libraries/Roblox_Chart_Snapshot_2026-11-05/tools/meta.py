import json, urllib.request, time
d=json.load(open('charts_live.json',encoding='utf-8'))
ids={}
for sid,gs in d.items():
    for i,g in enumerate(gs):
        ids.setdefault(g['universeId'],{'g':g,'sorts':[]})['sorts'].append(f"{sid}#{i+1}")
U=list(ids)
def get(u):
    r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(r,timeout=30).read().decode('utf-8'))
meta={}
for i in range(0,len(U),50):
    for t in range(3):
        try:
            for m in get("https://games.roblox.com/v1/games?universeIds="+",".join(map(str,U[i:i+50])))['data']: meta[m['id']]=m
            break
        except Exception as e: print('retry',e); time.sleep(5)
rows=[]
for u,v in ids.items():
    m=meta.get(u,{});g=v['g']
    up,dn=g.get('totalUpVotes') or 0,g.get('totalDownVotes') or 0
    rows.append(dict(uid=u,place=g['rootPlaceId'],name=g['name'],ccu=g.get('playerCount'),rating=round(100*up/(up+dn),1) if up+dn else None,votes=up+dn,genre=g.get('genreL1'),created=m.get('created','')[:10],updated=m.get('updated','')[:10],visits=m.get('visits'),desc=(m.get('description') or '')[:300].replace('\n',' '),sorts=' '.join(v['sorts'])))
json.dump(rows,open('rows.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(rows),len(meta))
