# The pick: Everything Is Cake!

**One sentence:** a toaster lands on your counter, you bet your money on whether it's secretly cake, you cut it, and the cakes you find fill your own shop and pay you while you sleep.

It keeps what you liked in Don't Get Chopped (the knife, the cut, the kitchen, laughing at what falls apart) and drops what kills it (needing a full server).

## Why this one
| What the market study says | How this game uses it |
|---|---|
| You look at a thing, risk your own money, find out: the best earners per player (Flip for Profit $22, Storage Hunters $20 a month per player online. Job sims $2) | Every object costs money to cut. Wrong = you lose it |
| Checking "is it real or not" got Shawarma Kiosk 1.36 billion visits from one developer's account, and from the clips it has nothing you own (I couldn't play it) | Same check, but the finds are yours |
| Random find + own place + earns while away = 4.1 to 5.6 visits per person. Without them 1.5 to 2 | Cake cases on your plot, offline money |
| An old satisfying video type turned into a hands on game went 105 to 6,900 players in a week (PorePop, but it's young and people barely return yet, see trends/11) | Cake or real videos: 225M, 45M, 32M, 26M, 15M views, and a TV show since 2022 |
| X or Y games are rising (zoo or oof +144%, npc or die +97%, hang or fall 325 to 9.4K) | Cake or real is one of those |
| The gate wants 100 players of 16+ who already spend | A joke every age gets, not pink, not babyish |

## The first minute
1. **0 to 4 seconds:** you stand at a counter with a butter knife. A toaster in front of you. Crumbs falling out of it. Button: CUT.
2. Swipe. The knife goes in slowly, the toaster opens like butter: chocolate cake inside. Pop, "+$50". (The first one is always cake.)
3. It flies into the glass case behind you and the first customer buys a slice.
4. Next object: a phone. This time you get to choose. Poke it. Clink. PASS or CUT?
5. You cut. Sparks, bent knife, minus $20. You laugh, and you know the whole game.

## The loop
**Object slides in > look for clues > PASS or CUT > slow reveal > cake goes in your case > customers pay, also while you're offline > better knife, bigger counter, stranger objects.**

- **Clues, not a coin flip.** Poke (cake dents), knock (real clinks), sniff, look for crumbs or a drip of cream. Easy objects show three clues, hard ones show one. People get better, so it isn't pure luck.
- **If you PASS on a cake,** the chef next door grabs it, cuts it in front of you and shows you the gold cake you just gave away. Funny, and you'll never pass so easily again.
- **Skill in the cut:** a straight, clean swipe gives +20%. The 500th cut still needs your hand.
- **Rarity is the colour you see inside:** vanilla, chocolate, strawberry, red velvet, mint, rainbow, gold, galaxy. No text needed.
- **Size roll:** sometimes the object comes GIANT. Same model, worth 10x, everybody on the server looks.

## Six changes after reading the last games and videos (3:27 AM)
1. **You pay before you know.** From the third object on, each one has a price tag: $20 for a phone, $5,000 for a statue. Buy it, then cut it. A real one can still be sold back for a bit. That's the part Flip for Profit, Storage Hunters and Roll for Cars share, and it's where their money per player comes from. Without a price it's only a quiz, and the quizzes died.
2. **Friends lock in an answer.** Two big buttons, REAL and CAKE, over your table. Anyone standing there presses one before the knife goes down, right answers get a small tip. In the BeckBros cake or real video (185K views) the arguing before the cut is the funny part.
3. **The spotlight.** When somebody buys the most expensive object on the street, everybody gets a five second look at that table, with a rose or a tomato to throw. Jazz Band Simulator does this with solos (5K players, 92% likes) and "the horrors of solos" got 726K views.
4. **The scam, first update.** Cut a corner, see it's real, close the icing again and sell it as cake. Small chance to get caught. Scamming is in the title of several top Flip for Profit videos, the biggest one (200K views) included.
5. **One more cut?** After a right guess you can put the cake in your case, or cut deeper for a rarer layer and maybe hit metal and lose it. Risky Heist lives on "one more door or run?" and has 96% likes. Greed is a better risk than a coin flip.
6. **First picture: toilet, toaster or car.** One of the dead cake games already shows a sneaker (games/cake_or_fake_lane). None of them shows the knife going in, so that's ours.

Number 1 belongs in the test on days 3 to 4. The rest waits until people like the cutting.

## Why it doesn't get old (this is what killed the others)
Every place has new objects AND one new rule:

| Place | Objects | New rule |
|---|---|---|
| Kitchen | toaster, phone, banana, mug, burger | poke |
| Bathroom | toilet, rubber duck, toothbrush, bathtub | sniff |
| Garage | tyre, scooter, toolbox, **a car** | knock, needs a chainsaw |
| Museum | statue, dinosaur skull, crown | one clue only, high price |
| Night market | anything | the seller talks, and he lies |
| Airport | suitcase, engine, **a whole plane** | two people can cut together, or you alone with the laser |

## Solo buildable: the numbers
- **40 objects x 8 insides = 320 things in the index, from only 40 models.** The insides are just 8 textures. That solves the "they all look the same" and "too many models" rules together.
- Start with 12 objects for release, add 4 a week.
- **You already have the hardest part.** The exact cut code in your chopping block repo (`src/shared/Tofu.luau`, tag `old-version`, tested) cuts a solid block along any line and closes the cut face. That covers toaster, phone, book, brick, soap, suitcase. Round or odd things (duck, sneaker, toilet) get cut once in Blender and just swing open.
- Fits a phone: one object on the counter at a time, small room, no big map.
- The kitchen and the knives you planned move over directly.

## Friends, without needing them
**Eat it:** take a bite of your own toilet cake, crunchy sound, a minute of luck. Mukbang Game holds 22K people on eating alone.

Works with zero others. With others: you see their cases, a gold or galaxy cut is announced to the server, server luck helps everybody. Version 2 flip: **bake a fake and put it in the queue of another player.** They cut a real brick, you get paid.

## Every Saturday, 11:30 AM New York
A bus drops in the middle of the map. Everybody saws at it for five minutes. What's inside decides everybody's luck for the hour. That's the admin abuse slot and the clip of the week.
Dates that fit by themselves: Feb 14 heart cakes, Apr 1 everything lies, Easter egg or cake, Halloween, Christmas present or cake.

## Money (prices copied from what sells, see trends/07)
| Item | R$ |
|---|---|
| Auto collect, 2x offline, faster belt | 39 to 99 each |
| 2x cash, VIP counter, bigger case | 199 to 249 |
| Katana, chainsaw, laser (looks and sound, tiny bonus) | 299 to 699 |
| Named helper with a face: "Grandma the Taster" checks one clue for you | 399 |
| Server luck in five steps | 99 / 149 / 249 / 499 / 899 |
| Golden chainsaw | 1,999 |
No Robux for a random result directly, so none of the paid random item rules apply to it (check Roblox's text again before release).

**What it could make, honest range:** at 1,000 players online $2,000 a month if it behaves like a job sim, up to $15,000 to $20,000 if it behaves like Roll for Cars or Storage Hunters. Built from RoTerminal's estimates, ads and tax not included.

## What could go wrong
1. **It's been tried.** About ten small cake or real games, best peak 667, now 0 to 62 players. From their pages they're quizzes and two player tables, I found none with risk, cutting or a shop. By our own failed copy check that's a yellow light, close to orange.
   And the loop isn't magic either: Own a Pawn Shop has inspect, haggle, own shop, 170 items, and 33 players (games/pawn_shop_lane). The first look decides.
2. Cutting games are small too outside Cut To Fit. If the cut isn't gorgeous, there's nothing here.
3. **Cut the Loot!** (cut open toys full of jewels) opened these days and has 1 player. Watch it.
4. **A funny premise alone dies in five days.** Be a teacher! went 49K to 17K average between Dec 19 and 24. So the case, the offline money and the index must be in on release day.
5. After 30 objects people know them all. That's why clues are random each time and places add rules.
6. It could look like a baby game. Keep the kitchen warm and normal, objects realistic-ish, no pink.
7. Someone will copy it within ten days. Weekly objects and the Saturday bus are the answer.
8. Stay away from the name and look of Netflix's "Is It Cake?" and from real brands on objects.

## Test it before building it
| When | What | Go on if |
|---|---|---|
| **Days 1 to 2** (Dec 26 to 27) | grey room, one block, your cut code, one cake texture, sound. Nothing else | you want to cut a tenth one yourself |
| Days 3 to 4 | 6 objects, clues, PASS or CUT, money, one case | ten early testers: at least 6 keep going past 10 minutes without you talking |
| Days 5 to 10 | kitchen + bathroom, 12 objects, 8 insides, offline money, saves, knives, 3 passes, funnel events | works on a cheap phone |
| Thu Jan 7 | release, $5 to $10 thumbnail test, then the "Kids and Select" campaign | best picture over 8% clicks |
| Two weeks later | look at the numbers | average visit over 12 minutes and home page players rising |

**Numbers to beat in the first week:** 90% make the first cut (Roll for Cars gets 95% to a first roll), 35% make ten cuts (Storage Hunters gets 31% to ten auctions), 3 or more visits per person after two weeks.

**Kill it if:** two rounds of fixes and it's still under 8 minutes a visit, or no picture out of 25 gets over 5% clicks. Then nothing is lost but two weeks, and the cut code is ready for Don't Get Chopped.
School starts Jan 11, so the plan ends before that on purpose.

## Success formula check
- **Explode: pass.** Seven year old test: "is that toilet cake?" Money shot: a car cut in half and it's red velvet.
- **Last: pass on paper**, best of all ideas I looked at. Still to be proven by the tests above.
- **Earn: pass.** Risk + luck + space + knives everyone sees.

Sources: files in ../games and ../trends, mostly flip_for_profit, storage_hunters_open_world, roll_for_cars, scary_shawarma_kiosk, porepop_asmr, cake_or_fake_lane, cut_games_lane.
