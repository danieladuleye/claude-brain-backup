---
tags: [research, anime, animation, vfx, rigging, commissions, licensing, ai-tools, mobile-performance]
status: Researched 2026-11-25. Web, DevForum, Roblox docs, Roblox public game API and YouTube transcripts. Team credits for the top games are thin and mostly come from fans; every claim below is labelled. Nothing approved and nothing built.
---

# Anime characters, animation and VFX on Roblox

## TL;DR

- **The top anime fighters don't use custom characters. They use the player's own avatar, forced to R6.** The Roblox games API (pulled 2026-11-25) shows Jujutsu Shenanigans, The Strongest Battlegrounds, Anime Crusaders X, Blue Lock: Rivals and Azure Latch are all set to `MorphToR6`. STAND OUT and Project Slayers 2 use `MorphToR15`. The "anime look" comes from animation, VFX, camera work and impact frames, not from modelled characters.
- **The tools are the usual ones:** keyframed animation (Moon Animator 2 in Studio, or Blender with an R6/R15 rig), and VFX made from ParticleEmitters (slash and flipbook textures), Beams, mesh VFX (meshes with scrolling or flipbook textures), and screen effects (ColorCorrection, Highlight, camera shake). Paid VFX plugins (VFX Forge, Sine VFX) and free ones (Arc) do the timing and mesh-particle work.
- **Small teams:** one or two leads plus contracted animators and VFX artists. Jujutsu Shenanigans lists four names (claim, fan wiki). A YouTube devlog shows a battlegrounds game built by one dev plus Discord volunteers.
- **Prices vary a lot.** A single combat animation goes for about 300–1,000 R$ from hobby animators and $50–100+ from pros (DevForum, Nov 2025 to May 2026). A single VFX effect goes for 200–250 R$ in hobby listings (2026) or $10–75 on a vendor marketplace (Oct 2026). A whole pro moveset was 250k–350k R$ (about $875–1,225) back in 2021.
- **AI helps with drafting, but it can't make finished anime combat yet.** Roblox's own Prompt to Animation (beta since 2026-11-05) makes R15 only, at most 10 seconds per clip, and Roblox itself says sport moves are hard for it. Webcam mocap breaks on fast limbs. What does work is retargeting bought or free mocap onto R15 with an AI agent writing the scripts, then cleaning it up by hand.
- **Licensing:** both licensed Blue Lock games show Kodansha's required notice that they have "no official connection" to "any officially licensed content". So a Kodansha license lets you use the IP, but you make every asset yourself. No official art, models, voice or music are supplied yet. Roblox says shared assets are "in progress" (DevForum, 2026-09-12).
- **Recommendation:** an R6 (or plain R15) player-avatar game. Commission a small set of signature animations and VFX moves, use free and paid VFX libraries for everything else, and save money on custom rigs unless the game needs IP characters as NPCs.

## How top games do it (per game, with evidence)

Rig type is a hard fact taken from `games.roblox.com/v1/games` (`universeAvatarType`, pulled 2026-11-25). Visits and creation dates come from the same call.

| Game | Creator | Rig | Visits | Created |
|---|---|---|---|---|
| Jujutsu Shenanigans | Jujutsu Shenanigans! (Tze) | **R6** | 8.03B | 2022-04-17 |
| The Strongest Battlegrounds | Yielding Arts | **R6** | 19.70B | 2022-08-02 |
| Anime Crusaders X | 32x | **R6** (player avatar; units are separate models) | 142.9M | 2025-05-07 |
| Blue Lock: Rivals | "Blue Lock Rivals Unofficial Fans" | **R6** | 5.06B | 2024-07-26 |
| Azure Latch | [B:S] Azure Latch Team | **R6** | 621M | 2024-12-20 |
| STAND OUT | Studio Umbra: Europa | **R15** | 33.7M | 2025-07-16 |
| Project Slayers 2 | Ouw Productions | **R15** | 162M | 2024-02-02 |

