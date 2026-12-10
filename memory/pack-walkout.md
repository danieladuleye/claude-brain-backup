---
name: pack-walkout
description: FC-style pack walkout test (Place1, unsaved, 2026-11-25). Stadium copy and light tunnel both rejected; now Empire's PackOpenAnim ported 1:1 with a walk-out-of-the-card beat inside it.
metadata:
  type: project
---

Built 2026-11-25 in a NEW unsaved place ("Place1"), for a later port into My Soccer Card Empire.

**Daniel's calls (feedback, keep):**
- First version (stadium bowl, drones spelling the position, LED screens) was "hot ass". Don't copy a reference 1:1. Study it, learn why it works, then make our own polished version.
- Use placeholder rigs (his plain R6 `Rig`, default colours), with no skin matching for now.
- Movement anims are the CUSTOM ones in the gojo test place's `StarterPlayer.StarterCharacterScripts.Animate` (walk 96129237319945, idle 113095216786705, run 111254819857601), NOT the default R6 clips in the rigs' own Animate scripts. Search Animate scripts too; skipping them cost a correction.
- No Empire pack art ("slop"). Use the plain pack mesh (`PackTemplate`) recoloured per pack type.
- "it's a pack opening walkout": it must start with opening the pack.

**Layout:**
- `ReplicatedStorage.Walkout`: WalkoutPlayer (sequence), WalkoutConfig (tiers 86/88/90, type colours, pack colours, sounds from Empire's Sfx ids, anims), Rig (R6), Pack, PlayWalkout remote.
- `ReplicatedStorage.CardShop`: Configs plus FootballCardVisual, MutationVisuals, UIConfetti, copied read-only from Empire's published place via `game:GetObjects("rbxassetid://118739277643069")`. **That trick reads any of his published places without opening them.**
- `Workspace.WalkoutSet` (Persistent streaming, at 0,0,1600).
- `ServerScriptService.WalkoutCommands`: `!walkout [pack] [tier, name or CardId]`.
- `StarterPlayerScripts.WalkoutClient`.
- API: `Walkout.Play(cardId, {Pack = "Gold"})`. Edit stills: `Walkout.Pose(cardId, "pack"|"tunnel"|"position"|"nation"|"edition"|"walk"|"final")` then `Unpose()`.

**Traps hit:** StreamingEnabled hid the far stage from the client (fix: Persistent model). The Studio edit camera snaps back unless `Camera.Focus` is set too. A cached `require` in Edit mode means testing a fresh clone of the whole folder. Empire's England `CountryImageId` is a Union Jack.

Not playtested by me. Related: [[card-shop-anim-direction]], [[soccer-card-shop]], [[gojo-moveset-remake]].

**Third build (2026-11-25, current):**
- Daniel rejected the light tunnel too: no juice, no innovation, "dont u know how to do a sequence". **Lesson: start from his own best system (Empire's PackOpenAnim, the BounceRow juice) and add the new idea inside it.**
- His opener is ported 1:1 to `RS.PackOpenAnim`, with deps PackCards, Sfx, WorldVFX, PackMesh, CardTemplate, CardShop.CardFaces/Assets and `StarterGui.PackOpen` (Flash, plus a TapPrompt built from his Rewards DayText stacked label).
- New beat, `RS.Walkout.WalkoutScene`: a walkout card (86+) dives into the lens and becomes a giant glowing doorway in the dark. Three tells hit it (shards, hit stop, his stacked text, rising pitch), the player walks out through the card as a silhouette, then the card spins to show its face. It hands back to the opener's flip.
- Stills: `WalkoutScene.Still(card, "tell3"|"walk"|"reveal")`.
- Glow law: SurfaceGui glow images need Brightness 3 to 4 to read, and Atmosphere density above 0.3 swallows them.
- Pack types are recoloured in this place's PackCards.
