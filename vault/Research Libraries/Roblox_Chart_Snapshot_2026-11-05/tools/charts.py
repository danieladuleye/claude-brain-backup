import json, urllib.request, sys, time
S="3f8a1c2e-1111-4a2b-9c3d-123456789abc"
def get(u):
    r=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(r,timeout=30).read().decode('utf-8'))
out={}
for sid in ["top-trending","up-and-coming","top-playing-now","top-earning","top-revisited","top-rated","fun-with-friends","top-paid-access"]:
    games=[];tok=""
    for _ in range(4):
        try:
            d=get(f"https://apis.roblox.com/explore-api/v1/get-sort-content?sessionId={S}&sortId={sid}&device=computer&country=all&pageToken={tok}")
        except Exception as e:
            print(sid,"ERR",e);break
        games+=d.get("games",[]);tok=d.get("nextPageToken") or ""
        if not tok:break
    out[sid]=games;print(sid,len(games))
json.dump(out,open("charts_live.json","w",encoding="utf-8"))
