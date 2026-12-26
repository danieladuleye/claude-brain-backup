# Design document 2: My Boxing Academy

**Version 2: you never fight. You find them, train them and stand in their corner.**

Dec 26, 2026. Same sections in the same order as document 1. Nothing is built. Prices and times come from the same small simulation (`scripts/boxing_economy_sim.py`), a first guess. I tried to make this the best version of the idea it can be, not a weak one to lose against the other.

---

## 1. The whole game in ten lines
You own a rusty ring behind a house. People walk down your street: a broke kid from the block, a rich one dropped off by a driver, an old champ who misses it. You wave one over, hold the pads for ten seconds, and feel what they've got. You haggle, you sign them, you train them with your own hands. Then you put them on a card and stand in the corner, shouting the right word at the right moment. They win, your sign gets bigger, better people walk down your street. You never throw a punch in a fight. You're the one who made them.

**One thing you collect: fighters. One thing you raise: your name, because it decides who walks by.**

## 2. Title, picture, who it's for
- **Title:** My Boxing Academy. Three words, same shape as My Football Academy Tycoon, which got to 12.4K.
- **Icon:** you with a towel on your shoulder, pointing, a huge fighter next to you.
- **Thumbnail 1:** a street full of people walking up to a small gym, one of them glowing. Thumbnail 2: skinny kid on the left, champion on the right, "Day 1, Day 30". Thumbnail 3: you in the corner, screaming.
- **For:** 14 and up, collectors, sports manager fans. A bit calmer than document 1.
- **Why somebody dreams this:** "I found him when he was nobody."

## 3. The first five minutes
| Time | What happens | What they feel |
|---|---|---|
| 0:00 | You're standing at your gate. Three people walk by on the street | who are they |
| 0:05 | One stops. "You train people?" His label: *slept in his car last night* | aw |
| 0:15 | You hold the pads. Three taps in rhythm. BOOM, the last one pushes you back | whoa |
| 0:30 | "Sign him: $0." He puts on your shirt | mine |
| 0:45 | He hits the bag by himself. A bar fills | |
| 1:10 | First card. **He walks out, you're in the corner** | come on |
| 1:25 | The other guy drops his hand. **"NOW!" lights up. You tap it.** Your guy lands it | I did that |
| 1:50 | He wins. $31. He runs over and lifts you up | he's the best |
| 2:10 | "Add a bench, $16" | |
| 2:40 | A black car stops. A rich kid gets out. He'd PAY you $40 | hmm, but he's lazy |
| 3:30 | Two in the gym now, one spot on the card. Who goes? | first real choice |
| 5:00 | GARAGE FOR SALE, $150. The sign says "better people walk down that street" | that's next |

## 4. The core loop
1. **Look at the street.** Somebody new every 40 seconds. Most are normal, sometimes the whole street turns to look.
2. **Try out.** Ten seconds of pads, a rhythm you tap. How they hit tells you more than any number.
3. **Haggle and sign.** The bar from the football game.
4. **Train.** Pads by hand is fastest. The bags work without you. A trainer you hire does it slowly.
5. **Make the card.** Who fights, against whom, in which order.
6. **Fight night in the corner.** See section 5.
7. **Spend, and look at the street again.**

## 5. Fight night from the corner, because it's the whole game
**This is the part that decides everything.** Seven games already did "sign them, watch them", and all seven are nearly empty or falling (`trends/31`). Watching isn't enough. So you get a job:

| You do | When | What it does |
|---|---|---|
| **"NOW!"** | the other one drops his hand for half a second | your fighter lands the big one |
| **"HANDS UP!"** | the other one winds up | he blocks it |
| **"BREATHE!"** | he's getting tired | he steps back and recovers |
| **The minute between rounds** | you pick ONE: ice, water, or advice | stop the swelling, more breath, or show him the trick |

