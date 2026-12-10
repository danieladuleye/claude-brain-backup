---
tags: [roblox, game-design, monetization, retention, pitching]
reviewed: 2026-11-15
source: Daniel's shared pack (Downloads "How great games find success KPI insights compilation.pdf", RobloxThumbPrompt2.txt, community notes, Roblox discovery signal tables). The PDF is an AI-assisted compilation of third-party talks and papers, so treat it as summaries, not primary sources.
---

# Design fundamentals pack (Daniel, 2026-11-15)

Sponsoring rules from this pack were already in [[Launch and Sponsor Checklist]] (perigrade / @k2_nz). They're not repeated here.

## How every pitch is written from now on
Use the **Game Design Concept and Pitch Template**:
- **High-level concept:** working title (communicates gameplay and style), concept statement (one tweet), genre, target audience, **unique selling points (critically important)**.
- **Product design:** player experience and point of view, visual and audio style, world fiction, monetization, platform and scope.
- **Systems:** core loops, objectives and progression, game systems, interactivity.

Assess each pitch against Roblox's current ranking signals, keeping the two supplied screenshot versions distinct. Rechecked November 15 against [Discovery](https://create.roblox.com/docs/discovery) and [Discovery FAQ](https://create.roblox.com/docs/discovery-faq): **play-through rate (PTR), first-play bounce, play days per user, playtime per user, intentional co-play days, qualified play sessions, spend days and Robux per user**. The older screenshot uses qualified/deep play-through terminology; do not silently equate it with current PTR.

Use signal-specific windows: PTR is listed with no time segment; bounce has under-60-second and 61-180-second bands; the longer-term measures use D1, D2-7 and D8-28. The playtime signal is capped at 60 minutes per user/game/day. Home ranking signals concern organically Home-acquired users. A pitch can state a mechanism, risk and measurement plan for each signal; it cannot supply a measured KPI or a guaranteed algorithm outcome. See [[Roblox Experience Teardown and Iteration Method]].

## Beating the grind (Adam Millard)
Grind is a state of mind: playing for future fun while the present isn't fun. The three fixes:
1. **Juice:** tactile audio-visual feedback.
2. **Challenge:** a skill ceiling, so it's never fully solved.
3. **Division:** small chunks, each with an immediate measurable reward.

Stardew Valley does all three at once.

## Retention layers
- **Moment to moment:** the core action must be fun by itself, or nothing above it works. This drives session length.
- **Hour to hour:** meta goals, the "one more round" pull. This drives D1.
- **Day to month:** mastery, collection, social identity. This drives D30.
- **D0-7:** understandable, novel hook, stable.
- **D7-30:** progression, mastery, return triggers.
- **D30-90:** social comparison, live ops.
- **D90+:** community.

## First session (FTUE)
- Reach the "Aha" moment fast.
- Disclose features progressively.
- Fill the empty state with bots or NPCs.
- Every effort gets an immediate micro-reward.
- No death in onboarding.
- Front-load your best content.
- Give a small fake upgrade early so the player feels powerful.
- Tease locked things.

Tutorials should teach through play and the environment, not popups. Level pacing follows Kishotenketsu: introduce safely, develop, twist, then a victory lap.

## Economy and monetization
- Sources and sinks; soft, hard and energy currencies; prices scale with earning power.
- Hoarding means you need a new sink. Churn at a choke point means more soft income.
- **Placement (@elev / @RealElevateds):** monetization should help players progress faster, meet needs, and solve unpleasant non-core objectives. It can give an edge, but **the game MUST be fun without spending**. Put offers at the points of interest where players are already looking or physically are.
- Ethics: the Artifact vs Hades contrast. Long-term value beats a short-term spike. No pay-to-skip frustration you created on purpose.

## Updates and game page
- **Each update targets one stat** and is monitored afterwards (for example, playtime rewards to lift session time). Listen to the community; an update they don't enjoy is useless.
- Game page: the thumbnail must explain the game without the name or description. Keep the name simple and the description simple.

## Thumbnails
The prompt file `Downloads\RobloxThumbPrompt2.txt` is Daniel's image-generation brief:
- Strictly Roblox avatars, never LEGO. 1024x576. No text unless asked.
- The main subject fills 40-60% of the frame, with a single focal point.
- Genre palettes and the edit-mode "95% rule".

Use it when making thumbnails ([[Roblox Thumbnail Art Direction Playbook]]).

## Discovery extras (from the pack, unverified)
- **Roblox Moments:** player clips in the discovery feed with a teleport button. Design clip-able peak moments.
- **Today's Picks curation** rewards polish, retention, originality and mobile quality.
- **Emitter2D** converts 3D particles into UI particles for juice.

## Not watched
Videos linked in the same message: "5 Principles of Game Design" (Field of View, youtu.be/pF2LGYVRCwI) and "Basic Principles of Game Design" (Brackeys, youtu.be/G8AT01tuyrk). Only the titles were confirmed via oEmbed; no transcript was read.

## Application guardrails from the full source pack

- Use the complete original pitch image, not only a short title-and-loop summary. Its 14 fields are: working title; concept statement; genre; target audience; unique selling points; player experience/POV; visual/audio style; world fiction; monetization; platform/technology/scope; core loops; objectives/progression; systems; interactivity. Include the literal moment-to-moment player actions, emotions and feedback, plus where purchases meet an existing need.
- Distinguish immediate enjoyment, a session goal and tomorrow's return engine. A satisfying transformation or an unfinished checklist alone does not establish the third layer. For the current idea hunt, pair this with the constraints and rejected concepts in [[2026-11-15 - CODEX HANDOFF - Idea Hunt, Rules and Findings]].
- Apply all three anti-grind levers: feedback, a skill/decision ceiling and short meaningful completions. More tools or longer procedures are not automatically better gameplay.
- Compare competitors doing the same player job, not only games with matching nouns. Explain a meaningful advantage; a different theme or an empty search result is not validation. Present 2-3 researched survivors only after rejecting weak candidates internally.
- Elev's placement advice connects the offer to an actual need and where the player encounters it. Keep the free core enjoyable; do not create unpleasant core work simply to sell its removal. A catalog of potential passes is not proof of demand, repeat spending or revenue.
- Treat the PDF as an AI-assisted secondary compilation, as its disclaimer states. Its psychology, market case studies, numerical claims and tool/performance assertions need owning-source checks before being presented as facts. Kenz's sponsor budgets, visit counts and CPP targets are dated community guidance, not universal statistical thresholds or platform guarantees. Existing sponsor guidance remains in [[Launch and Sponsor Checklist]]; do not duplicate it.
