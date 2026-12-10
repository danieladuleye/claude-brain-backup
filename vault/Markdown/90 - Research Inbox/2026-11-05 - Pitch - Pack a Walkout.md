---
tags: [roblox, research-inbox, pitch, soccer, pack-opening]
status: unverified - proposal, not approved
reviewed: 2026-11-05
---

# Pitch: Pack a Walkout! ⚽

Daniel asked for something built around unpacking or pack opening.

**The game:** rip soccer packs. When you pull a big player, a full walkout plays: the lights drop, the flag, position and club reveal one at a time, and the player walks out of the tunnel onto your plot. He then earns for you. Duplicates aren't junk, because you trade them into Challenges for better packs.

**The loop:** every pack I rip earns me players. Players earn cash on my plot. Duplicates complete Challenges. Cash and Challenges both buy better packs with bigger walkout odds.

## Evidence (2026-11-05 data)

- **Pack opening only works when people want what's inside.** Pack games: Steal an Anime Pack 7.1k, Steal a Superpower 5.5k, CASER 2.9k, Collect Cat Cards 1.5k. Most generic "open packs" and "unbox" games sit under 300.
- **Soccer cards are rising and not flooded:** 16 titled games, 4 launched in the last 90 days.
  - Break For Soccer Cards went 544 → 1.4k → 3.0k CCU (Nov 1, Nov 4, Nov 5) and gets 48 favourites per 1,000 visits; the median is about 7.
  - $20 Draft for Soccer Cards has 2.1k, Bid For Soccer Cards 0.9k.
  - Its loop, from the description only (not torn down): break lucky blocks, get cards, put them on your plot to earn, upgrade the pickaxe and conveyor, mutations, rebirth.
- **Nobody on Roblox has the walkout:** zero titled games. It's the most famous pack-opening moment in football gaming (EA FC Ultimate Team): the staged reveal of flag, then position, then club, then player. The format belongs to nobody; names and badges do.
- **The public loves a fresh fantasy on a chassis they already know** (see [[2026-11-05 - Public taste map - what players love]]). The chassis here (stands, cash per second, mutations, index, rebirth) is proven. The fresh part is the walkout and Challenges.

## Reuse from his own games

- the BounceRow pack opener
- the 150-card roster with portraits
- the weather and mutation stack (Gold, Diamond, Blood, Aurora, Rainbow)
- the Index and Rewards frames
- the admin panel and global messages
- the R15 rigs for walkout players in kit

All of these come from the card shop and Tackle. The shop chores (checkout, customers, build mode) are dropped. This is a pure collector.

## The gate

1. **Microgenre and desire:** soccer pack collector. The desire is proven twice: pack culture in EA FC, and Break For Soccer Cards on Roblox.
2. **First 30 seconds:** a free pack sits on a podium. Tap: the BounceRow rip, then 4 cards. The 4th is gold. The lights drop, a flag falls, then the position, then the club, then he walks out of your tunnel and stands on your first stand. Cash starts ticking.
3. **The repeat:** buy a pack, rip it, place or sell the cards, repeat. The variety comes from the tease sequence, mutation drops tied to weather, and the walkout odds climbing with pack tier.
4. **What changes between sessions:**
   - Challenges rotate. Example: "3 players from one nation plus 1 keeper" returns a Gold Pack.
   - Weather events change mutation odds.
   - Weekly limited packs (Icons, Rising Stars) are updates that add a system, not just more cards.
5. **Rewards you can see:** players stand on your plot in their kits, and walkout players get a pedestal. The Index has 150 players × 6 mutations.
6. **Reason to come back tomorrow:** offline income, a daily free pack, new Challenges, a limited pack timer.
7. **Competitors:** [Break For Soccer Cards](https://www.roblox.com/games/133110940777516) has the same collector chassis but breaks blocks instead of ripping packs, and has no walkout. $20 Draft and Bid For Soccer Cards are drafting and bidding. Nobody found has walkouts or Challenges.
8. **Scope:** mostly ports. New work is the walkout sequence (the camera, three reveal boards, the tunnel walk), the Challenges system (UI and server checks only), and stands with income. One hard pillar: the walkout has to feel huge on a phone.
9. **Solo and devices:** fully solo. Friends see each other's walkouts. A global message on rare pulls ("X packed a 99 Icon!") gives the whole server something to watch. On phone, opening is one tap.
10. **Unknowns, kill conditions and the prototype:**
    - **Prototype (2 days):** pack, rip, walkout for one player, stand, cash. No economy.
    - **Kill it if** strangers don't open a 5th pack without being asked, or if the walkout isn't something they react to.
    - **Unknowns:**
      - **Real names:** his roster uses Messi, Ronaldo, Mbappe and others. EA, FIFPro and the clubs own names, likeness and badges. Safer: real-sounding fictional players, or keep real names and accept takedown risk. **This is Daniel's call.**
      - Whether soccer card collecting holds up beyond Break For Soccer Cards' run.
      - Pack products are paid randomness: disclose the odds, check PolicyService, never let players bet one card against another (Roblox bans simulated betting).

## Money

- Luck passes (the anime and soccer winners all lead with luck).
- Auto Open, Open x3, extra stands, VIP.
- Pack bundles as developer products.
- Cosmetics: tunnel and walkout effects, plot stadium themes.

Daniel's own law from the card shop applies: the juice is the timing (bounce, hit stop, tease, a climbing pitch), not more effects.

## Explode, Last, Earn

- **EXPLODE:** strong. "Pack a Walkout" reads instantly to anyone who has seen pack-opening videos. Thumbnail: a gold card exploding, a player silhouette in the tunnel.
- **LAST:** plausible. Challenges as a duplicate sink, mutations, offline income, limited packs. The risk is "same stuff over and over", which only holds if walkouts and Challenges keep changing.
- **EARN:** fits. Luck and packs are what this genre sells.

Related: [[card-shop-rework-handoff]], [[card-shop-anim-direction]], [[research-before-claiming-loops]].
