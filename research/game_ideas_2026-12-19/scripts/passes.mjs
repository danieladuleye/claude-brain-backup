import fs from 'fs';
const list=JSON.parse(fs.readFileSync('games.json','utf8'));
const sleep=ms=>new Promise(f=>setTimeout(f,ms));
for(const n of ['Build an AI','Be a teacher!','Hyper Realistic Ragdoll','Sneaky Thief','Be a Cheater']){
 const g=list.find(x=>x.name.includes(n));if(!g){console.log(n,'not charted');continue}
 let r;for(let i=0;i<5;i++){r=await fetch(`https://apis.roblox.com/game-passes/v1/universes/${g.id}/game-passes?passView=Full&pageSize=100`);if(r.status!==429)break;await sleep(2000*(i+1))}
 if(!r.ok){console.log(n,'ERR',r.status);continue}
 const d=await r.json();
 console.log('\n##',g.name,g.id,'best ranks',JSON.stringify(g.sorts));
 console.log((d.gamePasses||[]).filter(p=>p.isForSale!==false&&p.price).sort((a,b)=>b.price-a.price).map(p=>`${(p.displayName||p.name).replace(/[^\x20-\x7e]/g,'').trim()} ${p.price}`).join(' | ')||'no passes listed');
 const q=await fetch('https://games.roblox.com/v1/games?universeIds='+g.id);if(q.ok)console.log((await q.json()).data[0].description.replace(/[^\x20-\x7e\n]/g,'').slice(0,900));
}
