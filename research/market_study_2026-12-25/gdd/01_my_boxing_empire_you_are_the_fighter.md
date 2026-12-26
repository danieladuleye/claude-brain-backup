# Design document 1: My Boxing Empire

**Version 1: you are the fighter, and you own the place.**

Dec 26, 2026. Written so you can put it next to document 2, same sections in the same order. Nothing is built. Numbers for prices and time come from a small simulation (`scripts/boxing_economy_sim.py`) and are a first guess to change after real players.

## Changed after more research (Dec 26, 12:55 AM)
Five changes. Where they differ from the text further down, these win.
1. **Knockouts are floppy and funny.** The last punch turns him into a ragdoll and he flies out of the ring into the front row. That's what US, UK and Canadian players click and pay for (`trends/32`). It's the best moment, not the theme, and "ragdoll" stays out of the title.
2. **The first picture is that moment:** a guy in mid air over the front row, popcorn flying, your name in lights above. Not a man with a belt, five other games have that one.
3. **A punch book.** Combos you find by trying them out, dark pictures that fill up, each with its own name and knockout. New ways to hit instead of a bigger number (`design/14`). It also feeds the show meter, because mixing punches is what the crowd wants.
4. **Two buttons first:** PUNCH (tap for jab, hold for hook) and GUARD (hold to block, flick to slip). Tested against the four button layout below. Timing numbers are in `design/13`.
5. **The fight and the arena never run at the same time.** No pop ups between the bells. Dave the Diver tried both at once and had to split them.

Also: no blood, so the game stays rated Mild. Every opponent goes through the six line checklist in `design/15`, and has a fastest knockout to beat.

---

## 1. The whole game in ten lines
You have a ring in your backyard and eight plastic chairs. You sell the tickets, you put your gloves on, and when the clock hits zero you walk out and fight. Every seat pays, and a great fight pays double. You buy more seats, better lights, a snack stand, and people to run them. After the fight somebody is always waiting at your back door, asking for a chance. You hold the pads for them, and if they've got something you sign them. Now they fight before you do, and they earn while you sleep. Backyard, garage, fight club, theater, arena, stadium. Your name in lights over all of it.

**One thing you collect: fighters. One thing you raise: your arena.**

## 2. Title, picture, who it's for
- **Title:** My Boxing Empire. Three words. "My ___ Empire" is what people click in the countries that spend (My Mall Empire is trending in the UK, Canada, Australia and Germany, `trends/31`).
- **Icon:** you, sweaty, belt over the shoulder, your own name in lights behind you.
- **Thumbnail 1:** split picture. Left: backyard, eight chairs, one bored guy. Right: the same spot as a packed arena. Thumbnail 2: the knockout, crowd on its feet. Thumbnail 3: a line of fighters at your door. **Put the arena first.** Boxing on its own pulls Russia, Iraq and Brazil right now.
- **For:** 16 and up, boys and men first. Easy enough for a 10 year old.
- **Why somebody dreams this:** "that's my place, and I'm the main event."

## 3. The first five minutes
| Time | What happens | What they feel |
|---|---|---|
| 0:00 | You're already in the ring. A guy called Neighbor Ned puts his hands up. JAB button glows | I'm fighting |
| 0:20 | He winds up slowly. SLIP glows. You slip, hit back, he wobbles | I'm good at this |
| 0:35 | FINISH. Slow motion, he goes down. Three people clap | ha |
| 0:45 | **$20 flies out of the chairs, one by one** | the seats pay me |
| 0:55 | "Add chairs, $8." You step on it, four chairs pop up | more seats, more money |
| 1:20 | The poster by the gate: next name, a face, a clock: 0:40 | who's that |
| 1:30 | Two people walk up. You hand them their tickets yourself | I run this |
| 2:00 | Lights. Fight two. He has one trick, he always comes in with a hook | oh, he does that every time |
| 2:50 | After the fight a kid in worn out shoes stands at the gate: "I saw that. Teach me?" | **the first signing** |
| 3:10 | You hold the pads for ten seconds. He hits HARD. "Sign him, $0" | he's mine |
| 3:40 | He fights before you now. You watch from your corner, eating | wait, that's great |
| 5:00 | A sign across the street: GARAGE FOR SALE, $160. You have $90 | that's next |

