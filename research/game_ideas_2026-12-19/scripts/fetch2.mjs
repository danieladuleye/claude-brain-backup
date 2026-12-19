import fs from 'fs';import {randomUUID} from 'crypto';
const get=async u=>{for(let i=0;i<12;i++){const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)throw new Error(r.status+' '+u);await new Promise(f=>setTimeout(f,2000*(i+1)))}throw new Error('429 '+u)};
const views=[['computer','us'],['phone','us'],['computer','gb'],['phone','gb']];
const res=await Promise.all(views.map(([d,c])=>get(`https://apis.roblox.com/explore-api/v1/get-sorts?sessionId=${randomUUID()}&device=${d}&country=${c}`)));
const all=new Map();
res.forEach((r,i)=>{for(const s of r.sorts||[])for(const [rank,g] of (s.games||[]).entries()){const e=all.get(g.universeId)||{id:g.universeId,name:(g.name||'').replace(/[^\x20-\x7e]/g,'').trim(),ccu:g.playerCount,up:g.totalUpVotes,down:g.totalDownVotes,sorts:{}};e.sorts[s.sortId]=Math.min(e.sorts[s.sortId]??999,rank+1);all.set(g.universeId,e)}});
const ids=[...all.keys()];
for(let i=0;i<ids.length;i+=50){const r=await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(','));for(const g of r.data){const e=all.get(g.id);Object.assign(e,{created:g.created.slice(0,10),max:g.maxPlayers,visits:g.visits,desc:(g.description||'').replace(/\s+/g,' ').replace(/[^\x20-\x7e]/g,'').slice(0,170),genre:g.genre_l2||g.genre_l1})}}
const list=[...all.values()];fs.writeFileSync('games.json',JSON.stringify(list));
console.log('games',list.length,'sorts',[...new Set(list.flatMap(g=>Object.keys(g.sorts)))]);
const cut='2026-10-15';
for(const g of list.filter(g=>g.created>=cut).sort((a,b)=>b.ccu-a.ccu).slice(0,75))console.log([g.ccu,g.name,Math.round(100*g.up/Math.max(1,g.up+g.down))+'%',g.created,'max'+g.max,(g.visits/1e6).toFixed(1)+'M',g.genre,g.desc].join(' | '));
