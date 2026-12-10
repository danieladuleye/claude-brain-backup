import json, urllib.request, urllib.parse, sys, time
S="3f8a1c2e-1111-4a2b-9c3d-123456789abc"
def get(u):
    r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(r,timeout=30).read().decode('utf-8'))
for kw in sys.argv[1:]:
    seen={}
    for q in [kw, kw+" game", kw+" simulator", "steal "+kw, kw+" tycoon"]:
        try:
            d=get("https://apis.roblox.com/search-api/omni-search?"+urllib.parse.urlencode({"searchQuery":q,"sessionId":S,"pageType":"all"}))
        except Exception as e: time.sleep(4); continue
        for grp in d.get("searchResults",[]):
            if grp.get("contentGroupType")=="Game":
                for g in grp["contents"]:
                    if kw.split()[-1] in g["name"].lower(): seen[g["universeId"]]=g
        time.sleep(1)
    c=sorted([g.get("playerCount") or 0 for g in seen.values()],reverse=True)
    print(f"{kw}: titled unique {len(c)} | >=500: {sum(x>=500 for x in c)} | >=2k: {sum(x>=2000 for x in c)} | median {c[len(c)//2] if c else 0}")
