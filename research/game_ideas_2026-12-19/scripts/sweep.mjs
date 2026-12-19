import fs from 'fs';const sleep=ms=>new Promise(f=>setTimeout(f,ms));const C=s=>String(s||'').replace(/[^\x20-\x7e]/g,'').replace(/\s+/g,' ').trim();
const get=async u=>{for(let i=0;i<12;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return null}catch{}await sleep(2500*(i+1))}return null};
const jobs=process.argv[2].split(',');const out={};
for(const j of jobs){const seen=new Map();for(const q of ['be a '+j,j+' simulator']){const s=await get('https://apis.roblox.com/search-api/omni-search?searchQuery='+encodeURIComponent(q)+'&pageToken=&sessionId=a&pageType=all');for(const r of s?.searchResults||[])for(const g of r.contents||[])if(g.universeId)seen.set(g.universeId,g)}
 const key=j.split(' ')[0].slice(0,5).toLowerCase(),t=[...seen.values()].filter(g=>C(g.name).toLowerCase().includes(key));
 const ids=t.map(g=>g.universeId);let d=[];for(let i=0;i<ids.length;i+=50){d.push(...((await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(',')))?.data||[]))}
 d.sort((a,b)=>b.playing-a.playing);const r=d.filter(g=>g.created>='2026-09-01');
 const ac=await get('https://apis.roblox.com/games-autocomplete/v1/get-suggestion/'+encodeURIComponent('be a '+j));const sug=(ac?.entries||[]).map(e=>C(e.searchQuery)).filter(Boolean).length;
 out[j]=d.map(g=>({id:g.id,n:C(g.name),p:g.playing,c:g.created.slice(0,10),v:g.visits}));
 console.log(j.padEnd(20),'titled',String(d.length).padStart(3),'| total',String(d.reduce((a,g)=>a+g.playing,0)).padStart(6),'| since Sep',String(r.length).padStart(2),'hit500',r.filter(g=>g.playing>=500).length,'| sug',sug,'|',d.slice(0,4).map(g=>C(g.name).slice(0,28)+' '+g.playing+' '+g.created.slice(2,7)+' '+(g.visits/1e6).toFixed(1)+'M').join(' ; '));
 fs.writeFileSync('sweep.json',JSON.stringify(out));}
