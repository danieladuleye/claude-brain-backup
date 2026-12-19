import fs from 'fs';import {randomUUID} from 'crypto';
const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<10;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {err:r.status}}catch(e){}await sleep(1800*(i+1))}return {err:429}};
const C=s=>String(s||'').replace(/[^\x20-\x7e]/g,'').replace(/\s+/g,' ').trim();
const S=async q=>((await get(`https://apis.roblox.com/search-api/omni-search?searchQuery=${encodeURIComponent(q)}&pageType=all&sessionId=${randomUUID()}`)).searchResults||[]).filter(x=>x.contentGroupType==='Game').flatMap(x=>x.contents||[]);
console.log('SUGGEST CONTROL');for(const q of ['dangerous theme park','dangerous library','ragdoll theme park','ragdoll library','deadly rides','worst theme park','unsafe rides','dangerous rides'])console.log(' ',q,'=>',((await get('https://apis.roblox.com/games-autocomplete/v1/get-suggestion/'+encodeURIComponent(q))).entries||[]).map(e=>e.searchQuery).slice(0,8).join(', '));
const m=new Map();console.log('TOP RESULTS');for(const q of ['dangerous theme park','worst theme park','ragdoll theme park','deadly rides','build your theme park','my theme park','run a theme park','ragdoll tycoon','launch guests','ragdoll guests','build dangerous rides','amusement park tycoon','ragdoll amusement park','build a ride','deadly waterpark']){const r=await S(q);r.forEach(x=>m.set(x.universeId,x));console.log(' ',q,'=>',r.slice(0,9).map(x=>C(x.name).slice(0,30)+' '+x.playerCount).join(' ; '))}
const ids=[...m.keys()],g=[];for(let i=0;i<ids.length;i+=50)g.push(...((await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(','))).data||[]));
const re=/(park|ride|coaster|attraction)/i,re2=/ragdoll|launch|danger|deadly|unsafe|injur|fling|crash|lawsuit|chaos|fly/i;
console.log('\nDESCRIPTIONS THAT MENTION BOTH RIDES/PARKS AND DANGER/RAGDOLL');
for(const x of g.filter(x=>re.test(x.name+x.description)&&re2.test(x.name+x.description)&&!/obby|cart ride|parkour/i.test(x.name)).sort((a,b)=>b.playing-a.playing).slice(0,28))console.log(x.playing,'|',C(x.name).slice(0,46),'|',x.created.slice(0,10),'|',(x.visits/1e6).toFixed(1)+'M |',C(x.description).slice(0,260));
