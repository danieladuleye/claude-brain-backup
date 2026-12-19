const ids=process.argv[2].split(',');const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<8;i++){const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {data:[],err:r.status};await sleep(2000*(i+1))}return {data:[]}};
const r=await get('https://games.roblox.com/v1/games?universeIds='+ids.join(','));
for(const g of r.data){console.log('\n##',g.name.replace(/[^\x20-\x7e]/g,'').trim(),'|',g.playing,'|',g.created.slice(0,10),'|',(g.visits/1e6).toFixed(1)+'M | max',g.maxPlayers);console.log((g.description||'').replace(/\s+/g,' ').slice(0,420));
 const p=await get(`https://apis.roblox.com/game-passes/v1/universes/${g.id}/game-passes?passView=Full&pageSize=100`);
 console.log('PASSES',(p.gamePasses||p.data||[]).filter(x=>x.price).map(x=>(x.displayName||x.name||'').replace(/[^\x20-\x7e]/g,'').trim()+' '+x.price).join(', ').slice(0,420))}
