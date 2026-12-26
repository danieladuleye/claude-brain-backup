# Test log

Dec 26 2026. The question: can someone find what's wrong with a game using **only** `HANDBOOK.md`?

## How I tested
A small program made up a game's dashboard, before and after an update. It picked the hidden fault by chance out of ten: phones load slowly, picture that lies, one confusing step, a price wall, nothing to come back for, ads changing the mix, update breaking phone memory, hidden shop, quiet season, content running out. It wrote the answer to a file. I read the numbers, went through sections 7 to 9, made my call, and only then opened the answer.

**Be honest about what this proves.** I wrote both the handbook and the program, so the faults were ones the handbook knows. It shows that the reading order works and doesn't fall for traps. It doesn't show it can solve everything in a real game. **The real test is the first real dashboard.** No other AI has tried it yet.

## Results
| Round | Cases | What was hard | Right |
|---|---|---|---|
| 1 | 3, one fault each | One game had only 630 new players a week | 3 of 3 |
| 2 | 5, one fault each | "Drops" that were only ads or season | 5 of 5 |
| 3 | 3, two faults each, no level data given | Two causes on top of each other | 3 of 3 for the causes. In one, wall and empty content couldn't be told apart without level data, and I said so |

One extra round with two faults was thrown out, because I saw the answers before I had written my call down.

## What the tests broke, and what I changed
1. **D1 looked great and the game was still dying.** Two games had D1 of 14% and D7 of 1%. The handbook had nothing that made this jump out. Added: D7 is normally about one eighth of D1. Under 0.08 means the first week is the problem.
2. **Comparing two weeks.** The luck table was for one number. A fall from 14.9% to 12.8% looked real and wasn't. Added: for two weeks take the ± plus 40%.
3. **Wall or empty?** The handbook said "log progress" and gave no way to do it. Added `Tracker.Progress` to the script, and how to read it.
4. **Two problems at once.** I first explained the drop and nearly missed the older, bigger problem. Added: "why did it drop" and "what's weakest" are two questions.
5. **One number off by a hair.** Home D1 fell 3.0 points where luck allows 2.7, and nothing was wrong. Added: a real problem shows in its neighbours too.
6. **Play through rate had no luck table.** Added.

## One case in full: a made up game with two faults
**Given:** 1,197 new players this week, 630 last week. D1 fell from 11.7% to 8.7%. Ads went from 5% to 55% of new players. Phone players: 36% gone in the first minute, computer 9%. "First action": phones 66%, computers 93%. People who leave at the first step on all devices go after 14 seconds. Memory exits normal. Home D1 12.0% before, 13.4% after.

**By the handbook:**
1. *What's wrong:* a third of phone players leave before they do anything, at around 14 seconds.
2. *Why:* only phones, at the first step, very early. That's loading and not confusion, because confused people hang around longer. Memory is normal. The same gap was there last week, so the update didn't do it.
3. *And the D1 drop?* Ads. Home players come back as before.
4. *How sure:* likely. Load the game on a cheap phone and count the seconds to prove it.
5. *This week:* load the start area first, let people move at once, the rest after.
6. *How we'll know:* phone first action from 66% to 80%. That needs about 170 phone players before and after.
7. *Leave alone:* picture, prices, the ads' effect on D1.

**The hidden answer:** slow phone loading and a change in ads. Right.

## A real case from the forum
A developer with about 15 daily players wrote that playtime nearly halves after every update, and that fewer people get the badge that everybody should get on joining. [Thread](https://devforum.roblox.com/t/every-time-i-publish-an-update-with-the-slightest-change-my-average-playtime-drops-to-nearly-half/4551961)

**By the handbook:** 15 players a day can't show a halved playtime. One person who stays an hour does that. But a join badge that not everyone gets isn't about averages, it's something that **breaks**. So: level 1, card H. Join the live game on a cheap phone as a normal player right after publishing, read the error report, look for things that load in a different order. Don't change the game's design at all until the badge is back at 100%. The thread never says what it was, so this one can't be checked.

## The script
`Tracker` was run outside Roblox with stand-ins for its services: double joins, old players, skipped steps, unknown names, purchases without an offer, leaving twice, errors from Roblox, and Studio mode. All fine after one fix in the test itself. **It hasn't run in a live game.** The first thing to do there is to open View Events and see that everything arrives.
