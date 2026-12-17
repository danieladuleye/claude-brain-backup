# Dec 17 v5: variety check and a new third idea

Daniel's note (Dec 17): Build a Snowman Army is weak because snowmen all look the same. The only thing that can change is accessories, and players want collectibles that look different. Every idea is now judged on that, and on the banned list (no rigged custom models).

## What changed

- **Build a Snowman Army is cut.** Agreed: a snowman is three white balls, so a full index would look like one model with different hats.
- **New idea 3: +1 Magic Wand Forge.** Wands are the most varied thing you can collect without a rig, and the "+1 Forge" family is sitting right in your 500 to 1,000 player band today.
- **Stomp to Grow Giant! stays, with no custom rigs.** You grow as your own Roblox avatar. Forms change your skin, add rigid add-on parts and change what your stomp does to the city.
- **Mine a Meteor gets a variety fix.** Meteors crack open into space relics that each have their own shape, instead of glowing cores that all look alike.

## The new test: do the collectibles look different?

A collectible passes when a player can tell two of them apart from across the map, by shape, not only by colour or an accessory.

| Idea | What you collect | Variety | Rigs needed |
|---|---|---|---|
| Stomp to Grow Giant! | Monster forms on your own avatar | 4 of 5 | None |
| Mine a Meteor (fixed) | Space relics on pedestals | 4 of 5 | None |
| +1 Magic Wand Forge | Wands, and the spell each one casts | 5 of 5 | None |
| Build a Snowman Army (cut) | Snowmen | 1 of 5 | None |

## Idea 1 fix: Stomp to Grow Giant! without custom rigs

The old write-up said you roll "monster forms" but never said what model you play as. A custom monster would need a custom rig, which is on your banned list, so here is how it avoids one.

- **You are your own avatar, scaled up.** The game grows the player's normal R15 character with the built-in body scale values, from normal size to skyscraper size. No new rig and no custom animations. Every player already looks different, because it is their own avatar.
- **A form is three layers on top of your avatar, all rigid parts:**
  1. **Skin:** a material and colour swap on the body parts. Lava has glowing cracks, Ice is glassy blue, Robot is metal plates, Candy is striped, Galaxy is a star texture.
  2. **Add-on parts:** horns, back spikes, shoulder armour, a tail, welded on like accessories. A tail can wag with a simple tween, so it needs no rig.
  3. **Stomp effect:** what your footsteps do to the city. Lava leaves fire puddles, Ice freezes buildings before they shatter, Candy turns rubble into sweets, Galaxy leaves small black holes.
- **Why this beats accessories only:** the stomp effect changes the whole street around you, so two players with different forms look different from far away, even at the same size.
- **Cost:** each new form is a material, a colour set, two or three meshes and one particle effect. That is cheap enough to ship a few every Saturday.

## Idea 2 fix: Mine a Meteor

- **Before:** each meteor held a core, and cores were glowing balls with mutations. On pedestals they would look as samey as snowmen.
- **After:** each meteor cracks open into a **space relic** with its own shape: a crystal skull, a broken satellite, a frozen comet heart, a tiny planet with rings, an alien helmet, a robot hand, a star in a jar. Mutations (Frozen, Solar, Void, Rainbow) sit on top as colour and glow.
- Relics are static meshes, so no rigs. Each one is one model, and a set of six fills a shelf on your plot.

## Idea 3: +1 Magic Wand Forge

**Fantasy.** You are a wizard who forges magic wands, and every wand you make casts a different spell. A 7 year old already knows what a wizard does.

