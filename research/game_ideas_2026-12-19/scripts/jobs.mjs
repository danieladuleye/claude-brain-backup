import fs from 'fs';const C=s=>String(s||'').replace(/[^\x20-\x7e]/g,'').replace(/\s+/g,' ').trim();
const P=JSON.parse(fs.readFileSync('pool.json')),like=x=>x.up/Math.max(1,x.up+x.dn);
// 1. hit rate of job-style names in the 5,271-game pool
const J=/^(be(come)? an? |.*\b(operator|teacher|lifeguard|patrol|nurse|doctor|dentist|judge|lawyer|pilot|firefighter|paramedic|chef|janitor|cashier|guard|principal|babysitter|detective|surgeon|vet|mechanic|waiter|receptionist|inspector|reporter|referee|conductor|farmer|trucker|bus driver|mailman|police|officer|boss)\b.*(sim|simulator|job|!)?)/i;
const S=/\b(sim|simulator)\b/i;const rec=P.filter(x=>x.c>='2026-09-20'&&x.c<'2026-12-12');
const line=(n,g)=>console.log(n.padEnd(34),'launched',String(g.length).padStart(4),'| 500+',g.filter(x=>x.p>=500).length,(100*g.filter(x=>x.p>=500).length/Math.max(1,g.length)).toFixed(0)+'%','| 5K+',g.filter(x=>x.p>=5000).length,(100*g.filter(x=>x.p>=5000).length/Math.max(1,g.length)).toFixed(1)+'%');
line('everything',rec);const jb=rec.filter(x=>J.test(C(x.n).replace(/^\[[^\]]*\]\s*/,'')));line('job names',jb);line('"Be a / Become"',rec.filter(x=>/^be(come)? (an?|the) /i.test(C(x.n).replace(/^\[[^\]]*\]\s*/,''))));
console.log(jb.sort((a,b)=>b.p-a.p).slice(0,30).map(x=>C(x.n).slice(0,36)+' '+x.p+' ('+x.c.slice(5,10)+', '+Math.round(100*like(x))+'%)').join('\n'));
