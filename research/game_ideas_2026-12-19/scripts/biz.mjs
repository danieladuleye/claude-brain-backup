import fs from 'fs';import {randomUUID} from 'crypto';
const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<12;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {err:r.status}}catch(e){}await sleep(1500*(i+1))}return {err:429}};
const J=f=>JSON.parse(fs.readFileSync(f)),ids=new Set();
for(const t of Object.values(J('revive.json')))for(const g of t.games)ids.add(g.id);
for(const f of ['lane5.json','lane6.json'])for(const l of Object.values(J(f)))for(const g of l)ids.add(g.id);
for(const g of J('games.json'))ids.add(g.id);
// wider search so the sample isn't only my old themes
for(const q of ['run a shop','run a business','own a store','my empire','hire workers tycoon','serve customers','sell to get rich','factory tycoon','motel','hotel','cafe','build a business','start a business','job simulator','manage a','my shop','sell a million','flip items','landlord','delivery business','animal shelter','daycare','grow your business','idle empire','money tycoon','ragdoll','ragdoll 2','realistic ragdoll','ragdoll physics','ragdoll fight','ragdoll christmas','new ragdoll','for animals','animals','animal shelter','steal animals','throw for animals','raise animals']){const d=await get(`https://apis.roblox.com/search-api/omni-search?searchQuery=${encodeURIComponent(q)}&pageType=all&sessionId=${randomUUID()}`);for(const x of (d.searchResults||[]).filter(x=>x.contentGroupType==='Game').flatMap(x=>x.contents||[]))ids.add(x.universeId)}
const all=[...ids].filter(Number.isFinite);console.log('ids',all.length);const g=[];
for(let i=0;i<all.length;i+=50){const r=await get('https://games.roblox.com/v1/games?universeIds='+all.slice(i,i+50).join(','));g.push(...(r.data||[]))}
const keep=g.map(x=>({id:x.id,n:x.name,d:x.description||'',p:x.playing,v:x.visits,c:x.created,u:x.updated,max:x.maxPlayers,f:x.favoritedCount,g:x.genre_l2||x.genre}));
for(let i=0;i<keep.length;i+=50){const r=await get('https://games.roblox.com/v1/games/votes?universeIds='+keep.slice(i,i+50).map(x=>x.id).join(','));for(const v of r.data||[]){const k=keep.find(y=>y.id===v.id);k.up=v.upVotes;k.dn=v.downVotes}}
fs.writeFileSync('pool.json',JSON.stringify(keep));console.log('pool',keep.length,'with votes',keep.filter(x=>x.up!=null).length);
