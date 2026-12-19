import fs from 'fs';
const dir='<HOME>/Documents/Assets/01 Projects/TrendWatch/snapshots/';
const files=fs.readdirSync(dir).sort();
const first=JSON.parse(fs.readFileSync(dir+files[files.length-1],'utf8'));
console.log(files[0],files.at(-1),JSON.stringify(first).slice(0,300));
const want=['Be a teacher','Build an AI','Clean a Pool','911 operator','Be a Cheater','Reverse Tower','Hyper Realistic Ragdoll','Sneaky Thief','Feed a Million','Be a Sniper','Ragdoll Prison','Ragdoll Restaurant'];
const flat=o=>{const out=[];const w=v=>{if(Array.isArray(v))v.forEach(w);else if(v&&typeof v==='object'){if(v.name&&(v.ccu??v.playerCount)!=null)out.push([v.name,v.ccu??v.playerCount]);else Object.values(v).forEach(w)}};w(o);return out};
const rows=Object.fromEntries(want.map(w=>[w,[]]));
for(const f of files.filter((_,i)=>i%4===0||i===files.length-1)){const l=flat(JSON.parse(fs.readFileSync(dir+f,'utf8')));for(const w of want){const h=l.find(x=>x[0].includes(w));rows[w].push(h?(h[1]/1000).toFixed(1):'-')}}
for(const w of want)console.log(w.padEnd(24),rows[w].join(' '));