No menu opens in the first five minutes. No shop popup. Only the poster, the clock and the thing you can buy.

## 4. The core loop
**A fight night, two to four minutes:**
1. **Get ready.** Pick one or two short jobs: tickets at the gate, pads with a trainer (you hit harder tonight), hang posters (more people), hand out snacks. You choose, you never do all of them.
2. **The warm up card.** Your own fighters go first. Shout from the corner if you want.
3. **You walk out.** Your music, your robe, your lights. People film you.
4. **You fight.** 40 to 75 seconds.
5. **Get paid.** Money comes out of the seats. The better the show, the more.
6. **Spend it, and see who's at the back door.**

Then the poster changes and the clock starts again.

**The day, the week:** next venue, next belt, a named champion every Friday, a photo wall of fighters that isn't full.

## 5. The fight, because it's the whole game
**Buttons (phone, thumb sized):** jab, hook, block (hold), slip (swipe left or right). The camera stays behind you like a normal Roblox camera and turns to the other guy by itself.

**How it works**
- Every big punch has a tell: he drops a shoulder, his glove glows, a half second pause.
- **Slip it and you get a short window where your punch does double.** That's the skill. A kid can mash and beat Ned. Nobody mashes past the garage.
- Punching costs breath. Empty means slow. So it isn't clicking.
- He wobbles, FINISH shows up, slow motion.

**The show meter is what makes this game different.** Next to the health bars there's the crowd. It goes from quiet (you get 1x) to going crazy (2x). It goes up when you mix punches, slip late, come back from almost out, taunt. **It goes down when you throw the same punch again and again.** So the money pays you to fight in a fun way, and the boring way is allowed but poor.

**Losing never takes anything away.** You get half the gate, he laughs at you on the poster, and the rematch sells a quarter more seats. Losing makes the next fight bigger.

**The first twelve, each with one trick**

| # | Name (made up) | Trick | Where |
|---|---|---|---|
| 1 | Neighbor Ned | slow, one big swing | backyard |
| 2 | Hook Harry | always starts with a hook | backyard |
| 3 | The Mailman | three jabs, then a pause | backyard |
| 4 | Big Tony | takes ten punches, hits once, hard | garage |
| 5 | Southpaw Sue | everything comes from the other side | garage |
| 6 | The Dancer | you can't hit her until she stops | garage |
| 7 | Twins Rick and Nick | swap places in the middle | club |
| 8 | Iron Grandpa | gets faster as he gets hurt | club |
| 9 | The Mirror | does what you did last | club |
| 10 | Lights Out | the lights go off for two seconds | theater |
| 11 | The Doctor | only the body hurts him | theater |
| 12 | The Champ | has all of it, and he adapts | arena |

**Tonight's twist** keeps it fresh without new people: grudge night (both hit harder), small ring, rain in the backyard, body shots only, sold out night, power cut, title night.

## 6. Signing: what you liked in the football game, moved over
After most nights **somebody waits at your back door.** Not a crate, a person with a name and a reason. All adults.

| Who | Costs | Good | Catch |
|---|---|---|---|
| The broke one | almost nothing | never gives up | starts weak |
| The rich kid | **pays you** | flashy, sells seats | lazy, trains slow |
| The old champ | a lot | great tonight | gets a little slower every week |
| The street fighter | cheap | hits like a truck | does what he wants |
| The show off | medium | crowd loves him | loses to anybody quiet |
| The quiet one | cheap | **you don't see how good until fight ten** | could be nothing |

