---
tags: [roblox, research-inbox, pitch, pack-opening, social]
status: unverified - proposal, not approved; no exact competitor found in native search, which is not proof none exists
reviewed: 2026-11-05
---

# Pitch: Pack Real Players! (working title; alternatives: Pull Your Friends, Pack a Player)

**The game:** rip packs where every card is a real Roblox player's avatar: strangers, your friends, and sometimes **you**.

**The loop:** every pack I open pulls real players, and their cards earn cash on my stands, which buys better packs. Every minute I play raises **my own** card's rating, so I become a rarer, more valuable pull in everyone else's packs.

## Why this solves every blocker so far

| Daniel's blocker | How this handles it |
|---|---|
| DMCA (jerseys, names, badges) | Cards are Roblox avatars rendered through Roblox's own APIs. Nobody else owns the content. |
| Rewards must be familiar and wanted | Avatars are the most familiar thing on Roblox, and avatar games are huge: Catalog Avatar Creator 52k, Catalog Avatar Runway 16.5k, My Avatar! 12.9k. |
| Same stuff over and over | The content is the playerbase itself and never repeats. Every new player is a new card. |
| No 3D modelling | Avatar thumbnails come from `Players:GetUserThumbnailAsync`. Walkouts load the avatar with `GetHumanoidDescriptionFromUserId` (Break the Dummy already used friend avatars). |
| Pack opening | His BounceRow opener, unchanged. |
| Floods | Native search 2026-11-05 found no game where you collect real players: "player rng" is 1 game at 1 CCU from 2024, and nothing for avatar cards, collect players or steal people. The football player cards are a separate, IP-bound lane. |

## The gate

1. **Microgenre and desire:** a pack-opening collector (Steal an Anime Pack 7.1k, Break For Soccer Cards 3.0k) crossed with the Roblox avatar fandom. The emotional hooks are fame ("people are pulling ME") and friends ("I packed my best friend").
2. **First 30 seconds:** a free pack. The rip, then 3 strangers' avatars on cards, and the 4th card is **your own avatar**, guaranteed in the first pack: "YOU PACKED YOURSELF!" Then a toast: your card is now in everyone's packs, so level up to make it rarer.
3. **The repeat:** buy a pack, rip it, put cards on stands for cash per second, and buy better packs. Rare pulls get the walkout: the lights drop, then a stat board, then the player's real 3D avatar walks out of your tunnel.
4. **What changes between sessions:** new players join the pool every day. Your friends join. Your own card climbs. Mutations come with weather (Gold, Diamond, Rainbow, from the existing stack). There are limited sets ("Server Set": everyone online right now).
5. **Rewards you can see:** your stand wall of avatars, mutated cards glowing, walkout players on pedestals, and your own card's rating and frame.
6. **Reason to come back tomorrow:** "Your card was pulled 37 times while you were away", plus offline cash, a daily pack, and friends who joined since.
7. **Competitors:** none exact. Adjacent: the pack collectors above, and the avatar fashion games that prove the avatar desire.
8. **Scope:**
   - ported: the opener, stands and income, mutations, admin and global messages
   - new: the card pool (DataStore of user IDs who have played, sampled by rating), card rendering from thumbnails, own-card rating from playtime and level, the walkout with HumanoidDescription, the opt-out setting
   - **the one hard pillar is the pool service:** sampling weighted by rating across servers, caching thumbnails, rate limits on avatar loads
9. **Solo and devices:** fully solo, since the pool holds every player who has ever joined and you're in it from minute one. Friends make it better: they appear in your packs more often and can autograph each other. On phone, opening is a single tap.
10. **Unknowns, kill conditions and the prototype:**
    - **Prototype (2 days):** a pool of every Studio and test account plus friends, a pack, the rip, your own card in pack 1, stands with cash.
    - **Kill it if** strangers' cards feel worthless (testers don't care who they pulled), or if testers don't open a 5th pack without being asked.
    - **Unknowns:**
      - Whether Roblox policy is fine with showing other users' avatars as collectibles. It's normal in leaderboards and runways, but verify against the Community Standards. Ship an opt-out and display names only.
      - Mockery risk ("your card is trash"): no negative labels, and ratings only go up.
      - A small pool at launch: seed it with friends and the developer's own "Legend" card.

## Later updates (systems, not more items)

- **Autographs:** meet a player whose card you own and they can sign it, which raises its value. That's real co-play, and Roblox's ranking counts intentional co-play days.
- **Trading** cards of real people.
- **Sets:** friend list complete, a whole server, a squad of 5.
- **Card frames for your OWN card:** a cosmetic everyone else sees when they pull you.

## Money

- luck, Open x3, Auto Open, VIP, more stands
- **Frames and effects for your own card.** You pay so that you look legendary in other people's packs. That's status spending that fits the fantasy, and it helps no one win.
- a "Spotlight" boost (your card appears more often for an hour); keep it cosmetic, never pay-to-win
- pack products need odds shown; no betting cards against cards

## Explode, Last, Earn

- **EXPLODE:** strong hypothesis. "Open packs and pull REAL players, even YOU" works at thumbnail size, and the clip writes itself ("I PACKED MY FRIEND").
- **LAST:** the content grows with the playerbase, your own card climbs, and there are friends, autographs and sets. The risk is that strangers' cards feel empty, so test it first.
- **EARN:** strong. Status on your own card is visible to the whole playerbase.

Related: [[2026-11-05 - Public taste map - what players love]], [[research-before-claiming-loops]], [[break-the-dummy]].
