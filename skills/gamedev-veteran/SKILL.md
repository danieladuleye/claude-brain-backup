---
name: gamedev-veteran
description: Veteran (30-year) working habits and numeric quality gates for every game-dev discipline - animation, drawing/painting, stylized texturing, VFX, modelling/clothing, UI/UX, thumbnails/icons, sound, game feel, level design, Roblox scripting architecture. Use when starting or reviewing any creative or technical game-dev task, to pick the pro workflow and the checks that prove the result before calling it done.
---

# Game-dev veteran

These are distilled from pro breakdowns (80.lv, Game Developer, GDC talks, Riot, Blender Studio, Roblox docs and DevForum). Full notes with sources are in `claude-brain-backup/research/pro_tips/01..06`. Daniel's own skills (`roblox-sauce`, the style skills) **win on style**. This skill is about **how to work and how to verify**.

## The seven habits (every discipline)
1. **Reference first:** footage, photos, top games in the niche. Never invent proportions or timing.
2. **Big to small:** blockout, grey-box, stepped keys, value thumbnails. Primary → secondary → tertiary. Nothing gets detail before the big read passes.
3. **Measure, don't eyeball.** Each discipline has numbers (below). I can't trust my own eye: score with a script or an independent critic.
4. **Test in context:** effects in the lit scene at game camera distance, UI at phone size, sound against the mix, levels with real movement metrics.
5. **Hierarchy and restraint:** rank what matters, make it loudest, quiet the rest. Cut noise.
6. **In game early, polish last.** Show a rough version fast.
7. **Reusable systems:** master materials, kits, presets, modules, palettes.

## Per-discipline workflow and gate
| Discipline | Pro workflow | Numeric gate before "done" |
|---|---|---|
| Animation | ref → stepped key poses → breakdowns (still stepped) → spline in 15–30 f chunks via flat tangents → polish arcs by nudging keys | lowest point = 0 every frame; foot slide < 5 mm in contact; loop seam ≈ 0; player-move anticipation ≤ 3–4 f; hit stop present; arc 2nd-difference spikes flagged |
| Drawing/painting | value thumbnails (2–5 values) → silhouette → limited palette → edges | greyscale check reads; focal point = max contrast; palette ≤ 5 hues |
| Stylized texture | bake AO/curvature/top-down gradient → grey value base → gradient map → stroke variation → hand paint edges | brightness falls top→bottom; warm-lit/cool-shadow hue shift; one flat colour per material ID; texel density ±25% |
| VFX | sketch → blockout in game → anticipation / climax / dissipation → ground it (decal, light, shake) | phase timings; last-frame alpha 0; flipbook power-of-two, minimum frames; overdraw proxy; screenshot in scene |
| Modelling/clothing | blockout from primitives → silhouette + internal breaks → secondary trims as own meshes → exaggerated thickness, few big folds | silhouette IoU vs reference from 3 views; colour-region IoU; `blender-asset-qa` pass; tris ≤ budget |
| UI/UX | hierarchy list → safe areas → top items first → one style system → juice | tap ≥ 44 pt; one radius/stroke/padding family (measured); phone-res screenshot critic |
| Icon/thumbnail | one subject, one action, light-separated, short caps hook | reads at 150 px; several variants for Roblox personalization (+8.5% avg qPTR) |
| Sound | decide feel → layer transient/body/tail(/sub) → trim leading silence → variants | leading silence < 5 ms; LUFS per category (UI ≈ −20, SFX ≈ −16..−14); true peak ≤ −1 dBTP; 3–5 variants + ±5% pitch |
| Game feel | instant response, wind-up/strike/recovery, easing, pops. Tiers: small (trauma 0.1–0.2, no stop), medium (0.3–0.5, stop 0.04–0.06 s, 6–12 particles), large (0.7–1.0, stop 0.10–0.15 s, 20–40 particles, zoom). Shake = max × trauma², decaying, limited by distance | input→visible response ≤ 1 frame; repeat during the effect and change scenes, and state restores; reduce-shake option still readable |
| Level design | metrics → sketch → grey blockout with landmarks + critical path → pinch/reveal, leading lines, framing → playtest | path times from speed (16 studs/s); spawn → first goal ≤ 5 s; next gate visible |
| Roblox scripting | server authority, validated remotes, ProfileStore single data path, modules + bootstraps, engine systems first | every remote validated (type/range/rate/owner); no server code in ReplicatedStorage; best-practices check done |

