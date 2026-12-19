import fs from 'fs';import {randomUUID} from 'crypto';
const sleep=ms=>new Promise(f=>setTimeout(f,ms));
const get=async u=>{for(let i=0;i<8;i++){try{const r=await fetch(u);if(r.ok)return r.json();if(r.status!==429)return {err:r.status}}catch(e){}await sleep(2000*(i+1))}return {err:429}};
// noun -> title regex source
const N=`airport,amusement park,aquarium,arcade,bakery,bank,bar,beach resort,bee|honey,bike shop,boat,bookstore|library,bowling,brick,bridge,bubble tea|boba,bunker,burger,bus,butcher,cake,camp,candle,candy,car dealer,car wash,casino,castle,cheese,chicken,chocolate,cinema|movie|theater,circus,city,clothing|fashion,coffee|cafe,construction,cookie,cotton candy,cruise|ship,dam,daycare,delivery,dentist,diamond,diner,dinosaur,doctor|hospital,donut,drone,egg farm,elevator,energy drink,factory,farm,festival|concert,fire station|firefighter,fireworks,flower|florist,food truck,french fries|fries,furniture,game studio,garage|mechanic,garbage|trash,gas station,glass,gold,golf,graffiti|spray paint,gym,hair|salon,haunted house|haunted,hotdog|hot dog,hotel,house flip|house,ice cream,ice,island,jewelry,juice,junkyard,karate|dojo,kingdom,laundry|laundromat,lava,lemonade|lemon,lighthouse,lumber|sawmill|wood,magic|wizard,mail|post office,makeup,mall,mansion,marble,massage,military|army,mine|mining,money|cash,motel,museum,music|band,nail,newspaper,nightclub|club,noodle|ramen,nuclear|reactor,office,oil,orphanage,pancake,paper,parking,pasta|spaghetti,pawn,perfume,phone,pizza,plane,plant,plumber|plumbing,popcorn,potato,potion,power plant,pool,prison,printer,pub,puppet,racetrack|race track,radio,railway|train,recycling,restaurant,robot,rocket,roller coaster|coaster,sandwich,sand,school,shoe|sneaker,ski,skyscraper|tower,slime,smoothie,soap,soda|cola,space,spa,sports|stadium,statue|sculpt,steel|metal,storage,streamer|youtube,subway,supermarket|grocery,sushi,sword|blacksmith,taco,tattoo,taxi,tea,theme park,tire,toilet,tomato,town,toy,tractor,treehouse,truck,tsunami,tv|television,vending,volcano,warehouse,water park|waterpark,water,watermelon,weapon|gun,wedding,windmill|wind,zoo`.split(/,|\n/).map(s=>s.trim()).filter(Boolean);
const out=[];
for(const n of N){
 const word=n.split('|')[0];const re=new RegExp('\\b('+n+')','i');const m=new Map();let sponsored=0;
 for(const q of [word+' tycoon',word]){
  const d=await get(`https://apis.roblox.com/search-api/omni-search?searchQuery=${encodeURIComponent(q)}&pageType=all&sessionId=${randomUUID()}`);
  for(const x of (d.searchResults||[]).filter(x=>x.contentGroupType==='Game').flatMap(x=>x.contents||[]))if(re.test(x.name)){m.set(x.universeId,x);if(x.isSponsored)sponsored++}
  await sleep(350);
 }
 const ids=[...m.keys()];const g=[];
 for(let i=0;i<ids.length;i+=50){const r=await get('https://games.roblox.com/v1/games?universeIds='+ids.slice(i,i+50).join(','));g.push(...(r.data||[]))}
 const ac=await get('https://apis.roblox.com/games-autocomplete/v1/get-suggestion/'+encodeURIComponent(word));
 const sug=(ac.entries||[]).map(e=>e.searchQuery).filter(s=>re.test(s||''));
 out.push({n:word,sug,sponsored,games:g.map(x=>({id:x.id,name:x.name.replace(/[^\x20-\x7e]/g,'').trim(),c:x.created.slice(0,10),v:x.visits,p:x.playing,max:x.maxPlayers,f:x.favoritedCount,up:m.get(x.id).totalUpVotes,dn:m.get(x.id).totalDownVotes}))});
 fs.writeFileSync('revive.json',JSON.stringify(out));
}
console.log('done',out.length);
