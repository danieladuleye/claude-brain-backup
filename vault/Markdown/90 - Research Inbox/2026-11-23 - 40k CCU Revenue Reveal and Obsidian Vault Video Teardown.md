---
tags: [research, youtube, monetization, ccu, obsidian, claude, video-format]
status: Researched 2026-11-23 from two YouTube links Daniel sent. Dashboard numbers read off full-res frames; dollar math is mine and unverified.
---

# 40k CCU revenue reveal + Obsidian vault video teardown

Related: [[2026-11-20 - Claude Code Tip Reels Teardown]], [[2026-10-11 - Soccer Card Shop monetization receipt pattern]]

Studied with the reel-study pipeline at one frame every 10 s, full transcript, and full-res crops wherever numbers were on screen.

## Video 1: "How much I make from a 40,000 CCU game" (Alex Builds Games)

https://www.youtube.com/watch?v=rmuK_o0gxW0. Posted 2026-11-21, 5:50 long. 22.4k views, 393 likes and 108 comments after 2 days.

### What's on screen
The game is **Build Your World!** (group Cozy Games!), a Minecraft-style free-build sandbox. All of these are read off the Creator Hub frames:

| Metric | Value |
|---|---|
| Live CCU | 41,571 (he says top ~60 on the platform) |
| Session time | 17.3 min |
| MAU | 4.99M |
| Top countries | US 18%, Brazil 7.3%, Mexico 6.8%, Indonesia 6.2% |
| Robux spent, ~11/18 5pm to 11/21 3pm (~70 h) | 534,036 (dev products 354,673, passes 174,055, private servers 4,571) |
| Hourly peak | about 18k R$/hr (his "18k peak yesterday" is Robux an hour, not dollars) |
| Dev products, last 28 days | 1,219,454 R$ from 120,513 sales |
| Top dev product | "Jumpscare player": 234,052 R$ from 33,436 sales |
| Other dev products | 10x Griefing TNT, Animal Pack, Jumpscare server, Rainbow Lucky Block, Fart server, Skip Cooldown, Lucky Block, Tornado strike, Nuke plot, Rideable horse, PVP ammo |
| Passes, last 28 days | 552,873 R$ from 10,390 sales |
| Top passes | Furniture Package (45 R$, 6,073 sales, 188k R$); Admin (999 R$, 195 sales, 133k R$); Diamond Sword (399); Creative Mode Flying (49); Magic Carpet (99); Base Protection (59); Paint Bucket (49) |
| Creator rewards, 90 days | 1,181,183 R$, about 13.4k R$ a day |
| Comparison game, same 70 h window | **Superhero Arena** (group The Duelists, his combat game, around 6k CCU): 690,206 R$ spent, 525,745 of it from passes |
| Superhero Arena, 10/16 to 11/21 | 21,308,357 R$ spent |

### Checking his claims
- **His dollar figures look inflated.** He expects "like $1,500" for the day, and says creator rewards are "$200 daily". Here's the math from the screen:
  - 534k R$ over about 70 h is about 183k R$ spent a day.
  - After Roblox's 30% cut, and at DevEx $0.0038, that's **about $490 a day**.
  - Creator rewards of 13.4k R$ a day come to about $51.
  - So the real figure is roughly a third of what he says. He seems to be converting at the price players pay for Robux, not the DevEx rate. **Unverified:** I'm assuming the window is about 70 hours, judging from the chart's axis.
- **The real point holds, and it's measured.** In the same window, Superhero Arena at about 6k CCU made **1.3× the Robux** that Build Your World made at 41k CCU. That's roughly **9× the spend per CCU**. Build Your World is earning about 4.4 R$ per CCU per day.
- His explanation: a free sandbox gives you everything for free, so there's nothing to buy, and a global audience is low-spending. Both match the data. Most of the spend is US-light, and the top product is a 7-Robux troll.

