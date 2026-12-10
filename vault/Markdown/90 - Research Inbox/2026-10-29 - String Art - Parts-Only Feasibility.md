---
tags: [roblox, concept, feasibility, simple-geometry, mobile-inspired]
status: Set aside - craft-heavy direction rejected; offline asset exercise preserved
created: 2026-10-29
---

# String art — test the asset path before the game

Daniel rejected the glass-art proposal because its detailed reference was not a dependable production target. String art then demonstrated a repeatable geometry pipeline, but Daniel rejected the continued focus on the Make Rugs/craft niche. Make Rugs was an example of adapting a mechanic across platforms, not a preferred genre. This note preserves an offline asset exercise; it is no longer the recommended game direction. Continue from [[2026-10-29 - Cross-Genre Mechanic Screening]].

## Candidate: Make String Art!

Pull colored thread between pegs and watch a geometric picture emerge. Choose a palette, complete a few guided passes, lift the finished board, then keep it in your studio or sell an NPC commission. The main transformation is accumulated straight lines becoming a recognizable pattern.

The relevant mobile references are [String Art](https://play.google.com/store/apps/details?id=com.blueberrygames.gameg) and [Line Puzzle: String Art](https://play.google.com/store/apps/details?id=com.bitmango.go.stringart). They advertise different activities within the same material family: making string pictures and manipulating fixed-node lines. Their store descriptions were reviewed; they were not installed or playtested. Borrow the construction relationship, not their artwork, level layouts, interfaces, or ad economy.

## A concrete geometry check

An original board was generated and rendered locally in Blender 4.5.4 using simple solids only. The build has:

- Five board/frame boxes.
- 48 simple peg cylinders.
- 92 straight, thin thread boxes.
- 145 solids total and 2,636 triangles in the offline mesh version.
- Seven plain materials and zero textures.

The proposed Roblox construction can represent those same elements with Parts and cylinders; the Blender scene is a visual proof of the geometry, not a required sculpting pipeline. The source coordinates and dimensions are saved alongside the scene. No detailed animals, illustrated glass panes, custom rigs, cloth solver, or physics rope is needed for this example.

![[Research Libraries/Roblox_Concept_Research_2026-10-29/StringArt_Geometry_Proof/string-art-preview.png]]

The footprint is about 8.48 × 8.40 studs at a one-unit-per-stud convention. This is a large display-board study. A workbench version would need appropriate scale and a close-up interaction camera. The render uses neutral studio lighting and plain material colors, with a small frame-edge chamfer in the preview. Its appearance is not a Roblox screenshot or a validated mobile rendering result.

The Blender collection passed the scoped static asset audit: 145 objects, 2,636 evaluated triangles, seven materials, zero reported warnings, no non-manifold edges, and no zero-area faces. This verifies those file properties only. It does not establish Roblox import parity, performance, touch usability, or game appeal.

The generated pattern is an original geometric study, not a promise of portraits or detailed character pictures. Those would introduce a new content-authoring problem and are outside this candidate's production argument.

## What the player would do

Within ten seconds, make the first visible thread connection on a supplied starter board. A forgiving peg highlight makes the destination readable. Work in a few continuous guided passes or short batches; 92 compulsory precision taps would be a failure of this version.

The first complete loop is **choose palette → weave → reveal → keep or sell → buy a useful tool or display improvement → make another pattern**. Common thread is supplied with an NPC order, so lack of money cannot prevent play. The first personal board is free to keep. NPC buyers support the full loop when the server is empty.

Variation should come from original geometric peg layouts, different thread paths, color grouping, and a desired display arrangement. A circle, an angular star, and a four-corner fan are possible low-cost families; only the circular study has been generated. Do not claim that changing a formula automatically yields a worthwhile new pattern.

The persistent artifact is the chosen pattern and palette installed on a studio wall. Friends can inspect it. A later owner-approved shared board can let two people weave different passes without allowing visitors to erase work. That collaboration and its reward/ownership rules require a separate implementation test.

## Why the cheaper asset path is not a complete verdict

Thin lines can alias or disappear on a phone. Dense crossing strands can look messy. Many visible boards can cost rendering time despite their simple shapes. Hold-to-fill might become passive, while manual peg selection might become tedious. Those are the main technical and design uncertainties to test.

Cap one active board at roughly this complexity and test a small number of nearby displays. Threads should be static visual geometry, with server-owned placement/completion data, not individually simulated ropes. Far-view simplification is a separate rendering task; no FPS or capacity claim has been established.

The first test needs one pattern, two palettes, one kept board, and one NPC sale. Observe whether people enjoy the operation and voluntarily make another. Do not add a large shop, rare thread rolls, offline workers, or trading to hide an uninteresting action.

## Current comparable check

The native Roblox Charts page was revisited and the native experience search queried for **String Art**. Its visible result set contained general art/drawing games and **String Vector**. The Games API description confirms String Vector is a grappling/racing game, not a string-craft workshop. This limited search did not identify a direct string-art workshop; it does not prove absence of competition or demand.

Adjacent [Build a Pixel Art!](https://www.roblox.com/games/100528428926965) advertises solo/cooperative assembly, retained work, upgrades, and offline income. [Paint to Get Rich](https://www.roblox.com/games/104320321984431) advertises painting, a gallery, and studio growth. A gallery/economy alone is therefore not the distinction. The proposed advantage must be the enjoyable physical weaving operation and a recognizable result.

Domino building was also screened and not selected: [Domino Lab!](https://www.roblox.com/games/100862168170664), [Domino Sandbox](https://www.roblox.com/games/14674865685), and [Brainrot Dominos](https://www.roblox.com/games/77339806611139) already advertise close build/topple/earn or shared-chain loops. Low public population does not create a sufficient differentiator.

## Success Formula status

| Law | Candidate case | Missing evidence |
|---|---|---|
| **EXPLODE** | A few visible connections turn into colorful geometric art | Whether the actual first action and reveal attract the intended audience |
| **LAST** | Palette authorship, different thread paths, kept boards, studio displays and optional shared work | Voluntary repeats and a sustainable supply of attractive patterns |
| **EARN** | Frames, studio presentation and decorative thread finishes fit expression | Willingness to pay while the free craft stays complete |
| Empty server | Supplied material, personal projects and NPC commissions | A complete solo/rejoin test |
| Production | The basic static geometry has been generated and visually reviewed | Studio recreation/import, touch interaction, density and performance checks |

This is a **set-aside asset exercise**, not a greenlit game. The offline proof answers the narrow question of whether the basic artwork can be constructed repeatably from simple geometry. It does not justify continuing a genre direction Daniel has rejected.

Related: [[Roblox Design Bible - 2026-10-29]], [[2026-10-29 - Cross-Platform Mechanics for Roblox]].
