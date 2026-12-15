---
name: pack-pet-design-rules
description: "How to make Roblox pack-style pets (Daniel's BrainrotPack/Animals style) - trace kit, custom-animal method, texture and anim rules learned the hard way"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e392b986-a88f-4781-92a7-e35ea23a36a7
  modified: 2026-12-10T17:39:54.120Z
---

For CUSTOM animals (no source model), build on the construction of the closest pack animal, never invented proportions. Penguin v1-v3 (my own spindle/barrel shapes) were called "ugly trash"; v4 built on the pack owl/chicken grammar worked. Camel only worked after studying the pack llama up close.

**Why:** the pack has a strict family look - big head block (~1/3 height, as wide as body), eyes on the head front (thin white frame + big pupil; on dark heads use a recessed light face panel or sparkle), small block beak/snout, compact two-shell chamfered body with a recessed chest panel, flat side wing panels, stubby block feet with split toes, zig-zag hair tufts in a 2nd tone, mouths as real jaw gaps (not paint), colour splits as knife cuts/insets.

**How to apply:**
- Before any custom animal: render the 2-3 closest pack animals and list their construction, AND look at reference photos. Never build first.
- Kit lives in scratchpad `petlib.py` (+ per-animal `*_build.py` / `*_rig.py`); canonical scene `Videos\brainrot_reverse_engineer\brainrot_study.blend`. Copy scripts somewhere durable if the scratchpad is cleared.
- Texture: painted mode = per-part gradient + AO + warm/cool, shading normalised so the chosen colour is the average; float bakes must be converted to sRGB (else rusty/dark).
- Rig: measure every axis direction in code; legs need knees (fold the lower leg on the swing) or walks look generic; ground-lock walks per frame; wings hinge on the top inner edge + limit rotation so they never enter the body.
- Anims per species, not a shared template (user noticed birds looked alike): give each a signature behaviour.

## Make every pet our own (Daniel, 2026-12-10)
Traces are for LEARNING the pack's construction. Anything we keep or ship must not be a 1:1 copy of the pack creator's work (legal risk). After the faithful trace + study, make an "own" version per animal: change proportions (head/body/leg ratios), re-cut the silhouette, redesign signature details (ears, horns, tails, markings, eye shape), use our own palette and our own painted texture (no projected/copied pixels from their texture). Keep the pack STYLE, change the DESIGN. The traced copies stay as study reference only, never exported.

## Features must sit ON their surface (Daniel, 2026-12-10, rhino)
Rhino v2 was called "ass up close": the fold bands were thin planks stuck onto the body, the neck fold was a slab, and the brow and eyes were axis-aligned boxes floating off a sloped head. The pack never does that.
- Bulk and armour come from chunky overlapping shells (the "two-shell" body), never strips.
- Brows and eyes lie on the plane they sit on, angled with it, like the pack bull's brow slab and the gorilla's brow ledge.
- Measure the real surface (BVH raycast of the built mesh) before placing features on a sloped head. My straight-line estimate missed the sloped head top, and the brow poked out above it.
- Always render the closest pack heads close-up next to mine, and check my own model close-up from the front and three-quarter views, not just far away.

## Carry lessons forward: mouths, one mass, references (Daniel, 2026-12-10, rhino v4-v5)
- **Procedure is mandatory every time:** real photos, then stylised and low-poly models of the same animal, then close-up renders of the closest pack parts, then a written design file. Only then build. Skipping it made the rhino head read as a rat.
- **Mouths:** the lower jaw follows the head silhouette and tapers to a chin, never a plain block. The upper lip or muzzle overhangs it (overbite), and the dark mouth is recessed between them, showing as a line along the front AND the sides (like the whale and the pack crocodile).
- **Eyes:** white plate flush on a FLAT face with the pupil inset by an even border. NO catch-light or glint dot; the pack never has one. The pupil never reaches past the white.
- **One mass:** neck humps and head blocks must be one hull, or sink deep into their neighbour. Separate blocks floated or left seam lines.
- **Joins:** tails and other appendages run INTO their tuft or end piece. Ending flush at a flat face leaves a visible chip.
- **Ears:** cupped, a thick rim leaf rooted wide in the skull with the pink bowl recessed into its face. Never a flat blade.

## Rhino left unfinished (Daniel, 2026-12-10): fix in the custom-pet remake round
- **Eyes "soulless":** pack eyes (gorilla, bear, others) are IRREGULAR shapes, slanted or cut polygons with character, not plain upright rectangles. Study their exact eye outlines close-up before any new eye.
- **Jaw and nostrils:** still "ass" after v6. Jaw and mouth need a fresh study of how the pack does lower faces (bull, cow, horse, crocodile) close-up from the front and three-quarter views.

## Alternate pack and custom animals (Daniel, 2026-12-10)
Interleave: after a pack animal, do one NOT in the pack (own design built on the closest pack animal's construction + real reference study), then a pack one, and so on. Don't neglect this; he won't keep reminding. Design changes must be real geometry changes (new parts, re-cut shapes, bent/segmented forms), never just a rotated or scaled existing piece - that reads as a bug, not a design.

## Rhino remake done (2026-12-15, v7)
- v6's side eyes were the "soulless" problem. EVERY pack face puts the eyes on the FRONT of the head block, under a brow, above a protruding muzzle block. This holds for long-headed animals too (bull, cow, horse).
- Nostrils are tall dark slots on the muzzle front (bull). With eyes above them they read as nostrils.
- The jaw sits under an overhanging lip, with a dark (not red) recessed mouth line showing on the front and both sides.
- Build: `examples/rhino_v7_build.py`. Paint: `scripts/packpaint.py`; use size 1024 for many-faced pets, because at 512 the tiny UV islands bleed into blotches.
