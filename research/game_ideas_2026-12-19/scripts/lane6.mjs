import fs from 'fs';import {randomUUID} from 'crypto';
const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<10;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {err:r.status}}catch(e){}await sleep(1800*(i+1))}return {err:429}};
const C=s=>String(s).replace(/[^\x20-\x7e]/g,'').trim();
const L={
 deadlypark:[['dangerous theme park','worst theme park','unsafe theme park','ragdoll theme park','deadly theme park','death park','action park','ragdoll roller coaster','death coaster','ragdoll rides','run a theme park','my theme park','theme park empire','build a theme park','amusement park'],/park|coaster|\brides?\b|amusement|carnival/i],
 waterpark:[['waterpark','build your waterpark','ragdoll waterpark','water slide','run a waterpark'],/water ?park|slide/i],
 ragdollbiz:[['ragdoll factory','ragdoll tycoon','ragdoll empire','ragdoll hotel','ragdoll airport','ragdoll hospital','ragdoll delivery','ragdoll circus','ragdoll gym','ragdoll school','ragdoll restaurant','ragdoll shop','run a ragdoll'],/ragdoll/i],
 crashlab:[['crash test lab','crash test dummy','test dummy','product tester','safety test','break the dummy','dummy factory'],/crash test|dummy|tester|testing lab/i],
 circus:[['circus','circus tycoon','run a circus','my circus','human cannonball','circus empire'],/circus|cannonball/i],
 stunt:[['stuntman','stunt show','stunt tycoon','movie stunts'],/stunt/i]};
const out={};
for(const [k,[qs,re]] of Object.entries(L)){const m=new Map();for(const q of qs){const d=await get(`https://apis.roblox.com/search-api/omni-search?searchQuery=${encodeURIComponent(q)}&pageType=all&sessionId=${randomUUID()}`);for(const x of (d.searchResults||[]).filter(x=>x.contentGroupType==='Game').flatMap(x=>x.contents||[]))if(re.test(x.name))m.set(x.universeId,{...x,ad:x.isSponsored||m.get(x.universeId)?.ad})}
 const ids=[...m.keys()],g=[];for(let i=0;i<ids.length;i+=50)g.push(...((await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(','))).data||[]));
 const ac=[];for(const q of qs.slice(0,6)){const a=await get('https://apis.roblox.com/games-autocomplete/v1/get-suggestion/'+encodeURIComponent(q));ac.push(...(a.entries||[]).map(e=>e.searchQuery).filter(s=>re.test(s||'')))}
 const rec=g.filter(x=>x.created>='2026-09-20');const like=x=>{const s=m.get(x.id);return Math.round(100*s.totalUpVotes/Math.max(1,s.totalUpVotes+s.totalDownVotes))};
 console.log(`\n## ${k}: ${g.length} titles, ${rec.length} in 90d, ${rec.filter(x=>x.playing>=500).length} at 500+ | suggests: ${[...new Set(ac)].slice(0,16).join(', ')}`);
 for(const x of [...g].sort((a,b)=>b.playing-a.playing).slice(0,14))console.log('  ',x.playing,'|',C(x.name).slice(0,50),'|',x.created.slice(0,10),'|',(x.visits/1e6).toFixed(1)+'M',like(x)+'%',m.get(x.id).ad?'AD':'',x.id);
 console.log('   past:',g.filter(x=>x.created<'2026-06-01').sort((a,b)=>b.visits-a.visits).slice(0,6).map(x=>C(x.name).slice(0,32)+' '+(x.visits/1e6).toFixed(0)+'M '+x.created.slice(0,4)+' '+like(x)+'% now '+x.playing).join('; '));out[k]=g;fs.writeFileSync('lane6.json',JSON.stringify(out))}
