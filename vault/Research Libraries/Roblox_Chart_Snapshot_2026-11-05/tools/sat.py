import json, urllib.request, urllib.parse, sys, time, datetime
S="3f8a1c2e-1111-4a2b-9c3d-123456789abc"
def get(u):
    r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(r,timeout=30).read().decode('utf-8'))
res={}
for kw in sys.argv[1:]:
    games=[]
    try:
        d=get("https://apis.roblox.com/search-api/omni-search?"+urllib.parse.urlencode({"searchQuery":kw,"sessionId":S,"pageType":"all"}))
        for grp in d.get("searchResults",[]):
            if grp.get("contentGroupType")=="Game": games+=grp.get("contents",[])
    except Exception as e: print(kw,"ERR",e); time.sleep(3); continue
    ids=[g["universeId"] for g in games]
    meta={}
    for i in range(0,len(ids),50):
        for t in range(4):
            try:
                for m in get("https://games.roblox.com/v1/games?universeIds="+",".join(map(str,ids[i:i+50])))["data"]: meta[m["id"]]=m
                break
            except Exception: time.sleep(6)
    w=kw.lower().split()[0]
    titled=[g for g in games if w in g["name"].lower()]
    recent=[g for g in titled if meta.get(g["universeId"],{}).get("created","")>="2026-08-07"]
    top=sorted(games,key=lambda g:-(g.get("playerCount") or 0))[:6]
    print(f"\n== {kw}: results {len(games)}, titled {len(titled)}, titled<90d {len(recent)}, sumCCU {sum(g.get('playerCount') or 0 for g in titled)}")
    for g in top:
        m=meta.get(g["universeId"],{})
        print(f"   {g.get('playerCount')} | {g['name'][:45]} | {m.get('created','')[:10]} | v{m.get('visits')} | place {g.get('rootPlaceId')}")
    time.sleep(1.5)
