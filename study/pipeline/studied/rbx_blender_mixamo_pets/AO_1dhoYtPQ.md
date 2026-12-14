STUDIED 2026-12-14
# Modeling & hand-texturing stylized animal ears for Roblox in Blender + FireAlpaca
28:20 long, 30 fps. Silent text-annotated Blender + FireAlpaca tutorial covering blocky-smooth stylized animal ears with inner fur tufts, UV grid layout, and Studio MeshPart export.

## What the frames show
- **0:00–0:04 (showcase):** displays 9 color variants of layered wolf/fox/cat ears with outer shell, warm inner ear cavity, and spiky layered white/accent fur tufts (UGC accessory `"Loot mates"`).
- **0:55–4:25 (blocking & `Path` tufts in Blender):**
  - models the outer ear cup over a Roblox dummy head using a **`Mirror` modifier** (`Mirror Object = rigbase`, Clipping on) + **`Subdivision Surface`** (`Catmull-Clark`);
  - builds the spiky inner-ear fur tufts using Blender **Path curves** extruded/beveled (`Object Data -> Geometry -> Bevel`), then sets **"Make the Path shape 'Shade Flat' and the ears 'Shade Smooth'"** (`4:25.5`) so fur spikes stay crisp and faceted against the smooth ear cup.
- **5:24–10:21 (shaping & layering):** tucks 3–4 curved fur tufts overlapping inside the ear rim (`7:39–8:33`) and narrows the inner cavity curve (`9:27–10:21`).
- **11:10–17:24 (FireAlpaca fur texture sheet):**
  - creates a 3-region palette/gradient sheet: top-left rich rust-brown outer fur, top-right **rounded square/rectangle pink-peach patch** for the inner ear (`11:10–12:04`), bottom-right cream/white band for fur tufts;
  - darkens top/bottom edges and lightens the middle (`12:58`), turns on pixel grid and **blends vertically to fake fur streaks** (`13:52`), then adds **2 nested darker/more vibrant curves inside the inner-ear rounded square** (`14:46`) for recessed cavity depth; exports `.png`.
- **18:18–26:15 (UV mapping & Studio import):** maps the outer ear UVs over the brown gradient, maps the inner ear faces onto the rounded square, maps the tufts onto the cream strip (`20:55`), exports `.obj`, and drops it into a Roblox Studio `MeshPart` (`24:31`).

## Technique (my words)
1. **Contrast shading modes intentionally:** `Shade Smooth` on the rounded ear shell + `Shade Flat` on Path-beveled fur tufts gives clean stylized volume without high polycounts.
2. **Atlas-first hand-painted gradient sheet:** paint 3 simple vertical-blended gradient zones (outer base, rounded-square inner cavity with 2 darker inner rims, cream tuft zone) so recoloring UGC/pet variants is just swapping hue or sliding UV islands.

## What I take / fix
- **Beveled Path curves (`Shade Flat`) for fur/feather/tuft clumps** is much faster and cleaner than sculpting spiky mesh geometry on pets and characters.
- **3-zone gradient + rounded-square inner ear texture sheet (`14:46`)** is a great template for stylized Roblox pet ears/tails.
