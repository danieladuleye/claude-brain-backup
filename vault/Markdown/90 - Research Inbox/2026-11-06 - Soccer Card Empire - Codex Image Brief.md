---
tags: [roblox, card-shop, codex, images, brief]
status: open, hand to Codex
reviewed: 2026-11-06
---

# My Soccer Card Empire: images for Codex to make

Place 118739277643069. Everything below is a slot that exists in the game right now and is showing a stand-in or nothing. When an image is uploaded, paste its **image id** (not the decal id) into the path given. Decal ids show up blank in an ImageLabel.

## The style every icon must match

Copy the look of the icons already in the shop:
- Customer Rush stand-in: `rbxassetid://130573507116958`, a money bag.
- Server Luck stand-in: `rbxassetid://75140840351027`, a gold clover.
- Restock stand-in: `rbxassetid://96697093139184`, a silver briefcase.

Rules:
- **512x512 PNG with a transparent background.**
- A glossy cartoon "sticker". One object, or a tight cluster, fills about 85% of the square.
- A **thick dark navy outline** (about #1B1F3B, roughly 6% of the width) around the whole silhouette, so it reads on any panel colour.
- Light comes from the top-left: soft highlight on the top-left edges, darker underside, and a few small white sparkles.
- Saturated but not neon. The game runs a colour-correction pass that boosts saturation, so stay one notch softer than you'd think.
- **No text and no numbers.** The UI writes the name and price next to it. Never use the `|` character anywhere.
- It has to read at **about 128x130 px**, the size the shop cards show it at. Use a big simple silhouette with no fine detail.

---

## 1. Shop: Robux action cards (4 icons)

These are the cards in **Shop > Main**, in two rows. Each one is a 247x147 card with the icon on the left and the name, description and price on the right. Each icon replaces the `Image` of the ImageLabel inside the card.

| # | Slot path (StarterGui.HUD.Frames.Shop.Inside.Main...) | What the product does | Price | Showing now | Draw |
|---|---|---|---|---|---|
| 1.1 | `ActionRow.CustomerRush` | Customers flood into your shop right now | 39 R$ | a money bag (borrowed) | A crowd of 3 or 4 blocky Roblox-style shoppers rushing forward out of a shop doorway, with speed lines. Or a shop door bursting open with shoppers' heads popping through. Money isn't the point; *people* are. |
| 1.2 | `ActionRow.CallWeather` | Starts a special weather for 5 minutes, and mutations go way up | 79 R$ | a crate of cash (borrowed) | A fat cartoon storm cloud with a rainbow arcing out of it and a small golden sun peeking behind. It should feel like "summon the sky". |
| 1.3 | `ActionRow2.NewStock` | Refills your online orders | 19 R$ | a silver briefcase (borrowed) | A stack of 3 cardboard delivery boxes with packing tape, the top one open with card packs poking out, and a small green refresh arrow circling the stack. |
| 1.4 | `ActionRow2.ServerLuck` | x2 luck for **everyone in the server** for 15 minutes; everyone sees who bought it | 99 R$ | the 2x Luck pass clover (borrowed) | A big glowing four-leaf clover held up above 3 small blocky player heads that are cheering. It must look different from the personal 2x Luck clover, because both sit in the same shop. The "whole server" part is the selling point. |

## 2. Weather icons (2 icons)

These appear in the weather pill at the top right of the HUD ("Sunny / Golden Hour in 4:59") and as chips in the boost bar. They're set in `ReplicatedStorage.CardShop.WeatherIcons`, one StringValue per weather; paste `rbxassetid://<id>` into the value. Match the existing Sunny, Golden Hour, Diamond Skies and Blood Moon icons, which are each one round weather emblem.

| # | StringValue | The weather | Showing now | Draw |
|---|---|---|---|---|
| 2.1 | `Rainbow` | Rainbow weather: rainbow-mutation cards drop more often | stand-in | A bold 5-band rainbow arc with two puffy clouds at its feet. |
| 2.2 | `Aurora` | Aurora weather: aurora-mutation cards drop more often | stand-in | A night-sky disc (deep navy) with green-to-purple aurora ribbons across it and two small stars. |

## 3. Badges (9 images)

Badge images upload as **512x512**. Roblox crops them to a **circle**, so keep everything inside the centre circle with a coloured round background (not transparent). Use one consistent frame for all nine, such as a gold ring, with the emblem inside.

The ids go in `ReplicatedStorage.PackCards` > `Badges` (each entry has `id = 0` right now). Badge creation needs Creator Hub, or an Open Cloud key with the `legacy-universe.badge:write` scope; the current key doesn't have it.

| # | key | Earned when | Draw |
|---|---|---|---|
| 3.1 | Welcome | First time joining | A shop door with an "open" sign shape (no letters) and a waving blocky hand |
| 3.2 | FirstPull | Opened your first pack | A card pack tearing open with a card flying out |
| 3.3 | FirstSale | Sold your first card | A single coin dropping into an open palm or a till drawer |
| 3.4 | Shopkeeper | 100 sales | A shop counter with a little stack of sold cards and a bell |
| 3.5 | CardTycoon | 1,000 sales | A tall stack of gold coins next to a mini shop building wearing a crown |
| 3.6 | Mutated | Found your first mutated card | A soccer card glowing with a rainbow shimmer and sparkles coming off it |
| 3.7 | FiveStars | 25 five-star customer ratings | Five gold stars in an arc over a smiling face |
| 3.8 | PhoneBoss | 10 phone deals | A chunky cartoon phone with a "deal done" handshake bubble (no text) |
| 3.9 | Millionaire | Earned 1,000,000 total | A huge pile of green cash bricks with a gold crown on top |

Rank them visually: 3.1 to 3.3 are bronze ring, 3.4 and 3.6 to 3.8 silver ring, 3.5 and 3.9 gold ring. It shows at a glance which ones are hard.

## 4. Optional, if Codex has time

- **Thumbnail (16:9, 1920x1080):** Daniel's idea. A blocky Roblox "baconhair" avatar in a sharp suit doing the Tony Stark arms-out pose in front of his own glowing card shop, with a fan of shiny soccer cards bursting behind him and a big rare card in front. A 3D render style matching the in-game look. **No real footballers, club badges or kit logos** (copyright). A clean staged screenshot exists at `workspace._ThumbnailStage` if Codex wants a real-game base to paint over.
- **Game icon (512x512):** the same character's head and shoulders, grinning, holding up one glowing gold soccer card. It has to read at 150 px in the game list.

## Done means
- [ ] Each image is uploaded under Daniel's account (userId 1753695066) and its image id pasted into the path above.
- [ ] Checked in the Shop menu at phone size: every icon still reads at ~128 px.
- [ ] None of them borrows another product's icon any more.
