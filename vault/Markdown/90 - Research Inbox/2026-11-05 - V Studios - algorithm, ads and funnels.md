---
tags: [roblox, research-inbox, discovery, analytics, retention, liveops]
status: one creator's claims (V Studios, part-owner of Rice Storm and Concrete Cleaning), from a video transcript Daniel pasted 2026-11-05; not independently verified
reviewed: 2026-11-05
---

# V Studios: getting from ads to home recommendations

The source is a 22-minute video about the creator's new game Shovel All Snow, on its 4th day of ads. These are his claims and his numbers, not measured data.

## How to read the ads phase

- **During ads, aim for an average session of 10+ minutes.** 2 to 6 minutes is bad. His game went from 9 to 13 minutes within 4 days of release, through fixes.
- **CCU should build day over day and never hit 0.** His example: day 1 about 20 peak, day 2 40 to 50, day 3 60 to 70, day 4 90 to 100, holding through peak hours. CCU that swings 20, 0, 3, 50, 0 means retention or the loop is broken. He says to turn the ads off and save the money.
- **Recommendations usually kick in around day 7 to 10 of ads.** Roblox looks back at whether players stayed and played long. A friend's game held about 40 CCU on ads for a week, then jumped to 5 to 6k.
- If players don't click at all, it's the name, the thumbnail or the concept. A reskin of a hit with new models is not a concept.

## Mechanics first

- Mechanics are everything: smooth, satisfying, the kind you'd play yourself. His examples: Tesla Roadster Chase (flips and pivots), the rally co-driver game.
- AI tools (Claude) are a tool, not a game maker. Low-effort copies fail.

## Funnels (second most important, after mechanics)

- Instrument every step of the first loop and look for the big drop. His "punch snow" step completed only 40%. Making it easier and much more obvious (highlight the button, point an arrow at it) took it to 85 to 90%.
- **Assume players won't find things.** Point at every first action.
- Keep improving during the ads phase. Don't release and wait.

## Scheduled event to farm day 7 retention

- Announce a "Chapter 2" update for about 10 days after release, with a **Notify me** opt-in on the second session or at the end of a run. On release, opted-in players get a Roblox notification, and the returners lift day 7 retention right when the algorithm is looking.
- Only ship the update if the game is holding players. If it's flopping, scrap it and move on.

## Mindset

- He shipped 15+ games before his first hit. It's a numbers game; whoever quits first loses.

## For My Soccer Card Empire

- Onboarding and Checkout funnels now exist, so read the Creator Hub funnel charts every day of ads and fix the biggest drop first.
- Plan a Chapter 2 drop (Location 2's 3rd floor or basement could be it) with a notify-me prompt. Roblox's opt-in API is `ExperienceNotificationService:PromptOptIn()`; check its current docs before building.
- Ads bar: under 10 minutes average session, or CCU falling to zero by day 3 to 4, means fix before spending more.

Related: [[2026-11-05 - Card shop polish lessons]].
