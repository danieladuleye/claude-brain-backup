import fs from 'fs';import {randomUUID} from 'crypto';
const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<9;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {err:r.status}}catch(e){}await sleep(1800*(i+1))}return {err:429}};
const lanes={
 chiropractor:[['chiropractor','chiropractor simulator','crack backs','back crack','bone cracking','spine doctor'],/chiro|crack.*(back|bone|neck)|(back|bone|neck).*crack|spine|adjust/i],
 dentist:[['dentist','dentist simulator','be a dentist','dentist empire','clean teeth','pull teeth','braces'],/dent(ist|al)|teeth|tooth|braces|grillz/i],
 earwax:[['ear cleaning','ear wax','clean ears'],/\bear(s|wax)?\b/i],
 skin:[['pimple','blackhead','pore','skincare clinic','spa'],/pimple|blackhead|pore|skin ?care|\bspa\b|facial/i],
 hoof:[['hoof','hoof trimming','farrier','sheep shearing','shear sheep'],/hoof|farrier|shear|sheep/i],
 carpet:[['carpet cleaning','rug cleaning','clean carpets','wash rugs'],/carpet|\brugs?\b/i],
 massage:[['massage','massage parlor','massage simulator'],/massage/i],
 surgery:[['surgeon','surgery simulator','operate now','plastic surgery','be a surgeon'],/surg|operat(e|ion)/i],
 makeover:[['makeover','glow up','makeover studio'],/makeover|glow ?up/i],
 shave:[['shave','beard','waxing'],/shav|beard|wax/i],
 petgroom:[['pet grooming','dog wash','groom dogs','pet salon'],/groom|wash.*(dog|pet)|(dog|pet).*(wash|salon|spa)/i],
 smoothie:[['smoothie','juice','blend','sell smoothies','my juice factory','drink tycoon'],/smoothie|juice|blend|\bdrinks?\b/i]};
const res={};
for(const [k,[qs,re]] of Object.entries(lanes)){const m=new Map();
 for(const q of qs){const d=await get(`https://apis.roblox.com/search-api/omni-search?searchQuery=${encodeURIComponent(q)}&pageType=all&sessionId=${randomUUID()}`);
  if(d.err)console.log('!!',q,d.err);
  for(const x of (d.searchResults||[]).filter(x=>x.contentGroupType==='Game').flatMap(x=>x.contents||[]))if(re.test(x.name)){const e=m.get(x.universeId);m.set(x.universeId,{...x,ad:x.isSponsored||e?.ad})}}
 const ids=[...m.keys()],g=[];for(let i=0;i<ids.length;i+=50){const r=await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(','));g.push(...(r.data||[]))}
 const ac=[];for(const q of qs.slice(0,2)){const a=await get('https://apis.roblox.com/games-autocomplete/v1/get-suggestion/'+encodeURIComponent(q));ac.push(...(a.entries||[]).map(e=>e.searchQuery).filter(s=>re.test(s||'')))}
 const rec=g.filter(x=>x.created>='2026-09-20');const row=x=>{const s=m.get(x.id);return `   ${x.playing} | ${x.name.replace(/[^\x20-\x7e]/g,'').trim().slice(0,52)} | ${x.created.slice(0,10)} | ${(x.visits/1e6).toFixed(1)}M | ${Math.round(100*s.totalUpVotes/Math.max(1,s.totalUpVotes+s.totalDownVotes))}% | ${x.id}${s.ad?' AD':''}`};
 console.log(`\n## ${k}: ${g.length} titles, ${rec.length} in 90d, ${rec.filter(x=>x.playing>=500).length} of those 500+ | search suggests: ${[...new Set(ac)].join(', ')}`);
 console.log([...g].sort((a,b)=>b.playing-a.playing).slice(0,7).map(row).join('\n'));console.log('   past visits:',[...g].filter(x=>x.created<'2026-09-20').sort((a,b)=>b.visits-a.visits).slice(0,4).map(x=>`${x.name.replace(/[^\x20-\x7e]/g,'').trim().slice(0,32)} ${(x.visits/1e6).toFixed(0)}M (${x.created.slice(0,4)}, now ${x.playing})`).join('; '));
 res[k]=g;fs.writeFileSync('lane5.json',JSON.stringify(res));}
console.log('\ndone');
