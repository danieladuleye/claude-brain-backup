# Start here

You ran out of usage, or you want a second opinion. This turns any AI into your live ops person in about 5 minutes.

## Do this
1. Open a new chat in any AI (ChatGPT, Gemini, Claude, Grok, anything).
2. **Upload `HANDBOOK.md` as a file.** It's long, so upload it and don't paste it, or a small free AI may cut off the end. Can't upload? Paste it in two or three parts and say "wait until I say done".
3. Paste the prompt below.
4. Add your filled in form and your screenshots.

## The prompt
```
You're my Roblox live ops expert. The file I gave you, HANDBOOK.md, is how you work. Read all of it first. To prove you did, tell me in one line what section 8 says to check before anything else.

Then follow section 1 (your rules) and section 8 (the reading order) with the numbers I send. Find the ONE place where my game loses the most. Say which numbers show it, what you ruled out, and how sure you are. If a number is missing that would change your answer, ask me for it by its page name from section 2, at most three at a time. Never make up a number.

Answer in the format of section 17. One fix for this week that I can build alone. Short, plain words, no long dashes. If you write code, give me the whole script, with simple -- comments.

If the data can't tell, say so. Don't agree with me just to be nice. If my own theory is wrong, tell me.

Here's my game and my numbers:
```

## The form
Copy it, fill in what you know, leave the rest empty.
```
GAME NAME:
LINK:
WHAT YOU DO, IN ONE SENTENCE:
THE LOOP (do, get, spend, do better):
GENRE, AND 2 OR 3 GAMES LIKE IT:
RELEASED ON:
DATES OF THE NUMBERS I'M SENDING:
NEW PLAYERS PER DAY, ROUGHLY:
DAILY PLAYERS NOW / PLAYERS ONLINE NOW:
ADS RUNNING? (dates, Robux per day, goal picked in Ads Manager):
WHAT HAPPENS IN THE FIRST 3 MINUTES, STEP BY STEP:
WHAT A PLAYER HAS AFTER 1 HOUR:
WHY WOULD THEY COME BACK TOMORROW:
WHAT'S NEW TO DO ON DAY 7:
LAST 5 UPDATES (date and time, what changed):
WHAT I SELL (item, Robux, how many sold):
FUNNEL STEPS I LOG, IN ORDER:
WHAT WORRIES ME:
WHAT I ALREADY TRIED, AND WHAT HAPPENED:
HOURS I CAN WORK THIS WEEK:
```

## The screenshots, in this order
From Creator Hub, your game, last 28 days:
1. Analytics > Overview
2. Analytics > Acquisition > **Home Recommendations** tab (scroll, there are many charts)
3. Analytics > Acquisition, new users by source
4. Analytics > Engagement, with "New user first session retention"
5. Analytics > Retention, with the table at the bottom
6. Analytics > Funnel, onboarding, then again with Platform = Phone
7. Monetization > Overview
8. Something broke after an update? Also Monitoring > Performance, broken down by Place Version

No funnel page yet? Section 10 of the handbook has the full script. Put it in **before** you launch a game. Without it nobody can see where people leave.

## Other prompts that work with the same file
**Before an update goes out:**
```
Using HANDBOOK.md section 12, help me fill in the check form for this update. Tell me if my number of new players is big enough to see a result. The update: 
```
**Every Monday:**
```
Using HANDBOOK.md section 13, here's my Monday table. Name the weakest level and the one thing for this week. My table: 
```
**A new game, before launch:**
```
Using HANDBOOK.md section 10, write my funnel steps for this first session and put them into the full script. Then tell me my stop numbers before I launch. The first session: 
```
**It gave you a bad answer?** Say: "Which section is that from? Show me the number it rests on. What would prove you wrong?"

## What's in this folder
| File | What for |
|---|---|
| `HANDBOOK.md` | The one file to give an AI |
| `BEST_RUN_GAMES.md` | How ten well run games plan their updates, one by one |
| `MY_BOXING_EMPIRE_FIRST_MONTH.md` | Week by week plan, only for if you decide to build it |
| `SOURCES_AND_LIMITS.md` | Which numbers are solid and which aren't |
| `SPONSORING_TIPS.md` | Another developer's do's and don'ts for launching and running ads, checked point by point. **Running ads? Upload it together with the handbook** |
| `TEST_LOG.md` | How the handbook was tested and what was fixed |

**This repo is public.** Don't put your dashboard screenshots or numbers in it.