1. **Try out:** you hold the pads for ten seconds. You feel how hard they hit. That's how you find out, not a number on a card.
2. **Haggle:** a marker runs over a bar, stop it in the gold. Push too far and they walk to the gym next door. (The football game's best two seconds.)
3. **They're yours.** They wear your colors, hit your bags, sleep on your bench, fight before you, and earn overnight.
4. **You never have to sell them.** They retire onto your wall with their record and give a small bonus forever. In the football game the good ones leave. Here they stay part of the place.

**And on nights you don't feel like fighting, send your best one out as the main event for 60% of the money and work his corner.** So version 2 lives inside this one, and you're never stuck doing the same thing.

## 7. How you grow
| Place | Seats | You get there after (free) | New thing to DO there |
|---|---|---|---|
| Backyard | 8 to 40 | start | fight, tickets, first signing |
| Garage | 50 to 250 | 10 min | pads, posters, hire a ticket guy |
| Fight club | 300 to 1,200 | 52 min | **make the card:** pick who fights who |
| Theater | 1,500 to 6,000 | about 4 h | face offs before the fight, your fighters' rivals show up |
| Arena | 8,000 to 20,000 | about 12 h | cameras, famous guests in the front row, belts |
| Stadium | 25,000 to 80,000 | about 30 h | title nights the whole server watches |

At 25 minutes a day that's day 1, day 1, day 3, day 10, day 29, day 73.

**It's one lot that changes six times, not six maps.** Each place adds something to do, not only seats. That's the rule from the 84 games: what keeps people is what a new thing lets them do (`trends/28`).

**You also grow:** new gloves, a robe, muscles, belts around your waist. Another player can tell how far you are by looking at you.

## 8. Money inside the game
**Every price is written in fights, not dollars.** A chair row is half a fight. Moving out of the garage is four fights. Then the cash amount is worked out, so the pace holds when numbers change.

| Place | One night pays | What things cost | Moving on |
|---|---|---|---|
| Backyard | $20 to $102 | $8 to $80 | $160 |
| Garage | $350 to $1.75K | $280 to $3.2K | $7K |
| Fight club | $5.5K to $22K | $11K to $130K | $310K |
| Theater | $75K to $298K | $370K to $3.9M | $10M |
| Arena | $1M to $2.6M | $12M to $73M | $210M |
| Stadium | $6.7M to $21M | $200M to $1.3B | the endless list |

Night = seats x how full x ticket x **the show meter** x snacks, plus your warm up fighters (0% at first, 40% at the end).

**What the simulation warned me about:** getting to the theater takes about 77 fights in four hours, the arena about 200. **If you had to throw every one of those punches you'd be sick of it.** That's what the twists, the twelve tricks and sending your own fighter are for. Also: 2x tickets cuts the whole climb in half, so it's worth a good price.

## 9. Why you stay, why you come back
| When | The hook |
|---|---|
| Right now | the clock on the poster, always under three minutes |
| This visit | the place across the street with the price on it |
| Tomorrow | **you sent a fighter to an away fight before you left, and the newspaper at your door says how it went.** A letter: somebody wants a rematch. A name on the poster you can't read yet |
| This week | Friday's champion, a real belt that stays on your wall |
| Long | a wall of 40 fighters. **Two photos are already hanging there on day one** |

Three goals on the screen at all times: a one minute one, a twenty minute one, a one week one. If you miss a day you lose nothing.

**All the ways to push playtime, coming back and money per buyer are in `design/12_how_to_raise_every_stat.md`,** in the order to build them. Money waiting for you is the weakest reason to come back, so it's never the only one.

## 10. Other players
- Six to a server, all on one street. You hear their crowd go off next door.
- **Walk into anybody's show and sit down.** You fill a seat, they get paid, you get a shirt.
- Challenge a neighbor in the ring, for fun and for a sticker on your gate.
- **Your champion against theirs, also when they're offline.**
- Two friends can run one night: one fights, one works the gate and the corner. Works alone too, every fighter is a bot.

## 11. What it sells
Prices in Robux. Nothing random, no paid punching power against real players.

| What | Price | Why somebody wants it |
|---|---|---|
| Walkout pack: fire, smoke, eagle, gold rain | 99 to 299 | **it's the 10 seconds where everybody looks at you** |
| Knockout effects | 79 to 149 | people buy how they win (Rooster Empire sells one for 149) |
| Ring and arena looks | 99 to 799 | Boxing Legend sells gyms up to 2,499 |
| The Golden Arena | 1,999 | the silly expensive one, somebody always buys it |
| 2x Tickets | 399 | halves the climb |
| Night manager: 24 hours offline instead of 8 | 199 | same as the football game |
| Two more fighter spots | 199 | more on the wall, more overnight |
| VIP: a famous guest in your front row, your name in gold | 349 | |
| Sell out tonight (single use) | 49 | |
| **Fill every arena on the server (single use)** | 199 | everybody thanks you. Build an Army sells this kind of thing |

**What it could earn.** Neighbours make about $3 to $5 a month for each person online when they're about punching or running a place, and $9 to $23 when they're about raising fighters (outside estimates, small sample). So at 1,000 people that's **roughly $3K to $9K a month before anything extra**, and it depends more on which countries come than on the shop.

**First offer:** after the first knockout at the garage, one small button: "Want smoke next time? 99". Never when they join.

## 12. Updates
**Every Friday, same hour, one new champion with a new trick and a belt you only get that week.** That's one body, one face, one trick. It's the cheapest update there is, and it's a live event. For games under 1,000 players an event day is worth about +82% (`trends/15`).

| Week | What |
|---|---|
| 1 | Friday champion 1, fixes from what players do |
| 2 | walkout pack 2, tag team night |
| 3 | street wars: the whole street's fighters against another street |
| 4 | **Kickboxing night.** New rule, kicks. A new way to fight, not a bigger number |
| 5 | the masked fighter: a secret one who might show up at your door |
| 6 | title fight weekend on the same dates as big real fights, no real names |
| 7 | rival promoter opens across the street and steals your guests |
| 8 | new city: rooftop arena, a new crowd, new music |

## 13. What else we can do with it
- **A poster maker.** Pick two fighters, a pose, a stupid slogan, screenshot it. That's a free ad.
- **Slow motion replay** of the last knockout, made for clips.
- **More sports in the same building:** kickboxing, wrestling, arm wrestling, robot night. The building is the game, so the sport can change.
- A story: the promoter who laughed at you in minute one is the last fight.
- Announcer lines as text with your name in them.
- Your own UGC: robes, gloves and belts people can wear in other games.
- Sparring school: teach a new player, both get something.
- Controller support. Four buttons, it fits a console.

## 14. Can you build it alone
| Part | How hard | Note |
|---|---|---|
| **The fight** | **hard, start here** | about eight animations on normal R15 bodies, tells, windows, slow motion, sound. Your server decides who got hit |
| Bots | medium | one brain with settings, a trick is a setting plus one small script |
| The lot that changes | easy | six versions switched on and off, simple parts |
| Crowd | medium | seated figures with no Humanoid, bobbing on the player's own device. Cap at about 60 on phones, flat pictures behind them |
| Signing and haggle | easy | two small mini games |
| Money, saving, offline | easy | you've done it |
| Walkouts, effects | easy | sells well |

No open map, no special models, no AI art needed. Music: free or licensed for Roblox, no known songs with singing.

**Order, first guess:** fight test 4 days, backyard and garage 10 days, signing 4 days, club and saving 7 days, shop and phone polish 6 days. About a month for a first release with three places.

## 15. What to measure, and when to stop
**Test 1, before anything else: one backyard, one ring, three opponents, ten chairs, no shop.** Get ten people who don't know you. Stop or rework if fewer than six of them start a fourth fight on their own.

After release, watch each step: joined, first punch, first slip, first knockout, first chair, second fight, first signing, garage bought, club bought.

| Number | Fix it first if |
|---|---|
| First knockout | under 85% get there |
| Garage | under 40% of new players buy it |
| Average visit | under 10 min |
| Day one return | under 6%, which one maker says is the middle for his kind of game. Over 11% is top |

## 16. Where it can go wrong
1. **The punch feels stiff.** Then nothing else in here matters.
2. **Too many fights.** See section 8.
3. **Somebody else is making it.** A game called Boxing Empire came out on Dec 24 with almost this pitch. 182 visits. Nobody has seen it yet, but watch it.
4. Boxing Legend adds a business tomorrow.
5. The crowd slows down cheap phones.
6. Boxing alone pulls countries that don't spend, so the pictures must sell the arena.
7. Keep it clean: no blood, no kids fighting, everybody gets back up.

## 17. Explode, Last, Earn
- **Explode: likely.** One look and you get it. My judgment, the thumbnail test decides.
- **Last: open.** This kind of game keeps about a third of its best day after two weeks. Friday champions and the fighter wall are the answer, and they're not proven.
- **Earn: likely.** Walkouts and arena looks fit the dream, and signed fighters are what the best earner next door is built on.

Read with: `trends/31_boxing_demand_check.md`, `games/my_football_academy_tycoon.md`, `games/fight_business_lane.md`, `games/be_a_boxing_legend.md`, `games/my_mall_empire.md`, `trends/15_updates_and_live_events.md`