**Title.** Pick: **+1 Magic Wand Forge**. Backup: Forge a Magic Wand!
- The "+1 ... Forge" name tells a player the loop before they click, the same way "Steal a" does.
- "Wand" searches are empty: 12 results, the biggest at 24 players, none of them a forge or wand collecting game ([RoTerminal search](https://roterminal.co/search.md?q=wand), Dec 17 at 4:19 AM ET).

**Why now: this family lands in your 500 to 1,000 band.** RoTerminal, Dec 17 at about 4:19 AM ET:

| Game | Released | Peak | Players now |
|---|---|---|---|
| [+1 Gun Forge](https://roterminal.co/g/10766957927.md) | Sep 18 | 17,254 (Nov 11) | 1,119 |
| [+1 Bow Forge](https://roterminal.co/g/10770433673.md) | Oct 24 | 11,082 (Nov 21) | 1,217 |
| [+1 Bizarre Stand Forge](https://roterminal.co/g/10778555881.md) | Nov 22 | about 1,015 (Dec 16) | 770 |
| +1 Loot To Forge | not shown | not shown | 701 |
| [+1 Forge a Mech](https://roterminal.co/g/10775360773.md) | Nov 21 | 1,115 (Dec 12) | 453 |

Two things stand out:
- **This is exactly your cash game shape.** Gun Forge and Bow Forge spiked in their second month, then settled at about 1,100 to 1,200 players two to three months in, still updating weekly.
- **Late entries still reach your target.** Bizarre Stand Forge came out a month after Bow Forge and peaks at about 1,000 with a 94% like ratio. Forge a Mech, out the same week, peaked at about 1,100.

([+1 Forge search](https://roterminal.co/search.md?q=%2B1+Forge), Dec 17.)

**The rule it flips.** In the other forge games the weapon is a number: a bigger bow does more damage. Here each wand **casts a different spell you can see**: fireball, freeze ray, lightning chain, turn an enemy into a chicken, gravity bubble, summon a rain cloud. So the collection is double: what the wand looks like, and what it does.

**Map and performance.** One small arena per server: forge plots in a ring around a shared dummy field. Targets are training dummies and slimes made of simple parts, then a big boss blob for events. No open world.

**What you collect, and why it looks different.**
- A wand is three rolled parts: **handle** (wood, bone, crystal, metal, candy cane), **tip** (orb, star, skull, flame, eye, crescent moon) and **element** (fire, ice, lightning, void, nature, light), shown as the glow and the spell.
- 5 handles, 6 tips and 6 elements already make 180 different-looking wands from 17 small models and 6 particle sets.
- Mythic and Secret wands get a unique full model, such as a staff with a floating planet or a wand made from a dragon bone.
- Wands are tools held with the default tool grip. No rigs and no custom animations; spells are particles and simple projectiles.

**How the main action changes.**
- Your power stat goes up by one every second (the "+1" part), and you forge with it.
- Tap to cast, then charge a big spell, then combine two wands for a combo spell (fire plus ice makes a steam blast), then a staff that hits the whole field.
- Rebirth resets power for a permanent multiplier and a new display slot.

**Live events and admin abuse.**
- **Full Moon:** for 30 minutes every forge rolls a mutation (Cursed, Starlight, Golden).
- **Spell Storm:** admins rain mana crystals and server luck goes to x10.
- **The Admin Wizard:** an admin casts a giant spell on the server, such as turning everyone into chickens for a minute, and the boss blob drops a limited wand. This is the clip moment.

**Money.**
- 5 Robux stacking Forge Power tier (Tizzy's first-purchase breaker).
- Lucky Forge consumable for the next 10 forges.
- Server luck at the Steal a Brainrot ladder.
- One limited-stock wand each week, live from week 1.
- Offline power 2x at 19 Robux.
- Passes: 2x Power 149, Extra Display Slot 299. No cash packs and no auto-forge.

**Who plays and how long.**
- Boys and girls about 7 to 13. Wizards and magic reach girls more than guns or bows do, which widens a family that is mostly boys.
- Phone first: tap to cast, one button to forge.

**Day 7 and day 10.**
- Combo spells you have not unlocked yet.
- The weekly limited wand.
- Index pages by element.
- Offline power waiting.

**Friends.** Two players can cast at the same boss for a team combo, and friends in the server give a forge luck bonus.

**Risks.**
- **This is a clone wave, not an early trend.** The family is already a few months old and its biggest games are falling from their peaks. Wands and spells are the edge, so a plain "+1 Wand Forge" with no spells would not be enough.
- **One spell try failed.** "+1 Spells To Forge" has 0 players ([search](https://roterminal.co/search.md?q=spell+forge)). One dead copy does not prove there is no demand, but the thumbnail has to show a spell hitting something, not a menu.
- **Speed matters.** The family may cool by February, so this is a ship-in-2-to-3-weeks build.

## Updated scorecard

Scores are out of 5 and are my judgement.

| | Stomp to Grow Giant! | Mine a Meteor | +1 Magic Wand Forge |
|---|---|---|---|
| Fantasy and title click | 5 | 4 | 5 |
| Trend fit today | 5 | 3 | 4 (proven 500 to 1K family) |
| Collectibles look different | 4 | 4 | 5 |
| Admin abuse and odds boosts | 4 | 5 | 5 |
| Small map and performance | 4 | 5 | 5 |
| Build speed | 3 | 4 | 4 |

**Ranking.** Stomp to Grow Giant! still leads on trend and clip. +1 Magic Wand Forge moves to a close second: it has the best collection variety and real proof that its family lands at 500 to 1,000 players. Mine a Meteor is third.

## Sources

- RoTerminal searches, Dec 17 at about 4:17 to 4:19 AM ET: [wand](https://roterminal.co/search.md?q=wand), [forge](https://roterminal.co/search.md?q=forge), [+1 Forge](https://roterminal.co/search.md?q=%2B1+Forge), [spell forge](https://roterminal.co/search.md?q=spell+forge), [sword](https://roterminal.co/search.md?q=sword), [planet](https://roterminal.co/search.md?q=planet), [steal a planet](https://roterminal.co/search.md?q=steal+a+planet), [lasso](https://roterminal.co/search.md?q=lasso), [galaxy](https://roterminal.co/search.md?q=galaxy), [solar system](https://roterminal.co/search.md?q=solar+system).
- Game pages: [+1 Gun Forge](https://roterminal.co/g/10766957927.md), [+1 Bow Forge](https://roterminal.co/g/10770433673.md), [+1 Bizarre Stand Forge](https://roterminal.co/g/10778555881.md), [+1 Forge a Mech](https://roterminal.co/g/10775360773.md), [Destroy Planets for Powers!](https://roterminal.co/g/10778768941.md).
- Planet ideas were checked and dropped: "Steal a Planet" has 12 copies holding 49 players between them and "Lasso a Planet" has 12 players, so the noun alone is not drawing players.
