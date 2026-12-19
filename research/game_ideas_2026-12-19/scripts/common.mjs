import fs from 'fs';const D=JSON.parse(fs.readFileSync('detail.json'));const C=s=>String(s).replace(/[^\x20-\x7e]/g,'').replace(/\s+/g,' ').trim();
const W=D.filter(x=>x.k==='win'),R=W.filter(x=>x.c>='2026-09-01'),F=D.filter(x=>x.k==='flop');
const med=a=>{a=[...a].sort((x,y)=>x-y);return a.length?a[a.length>>1]:0};const like=x=>x.up/Math.max(1,x.up+x.dn);
const pt=x=>x.ps.map(p=>p[0]).join(' | ');
const T={
 'desc: customers/guests/clients':x=>/customer|guest|client|patient|visitor/i.test(x.d),
 'desc: hire/staff/workers':x=>/hire|staff|worker|employee|helper/i.test(x.d),
 'desc: hands-on verbs (3+ different)':x=>new Set((x.d.toLowerCase().match(/\b(cook|bake|cut|clean|wash|pack|fill|feed|serve|stock|mix|pour|fix|repair|paint|brush|chop|mine|dig|catch|build|craft|decorate|drive|deliver|fold|scoop|stack|sort|scan|check|train|collect)\b/g)||[])).size>=3,
 'desc: expand/grow/empire':x=>/expand|grow|empire|bigger|biggest/i.test(x.d),
 'desc: unlock':x=>/unlock/i.test(x.d),'desc: upgrade':x=>/upgrade/i.test(x.d),
 'desc: offline earnings':x=>/offline|while you.{0,12}(away|sleep|gone)/i.test(x.d),
 'desc: rebirth/prestige':x=>/rebirth|prestige/i.test(x.d),
 'desc: friends/co-op':x=>/friend|co-?op|together|multiplayer/i.test(x.d),
 'desc: decorate/customise':x=>/decorat|customi[sz]e|design|your own style/i.test(x.d),
 'desc: rags to riches (start from nothing)':x=>/from (nothing|scratch|zero|a (small|tiny|single|little))|start (small|with (just|only|a))|broke\b|small shop/i.test(x.d),
 'desc: rare/mutation/luck':x=>/rare|mutation|lucky|legendary|secret/i.test(x.d),
 'desc: numbered how-to-play':x=>/how to play/i.test(x.d),'desc: codes':x=>/\bcode/i.test(x.d),
 'title: update tag []':x=>/[\[\(]/.test(x.n),
 'pass: worker/helper/auto':x=>/worker|helper|auto|manager|staff|cashier|chef|assistant|employee|crew|bot\b|hire/i.test(pt(x)),
 'pass: 2x money':x=>/(2x|x2|double|\+50%|3x|x3).{0,14}(cash|money|coin|income|profit|earning)/i.test(pt(x)),
 'pass: VIP':x=>/vip/i.test(pt(x)),'pass: speed':x=>/speed|fast/i.test(pt(x)),'pass: more customers':x=>/customer|guest|client|magnet|traffic|popular/i.test(pt(x)),
 'pass: starter pack':x=>/starter/i.test(pt(x)),'pass: expansion/space':x=>/expan|slot|plot|area|wing|space|limit|floor/i.test(pt(x)),'pass: looks/decor':x=>/decor|skin|theme|pack|outfit|paint|color/i.test(pt(x)),
 'server size 8 or less':x=>x.max<=8,'has a game pass':x=>x.ps.length>0,'5+ passes':x=>x.ps.length>=5,'5+ badges':x=>x.bd.length>=5,
 'updated in last 3 days':x=>x.u>='2026-12-17','90%+ liked':x=>like(x)>=.9};
const pc=(g,f)=>Math.round(100*g.filter(f).length/g.length);
console.log('winners',W.length,'recent winners',R.length,'flops sampled',F.length,'\n');
const rows=Object.entries(T).map(([n,f])=>[n,pc(W,f),pc(R,f),pc(F,f)]).sort((a,b)=>(b[2]-b[3])-(a[2]-a[3]));
console.log('feature'.padEnd(44),'all win  recent win  flop  gap');for(const r of rows)console.log(r[0].padEnd(44),String(r[1]).padStart(5)+'%',String(r[2]).padStart(8)+'%',String(r[3]).padStart(7)+'%',(r[2]-r[3]>0?'+':'')+(r[2]-r[3]));
console.log('\nmedians: likes win',(100*med(R.map(like))).toFixed(0),'flop',(100*med(F.map(like))).toFixed(0),'| server size',med(R.map(x=>x.max)),med(F.map(x=>x.max)),'| passes',med(R.map(x=>x.ps.length)),med(F.map(x=>x.ps.length)),'| pass price',med(R.flatMap(x=>x.ps.map(p=>p[1]))),med(F.flatMap(x=>x.ps.map(p=>p[1]))));
console.log('age of winners in days: ',med(R.map(x=>(Date.parse('2026-12-19')-Date.parse(x.c))/864e5)).toFixed(0));
// earnings split
const E=W.filter(x=>x.rev>0&&x.rp>=1000).map(x=>({...x,e:x.rev/(x.rp/1000)})).sort((a,b)=>b.e-a.e),t=Math.floor(E.length/3),hi=E.slice(0,t),lo=E.slice(-t);
console.log('\nEARN: top third vs bottom third, $/mo per 1K players',Math.round(med(hi.map(x=>x.e))),Math.round(med(lo.map(x=>x.e))));
for(const r of Object.entries(T).map(([n,f])=>[n,pc(hi,f),pc(lo,f)]).sort((a,b)=>(b[1]-b[2])-(a[1]-a[2])))if(Math.abs(r[1]-r[2])>=12)console.log(' ',r[0].padEnd(44),r[1]+'% vs',r[2]+'%');
console.log('  median passes',med(hi.map(x=>x.ps.length)),med(lo.map(x=>x.ps.length)),'| median price',med(hi.flatMap(x=>x.ps.map(p=>p[1]))),med(lo.flatMap(x=>x.ps.map(p=>p[1]))),'| likes',(100*med(hi.map(like))).toFixed(0),(100*med(lo.map(like))).toFixed(0),'| age days',med(hi.map(x=>(Date.parse('2026-12-19')-Date.parse(x.c))/864e5)).toFixed(0),med(lo.map(x=>(Date.parse('2026-12-19')-Date.parse(x.c))/864e5)).toFixed(0));
console.log('  best earners per player:',E.slice(0,14).map(x=>C(x.n)+' $'+(x.e/1000).toFixed(1)+'K').join('; '));
console.log('\nALL WINNERS (players | name | made | likes | max | $ | description)');
for(const x of W.sort((a,b)=>b.rp-a.rp))console.log(x.rp,'|',C(x.n).slice(0,38),'|',x.c.slice(2,10),'|',Math.round(100*like(x))+'%|',x.max,'| $'+(x.rev/1000).toFixed(0)+'K |',C(x.d).slice(0,270));