- Every call has a short wait after it, so you can't spam it.
- **He has a character.** The street fighter ignores you when he's angry. The quiet one does exactly what you say. The show off listens only when the crowd is loud.
- Shouting right builds trust. At full trust he does one thing on his own that you've been training.
- Three fights on one card later on, you run between corners.

**Losing:** he sits on the bench with an ice pack and looks at you. You choose: comfort him, train him harder, or let him rest. Nobody gets sold or lost.

**Honest:** the best version of this is maybe two thirds as exciting as throwing the punch yourself. That's my judgment, it needs the same test as the other one.

## 6. Signing: the heart of this version
**Where they come from decides what they want.** That's the part you remembered from the football game.

| Who | Wants | Good | Catch |
|---|---|---|---|
| Broke kid | a place to sleep | never quits | starts weak, eats a lot |
| Middle family | a fair share | steady | leaves if he loses five in a row, unless you talk to him |
| Rich kid | to be famous | **pays you**, brings guests | skips training |
| Old champ | one more night | strong right now | gets slower |
| From another gym | revenge on his old coach | knows a trick | his old gym comes for him |
| Nobody knows | says nothing | **shows it only after ten fights** | could be nothing |

All adults in the game. On the wall: 60 of them, two there on day one, black shapes for the rest.

**Your name decides who walks by.** A rusty gym gets the broke kid. A title gym gets people in suits. So a better gym isn't only bigger, **it changes who shows up tomorrow.**

**You keep them.** When they're done they become a trainer in your gym with their own trick to teach, or go on the wall. The best one gets a statue.

## 7. How you grow
| Place | On the card | You get there after (free) | New thing to DO there |
|---|---|---|---|
| Backyard gym | 1 | start | pads, corner, first signing |
| Garage gym | 2 | 13 min | choose who fights, hire a trainer |
| City gym | 3 | about 1 h | scouting trips: send a fighter to look in another part of town |
| Boxing school | 4 | about 4 h | classes: old fighters teach new ones their trick |
| Title gym | 5 | about 12 h | belts, a rival gym that tries to take your people |
| World camp | 6 | about 31 h | tours: five nights in a row, no rest |

At 25 minutes a day: day 1, day 1, day 3, day 10, day 30, day 74. Almost the same pace as document 1, on purpose, so you compare the games and not the numbers.

## 8. Money inside the game
| Place | One night pays | What things cost | Moving on |
|---|---|---|---|
| Backyard gym | $31 to $75 | $16 to $95 | $150 |
| Garage gym | $225 to $875 | $220 to $1.9K | $4.4K |
| City gym | $1.9K to $8.3K | $4.7K to $53K | $130K |
| Boxing school | $15K to $65K | $90K to $900K | $2.6M |
| Title gym | $112K to $438K | $1.6M to $13M | $39M |
| World camp | $675K to $3M | $23M to $190M | the endless list |

Night = every fighter on the card x their purse x how well you coached. Money goes out for food, trainers and signing people, so a full gym costs something.

**What the simulation warned me about:** about 90 cards to the boxing school. Watching 90 cards with three fights each is 270 fights. **You have to be able to skip the ones that don't matter,** and then you're skipping the game. Football sells a pass for exactly that.

## 9. Why you stay, why you come back
| When | The hook |
|---|---|
| Right now | who's the next one on the street |
| This visit | he's one win away from his first belt |
| Tomorrow | an overnight choice: rest him, push him, or send him on a trip. **You see in the morning how it went** |
| This week | the tournament on Friday, eight gyms, one bracket |
| Long | 60 on the wall, and the ones you're proud of teaching the new ones |

**This is where version 2 is stronger than version 1.** You worry about a person, not about a building.

## 10. Other players
- Six gyms on one street. **You all see the same people walk by, and the good one goes to whoever waves first.** That's the moment kids will scream about.
- Your best against theirs, both coaches in the corner, live. Also when one's offline.
- Lend a fighter to a friend for one night.
- Trading fighters: possible, but it brings cheating and scams, so not at the start.

