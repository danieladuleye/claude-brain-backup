import {randomUUID} from 'crypto';
const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<9;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {err:r.status}}catch(e){}await sleep(1800*(i+1))}return {err:429}};
const m=new Map();
for(const q of ['chiropractor','chiropractor simulator','chiro','crack it','crack a back','back crack','crack backs','adjust spine','stretch your neck','massage','bone cracking','quiropractico','quiropraxia','crack your back asmr','be a chiropractor','realigning','human repair shop','fix people'])for(const x of ((await get(`https://apis.roblox.com/search-api/omni-search?searchQuery=${encodeURIComponent(q)}&pageType=all&sessionId=${randomUUID()}`)).searchResults||[]).filter(x=>x.contentGroupType==='Game').flatMap(x=>x.contents||[]))m.set(x.universeId,{...x,q});
const ids=[...m.keys()],g=[];for(let i=0;i<ids.length;i+=50)g.push(...((await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(','))).data||[]));
const re=/chiro|crack (it|back|neck|bone|spine)|spine|vertebra|back ?pain|posture|quiropr|massage|joint/i;
for(const x of g.filter(x=>re.test(x.name+' '+x.description)).sort((a,b)=>b.playing-a.playing)){const s=m.get(x.id);console.log(x.playing,'|',x.name.replace(/[^\x20-\x7e]/g,'').trim(),'|',x.created.slice(0,10),'upd',x.updated.slice(0,10),'|',x.visits,'visits | max',x.maxPlayers,'|',s.totalUpVotes,'/',s.totalDownVotes,s.isSponsored?'AD':'','\n    ',(x.description||'').replace(/\s+/g,' ').slice(0,330))}
console.log('checked',g.length);
