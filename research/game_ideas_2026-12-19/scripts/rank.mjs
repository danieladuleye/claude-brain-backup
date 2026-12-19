import fs from 'fs';
const o=JSON.parse(fs.readFileSync('revive.json'));const M=1e6;
const rows=o.map(t=>{const g=t.games,old=g.filter(x=>x.c<'2026-01-01'),rec=g.filter(x=>x.c>='2026-09-20');
 const top=[...old].sort((a,b)=>b.v-a.v)[0],live=[...g].sort((a,b)=>b.p-a.p)[0],rl=[...rec].sort((a,b)=>b.p-a.p)[0];
 return {n:t.n,sug:t.sug.length,past:old.filter(x=>x.v>=10*M).length,topv:(top?.v||0)/M,top:top?.name,live:live?.p||0,ln:live?.name,rec:rec.length,hit:rec.filter(x=>x.p>=500).length,rl:rl?.p||0,rn:rl?.name}});
console.log('themes',rows.length,'| recent launches',rows.reduce((a,r)=>a+r.rec,0),'| at 500+',rows.reduce((a,r)=>a+r.hit,0));
console.log('\nBIG PAST, WEAK NOW (past top >=20M visits, best live <700)');
for(const r of rows.filter(r=>r.topv>=20&&r.live<700).sort((a,b)=>b.topv-a.topv))console.log([r.n,'sug'+r.sug,'past10M+:'+r.past,r.topv.toFixed(0)+'M '+r.top,'live '+r.live+' '+r.ln,'90d '+r.rec+' hits '+r.hit+' best '+r.rl+' '+(r.rn||'')].join(' | ').slice(0,230));
