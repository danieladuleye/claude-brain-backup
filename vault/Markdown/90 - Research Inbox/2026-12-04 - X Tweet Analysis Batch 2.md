---
tags: [research, twitter, tools, vfx, particles, ai-debate]
status: reviewed
date: 2026-12-04
---

# X Tweet Analysis Batch 2 — 2026-12-04

## 1. RoDesigner AI — 27 Claude Code Skills for Roblox
**@rodesignerai** (82 followers) · [link](https://x.com/rodesignerai/status/2128675807493304504)

**Numbers:** 6.5k views, 121 likes, 207 bookmarks, 0 replies. **80x reach** = algorithm pushed hard. **1.71 bookmark/like** = massive resource-save ratio, one of the highest we've seen. Zero replies means nobody's debating it — they're just saving.

**What it is:** 27 free MIT-licensed skills that turn Claude Code into a full Roblox studio team. Organized into 6 departments:
- **Game designer (5):** game-pipeline, project-intake, market-research, dev-workflow, design-and-launch
- **Programmer (5):** engine-2026, data-saves, combat-tools, match-flow, bots-npcs
- **UI designer (5):** ui-mobile, ui-layout, ui-typography, ui-genre-studs, ui-genre-scifi
- **VFX + sound (4):** fun-effects, feel-audio-vfx, audio, cinematics
- **3D artist (4):** character-design, character-motion, blender-export, store-art-pack
- **Launch + live ops (4):** launch-benchmarks, release-automation, pitfalls, studio-ai-tools

Install: `/plugin marketplace add RoDesignerAI/roblox-skills` then `/plugin install roblox-skills@roblox-skills`. Or just clone the repo.

**Verdict:** Real resource. We already cloned all 27 to `D:\Assets\06 Libraries\roblox-skills\`. Need SkillSpector scan before trusting any of them. The org chart infographic is clean marketing — solo dev positioning themselves as a tools brand. Worth watching this account.

**What to steal:** Compare their skills against ours. Their ui-genre-studs and ui-genre-scifi are genre-specific UI recipes we don't have. Their launch-benchmarks and pitfalls could save launch mistakes. engine-2026 might have current API patterns.

---

## 2. Roblox Creators — New ParticleEmitter Effects (Studio Beta)
**@RobloxCreators** (692k followers) · [link](https://x.com/RobloxCreators/status/2128980350504247393)

**Numbers:** 26k views, 1039 likes, 382 bookmarks, 17 replies. 0.04x reach (expected for a massive account). 0.37 bookmark/like = solid resource-save.

**What it is:** Three new ParticleEmitter properties now in Studio beta:
- **Warp** — heat-distortion effect. The video shows fire with convincing air shimmer.
- **Detail** — secondary texture layer. Portals in the video show a swirling inner texture over the base glow, adding depth without extra emitters.
- **Alpha Erosion** — dissolve/burn edges. Smoke in the video dissolves naturally instead of fading uniformly.
- **ParticleEmitter2D** — particles in UI space. Huge for menus, reward screens, card reveals.

**Video breakdown (10s):** Grid of 9 particle effects on a transparent checker background. Top row: pink swirl (Warp), fire jet (Detail), orange star burst (Alpha Erosion). Middle row: purple vortex, green splat, cyan portal. Bottom row: variations. All loop seamlessly. The effects are noticeably richer than current ParticleEmitter — the Warp distortion on fire is the standout.

**Replies:** Mostly hype. Key ones:
- @ronoxino_ self-promoting their DBZ VFX (see tweet 3)
- @shadowaguy worrying about GPU cost — valid concern for mobile
- @nyxfml requesting particle collisions next
- @Dampv2 noting portals were hard before, now easy

**DevForum link:** https://devforum.roblox.com/t/studio-beta-particleemitter-secondary-detail-texture-warp-and-alpha-erosion-effects/5016333

**What to steal:** Turn on the beta NOW. Warp for fire/explosions, Alpha Erosion for smoke/dissolves, ParticleEmitter2D for card-pack opening sparkles and UI juice. Test GPU cost on mobile before shipping.

---

## 3. ronoxino_ — "Day 6 of Learning VFX" (Dragon Ball Z)
**@ronoxino_** (22 followers) · [link](https://x.com/ronoxino_/status/2128190271162921321)

**Numbers:** 6.7k views, 91 likes, 35 bookmarks, 6 replies. **303x reach** = massive breakout from 22 followers. 0.38 bookmark/like = resource-save level.

**What it is:** 35-second Roblox VFX showcase. A blocky yellow character performs a DBZ-style power-up sequence.

**Video breakdown (2 contact sheets, 18 frames):**
- **0-4s:** Character stands on flat grey ground. White orbs gather around them. Ground cracks with blue energy lines radiating outward (decals or beams on the baseplate).
- **4-8s:** Camera zooms in. Rocks/debris lift off the ground (unanchored parts with BodyForce). Blue energy intensifies. Ground cracking expands.
- **8-12s:** Full power-up burst — massive white sphere fills most of the screen. Character silhouette visible in center. Classic DBZ energy ball.
- **12-16s:** Energy ball expands. Camera pulls to wide shot. Blue grid/structure visible in background (arena walls?). Dust/smoke particles.
- **16-22s:** Sustained energy sphere, cyan tint. Rocks and debris orbiting. The sphere has convincing inner turbulence.
- **22-28s:** Sphere grows even larger, particles and light rays emanating outward. Ground fully shattered into chunks.
- **28-34s:** Aftermath — dust settling, blue energy ring on the destroyed ground, character standing in crater. Classic DBZ "power revealed" pose.

**Production quality:** The ground-cracking effect is well done — radiating blue lines that spread over time. The energy sphere has good layering (inner glow + outer particles + light rays). The debris physics looks real (unanchored parts). Camera work is cinematic — starts close, pulls wide for the explosion, good timing.

**The AI debate (replies):**
- @Light09x: "sure this aint just forge my guy?" (5 likes)
- @setstack: "least obvious AI vfx" (4 likes, sarcastic)
- @MisterAru: "Nga used claude and think we wouldn't notice it" (1 like)
- ronoxino_ responds: "no idea what's forge sir i just started VFX last week. I do use AI of course but definitely not the way people who are crying non-stop in my comments are thinking"

**Verdict:** The VFX work is real Roblox Studio output — you can see actual ParticleEmitters, beams, and unanchored parts. The ground crack pattern and energy sphere layering are standard Roblox VFX techniques, not AI-generated video. "Forge" likely refers to an AI video tool. The poster admits using AI (probably Claude for scripting the VFX sequence) but the actual effects are running in-engine. The skepticism in replies is because the quality is suspiciously good for "day 6" — but with Claude writing the particle scripts, that timeline is plausible.

**What to steal:** The ground-crack radiating pattern — blue beam/decal lines spreading from a center point on impact. Good for Rodeo bull-stomp or any impact VFX. The layered energy sphere (inner glow + outer particles + debris) is a reusable recipe. The camera pull-to-wide on explosion is a standard anime technique worth having as a cutscene preset.

---

## Patterns Across Posts

1. **AI-assisted Roblox dev is becoming visible.** RoDesigner sells skills for it. ronoxino_ uses Claude for VFX scripting. The community is split — some embrace it, some call everything "AI slop." Being good at Claude-assisted dev is a competitive advantage RIGHT NOW.

2. **VFX is the current flex.** Two of three tweets are VFX. The new ParticleEmitter beta will make VFX even flashier. Games with good VFX juice will stand out more.

3. **The bookmark/like ratio across all three is high (0.37-1.71).** People are saving tools and techniques, not just reacting. The dev community is in learning mode.
