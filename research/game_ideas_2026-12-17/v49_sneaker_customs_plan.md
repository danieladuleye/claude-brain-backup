# v49: Sneaker Customs, game plan (Dec 19, 2026)

Daniel (12:04 PM Regina): "ok i think sneaker customs could be it".

## Proof and lane (checked Dec 19)
- Closest proof: Barber Empire (universe 10773971368, created Oct 31). 13.6K playing at lunch, 40.6M visits, 1.95M favourites, 12,017 up and 3,657 down (77%), 8 player servers.
  - roterminal daily average: Sat Dec 12 12,399 (peak 16,676); Thu Dec 17 6,390; today 10,355 (peak 13,819). Down 17 to 50% week on week, so its peak was early December and the lane lives about 2 months. https://roterminal.co/g/10773971368
  - Its loop: real strand-by-strand cutting, match the order for 5 stars, every cut filmed for before and after posts that grow followers and bring customers, shop grows, hired barbers earn offline, special customers (celebrities, critics, big tippers, rare glowing aura customers), daily rewards, quests, Barber Pass, co-op with a friend, group bonus +10% cash.
  - Its 18 passes in Robux: Golden Tools 80, Mirror 40, Pro Products 40, Auto Call 32, Hair Dye 40, Barber Pass 120, VIP 120, Shop Pet 64, 2x Daily 40, 24H Offline 40, Lucky Guests 48, 2x Followers 64, Auto Tips 40, Everything 320, Paint Pro 40, +1 Barber 64, 2x Cash 80, Speedy Barbers 56.
- Sneaker lane today: only resell games and low-effort starts. The Drop: Buy & Sell Sneakers 552, Sneaker Resell Simulator 195, Sole City 29, Sneaker Empire games at 0 to 7 (Nov 2, Dec 8, Dec 10), Create A Shoe! 0 (Oct 22), Design a Sneaker! 0 (Oct 27), Custom Kicks Studio 0 (Dec 10), Sneaker Wash Shop 2 (Dec 13), Emoto Customs 1, sponsored Steal a Shoebox (Dec 18). Devs are circling it, so speed matters.

## Name and thumbnail
- Pick: "Sneaker Customs". Backups: "Custom Sneaker Empire", "Customize Sneakers!".
- Thumbnail: your avatar holding a fresh red-to-black fade pair, tape half peeled, before and after split, a "10K" likes bubble.
- No real brands: fictional silhouettes and logos only.

## The 10-second moment
Tape off the toe box, hold to spray a fade, peel the tape to a crisp line, the customer reacts and your post's likes start climbing.

## Minute loop (one order, 60 to 120 seconds)
1. A customer walks in with an order card: the shoe, colours, pattern and budget.
2. Prep: wipe the deglazer and the factory finish lifts to clean white.
3. Mask: drag tape lines across panels.
4. Paint: airbrush fades, spray, dip dye, splatter, drips, stencils, fine marker.
5. Peel the tape (the reveal), then seal, lace and box.
6. Score against the order: colour match, clean edges (overspray costs stars), speed. Stars and tip.
7. The before and after clip posts to the in-game feed, followers grow, better customers come.

## Session loop
- Cash buys tools, paints, stations (spray booth, dye tank, drying rack), shop size and decor.
- Followers unlock customer tiers: locals, athletes, rappers, celebrities (fictional), and rare glowing customers who pay big.
- Assistants run orders while you are offline (24 hour cap, more with a pass).
- Free design and drops: design anything, then drop a limited run that other players on the server buy with game cash. This is the creative freedom and the flex.
- Wear any pair you made on your avatar, so everyone in the server sees your best work.

## Goals
- Day 1: first 10 orders, first 5-star, spray booth, 1K followers, first drop.
- Day 7: 3 silhouettes, metallic and glow paints, 100K followers, 2 assistants, a celebrity order.
- Day 30: every silhouette, chrome and galaxy finishes, 1M followers, a flagship store, a drop that sells out on the server.

## Collect (all clearly different)
- Silhouettes: low top, high top, runner, chunky, slide, boot (5 or 6 models).
- Finishes: matte, gloss, metallic, chrome, glow, colour shift, crackle, galaxy.
- Your own pairs in a closet and display wall.

## Social
- Co-op shop with a friend.
- Server feed of top customs with likes.
- Visit other shops.
- Weekly theme contest (players vote) with a trophy pair.
- Drops sold between players.

## Money (copy Barber Empire's proven price points)
2x Cash 80, VIP 120, Customs Pass 120, Golden Airbrush 80, Pro Paints 40, Auto Customers 32, 24H Offline 40, Lucky Customers 48, 2x Followers 64, +1 Assistant 64, Speedy Assistants 56, Everything 320. Group join +10% cash. Free players can reach everything.

## Live ops and admin abuse
- Limited drop events for the whole server.
- Celebrity visit hour (admin-spawned customer who pays 10x).
- Double followers hour, golden paint rain.
- Theme weeks (holiday colourways, glow week).
- A new silhouette or finish every week.

## Assets (one dev)
- 5 or 6 sneaker meshes with UV panels (toe box, vamp, quarter, heel, eyestay, tongue, midsole, outsole, laces).
- Paint by code: EditableImage on each shoe's texture. Spray is soft brush stamps, tape is a mask layer, peel removes the mask.
- Save designs as a small layer list (panel colours, stroke list, stencils), not raw pixels, so they fit DataStore and redraw on any client.
- Shop kit of about 20 props, NPC customers from random catalog outfits on the normal rig (HumanoidDescription), so there is lots of variety for free.
- UI: order card, tool belt, colour picker, feed.
- No AI art.

## Tech risks and answers
- Phone memory: cap shoe textures at 256 to 512 px, only keep a few EditableImages live, redraw others' pairs from layer data when near.
- Moderation: freehand strokes can draw bad things. Keep public drops and the feed to stencils, tape, fades and patterns; freehand stays private, plus a report button.
- Wearing pairs: attach the shoe mesh over avatar feet for R15 and R6, test both.
- Mobile controls: hold to spray, drag for tape, two-finger rotate, big tool buttons.

## Build order (ship the vertical slice first)
- Week 1: one silhouette, wipe, tape, spray, peel, score, one customer, cash. Test the feel on a cheap phone.
- Week 2: order cards with references, stars and tips, feed and followers, 3 tools, shop upgrades, offline assistants.
- Week 3: 3 silhouettes, finishes, drops, wear on avatar, passes, funnel analytics.
- Then launch, run small ads to test thumbnails, fix the weakest step, update weekly.

## Targets and kill points
- Targets: first order finished by 80% of new players, D1 25% or more, average session 12 minutes or more.
- Kill or pivot if 3 thumbnails all fail to get clicks, or D1 stays under 15% after 2 onboarding fixes.

## Explode, Last, Earn
- Explode: pass. Sneakers are a covetable noun, and the peel reveal is the clip.
- Last: pass with work. Weekly silhouettes and finishes, drops, contests, celebrity orders. Barber Empire shows about 2 months of life, which fits the cash game target.
- Earn: pass. Proven pass set at Barber Empire's prices.

## Main risks
- Copycats are already circling the sneaker noun.
- Painting has to feel great on phones or the whole game fails.
- Barber Empire is fading 17 to 50% a week, so the craft-plus-clout lane may cool before launch.
