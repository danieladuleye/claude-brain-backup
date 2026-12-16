---
tags: [deep-dive, master-plan, self-improvement, verifiers]
status: plan
date: 2026-12-15
---
# Deep dive master plan: how Claude becomes a veteran in every craft

These are the combined findings from 8 parallel research reports (`00`–`07` in this folder, about 31k words, with a URL for every claim). The web-search budget was shared and ran out partway, so items marked [unverified] in each report still need checking.

## The one finding all 8 reports agree on
**I don't get better by looking at my own work.** Every study says the same thing:
- AI judges agree with humans less than humans agree with each other:
  - 3D: 0.66 vs 0.79 (BlenderGym)
  - 2D art: 0.70–0.86
  - subtle UI A/B comparisons: about 50%, which is chance
  - image pairs: GPT-4V about 78%
- Models favour their own outputs. Anthropic found self-graders "reliably skew positive".
- Coding agents look at their renders and don't fix what they see (VibePrevisBench, animation).

What works everywhere:
1. a **numeric scorer the builder doesn't control**;
2. a **fresh-context critic that lists differences**, compares two versions in both orders, and gives one judgement per dimension;
3. **keep the best attempt and roll back on a score drop** (EASEL, ParticleGen, CAD-Recode best-of-10);
4. lessons are kept only if they raise the score on held-out tests (EvoSkill, AWM, DGM, GEPA).

Proof it works:
- VIGA +35% on BlenderGym.
- Error feedback raised the share of 3D scripts that run from 0.70 to 0.97.
- GameDevBench rose from 41% to 52% with visual feedback.
- ParticleGen got its gains from a checklist judge, not from CLIP.

## Best metrics per craft (from the reports)
| Craft | Numbers first | Learned scorer | Judge (last) |
|---|---|---|---|
| 3D modelling | silhouette IoU over 8 fixed views, normal-angle error, Chamfer distance and F-score vs a target, floating-part and texel-density checks | DINOv3 (0.972 vs human rankings), SigLIP-2 (0.964), DreamSim | critic lists differences per view |
| Animation | foot slide, ground penetration, jitter, loop seam, arc traces, NPSS; plan a timing chart first | MotionCritic (52.5k human preferences, humanoid via SMPL), TMR | yes/no checklist on 1 fps contact sheets |
| 2D art/GFX | value groups, palette and gamut, silhouette, pixel-art lint, Roblox thumbnail spec | DreamSim (96.2% human agreement), Aesthetic v2.5, HPSv3, ImageReward (rank versions only, never as a pass mark) | pairwise A/B judgement by two AI models at display size |
| VFX | transparent cell borders, brightness curve (peak in the first 25% of frames, last frame under 5% of peak), reads at 64 px, overdraw, loop seam, colour count | — | yes/no checklist on a 6–12 frame sheet; render → critique → patch, at most 4 rounds |
| UI/UX | contrast 4.5:1 for text and 3:1 for button edges and icons, tap targets ≥ 24/44 px, 4/8 px grid, AIM clutter metrics, reserved zones | UIClip | UICrit-style critique with retrieved examples and boxed issues |
| Audio | LUFS and true peak, clipping, leading silence, attack, spectrum, tail, loop seam | Audiobox Aesthetics, CLAP, PAM, FAD | an audio-captioning model (Qwen3-Omni Captioner) describes the clip blind; accept only when 2 of 3 agree |
| Scripting/building | selene, luau-lsp analyze, StyLua, Lune or Jest-Lua tests, a check on the edited scene **and** a check in play | — | never accept "the error went away"; inspect the place before editing (+10–13 points in OpenGameEval) |

## Build order (my recommendation, needs Daniel's go)
1. **`render_score.py` (3D)**: 8 fixed views, silhouette/normal/shaded passes, IoU, normal error, DreamSim/DINO, and an XOR diff image showing where it's wrong. This fixes the M8 and coat failures directly.
2. **A Stop hook**: block "done", "matches" and "1:1" claims unless a fresh score file exists. Step lists in JSON with `passes`, and only a score file can flip it.
3. **A bank of Daniel's verdicts plus judge calibration**: 40–60 pairs per craft; target ≥ 0.85 on rejecting bad work and κ ≥ 0.6.
4. **`vfxscore.py` plus a numpy layer generator** (core, glow, streak, smoke, ring, spark, slash), with deliberately broken test sheets it must fail.
5. **An animation metric scorer** (Blender headless JSON plus a Luau checker) and timing charts before keying.
6. **`audio_qa.py`**, and a Roblox Audio API section for the `audio-design` skill.
7. **A `ui-verify` Luau gate**, a device screenshot matrix, and a StyleSheet token template in `roblox-ui-styles`.
8. **`art-judge`** (value, palette, silhouette and pixel lint, plus DreamSim) with keep-best and rollback.
9. **A fixed benchmark per craft** (20 3D assets, 12 animation briefs, a 30-task OpenGameEval subset), re-run after every skill change and logged in the vault.
10. **Lessons gate:** skill-creator evals on the top 8 craft skills, GEPA on the best-measured skill, and a SkillSpector scan on any skill I write.

## Tutorial following (the "can't follow a tutorial" fix)
- Turn tutorial screenshots and transcripts into **structured steps with checks**: Resource2Skill raised success from 29.5% to 44.1%, and dropping the frames costs about 9 points. BlenderLore applies the same idea at scale.
- Each step's check: exact vertex and modifier counts where the tutor shows them, plus a render from **the tutor's camera** scored against their frame.
- Using videos as in-context text alone adds only about 3 points (Watch & Learn).

## Licence notes
- **Safe to use:** TRELLIS.2 (MIT), MoMask, MotionGPT, UniRig (MIT), ToonCrafter (Apache-2.0), ACE-Step, YuE (Apache-2.0), MMAudio code (MIT), CMU mocap, Mixamo in-game, Kenney CC0, Freesound CC0 filter.
- **Not for shipping:** SMPL-based outputs need a Meshcapade licence; LAFAN1 and Bandai mocap are non-commercial; MusicGen and AudioGen are non-commercial; TangoFlux is research-only; RMBG-2.0 is non-commercial; Hunyuan has custom terms.
- GPU: TRELLIS.2 needs 24 GB, Hunyuan3D 29 GB, HY-Motion 26 GB. Check the local GPU before planning on them.

## Skills found but not installed (scan first)
- KanzeroG/roblox-vfx-animation (MIT)
- EL4CTEO/blender-skills (6.4k stars; our blender-* set already matches it)
- four community Blender animation skills
- obra/superpowers `writing-skills`
- GEPA's Claude Code skill