## 11. What it sells
| What | Price | Why |
|---|---|---|
| Outfits, robes and walkouts for each fighter | 49 to 299 | **many fighters, so many things to dress.** Best thing about this version |
| Two more fighter spots | 199 | |
| One more spot on the card | 299 | |
| Better street: more people walk by for 15 minutes, the whole server gets it | 49 to 499 | |
| 2x Purses | 399 | |
| Night manager, 24 hours offline | 199 | |
| Gym looks | 99 to 799 | |
| Statue of your champion | 499 | |
| **Never:** a random box with fighters in it | | every copy did it, and Roblox makes you show the odds |

**What it could earn.** The closest games make about $9 (Build a Muay Thai Gym) and $23 (Rooster Empire) a month for each person online, the football game $5. All outside estimates, and the top two are mostly Thailand. At 1,000 people **roughly $5K to $9K a month, more if people really collect.** So more for each person than version 1, but probably fewer people.

## 12. Updates
Every week three new people walk down the street, each with a face, a reason and one trick. Every Friday a tournament.

| Week | What |
|---|---|
| 1 | three new people, first Friday tournament |
| 2 | the twins who only sign together |
| 3 | rival gym across the street |
| 4 | kickboxing school: a new kind of fighter and new corner calls |
| 5 | a masked one who only comes at night |
| 6 | tour of one new city |
| 7 | your retired fighters open their own gyms |
| 8 | team fights, five against five |

**Cheaper than version 1:** a new fighter here is a face, clothes, a story and settings.

## 13. What else we can do with it
- Every fighter gets a page with their record and photos from the day you signed them.
- A family tree: who was taught by whom.
- Other sports in the same school: kickboxing, wrestling, judo.
- A documentary button: 20 seconds from "day one" to "champion", made for clips.
- Name them yourself. People don't quit a game where a fighter has their brother's name.

## 14. Can you build it alone
| Part | How hard | Note |
|---|---|---|
| Fights | medium | bots against bots. Still needs good animations, everybody's looking at them |
| Corner calls | **hard to get fun** | easy to build, hard to make matter |
| People on the street | medium | faces, clothes, reasons, walking around |
| Characters and trust | medium | lots of small rules, easy to get wrong |
| Training by hand | easy | rhythm taps |
| Money, saving, offline | easy | |
| Menus | **more than version 1** | roster, card, training, wall. That's where the football game got heavy |

**Order, first guess:** fight and corner test 5 days, street and signing 6 days, training and garage 7 days, card and saving 7 days, menus and phone polish 8 days. A bit over a month.

## 15. What to measure, and when to stop
**Test 1: one fighter, one ring, the three calls, three cards. No building.** Ten strangers. Stop if fewer than six start a fourth card on their own, **or if most of them stop pressing the calls.** That means they're only watching.

Steps to watch: joined, first pads, first signing, first call, first win, second fighter, garage, city gym. Same bars as document 1.

## 16. Where it can go wrong
1. **You're watching.** Seven games show it: Train a Fighter 94% likes and five players, Coach a Fighter 13.2M visits and 27 players.
2. It turns into menus.
3. The fighters end up as numbers, and you stop caring who they are.
4. Close to the football game, so people say "football with gloves".
5. A Dec 22 game called Boxing Empire already has signing, pads and walkouts. 113 visits.
6. Without a big moment there's no clip. In version 1 every knockout is one.

## 17. Explode, Last, Earn
- **Explode: weaker.** "Sign people" is harder to put in one picture than a knockout. My judgment.
- **Last: maybe better,** if people care about the fighters. Not proven, the seven games say no so far.
- **Earn: better for each person.** Many fighters, many things to dress and show.

Read with: `trends/31_boxing_demand_check.md`, `games/my_football_academy_tycoon.md`, `games/fight_business_lane.md`
