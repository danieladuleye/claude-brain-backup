import fs from 'fs';const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<14;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {err:r.status}}catch(e){}await sleep(1500*(i+1))}return {err:429}};
const win=fs.readFileSync('win.txt','utf8').trim().split(/\s+/).map(s=>s.split(',').map(Number));const pool=JSON.parse(fs.readFileSync('pool.json'));const P=new Map(pool.map(x=>[x.id,x]));
const miss=win.map(w=>w[0]).filter(i=>!P.has(i));
for(let i=0;i<miss.length;i+=50){const q=miss.slice(i,i+50).join(',');for(const x of (await get('https://games.roblox.com/v1/games?universeIds='+q)).data||[])P.set(x.id,{id:x.id,n:x.name,d:x.description||'',p:x.playing,v:x.visits,c:x.created,u:x.updated,max:x.maxPlayers,f:x.favoritedCount,g:x.genre_l2||x.genre});for(const v of (await get('https://games.roblox.com/v1/games/votes?universeIds='+q)).data||[]){const k=P.get(v.id);if(k){k.up=v.upVotes;k.dn=v.downVotes}}}
const biz=/customer|your (own )?(shop|store|business|restaurant|factory|empire|company|caf|salon|studio|motel|hotel)|hire|tycoon|serve /i;
const W=win.map(w=>({...P.get(w[0]),rp:w[1],rev:w[2],k:'win'})).filter(x=>x.n);
const wid=new Set(W.map(x=>x.id));const no=/obby|tower|horror|\+1|escape/i;
const recentFlop=[...P.values()].filter(x=>!wid.has(x.id)&&x.c>='2026-09-01'&&x.c<'2026-12-12'&&x.p<30&&x.v>=20000&&biz.test(x.n+' '+x.d)&&!no.test(x.n)).map(x=>({...x,k:'flop'}));
console.log('winners',W.length,'recent winners',W.filter(x=>x.c>='2026-09-01').length,'| flops with 20K+ visits',recentFlop.length);
// deterministic sample of flops
const F=recentFlop.sort((a,b)=>a.id-b.id).filter((_,i,a)=>i%Math.max(1,Math.floor(a.length/120))===0).slice(0,120);
const out=[...W,...F];
for(const x of out){const p=await get(`https://apis.roblox.com/game-passes/v1/universes/${x.id}/game-passes?passView=Full&pageSize=100`);x.ps=(p.gamePasses||p.data||[]).filter(y=>y.price).map(y=>[y.displayName||y.name,y.price]);
 let b=[],c='';for(let k=0;k<3;k++){const r=await get(`https://badges.roblox.com/v1/universes/${x.id}/badges?limit=100&sortOrder=Asc&cursor=${c}`);b.push(...(r.data||[]).map(y=>[y.name,y.statistics?.awardedCount||0,y.created?.slice(0,10)]));c=r.nextPageCursor;if(!c)break}x.bd=b;fs.writeFileSync('detail.json',JSON.stringify(out))}
console.log('done',out.length);