**Jujutsu Shenanigans**
- Team: a fan wiki (dogslamloop.com) lists "Tze, Imed, Frost, Fahooey". A Portuguese fan blog claims Tze does the scripting, the VFX and part of the animation himself (claim, not a primary source). A YouTuber who met JJS devs at RDC 2026 names Imed and Fahooey (Fumblit, YouTube `hj28mAgPDDI`, 2026).
- Technique: the game ships a "Skill Builder" that lets players build movesets from animation IDs and VFX IDs (bo3.gg guide; the fan tool jjsbuilder.pages.dev). That means its moves are made of reusable animation and VFX assets you can swap, not one-off cutscenes.
- Its description says "combat based off many battleground games" and "Best Action Experience RIA 2026".

**The Strongest Battlegrounds**
- Team: the same YouTuber names "Mr. Cool" as a main developer who "did all of the VFX" for the Cosmic Garou awakening, "55 Eppa" as an animator, and "Doug" on anti-cheat (Fumblit, YouTube, 2026, claim). A fan encyclopedia names a lead called "Takumi" (unverified). The owner is listed as freshfrenchfries (Grokipedia, treat with caution).
- Style: player R6 avatars, impact frames, ragdolls, camera shake. A compilation of "All Battlegrounds Impact Frames" has 510k views (YouTube `LZuSLM6LumU`), which shows impact frames are a genre signature.

**Anime Crusaders X** (tower defence)
- Players are R6. Units are collectible anime characters with ability VFX. No team or pipeline info is public; the developer is listed only as "32x".

**Blue Lock: Rivals and Azure Latch**
- Both are R6 player avatars with ability VFX on a football pitch. Both descriptions carry the License Manager and Kodansha notice (see Licensing). Blue Lock: Rivals' owner group is literally named "Unofficial Fans".

**STAND OUT** (JoJo-inspired)
- R15. It's a "Stand" game, so a second rigged figure (the Stand) is summoned next to the player ("SUMMON: E", "PILOT MODE"). The Stand is a custom model, which is why this genre needs a modeller and rigger as well as an animator. No public team credits beyond the studio name.

**Project Slayers 2**
- R15, an RPG with bosses and raids. Ouw Productions launched on 2026-09-18 (progameguides). No public team credits.

**What a small battlegrounds build looks like:** MajesticDev's devlog "Making Abilities for my Battlegrounds Game" (YouTube `ZGfGIxwx1w4`, 484k views) shows one scripter crediting a different Discord volunteer for each move's animation, VFX and SFX. The animation, VFX and sound are separate jobs done by separate people.

**Gaps:** no public interview gives team headcount or pay for any of these games. To get the real numbers, ask people in their Discords, or look up the credited artists' portfolios.

## VFX techniques and phone budgets

### The toolkit the genre uses
- **ParticleEmitter slashes and bursts.** Emit once (`Emit(n)`) with Lifetime 0.2–0.3 s, Speed about 0.01 so it faces correctly, LightInfluence 0, several layered textures, and ZOffset steps for stacking (Twist VFX "How to Make Slash VFX", YouTube `zlKdwujvP2A`, 288k views).
- **Flipbooks.** `FlipbookLayout` can be 2x2 (4 frames), 4x4 (16), 8x8 (64) or Custom. Frame rate tops out at 30 fps. The example texture is 1024x1024. "Clients automatically deactivate flipbooks when they are low on memory", which is likely on older phones (Roblox docs, Particle emitters, read 2026-11-25).
- **Beams.** Used for streaks, lasers and auras. They "keep their segment count at all quality levels", so they don't get cheaper on low settings (Roblox docs, Design for performance). One DevForum stress test found a beam costs about the same as a part (anecdotal).
- **Mesh VFX.** Rings, crescents and tornadoes are made in Blender and imported as MeshParts. They are animated either with a `Texture` child whose `OffsetStudsU/V` is tweened (scrolling) or by swapping meshes or textures per frame ("mesh flipbook"). Mesh flipbooks are not a native feature; you need a module or plugin (DevForum "What are mesh flipbooks", "Open-Source Mesh Flipbook Pack"; ghxstying tutorial, YouTube `ziwM2R2njeA`). A DevForum caveat: `Texture` objects use Roblox's face UVs, not the mesh's own UVs, so plan the UV layout for that.
- **Screen effects and impact frames.** Stack ColorCorrection to invert colours, put a Highlight on the characters that should stay visible, then add camera shake. These are scripted events, not real-time post-processing (DevForum "Advanced impact frames", the Impactframe Module). Highlight limits: "Studio only displays 255 simultaneous Highlight instances". The first Highlight costs "up to about 1 ms on mobile", and on mobile the cost grows with how much of the screen it covers (Roblox docs, Highlighting).
- **Plugins (claims from their own posts):**
  - **VFX Forge** v3: mesh particles with curves, mesh flipbooks, lightning, beams and trails with flipbooks, and a runtime module `zilibobi/forge-vfx`. $24.99 one-time, plus an optional $7.99/mo add-on that adds MCP agent access (DevForum, first posted 2025-08-08).
  - **Sine VFX**: mesh particles, mesh flipbooks, a 14k-asset library, $7 (DevForum, 2026-08-11).
  - **Arc**: a free keyframe timeline for particles, beams, meshes, ColorCorrection, impact frames and camera shake, synced with Moon Animator (DevForum, 2026-09-29).
  - Others named in tutorials: VFX Suite, Sonido Visuals and "VFX Studio".

