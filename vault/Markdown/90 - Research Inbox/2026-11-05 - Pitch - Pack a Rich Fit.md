---
tags: [roblox, research-inbox, pitch, pack-opening, avatar, fashion]
status: unverified - proposal, not approved; lane numbers from native search 2026-11-05
reviewed: 2026-11-05
---

# Pitch: Pack a Rich Fit! (working title; alternatives: Unbox a Drip, Bacon to Rich)

Replaces [[2026-11-05 - Pitch - Pack Real Players]], rejected because most avatars are default bacon hairs, so the cards are boring.

**The game:** rip crates of famous Roblox catalog items (Dominus, Valkyrie, Korblox, Headless, Sparkle Time Fedora, top UGC) and **wear them instantly**. You start as a bacon hair and pack your way into the richest fit in the server.

**The loop (fusion):** crates output items, and items are the input to the runway. Your Fit Value (the summed worth of what you wear, plus set bonuses) decides how much cash the runway crowd throws. Cash buys better crates.

## Evidence (native search 2026-11-05)

- Avatar and fashion is the biggest desire on the platform: Dress To Impress 66.6k, Catalog Avatar Creator 54.1k, Catalog Avatar Runway 14.7k, My Avatar! 12.9k, Facecard 9.9k, Style Outfit Tower 5.1k.
- Case opening works with wanted content: CASER 2.9k, Case Simulator RNG 2.0k, Jump for Cases 0.9k. The old Unboxing Simulator still holds 671.
- "rich avatar": 2 titled games, 0 in the last 90 days. "dominus" and "drip": 2 titled each. No game found where you pack limiteds and wear them, but a failed search isn't proof.

## The gate

1. **Microgenre and desire:** case opening crossed with avatar flexing. The desire is "look rich", which every bacon hair already has.
2. **First 30 seconds:** you spawn as a plain bacon hair. A free crate: the rip, then a Valkyrie lands on your head in front of the server. Walk the runway and the crowd throws cash. Buy the next crate.
3. **The repeat:** crate, wear or stash, runway walk, cash. Each slot (hat, face, hair, back, legs) fills separately, so you always know what's missing.
4. **What changes between sessions:** rotating themed crates (Valk week, Korblox crate), sets (Dominus set = +50%), the server's richest-fit crown, duplicates into trade-ups.
5. **Rewards you can see:** your own avatar. Everyone in the server sees what you pulled.
6. **Reason to come back tomorrow:** a daily crate, the limited crate timer, an unfinished set.
7. **Competitors:** the avatar editors (dress up from the whole catalog for free, nothing to earn) and the case openers (CS-style skins, not wearables). None found combine the two.
8. **Scope:** no 3D modelling. Items render with HumanoidDescription and asset IDs (Catalog Avatar Creator proves it). Ported: the BounceRow opener, the mutation stack (Gold Dominus), admin and global messages. New: a curated item table of about 150 items with hand-set rarity (no live RAP), outfit apply and save, the runway and crowd, deterministic trade-up. The hard pillar is accessory load time on phones.
9. **Solo and devices:** fully solo, and the server is the audience. On phone, opening is one tap.
10. **Kill conditions and prototype:**
    - **Prototype (2 days):** 30 items, 1 crate, wear on pull, a runway with cash, a Fit Value label.
    - **Kill it if** testers don't react to the first big item landing on their head, or don't open a 5th crate without being asked.

## Money

- Luck, Open x3, Auto Open, VIP, more outfit slots.
- **A "Buy the real one" button** (PromptPurchase) on non-limited items. Experiences reportedly earn a commission on catalog sales made in them. **Verify the current rate before counting on it.**

## Rules to respect

- Never imply the items are real or free outside the game: the title, icon and UI say in-game only. "Free UGC" bait is moderated.
- Paid crates show odds and check PolicyService.
- Trade-up is deterministic, so no chance-based "upgrade" (simulated gambling). No betting items against items.

## Explode, Last, Earn

- **EXPLODE:** strong hypothesis. "Bacon hair to Dominus" is the clip, and the thumbnail is a bacon hair in a Valk and Dominus raining from a crate.
- **LAST:** plausible. Slots, sets, themed crates, server crown. Risk: once a fit is maxed, what's left? Answer: mutations and rotating sets.
- **EARN:** strong. Luck and passes, plus the real-item button.

Related: [[2026-11-05 - Public taste map - what players love]], [[research-before-claiming-loops]].
