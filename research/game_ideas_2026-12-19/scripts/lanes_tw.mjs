import fs from 'fs';const dir='<HOME>/Documents/Assets/01 Projects/TrendWatch/snapshots/';
const s=fs.readdirSync(dir).sort().map(f=>JSON.parse(fs.readFileSync(dir+f)));
const fam={ragdoll:/ragdoll/i,animals:/for animals|animal|\bpets?\b|zoo/i,eggs:/\begg/i,business:/shop|store|empire|factory|bakery|restaurant|tycoon|caf|salon|studio|barber|boss|profit|\bsell\b|run (a|your)|own a|motel|waterpark/i,asmr_clean:/asmr|clean|squish|keyboard/i,build:/^\W*(\[.*?\]\s*)*build/i};
const byDay={};for(const x of s){const d=x.stamp.slice(0,8);(byDay[d]??=[]).push(x)}
console.log('days',Object.keys(byDay).length,'| total chart games in last',s.at(-1).games.length);
for(const [n,re] of Object.entries(fam)){console.log('\n'+n);for(const [d,xs] of Object.entries(byDay)){const x=xs.at(-1),g=x.games.filter(y=>re.test(y.name)),tot=x.games.reduce((a,y)=>a+y.ccu,0),sum=g.reduce((a,y)=>a+y.ccu,0),top=[...g].sort((a,b)=>b.ccu-a.ccu)[0];
 const day=d.slice(0,4)+'-'+d.slice(4,6)+'-'+d.slice(6);const fresh=g.filter(y=>(new Date(day)-new Date(y.created))/864e5<=21);
 console.log(' ',d.slice(4),x.stamp.slice(9,11)+'h','titles',String(g.length).padStart(3),'| players',(sum/1e3).toFixed(0).padStart(5)+'K','| share of chart',(100*sum/tot).toFixed(1)+'%','| made in last 21d:',fresh.length,(fresh.reduce((a,y)=>a+y.ccu,0)/1e3).toFixed(0)+'K','| top share',Math.round(100*(top?.ccu||0)/Math.max(1,sum))+'%')}}