### New in 2026
- **UI Particles (`ParticleEmitter2D`)** are in Studio beta. They are spritesheet particles on GuiObjects, but you can't publish them in a live game yet (Weekly Recap, Nov 16–20, 2026).
- **Animation Graphs** with State Machine and Luau Expression nodes are now fully released (same recap). They are useful for combo state machines.
- **Prompt to Animation and Motion Rebuilder** are in beta (2026-11-05); see the Solo plus AI path section.
- The Studio MCP gained `screen_capture` and `save_place` (same recap), which helps when an agent needs to check VFX by eye.
- I found no official 2026 changes to 3D particles or beams.

### Phone budgets (official first)
- **Particles:** "up to 400 particles per second (100 per second on mobile)" per emitter. Lifetime is capped at 20 s. Overdraw from overlapping transparent particles and large particle sizes costs GPU (docs, Particle emitters).
- **Textures:** memory depends on pixel count, so 1024² uses 4x the memory of 512². Most images should be 512² or smaller, and small ones 256² or smaller (docs, Improve performance). 8x8 flipbooks at 1024² are the expensive case.
- **Scene:** the example target is "below 1,000 draw calls and 1,000,000 triangles" on one baseline device. Particles don't batch and add draw calls. Shadows switch off below quality level 4 (docs, Design for performance and Improve performance).
- **Don't** script effects off `SavedQualityLevel`, because it fights the engine's automatic scaling (docs, Design for performance). Note that a DevForum thread (2024) recommends doing exactly that. Follow the docs.
- **Low graphics reality:** one VFX artist reports that high-rate effects are "basically not usable" at quality 1 and fine from 3 up (DevForum, 2024-01-23, anecdotal). Build effects from a few large, bold sprites, not many small ones.

## Commission prices table

R$ amounts are what was posted. As a rough guide, DevEx pays out about $0.0038 per R$ (Bloxg, Oct 2026), so 1,000 R$ is about $3.80 to the artist.

| Role | Price range | Source | Date |
|---|---|---|---|
| Animator, single animation (hobby) | 300–1,000 R$, cutscenes "5000+" | DevForum t/4071933 (replies N3s0, RocketSlither) | 2025-11-15 |
| Animator, single animation (professional) | $50–100+ per animation | Same thread, ColorfulAlchemy | 2026-05-04 |
| Animator, single animation (marketplace) | $15–75; set $75–400; full character pipeline $400–1,500 | Bloxg rate guide (vendor) | Oct 2026 |
| Animator, single animation (Fiverr floor) | from about $10–20 | Fiverr gig pages (seller-set) | seen 2026-11-25 |
| Animator, R6 combat, hourly | $35/hr or 10k R$/hr | DevForum t/1398374 (Combat Warriors) | 2021-08-07 |
| VFX, single effect (hobby) | 200 R$ per effect; "250+ per vfx minimum" | DevForum Throw a Potion hiring; a VFX for-hire post | Mar 2026; date unclear |
| VFX, single effect / pack / polish | $10–75 / $75–400 / $400–2,000 | Bloxg (vendor) | Oct 2026 |
| VFX, whole small game | $50–200 total | DevForum t/4813741 (Hungry Fish) | 2026-08-16 |
| VFX, pro anime moveset | 250k–350k R$ per moveset ($875–1,225) | DevForum t/1473290 (JoJo RPG "Project Star") | 2021-09-19 |
| Rigger, existing character to R15 | 30 GBP per rig | DevForum t/4804153 | 2026-08-11 |
| 3D modeller, character | $75–400 per character (not stated whether rigging is included) | Bloxg (vendor) | Oct 2026 |
| 3D modeller, anime character (Fiverr) | "up to $50" listings | Fiverr gig pages (seller-set, low end) | seen 2026-11-25 |

