# Scorers: numbers before "it's done"

Built 2026-12-15 from deep dives 00-10 (`research/deep_dive/`). Rule: the builder never grades itself. Run the craft's scorer, quote its numbers, and claim a match only on a PASS. Every scorer appends to `~/.claude/score_log.jsonl`. The Stop hook `tools/hooks/visual_claim_gate.py` (installed in `~/.claude/settings.json`) blocks "1:1 / matches the reference" claims unless the latest logged score in the last 45 minutes passed.

| Craft | Tool | Checks | Verified on |
|---|---|---|---|
| 3D model vs reference | `render_score.py` (+ `render_pair.py`, run by Blender) | 8-view silhouette IoU, worst view, edge F1, normal-angle error, XOR diff sheet (red = missing, blue = extra). Image mode: `--img-ref/--img-cand` | identical (1.0), close (0.99), wrong (0.846, FAIL) |
| Following a tutorial | `steplist.py` | JSON steps; `pass` is refused unless the score file says pass and is under 1 hour old | refused a failing score |
| VFX | `vfx_layers.py` + `vfx_score.py` | layer generator for core/glow/ring/streaks/smoke/sparks/slash flipbooks. Score: pow2 size, clear cell borders, peak in the first 25%, fade out, reads at 64 px, overdraw, loop seam, dark-on-additive | 7 layers PASS; bleed, no-fade and late-peak sheets FAIL |
| Animation (any rig) | `anim_score.py` (run by Blender) | foot slide measured against the treadmill speed, ground steady, jerk pops, loop seam, arcs | clean step PASS; sliding/popping step FAIL at frame 18; real pet walks flagged 135-230 mm slides |
| Audio | `audio_qa.py` (ffmpeg) | EBU R128 LUFS and true peak, clipping, leading silence, DC, centroid, mono safety, loop seam, set loudness spread; PC norm -24, mobile -18 | good PASS; clipped, late and quiet sounds FAIL |
| 2D art / icons / thumbs / pixel | `art_judge.py` | value range and groups (squint test), subject vs background light and warmth, reads at 64 px, busy, palette and oversaturation, pixel lint, ref SSIM and histogram, keep-best with ROLLBACK, verdict bank plus `calibrate` | good icon PASS; flat, noise and darker-blurred FAIL; rollback triggered |

## Loop for any craft
1. Write the step list (`steplist.py new`) with a check for each step.
2. Build one step, run the scorer, then `steplist.py pass N score.json`.
3. Keep the best version (`art_judge --track`, or by hand from score.json), and roll back when a score drops.
4. Give Daniel's verdicts to the bank (`art_judge.py verdict IMG good|bad "why"`), then `calibrate` to retune the gates against his eye.
5. Learned scorers (DreamSim, DINOv3, PickScore, Audiobox Aesthetics, MotionCritic) only rank versions. They are noisy: a 1-2% gap is a tie. See deep dive 09/10.

## Gates are starting points
The "close" 3D test (top block 1.4x in one axis) still passes the strict 3D gate, and the 2D thresholds are guesses until the verdict bank has data. Tighten them from Daniel's verdicts, never loosen them to make our own work pass.
