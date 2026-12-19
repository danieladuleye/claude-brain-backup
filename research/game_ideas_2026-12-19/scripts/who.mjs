// node who.mjs "name|name": search each name, show the best match with description, votes, badges and passes
const sleep=ms=>new Promise(f=>setTimeout(f,ms));const C=s=>String(s||'').replace(/[^\x20-\x7e]/g,'').replace(/\s+/g,' ').trim();
const get=async u=>{for(let i=0;i<10;i++){const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return null;await sleep(2500*(i+1))}return null};
for(const q of process.argv[2].split('|')){const s=await get('https://apis.roblox.com/search-api/omni-search?searchQuery='+encodeURIComponent(q)+'&pageToken=&sessionId=a&pageType=all');
 const gs=(s?.searchResults||[]).flatMap(r=>r.contents||[]).filter(g=>g.universeId);const n=x=>C(x).toLowerCase().replace(/[^a-z0-9 ]/g,'');
 const m=gs.filter(g=>n(g.name).includes(n(q))).sort((a,b)=>b.playerCount-a.playerCount)[0]||gs[0];if(!m){console.log('\n## none:',q);continue}
 const g=(await get('https://games.roblox.com/v1/games?universeIds='+m.universeId))?.data?.[0];if(!g)continue;
 const p=await get(`https://apis.roblox.com/game-passes/v1/universes/${g.id}/game-passes?passView=Full&pageSize=100`),b=await get(`https://badges.roblox.com/v1/universes/${g.id}/badges?limit=25&sortOrder=Asc`);
 console.log(`\n## ${C(g.name)} [${g.id}] | ${g.playing} now | made ${g.created.slice(0,10)} | ${(g.visits/1e6).toFixed(2)}M visits | ${Math.round(100*m.totalUpVotes/Math.max(1,m.totalUpVotes+m.totalDownVotes))}% liked | max ${g.maxPlayers} | by ${C(g.creator.name)}`);
 console.log(C(g.description).slice(0,650));
 console.log('PASSES:',(p?.gamePasses||[]).filter(x=>x.price).map(x=>C(x.displayName||x.name)+' '+x.price).join(', ').slice(0,450));
 const bs=(b?.data||[]).map(x=>[C(x.name),x.statistics.awardedCount]).sort((a,b)=>b[1]-a[1]);if(bs.length)console.log('BADGES:',bs.slice(0,12).map(x=>x[0]+' '+Math.round(100*x[1]/Math.max(1,bs[0][1]))+'%').join(' > '));
 console.log('SAME SEARCH:',gs.filter(x=>x!==m).slice(0,7).map(x=>C(x.name).slice(0,34)+' '+x.playerCount).join(' | '));}
