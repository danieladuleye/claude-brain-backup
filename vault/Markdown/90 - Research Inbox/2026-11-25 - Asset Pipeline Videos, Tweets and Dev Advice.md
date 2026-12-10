---
tags: [research, assets, blender, ai-modelling, twitter, youtube, dev-advice]
status: Studied 2026-11-24/25 with reel-study and the new tweet-study skill. Creator statements are claims unless marked checked.
---

# Asset pipeline videos, tweets and dev advice (2026-11-24/25)

Related: [[2026-11-23 - Success Stories, Live Trends and Licensed-IP Directions]], [[2026-11-23 - 40k CCU Revenue Reveal and Obsidian Vault Video Teardown]]

## How AI-assisted Roblox assets are actually being made

| Source | Pipeline | Verdict |
|---|---|---|
| **30dev**, "Make INSANE 3D ROBLOX Assets with Claude" (svsk8vzmqJI, 2026-11-22, 18k views) | ChatGPT image gen makes an **exploded diagram** of the reference object. Claude (Opus) gets the diagram plus the original image through the **Blender MCP**. A **Sonnet subagent scores fidelity against the references, repeating until it scores 80% or more, up to 4 rounds**. Then it makes a high-poly model, **bakes its textures onto a low-poly** version, and pushes it into Studio through the Studio MCP. The rules live in an Obsidian vault. | The fidelity-scoring loop and the bake are the real value. We already have both as skills (`concept-target-visual-gate`, `blender-texture-baking`). The exploded diagram is a cheap trick worth adopting for weapons and props. His full prompt is behind his Discord. |
| **kel**, "How to Create GOOD Roblox Models Using AI" (gNSS5lu4Lj0, 2026-11-23) | ChatGPT makes a front, side and back reference sheet plus a style prompt, and Claude builds it in Blender through the MCP. | The results are voxel monster pets. His "master prompt" is behind his Discord. Daniel's three downloaded monster prompts are the same school (breakdown in memory `downloaded-ui-kits-2026-11-24`). |
| **Kale_3D** tweet (2125170269954118129, 23.7k views, 0.51 bookmarks/likes) | Kale sells Roblox asset packs. He records the modelling process because buyers accuse him of AI. The frames show it: **hand box-modelling** low-poly animals in Blender (mirror modifier, faceted volumes), **texture painting in Substance Painter** (gradient tail), then import into Studio. | This is the real style that the "Steal an Egg pet" monster prompts imitate. The AI prompts copy the look but skip the topology and texturing craft, which is why their results don't convince. Kale's packs are a buy-or-commission option for creature models. |
| **HollyHollers**, "How I made 9000 Assets" (2_IXDBk3uRg, 51k views) | About 80% of her assets are **3D scans of museum artefacts from Sketchfab** (many CC-BY with commercial use allowed if credited, credited in-game). About 15% she made herself and 5% came from the Toolbox. She decimates in Blender down to Roblox's triangle limit. She also mentions phone 3D-scanning apps and an image-to-3D site ("Nuan 3D", probably Hunyuan3D, about $0.20 a model, claim). | A legitimate free source for realistic props. Check each model's licence. **Tri limit:** she says 10k and 30dev says 20k; the current Roblox mesh import limit needs a check against Creator Docs. |

## Tweets
- **@apitoxd** (2125192561795211268): "Krl como q os cara ganham tanto dinheiro com o Claude" ("damn, how do these guys make so much money with Claude"). 416k views from a **186-follower account (2,240x reach)**, 7.5k likes and **2.7k bookmarks (0.36 per like)**. A Brazilian "how do I make money with AI" question went massively viral; the demand to know is huge. The top replies:
  - the grift path (sell courses, templates or skill packs to beginners)
  - "faceless" content (TikTok "dark" channels, AI fruit videos)
  - ebooks with Meta ads
  - selling automation, sites and WhatsApp bots to local businesses
  - **"faz jogo no Roblox e gg"** ("make a Roblox game, gg")
  - "in a gold rush, sell shovels"
  - an English reply suspecting the money claims are paid Claude promotion

  **Takeaway:** most "AI money" is selling AI-money courses. Real money is services for businesses, or products like games.

## Dev-advice videos (CuliRBLX, AC4ZA0omCkQ and L5QzacnSt9o)
Generic and correct, with nothing new beyond the Success Formula:
- research the genre before building
- the core loop has to be fun
- the first-time experience decides everything
- retention drives recommendations
- ads can't fix a boring game
- presentation and differentiation matter
- don't quit too early, but don't sink six months either

For ideas: study 10 games in a genre, find a weakness, scope to the smallest playable version, plan monetization that fits, and prototype and watch players without coaching them. **No numbers or evidence.**

## Done 2026-11-25
Daniel's four videos and the 20-video success and failure batch are written up in [[2026-11-25 - Success and Failure Video Batch (23 videos)]].
