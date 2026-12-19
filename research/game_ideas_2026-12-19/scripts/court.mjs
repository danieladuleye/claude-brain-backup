const sleep=ms=>new Promise(f=>setTimeout(f,ms));const C=s=>String(s||'').replace(/[^\x20-\x7e]/g,'').replace(/\s+/g,' ').trim();
const get=async u=>{for(let i=0;i<12;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return null}catch{}await sleep(2500*(i+1))}return null};
const all=new Map();const re=new RegExp(process.argv[3],'i');
for(const q of process.argv[2].split('|')){for(const tok of ['']){const s=await get('https://apis.roblox.com/search-api/omni-search?searchQuery='+encodeURIComponent(q)+'&pageToken='+tok+'&sessionId=a&pageType=all');for(const r of s?.searchResults||[])for(const g of r.contents||[])if(g.universeId)all.set(g.universeId,g)}
 const a=await get('https://apis.roblox.com/games-autocomplete/v1/get-suggestion/'+encodeURIComponent(q));console.log('suggest',q,'->',(a?.entries||[]).map(e=>C(e.searchQuery)).filter(Boolean).slice(0,8).join(', '))}
const ids=[...all.keys()];let d=[];for(let i=0;i<ids.length;i+=50)d.push(...((await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(',')))?.data||[]));
const m=d.filter(g=>re.test(C(g.name)+' '+C(g.description))).sort((a,b)=>b.playing-a.playing);
console.log('\nall results',d.length,'matching title or description',m.length);
for(const g of m.slice(0,45))console.log(String(g.playing).padStart(6),g.created.slice(0,10),(g.visits/1e6).toFixed(2)+'M','max'+g.maxPlayers,'|',C(g.name).slice(0,44),'|',(C(g.description).match(new RegExp('.{0,60}('+process.argv[3]+').{0,90}','i'))||[''])[0]);