**Where to hire:**
- **DevForum "Find and Hire Talent"** is the most active venue with visible prices.
- **Talent Hub** exists but is quiet. Recent threads are about filters and verification, and a profile has been "stuck in moderation" (DevForum tag page, 2025–2026).
- **Twitter/X portfolios and VFX Discords** (e.g. the "Ro VFX" Discord mentioned in the ghxstying video).
- **Fiverr** is the cheap tail.
- **Artists credited on the top games** (e.g. TSB's animator and VFX names above) are the high end. Their rates aren't public.

**Red flags** (Bloxg Oct 2026 plus DevForum norms):
- Paying 100% upfront to a stranger. Use 50/50 or milestones, with escrow where you can.
- A portfolio that's only screenshots. Ask for a test place or a screen-share.
- Only being handed an animation ID. Get the rbxm, KeyframeSequence or .blend file and upload it under your own group, otherwise it may not play in your game.
- Unpaid "test tasks" and scope creep.
- Very cheap "full games" or packs. They may be stolen or leaked (see the Throw Food V2 leak in memory).
- Free-model VFX packs carrying hidden scripts. Scan them before use.
- Discounted third-party Robux, which breaks the Roblox Terms of Use.
- A price that seems too good, like 50 R$ per animation. DevForum replies call that "super super low" (2025-11-15).

## Solo plus AI path (what works, what doesn't)

**Roblox Prompt to Animation** (Studio beta, 2026-11-05, DevForum t/4977709)
- Text goes in and a clip comes out. It is **R15 only**: R6 is "planned for a later date", and custom or non-humanoid rigs aren't supported.
- Clips are 10 s or less. Generation takes about 20–30 s each, with up to 4 per minute, free during the beta.
- Roblox's own limits note says "some swimming and sport moves, such as golf swings" are hard for it. Known bugs include backwards knees and elbows and stretching on skinned characters.
- Motion Rebuilder converts R6 clips to R15.
- It's also reachable through the Studio MCP `generate_animation`, which is already installed here.
- Hands-on evidence: a vendor's launch-day test found walks only looped when the prompt included "loop", the hands over-rotated, and parts clipped through each other. Combat wasn't tested (nocapmocap.com blog, 2026-11-06, vendor).
- **Verdict:** good for idles, walks, emotes and NPC filler. It is not proven for anime combat, and it can't be used in an R6 game yet.

**Video mocap (Rokoko Vision, Move.ai, DeepMotion, Roblox Live Animation Creator, FreeMoCap)**
- With one camera, accuracy is "inconsistent" and occlusion breaks it (Rokoko's own explainer). For combat, "timing and readability matter more than realism, so motion is often reshaped" (industry article).
- DevForum users say AI mocap needs a manual pass on top, and the Roblox and DeepMotion paths are R15 only (DevForum Live Animation Creator thread and DeepMotion tutorial).
- I found no independent test of these tools on fast martial arts.

**Retargeting existing mocap or keyframe packs with an AI agent** (the path that actually worked)
- YorusDevs (YouTube `X8L-mP92zcA`, 118k views) got real sword combat into Roblox with an AI agent. He took Unreal/Fab animation packs, exported the bones with Python, and retargeted the 71 bones down to the 15 R15 parts, using IK to keep the hands on the hilt. He then ran a blade-vs-body clipping check every frame, which cut clipping from 1,700 frames to 67.
- He also ran multi-camera FreeMoCap through the same pipeline. His own warnings: straight-arm twist is lost, there's no prop, and a "six frames a second" source is too slow for fast moves.
- Quote: "I can't animate and AI can't either, not yet."

**Blender MCP**
- It can script the retargeting, the cleanup and the export (Daniel has Blender MCP and the blender-animation and character-rigging skills).
- It does not supply the anime timing: the holds, smears and anticipation that make a move hit. That still comes from a human animator or a hand-keyed reference.

**Bottom line**
- AI is good for locomotion, filler, NPCs and retargeting bought mocap.
- Signature moves, ultimates and awakenings still need a human animator.
- For VFX, AI can write the emit and timing scripts and drive VFX Forge through its MCP add-on (vendor claim). The look still comes from textures and artists.

## Licensing notes

- **What a license is:** the rights holder sets the "license scope" (which parts of the IP you can reference), the content standards, and a revenue share of 0–95% (Roblox docs, License Manager).
  - Full game licenses can require a minimum of 1,000 or 25,000 average DAU.
  - Since 2026-09-12 there is also an **In-Game Sales License**, where the share applies only to the licensed passes and products. Approval is "No", not guaranteed (DevForum t/4868288, 2026-09-12, updated 2026-09-14).
- **Official assets, likeness, voice, music:** **not supplied today.** Roblox is "working on" letting rights holders share access-controlled "images, models, meshes, and music". It isn't live (same post). The docs never mention voice or likeness; whatever the scope says is the rule.
- **Hard evidence:** Azure Latch and Blue Lock: Rivals both carry the notice: "permitted under Roblox License Manager and has not been subject to official supervision or endorsement by the authors of IP or Kodansha... no official connection to the original manga series... or any officially licensed content thereof." So licensed Kodansha games ship with fan-made art, models and VFX, and not the anime's voice actors or soundtrack.
- **Kodansha:**
  - Blue Lock and *That Time I Got Reincarnated as a Slime* were announced at RDC 2025 (Roblox docs, Use Iconic IP).
  - FAIRY TAIL, Knights of Sidonia and Ghost Encyclopedia were added on 2026-09-12.
  - TenSura and FAIRY TAIL were both in the public catalog on 2026-11-23 (memory `roblox-license-catalog`).
  - Exact scope, share and DAU minimum per IP are behind "View details" and need Daniel's login. **Still unread.** A DAU minimum could rule out a brand-new game. Check that first.
- **Practical effect:** budget for every character model, animation and effect yourself, and stay inside the scope wording. For example, it may allow character names but not voice lines or OST.

## Recommended pipeline for Daniel

1. **Read the TenSura and FAIRY TAIL license terms first** (scope, share, DAU minimum, content standards). Everything below depends on whether a new game is even eligible.
2. **Rig choice:** player avatars, with R6 forced to match the genre leaders. Note the trade-off: Prompt to Animation is R15 only today. If you want the AI tools to help, choose plain R15, which STAND OUT and Project Slayers 2 prove can work. Pick one before commissioning anything, because animations don't transfer cleanly between the two.
3. **Custom models only where the IP demands it:** for example TenSura forms, a FAIRY TAIL Stand-style summon, or boss NPCs. Commission a modeller and rigger per character, budgeting about $75–400 per character model on top of rigging (vendor and DevForum figures above). Get the .blend and the rig.
4. **Commission the signature content.** Example starter budget, estimated from the table above (not quotes):
   - 3 characters x 4 moves: 12 combat animations x $50–100 = **$600–1,200**.
   - 12 VFX moves x $40–100 for mid-tier work (between the hobby and vendor ranges) = **$480–1,200**.
   - One "ultimate" cutscene animation, priced separately ("5000+ R$" hobby, more for pros).
5. **Do the rest solo with AI:**
   - Locomotion, idles and emotes from Prompt to Animation (if R15) or retargeted packs, scripted through Blender MCP.
   - Hit-sparks, dashes and auras from VFX Forge or Sine and a few bought packs. Scan them.
   - Write the effect, emit and timing code with Claude, and sync it with Arc or Moon Animator.
6. **Phone gate before calling any move done:**
   - Each emitter stays at or under 100 particles/s on mobile.
   - Flipbooks at 512² where possible.
   - One Highlight for impact frames, removed after the hit.
   - No layered transparent sheets filling the screen.
   - Test at graphics quality 1 and 3 in Device Simulator. Don't script quality tiers yourself.
7. **Payment hygiene:** 50/50 or per milestone, a test place for each delivery, files uploaded under your group, and Daniel's own account and group keep ownership.

## Sources (read 2026-11-25 unless noted)
- Roblox games API: `games.roblox.com/v1/games?universeIds=8172250815,3508322461,3808081382,7660436108,6325068386,6945584306,5595353122` (rig types, visits, descriptions)
- https://devforum.roblox.com/t/licensing-platform-update-in-game-sales-license-and-3-new-kodansha-ips/4868288
- https://create.roblox.com/docs/ip-licensing/license-manager ; https://create.roblox.com/docs/ip-licensing
- https://devforum.roblox.com/t/studio-beta-generate-r15-animations-from-a-prompt-plus-optional-r6-motion-rebuilder/4977709
- https://www.nocapmocap.com/blog/roblox-prompt-to-animation-vs-nocapmocap (vendor)
- https://create.roblox.com/docs/effects/particle-emitters ; https://create.roblox.com/docs/performance-optimization/improve ; https://create.roblox.com/docs/performance-optimization/design ; https://create.roblox.com/docs/effects/highlighting
- https://devforum.roblox.com/t/weekly-recap-november-16%E2%80%9320-2026/4998199
- https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553 ; https://devforum.roblox.com/t/plugin-sine-vfx-a-vfx-plugin-for-roblox-studio-and-library-with-14k-assets/4803771 ; https://devforum.roblox.com/t/arc-a-vfx-animation-plugin/4903133
- https://devforum.roblox.com/t/scrollable-textures-for-meshparts/2820890 ; https://devforum.roblox.com/t/what-are-mesh-flipbooks/2656999 ; https://devforum.roblox.com/t/advanced-impact-frames/2468478 ; https://devforum.roblox.com/t/how-to-optimize-vfx-and-retain-quality-at-low-graphics/2804870
- https://devforum.roblox.com/t/am-i-offering-a-good-price-for-animators-per-animation/4071933 ; https://devforum.roblox.com/t/hungry-fish-looking-for-vfx-artist/4813741 ; https://devforum.roblox.com/t/closed-character-rigger-blender/4804153 ; https://devforum.roblox.com/t/closed-hiring-developers-builders-and-visual-effects/1473290 ; https://devforum.roblox.com/t/35hr-or-r10khr-looking-for-r6-animator-for-combat-warriors/1398374 ; https://devforum.roblox.com/t/hiring-roblox-vfx-artist-%E2%80%93-throw-a-potion/4490983
- https://bloxg.com/blog/how-much-to-pay-a-roblox-developer (vendor, Oct 2026)
- https://www.rokoko.com/insights/the-future-of-motion-capture (vendor) ; https://devforum.roblox.com/t/animate-from-a-recording-with-deepmotion-ai-tutorial/1692852 ; https://devforum.roblox.com/t/live-animation-creator-beta/1908284
- YouTube transcripts: `X8L-mP92zcA` (YorusDevs, AI retarget), `ZGfGIxwx1w4` (MajesticDev devlog), `hj28mAgPDDI` (Fumblit, TSB/JJS devs at RDC), `zlKdwujvP2A` (Twist VFX slash), `ziwM2R2njeA` (ghxstying mesh flipbook)
- Fan sources (low trust): dogslamloop.com, manoftomorrow.com.br, bo3.gg, progameguides.com, grokipedia.com

## Correction from Daniel (2026-11-25): two different kinds of anime game
The "top games use R6 player avatars" finding only holds for one kind:
- **Player IS the anime fighter:** Blue Lock: Rivals (football with Blue Lock abilities), TSB (One Punch Man-style fighting), Jujutsu Shenanigans (JJK-style), STAND OUT (JoJo). The avatar uses the show's abilities, so the cost is **movesets** (animation, VFX, impact frames, sound), not character models. This lane is dominated by TSB and JJS, so you'd need a new arena (as Blue Lock did with football).
- **Player COLLECTS anime characters:** Anime Crusaders X (TD units), Jujutsu Farm, Blue Lock Farm, Anime Card Clash. The cost is **many character models** (or 2D card art), each animated with VFX, plus rarity and odds systems. This is where a 3D-rig budget goes. TD is saturated per Daniel.
- **The licensed survivors are hybrids:** TenSura (you are Rimuru: a moveset plus a new body per eaten form; you also collect named monsters) and FAIRY TAIL (you cast the magic; you recruit members for jobs).
Name which kind a pitch is first, then cost it.
