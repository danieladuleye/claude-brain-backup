---
tags: [plan, ai-army, skills, self-learning]
status: proposal
date: 2026-12-15
---
# Action plan: turn the research into a self-improving game-dev "army"

The research in notes 01–06 has one common thread. **Agents improve when every attempt is scored by something other than themselves, and only verified lessons become skills.** My failed follows (the M8 car and the GPO coat) skipped the independent score.

## 1. Build the verifier first (biggest win, all disciplines)
| Discipline | Hard numeric checks | Critic pass (a separate agent with a rubric and few-shot examples) |
|---|---|---|
| Modelling / clothing (tutorial follow) | Render from the tutorial camera (solve it from the dummy's known size), then silhouette IoU plus IoU for each colour region against his frame at the same timestamp. Plus asset-qa. | Rubric: proportions, piece count, detail density, faithfulness to construction method |
| Texturing / 2D / UI / GFX | Palette share and ΔE against the reference (`look.py`, `ui_colors.py`); outline thickness; text legibility at the target size | Style-guide principles, "AI slop" list, consistency across the set |
| VFX | Frame-sheet timing: alpha falloff on the last frame, loop seam difference, additive brightness | Readability at game camera distance, layering |
| Animation | Lowest point = 0 on every frame, foot sliding (mm), joint limits, loop seam | Weight, timing, overlap, species behaviour |
| Sound | LUFS and true peak (`loudnorm`), length, silence trim, spectral centroid vs the reference | Since Claude can't hear, the checks must be numeric |
| Scripting | Type checks, unit tests, Studio console clean, playtest-report | Architecture rules (roblox-sauce) |
| Building | Footprint, gaps, part counts, palette | Silhouette and interest from screenshots |

**Calibrate each critic on Daniel's past verdicts.** Every "this is trash" plus its screenshot becomes a few-shot example with a score breakdown. That is how the evaluator learns his taste.

## 2. Tutorial follow protocol v2 (from video-learning research and VIGA)
1. Turn the sheets into a **JSON step list**: time range, action, expected result frame, `passes: false`.
2. For each step: build, render from his camera, score, fix, and only then set `passes: true`. I may never edit the steps or thresholds.
3. Keep an evolving memory of plan, code diff and render history for each step, in the repo.
4. After the follow, run a Reflector + Curator pass. A lesson is added to a skill **only if** it improved a score.

## 3. Skill library upkeep (EvoSkill, Zep, SkillBrew)
- Run `skill-creator` evals on our top skills (blender-clothing, blender-hardsurface, roblox-vfx, roblox-ui-styles), each with 5–10 scored test prompts.
- Every month, prune, merge and re-test the skills.
- Try EvoSkill or GEPA on a skill once it has a scored test set. The text evolves; the model doesn't need to.

## 4. Borrow from outside Roblox (scan before installing)
- `gamedev-skills/awesome-gamedev-agent-skills`: the master-router pattern.
- `Donchitos/Claude-Code-Game-Studios`: studio roles and the playtest-report and QA flow.
- PixelLab-style skeleton-driven consistency for 2D. Video-to-flipbook for VFX.
- Rig with UniRig, then retarget HY-Motion motion onto R6/R15. Use TRELLIS.2 or Hunyuan3D for blockout references.

## 5. Order of work, when Daniel says go
1. Write `render_score.py`: camera solve plus silhouette and colour-region IoU. Calibrate it on the GPO coat frames.
2. Redo the GPO coat with protocol v2 and the scorer, until every step passes.
3. Turn the scorer and the protocol into a `tutorial-follow` skill, then go back to the M8.
4. Write critic rubrics for UI, VFX and building from Daniel's past corrections.

Nothing in sections 4–5 has been installed or started. It needs Daniel's go.
