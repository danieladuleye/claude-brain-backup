import fs from 'fs';const J=f=>JSON.parse(fs.readFileSync(f));const C=s=>String(s).replace(/[^\x20-\x7e]/g,'').replace(/\s+/g,' ').trim();
const pool=J('pool.json'),win=J('detail.json').filter(x=>x.k==='win'),wid=new Set(win.map(x=>x.id));
const biz=/customer|your (own )?(shop|store|business|restaurant|factory|empire|company|caf|salon|studio|motel|hotel|bank|farm|resort)|hire|tycoon|serve |flip (them|it)|sell (them|it|to)/i,no=/obby|tower of|horror|\+1|escape/i;
const all=new Map();for(const x of pool)if(x.c>='2026-09-01'&&x.c<'2026-12-12'&&biz.test(x.n+' '+x.d)&&!no.test(x.n))all.set(x.id,x);for(const x of win)if(x.c>='2026-09-01')all.set(x.id,x);
const A=[...all.values()],hit=x=>x.p>=1000||wid.has(x.id),like=x=>x.up/Math.max(1,x.up+x.dn);
const F=A.filter(x=>x.p<30&&x.v>=20000),R=A.filter(hit);
console.log('recent business games',A.length,'| 1K+',R.length,`(${(100*R.length/A.length).toFixed(0)}%)`,'| flops that still got 20K+ visits',F.length);
const t=x=>x.n+' '+x.d;
const H={'trouble: thieves, raids, riots, night, anomalies':/thie(f|ves)|robber|\braid|riot|jailbreak|zombie|night (falls|shift)|at night|anomal|enemies|shoplift|karen|monster|cops/i,
'each customer wants something different':/special request|each (customer|client|guest)|every (customer|client|guest)|order(s)? (right|match)|match the order|wish|perfect (order|room|match)|asks? for/i,
'stars, reviews or perfect grades':/\bstars?\b|review|perfect|grade|rating/i,
'design your own product':/design (your|every|unique|and)|draw your|your own (products?|recipes?|cards?|designs?)|invent|paint (them|your|it)|custom(ize)? (your )?(product|gun|card|phone)/i,
'surprise finds: auctions, packs, mystery':/auction|mystery|\bpacks?\b|treasure|rare (find|item|loot|card|pull)|\bloot|blind box/i,
'buy broken or cheap, fix, resell':/\bflip\b|junk|fix (them|it|up)|repair|restore|buy low|resell/i,
'named stages you climb (garage to HQ)':/from (a|an|your|one) .{3,50} (to|into)|start (in|with|from) (a|an|one|your) .{3,60}(into|to the|grow|build)|promot|rank|stage|career|ladder/i,
'story or a goal with an end':/retire|save the|bills|family|survivors|your mom|prove|debt|broke\b|grandpa/i,
'sells food or drink':/bak(e|ery)|cook|restaurant|sushi|pizza|burger|caf[eé]|boba|cookie|chocolate|food|fries|lemon|donut|kitchen|ramen|pho\b/i,
'runs a place people visit (not food)':/motel|hotel|resort|gym|studio|salon|bank|prison|hospital|daycare|school|academy|airport|shelter|park|airline|club|party|arcade|spa\b|clinic/i,
'conveyor/factory':/conveyor|factory|machine|dropper/i};
const pc=(g,re)=>Math.round(100*g.filter(x=>re.test(t(x))).length/g.length);
console.log('\npattern'.padEnd(54),'winners flops | hit rate with it vs without');
for(const [n,re] of Object.entries(H).sort((a,b)=>(pc(R,b[1])-pc(F,b[1]))-(pc(R,a[1])-pc(F,a[1])))){const w=A.filter(x=>re.test(t(x))),o=A.filter(x=>!re.test(t(x)));console.log(n.padEnd(53),pc(R,re)+'%',pc(F,re)+'%','|',(100*w.filter(hit).length/w.length).toFixed(0)+'% of '+w.length,'vs',(100*o.filter(hit).length/o.length).toFixed(0)+'% of '+o.length,'| e.g.',R.filter(x=>re.test(t(x))).sort((a,b)=>b.p-a.p).slice(0,5).map(x=>C(x.n).slice(0,20)).join(', '))}
console.log('\nlikes among recent business games with 2K+ votes... hit rate by like ratio');for(const [a,b] of [[0,.6],[.6,.7],[.7,.8],[.8,.9],[.9,1.01]]){const g=A.filter(x=>x.up+x.dn>=300&&like(x)>=a&&like(x)<b);console.log(' ',Math.round(a*100)+'-'+Math.min(100,Math.round(b*100))+'%','n',g.length,'1K+',g.filter(hit).length,(100*g.filter(hit).length/Math.max(1,g.length)).toFixed(0)+'%')}
const word=x=>C(x.n).replace(/\[[^\]]*\]|\([^)]*\)/g,'').trim().split(/\s+/).length;const med=a=>[...a].sort((x,y)=>x-y)[a.length>>1];console.log('\ntitle words winners',med(R.map(word)),'flops',med(F.map(word)));
// second stage drop-off from badges
const B=win.filter(x=>x.bd.length>=4&&Math.max(...x.bd.map(b=>b[1]))>5000).map(x=>x.bd.map(b=>b[1]).sort((a,b)=>b-a));console.log('badge funnels',B.length,'median 2nd badge',Math.round(100*med(B.map(b=>b[1]/b[0])))+'%','3rd',Math.round(100*med(B.map(b=>b[2]/b[0])))+'%','4th',Math.round(100*med(B.map(b=>b[3]/b[0])))+'%');
// how many of the 84 have each
console.log('\nflip family in all 84 winners:');for(const x of win.filter(x=>/flip|auction|junk|buy a container|fix it up|buy low/i.test(t(x))).sort((a,b)=>b.rp-a.rp))console.log(' ',x.rp,C(x.n),'$'+(x.rev/1000).toFixed(0)+'K','$/1K',Math.round(x.rev/x.rp*1000));
console.log('\ntrouble family in all 84 winners:');for(const x of win.filter(x=>H['trouble: thieves, raids, riots, night, anomalies'].test(t(x)+' '+x.bd.map(b=>b[0]).join(' ')+' '+x.ps.map(p=>p[0]).join(' '))).sort((a,b)=>b.rp-a.rp))console.log(' ',x.rp,C(x.n),'$/1K',Math.round(x.rev/x.rp*1000),'|',C(t(x)+' '+x.bd.map(b=>b[0]).join(', ')).match(/.{0,35}(thie(f|ves)|robber|raid|riot|jailbreak|zombie|night|anomal|enemies|shoplift|karen|monster|cops).{0,30}/i)?.[0]);
