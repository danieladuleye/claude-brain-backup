import fs from 'fs';const r=Object.values(JSON.parse(fs.readFileSync('revive.json')));
const m=new Map();for(const t of r)for(const g of t.games)m.set(g.id,g);
const all=[...m.values()],g=all.filter(x=>x.c>='2026-09-20');
const C=s=>String(s).replace(/[^\x20-\x7e]/g,'').trim();
console.log('unique titles',all.length,'| launched since Sep 20:',g.length,'| 500+',g.filter(x=>x.p>=500).length,'| 100+',g.filter(x=>x.p>=100).length);
const P=[['Run a/your',/\bRun (a|your|an)\b/i],['My X',/\bMy [A-Z]/],['X Empire',/empire/i],['Tycoon',/tycoon/i],['Be/Become a',/\bBe(come)? (a|an)\b/i],['Sell',/\bSell\b/i],['Make',/\bMake\b/i],['Build',/\bBuild\b/i],['Clean/Wash',/\b(Clean|Wash)\b/i],['Clinic/Studio/Salon/Spa',/clinic|studio|salon|\bspa\b/i],['Simulator',/simulator|\bsim\b/i],['+1',/\+1/]];
for(const [n,re] of P){const s=g.filter(x=>re.test(x.name)).sort((a,b)=>b.p-a.p),h=s.filter(x=>x.p>=500).length;console.log(n.padEnd(24),'n',String(s.length).padStart(3),'| 500+',String(h).padStart(2),`(${Math.round(100*h/Math.max(1,s.length))}%)`,'| median',s[s.length>>1]?.p,'|',s.slice(0,4).map(x=>C(x.name).slice(0,26)+' '+x.p).join('; '))}
// old hits that were well liked and are dead now
console.log('\nLIKED OLD HITS, DEAD NOW (>=20M visits, >=88% liked, <150 playing, created before 2026)');
const q=all.filter(x=>x.c<'2026-01-01'&&x.v>=2e7&&x.p<150&&x.up/(x.up+x.dn)>=.88&&!/obby|tower|story|horror|escape|scary/i.test(x.name)).sort((a,b)=>b.v-a.v);
const theme=id=>r.find(t=>t.games.some(g=>g.id===id));
for(const x of q.slice(0,45)){const t=theme(x.id),live=Math.max(...t.games.map(y=>y.p)),rec=t.games.filter(y=>y.c>='2026-09-20');console.log(t.n.padEnd(14),C(x.name).slice(0,34).padEnd(35),(x.v/1e6).toFixed(0)+'M',x.c.slice(0,4),Math.round(100*x.up/(x.up+x.dn))+'%','now',x.p,'| theme best',live,'| 90d',rec.length,'hits',rec.filter(y=>y.p>=500).length)}
