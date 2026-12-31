# Measuring: which number, which test, and finding what broke

Open this when you set up analytics, run a test, or the game got slower after an update.

## Set this up before launch
1. **One event per tutorial step.** Tower Defense Simulator saw 5% gone at the start, 24% gone by the step where you pick a certain tower, and 72% at the end ([Tower Defense Simulator 8:12](https://www.youtube.com/watch?v=DxrLfwsfV1I&t=492s)). Without steps you'd only know "28% left".
2. **Coins in, coins out.** What gives them, what takes them, how much people hold ([Tower Defense Simulator 7:40](https://www.youtube.com/watch?v=DxrLfwsfV1I&t=460s)).
3. **First time they do the main action, and how many seconds after joining.** One of five empty games took about 40 seconds ([CCU Dev 0:30](https://www.youtube.com/watch?v=y5QBxZUcFYw&t=30s)).
4. **Win and loss per level.** They keep easy modes at three or four wins per loss, and hard ones lower ([Tower Defense Simulator 10:21](https://www.youtube.com/watch?v=DxrLfwsfV1I&t=621s)).

## Which chart answers which question
| Question | Look at |
|---|---|
| Is the start broken? | New user first session retention |
| Is there a reason to return? | Day 1, and days 2 to 7 |
| Why less traffic? | Home Recommendations tab, signal by signal |
| Did the update do it? | Charts split by place version |
| Is it only some phones? | Split by device, then by memory |

## Running a test on half the players
**Checked** on [the experiments page](https://create.roblox.com/docs/production/experiments):
- 14 to 60 days. Let it run to the end.
- Under 1,000 players a day it probably won't tell you anything.
- Look at the smallest change it can detect before you start. Over 100% means don't bother.
- Don't change the game while it runs.
- Write down first what you expect and why.

**What that means for a small game:** at 200 players a day you can't test button colours. Change one big thing, compare the week before with the week after, and be honest that it's weaker proof.

**A test done well:** trz changed one thing, prices after minute ten, for about 153,000 people on each side, and left it alone for almost six weeks. Buyers: no real change. Still here after a week: up 13%, and real ([trz, 1,000 players 5:43](https://www.youtube.com/watch?v=NEpMn5m2Hgg&t=343s)). I ran the numbers: the first gap happens by chance about 4 times in 10, the second about once in ten thousand.

**A rule from Adopt Me:** what the community begs for sometimes fails in a test. Fix it or drop it ([RDC money 25:50](https://www.youtube.com/watch?v=hoMbv_R8AMU&t=1550s)).

## When the game suddenly runs badly
Five steps from Roblox's analytics team and the studio behind Steal a Brainrot ([RDC performance 15:47](https://www.youtube.com/watch?v=bVU69VImiEc&t=947s)):
1. **Notice it.** Alerts for frames per second, crashes and playtime, sent to your Discord ([RDC performance 2:13](https://www.youtube.com/watch?v=bVU69VImiEc&t=133s)).
2. **Who has it?** Cut it down: phone or PC, Android or iPhone, little memory. Their joke: it's always Android with little memory. Only one group means it's a resource problem, not that people dislike the update ([RDC performance 17:23](https://www.youtube.com/watch?v=bVU69VImiEc&t=1043s)).
3. **Since when?** If it starts the minute you published, look at that update first.
4. **Catch it happening.** They take a MicroProfiler snapshot from a real phone in a live server, one from before and one during, and compare ([RDC performance 11:04](https://www.youtube.com/watch?v=bVU69VImiEc&t=664s)).
5. **Fix that one thing.** For them it was the particles in some events, not the whole event.

**Don't trust the average.** A game can be fine for most and unplayable for one phone, and the total hardly moves ([RDC performance 19:04](https://www.youtube.com/watch?v=bVU69VImiEc&t=1144s)).

**For one person:** you don't need their tools. Roblox now has alerts, error reports you can filter by "new since this version", and dashboards you build yourself ([RDC performance 2:43](https://www.youtube.com/watch?v=bVU69VImiEc&t=163s)). Take the slowest phone you can borrow, join the live game, and record the MicroProfiler there.

**In Studio on a laptop** a big city runs fine and tells you little. Test on the phone from the first week. (My reading.)

## Numbers lie in these ways
- **Day one says little.** Of two games, the one with twice the players and all the money was dead a day later. The other one passed a million visits ([trz 0:37](https://www.youtube.com/watch?v=STVeBPXhUlk&t=37s)).
- **Your best numbers fall when you grow.** More impressions reach people who like it less. Top 10% numbers at a small size won't hold by themselves ([RDC discovery 20:54](https://www.youtube.com/watch?v=bkRZeTZAvLw&t=1254s)).
- **The same game, two answers.** 7 of 100 and 168 of 1,000 back the next day, same maker, same game (see `coming_back.md`). Always write down who was counted.
- **Players away from the keyboard count as playtime** ([NoobieDev 8:17](https://www.youtube.com/watch?v=Mjr8voNaDiA&t=497s)), and Roblox only counts 60 minutes a day anyway.
- **Hits talk, flops don't.** Almost everyone on stage has a game that worked. trz and NoobieDev are worth more to a beginner because they show the bad ones.