## Verifier order (deep dive 2026-12-15, `research/deep_dive/08_MASTER_PLAN.md`)
1. **Numbers I don't control** first: IoU, normal error, foot slide, LUFS, contrast, tests in play.
2. **Learned scorers** next, used to rank versions and never as a pass mark: DreamSim (96% agreement with humans), DINOv3 or SigLIP-2 for 3D renders, MotionCritic, Audiobox Aesthetics, UIClip.
3. **A judge last**: a fresh-context critic that **lists differences** against the reference, runs both A/B orders, and gives one judgement per dimension. AI judges agree with humans less than humans agree with each other (0.66 vs 0.79 in 3D, about chance on subtle UI), so a judge alone never passes work.
- **Keep the best attempt; roll back** when a score drops. Make several variants and keep the best by metric.
- Roblox: **inspect the place before editing**, and check both the edited scene **and** play. "The error went away" is not done.

## How to use this when following a tutorial or brief
1. Write the **step list as JSON** with a `passes` field per step and the gate metric for each step.
2. After each step, run the gate (script or fresh-context critic). Only a pass moves you on.
3. The critic is separate from the builder and is calibrated on Daniel's past verdicts. A self-grade is not a pass.
4. Save only **verified** lessons back into the relevant skill.

## Scorers (built 2026-12-15, `claude-brain-backup/tools/scorers/README.md`)
Run before saying "done" or "matches". Every scorer logs to `~/.claude/score_log.jsonl`, and a Stop hook blocks match claims without a recent PASS.
- 3D vs reference: `render_score.py --ref A --cand B --out DIR` (silhouette IoU, edge F1, normals, diff sheet). Tutorial steps: `steplist.py`.
- VFX: `vfx_layers.py` makes core/glow/ring/streaks/smoke/sparks/slash flipbooks; `vfx_score.py SHEET --grid 4`.
- Animation: `blender -b FILE --python anim_score.py -- --rig R --action A --loop` (foot slide vs treadmill, ground, pops, seam).
- Audio: `audio_qa.py DIR --cat sfx|ui|music --platform pc|mobile`. 2D, icons and thumbnails: `art_judge.py score IMG --kind icon|thumb|pixel [--ref] [--track]`.

## What models trained on millions of human judgements learned (deep dives 09 + 10)
- Humans agree with each other only 65-77% of the time, so a 1-2% scorer gap is a tie. Learned scorers rank versions; they never prove a match.
- Pictures lose points for: a subject that is too small, blur or poor focus, being too dark, and missing the brief. Scorers like oversaturation and added clutter, and humans don't, so never tune toward a scorer.
- Colour: lightness contrast with similar hues; put a lighter, warmer subject on a cooler, darker background. Avoid chartreuse as a main colour.
- 3D: geometry quality drives the overall rating; textured beats untextured by +144 Elo; review sheets need RGB plus normal renders.
- UI: designers judge contrast, alignment and proximity first. Zero-shot AI critiques are mostly invalid (13% valid), so show solved examples first.
- Motion: people see foot sliding above about 21 mm, and any fix beats none. Horizontal speed errors read worse than vertical. Wind-up sells the physics, and the size of a lifted object sells its weight.
- Juice: none and extreme are both worse; medium to high is best. Heavy feedback blurs cause and effect. Hit feel = hit stop + matching sound + camera response.
- Audio: mix to -24 LKFS on PC/console and -18 on mobile. SFX are the hardest to score automatically, so trust your ears and the numbers together.
- Roblox: get the player to the fun inside 5 minutes and track each onboarding step. Test up to 5 genuinely different thumbnails for at least 7 days (personalisation gave +8.5-12%).

## AI Models kit + modelling from photos (2026-12-16)
- All trained models live in `C:/Users/Eriol/AI Models` (README there): one venv, one weights folder, one launcher, `tools/kit.py`.
  - Making: refprep (cut-out), depth, segment (SAM), blockout (TripoSR, guide only), normals (Marigold), pose (ViTPose from video), stems (Demucs).
  - Judging: sim (DINOv2, DreamSim, LPIPS), rank (PickScore), aesthetic (v2.5), audio_aes (Audiobox), sound_match (CLAP).
- No tutorial? Use the `model-from-references` skill: references from 4 views, then refprep, then `refboard.py setup`, then build, then `refboard.py check` (every view IoU ≥ 0.92).
- `render_score.py --deep` (DreamSim) and `art_judge.py --learned` call the kit automatically. They rank; they never pass anything on their own.