### The lesson for us
1. **In a free sandbox, what sells is doing something to other players, not buying power.** Jumpscare player, griefing TNT, fart server, nuke plot and tornado strike are all cheap, impulse, social products, and they're the top earners.
2. **The second earner is a cheap content unlock** (Furniture Package at 45 R$). Admin at 999 R$ makes a lot from very few buyers.
3. **Combat and progression games out-earn a sandbox per player by an order of magnitude.** This supports the gate rule to "look into monetization before you start any project". Add it to the pitch gate as a number: any pitch has to name **who it sells to and what**, and a design that hands players everything up front is a red flag.

### From the comments (unverified)
- "crazy well monitized anime games make like 20m daily at that ccu" (62 likes). That's about 500 R$ per CCU per day, roughly $53k a day after the 30% cut and DevEx. It's one unsourced comment and 12× the data points below, so treat it as the top-of-market ceiling at best.
- "my anime game at 800 ccu makes half of his 40k ccu game every 3 days". That's about 30k R$ a day, or about 38 R$ per CCU per day.
- **Rough benchmark from the measured points:** a sandbox earns about 4 R$ per CCU per day; decently monetized combat and anime games earn about 40 (Superhero Arena is about 40, the anime commenter about 38). At the 500 CCU goal, that's about 20k R$ a day, or roughly $50.

### How the video is built
- Facecam plus a raw screen recording of the Creator Hub, 3 cuts in 5:50.
- The picture sits still 84% of the time. Sound peaks at -18.3 LUFS. No music. 169 words a minute, no script.
- The hook is the number in the title, plus an expectation flip in the first sentence ("it is not what you're expecting").
- The caption pre-frames disappointment.
- The 108 comments are mostly people pitching him monetization ideas, because he asks for them.
- **The format works because the dashboard is the proof.** Real revenue screens get views on their own. Worth copying for a devlog once one of our games has numbers.

## Video 2: "Claude + Obsidian for Roblox Development Explained Like You're 5" (slinkygood)

https://www.youtube.com/watch?v=mHcXNpLnU5I. Posted 2026-11-19, 9:01 long. 4k views, 169 likes.

### What it says
1. Install Obsidian.
2. Make a vault, which is just a folder.
3. Point Claude's "choose folder" at that folder.
4. Paste a setup prompt (in the description) that creates a per-game folder: `00 Start Here`, Game Idea, Bugs, Changelog, Systems, Scripts, References, and Inbox.
5. The prompt also writes standing rules: save every reference and break it down into a note with takeaways, research anything unknown with sources, update Start Here, Changelog and Bugs after every session, and always read Start Here first.

He then shows the loop: search "stud UI" images or videos, tell Claude to study them frame by frame, and save the notes to the vault. He says it now makes him "perfect stud UI using Figma".

### How the video is built
- Miro whiteboard slides with red pen underlines and arrows, plus a few Obsidian screen captures.
- 23 cuts, but the picture is still 91% of the time.
- No music (0.1 sound hits per 10 s). 179 words a minute, peaking at -18.8 LUFS.
- The hook is a "YOU NOW / YOU AFTER" card over a deliberately ugly "FREE ADMIN OBBY" image.

### Checking his claims
- **"Claude will create the exact model you want, you won't have to reteach it" is overstated.** Notes give Claude rules and references. They don't make it a better modeller. Our own Treehouse and car work needed QA passes even with the vault.
- "Claude forgets between chats" is only half true now. Claude Code has file memory, and this laptop uses both.
- The prompt itself is harmless. There's no "comment for the link" bait, and the Obsidian link is the official site.

### For us
**This is the setup we already run**: the Roblox Sauce vault, reel-study, and "study references, write takeaways, update after each session". Nothing to adopt. The one difference worth considering: he keeps **per-game Start Here, Bugs and Changelog notes in the vault**, while ours live in Claude memory files. Moving active-game state into the vault would let Codex and other tools read it too. Daniel's call. Not done.
