import {randomUUID} from 'crypto';
const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<6;i++){const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {err:r.status};await sleep(1500*(i+1))}return {err:429}};
const qs={'build a robot':/robot|mech|android/i,'robot factory':/robot|android/i,'humanoid robot':/robot|humanoid|android/i,'robot simulator':/robot/i,'train a robot':/robot/i,'be a ghost':/ghost|haunt|poltergeist/i,'haunt the house':/haunt|ghost|scare/i,'scare people':/scare|haunt|ghost/i,'be the monster':/be (a|the) |monster/i,'build an ai':/\bai\b/i};
for(const [q,re] of Object.entries(qs)){
 const d=await get(`https://apis.roblox.com/search-api/omni-search?searchQuery=${encodeURIComponent(q)}&pageType=all&sessionId=${randomUUID()}`);
 if(d.err){console.log('##',q,'ERR',d.err);continue}
 const g=(d.searchResults||[]).filter(x=>x.contentGroupType==='Game').flatMap(x=>x.contents||[]);
 const ids=g.map(x=>x.universeId);const m=new Map();
 for(let i=0;i<ids.length;i+=50){const r=await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(','));for(const x of r.data||[])m.set(x.id,x)}
 const t=g.filter(x=>re.test(x.name)).map(x=>({...x,...(m.get(x.universeId)||{})}));
 const recent=t.filter(x=>(x.created||'')>='2026-09-20');
 console.log(`\n## ${q}: ${g.length} results, ${t.length} title hits, ${recent.length} made in 90d, ${recent.filter(x=>x.playerCount>500).length} of those >500`);
 for(const x of t.sort((a,b)=>b.playerCount-a.playerCount).slice(0,7))console.log('  ',x.playerCount,'|',x.name.replace(/[^\x20-\x7e]/g,'').trim(),'|',(x.created||'?').slice(0,10),'|',((x.visits||0)/1e6).toFixed(1)+'M','| max',x.maxPlayers,'|',Math.round(100*(x.totalUpVotes||0)/Math.max(1,(x.totalUpVotes||0)+(x.totalDownVotes||0)))+'%');
}
