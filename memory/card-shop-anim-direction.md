---
name: card-shop-anim-direction
description: "Daniel's direction for the soccer card shop pack opening prototype (2026-11-01): cartoony not simulator cartoony, blank pack, art-only cards, no sound, no background effects, research first."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 463bd2dd-8812-41e5-8dbf-330b2f28fb0b
  modified: 2026-11-01T17:12:48.012Z
---

Soccer card shop UI style is **cartoony, not simulator cartoony**.

Pack opening prototype rules from Daniel, 2026-11-01, after rating my second attempt worse than the first:
- No texture on the pack (being revamped). Cards are card art only: no faces, no stats, no text.
- No sounds. No sunbursts or background effects unless he asks. The rays and tinted backdrop were "ugly".
- Reveal one card at a time.
- Tackle Soccer Stars and Card game thing already have openers he rates above mine; study them, don't lose to them.

Cartoony font is **Fira Sans Heavy** `rbxassetid://12187374954` with the stacked text (roblox-ui-styles cartoony.md). Fredoka is simulator cartoony only; he called this out.

Default Roblox sparkles are rejected. Custom VFX images (decal to image id): Sparkle 106981193224106, Star 113843715247300, Shard 126870440960742, Ring 122451231176665. Sources in `Documents\Assets\04 Asset Library\VFX\Pack Opening`.

Upload route that works: the Studio MCP `upload_asset` can't see the key, so POST to `apis.roblox.com/assets/v1/assets` directly with `ROBLOX_OPEN_CLOUD_API_KEY` from the User environment (creator user 1753695066), then `InsertService:LoadAsset(decalId)` and read `Decal.Texture` for the image id.

Card game thing's Lighting has heavy purple Ambient plus bright contrast: pale colours blow to white and any roofed room floods purple. Build open-topped with mid-value colours, as that game's plots do. Don't touch the lighting to compensate.

Place1 shop (2026-11-01): `workspace.Shop` open-top store plus staff back room around Daniel's `workspace.Conveyor`; `ServerScriptService.ConveyorService` (free pickup, no money yet) and `PackCarryService` (copied from the card game).

Teleport law: a cloned visual jointed to a character must be Massless itself and start at the character. Otherwise it outweighs them, becomes the assembly root and drags them to its own position (origin, which looked like teleporting to spawn). The card game's `prepareVisual` only touches descendants, so copying it brought the bug along.

Mid-test trap: `capture_screenshot` shows the running playtest while one is live, so always check `get_connected_instances` for server and client peers before an Edit-mode preview.

Update 2026-11-01: cards now show the real roster (he asked), so "art only" no longer applies. He wants real Blender meshes with proper states, not faked parts ("not some slop"). Reread this file before touching the opening; forgetting it cost a whole rejected animation.

Update end of 2026-11-01, this overrides the "no sound, no effects" rules above: Daniel says the original BounceRow opener had the dopamine and my quiet rip versions had none. He wants juice AND polish: bounce, hit stop, shards, rarity tease, sound climbing in pitch, number ticking up. Keep 4 cards. He was angry when he thought I'd gone back to 5: "reminded you how you did it" did not mean restore it verbatim. Never tint with a ColorCorrectionEffect during the reveal, it dulls the cards too; darken with a part behind the stage. Preview frames by `Stage:Pose(t)`, and pose repeatedly: a single pose can show a SurfaceGui with its images missing, which is a capture artifact.

**Why:** I bolted assets and effects together from other games instead of studying what makes pack openings feel good, so more effects made it worse.

**How to apply:** research real pack openings and motion first. Quality comes from timing, weight and contrast in a few moves, not from adding effects. Related: [[card-shop-rework-handoff]], [[ui-style-journey]].
