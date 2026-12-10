---
tags: [roblox, card-shop, teardown, research-inbox]
status: observed-from-screenshots
verified: 2026-11-02
---

# TCG shop sim reference teardown

Source: Daniel's screenshots of a Roblox card shop simulator he wants the card shop to move toward. Direct observation plus his notes; not played by Claude.

## Structure
- Day cycle: CLOSED until you walk to the sign; OPEN 8 AM to 8 PM with a CLOSE DOORS button; end of day report (sold, cost, profit, happy and unhappy, foot traffic sources, best pull, review lines with a fix hint).
- XP levels unlock features and build items one at a time ("Level 2: Sleeving at the register"). Build items show a price badge and a level badge.
- Two currencies: cash with cents, gems.

## Register
- Not modal: the camera stays free, a small side panel ("Register: Waiting for the next customer").
- Items lie on the counter; click the glowing item in the world or the row in the Items list, both scan. Scanned items move to a pile on one side.
- Payment is one flow split into small panels shown one after another. Card: take card, type the amount on a keypad, swipe down. Cash: collect the cash, then build change from notes and coins with use counts, "Exact!" when right.

## Other systems
- Card Sales Case: 8 slots filled from the album, Fill Case button; customers and visiting players can buy.
- Shelves: pegboard gondola, stacked packs with a shelf-edge label showing name, count and price.
- Paid stations customers use: play table ($5 a player), card cleaning bench, arcade, popcorn, vending, soda.
- Roaming NPCs; take a flyer from your store and hand it to one, who says yes or no.
- Promoter hire pad, rating board outside the door, delivery mat with a marker.
- Build menu tabs: Store, Decor, Walls, Floor, Ceiling, Storage, Areas, Color; description panel under the grid; extra counters and utilities (trash can, air conditioner).

## Laws drawn from it
- Never lock the player at a station: a side panel plus world clicks lets them serve, restock and promote in one loop.
- Split a multi-step interaction into sequential small panels instead of one crowded screen.
- Gate features and build items by level to control onboarding complexity.
