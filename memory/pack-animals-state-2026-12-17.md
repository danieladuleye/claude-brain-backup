---
name: pack-animals-state-2026-12-17
description: Where the pack-animal work stopped on 2026-12-17 - what's fixed live, what's left, tools and file locations
metadata:
  type: project
---
Daniel's direction: finish the PACK (trace every pack animal properly, fix Antigravity's broken rigs and anims) before any more custom animals. The sheep continues in the background only.

**Saved in brainrot_study.blend (2026-12-17):**
- Floating fixed for 15 animals: set rig["ground"]=0, then re-ran walks and idles.
- Horse, zebra and GP head/mane cracks fixed: averaged weights on co-located verts (cracklib.weld_weights).
- Knee and hock tearing fixed for 20 animals: rigid split joints plus hidden caps (kneelib).
- Gorilla elbow fixed; wolf duplicate vertex groups merged; idle loop snaps fixed for DG, CR, CW, LN and WF.
- Sheep v15 (Custom_Sheep): v13's skirt-tier style tidied up. Next: square off the body and top bevels, make the crease tone read, and stop the tuft looking like a crown.

**Not done yet:**
- triceratops hip islands at x ±2.45; kitsune tail block;
- bat wings and the hover snap; ostrich peck neck;
- hedgehog face and feet; frog eyes and jaw; axolotl toes;
- pig and rhino resting above z=0;
- capybara walk (the crab took the CB actions); bear walk foot lift.
- Pack traces not done: llama, pony, polar bear, jellyfish. Agents were stopped mid-build and may have left partial objects in the unsaved live session.

**Tools:**
- Live bridge: claude-brain-backup/blender_animals/live (watcher.py plus run.sh). Blender MCP times out.
- Audit: blender_animals/anim_audit (audit.py, crack_scan_all.py, fixes/fix_<CODE>.py, FIX_REPORT.md, REPORT.md).
- Renderer: sheep/turnaround.py plus sheet.py. Blender 4.5 needs the engine name BLENDER_EEVEE_NEXT, and the skill scripts closeup.py and anim_frames.py still say BLENDER_EEVEE and need patching.

Related: [[sheep-wool-rejections-2026-12-17]], [[antigravity-lessons-2026-12-14]].

## Direction 2026-12-17 (later): parked Antigravity issues
Daniel: don't go back to the Antigravity fixes; save issues for later. Trace + rig + animate ALL pack animals while he is away, then return to fixes with everything learned. Parked: triceratops paw ankle wedge still visibly open at peak swing (pawblend.py only partly fixed it; he circled it), kitsune tail, bat wings/hover, ostrich peck neck, hedgehog, frog, axolotl toes, capybara walk, bear foot lift.

## 2026-12-17 evening: full pack traced + scoring
- All 42 pack animals now traced+rigged+animated in live blend (added llama LM, pony PY, polar bear PB, jellyfish JF, capybara CP, via `pack_traces/tracelib.py` configs + `build_cp.py`). 76/87 brainrots statically traced (`brainrot_traces.json`).
- Scorer: `pack_traces/score/score_traces.py` = silhouette IoU over 6 object-local views + colour score; MUST set armatures to REST pose first (pose made ostrich score 0.36). Results in `score/scores_v*.json`.
- Discovery: old DG (dog), CT (cat), HM (hamster), BN (bunny) "traces" were Antigravity's different animals, not traces of the pack originals. DG/CT re-traced as DOG/CAT (old shelved as *_AGold in AG_old). HM/BN still to redo. Weak geometry: Worl, Lagrandecombinasion, Sixseven.
- Textures: pack characters carry detail (eyes, patterns) IN the texture, so study traces must project it (retex.py, 2048 for brainrots, crisp 'Closest'); per-face flat colour loses eyes. Own painted textures are for our redesigned pets only.
- Daniel wants (2026-12-17): score everything, rig+animate brainrots too, high quality textures, no 1:1 copies in shipped work, rigs must match original (arms).

## 2026-12-17 night: brainrot rigging REJECTED by Daniel ("trash", parts flying, ~5/86 ok). Stopped; he may hand it to another model.
What is good and keep:
- `pack_traces/fixtrace.py` (face-level exact trace: delete trace faces >0.012 from original surface, add uncovered original polys). Applied to 49 brainrots + retex; dry-check after = 0 far / 0 uncovered for all. Geometry of all 84 brainrot traces is now exact. `audit1.py` renders 6-angle orig-vs-trace sheets.
- v4 scores (before fixtrace): IoU mean 0.995, colour 0.964.
What failed and why (don't repeat):
- `autorig.py` / `charrig.py` = generic auto-rig: one rigid bone per welded island, parented by contact BFS, roles guessed from bbox position. This is NOT how the pack animals were rigged (those had hand-measured pivots at shared vertex rings, joints, level paws, FK walks per species - see roblox-pet-modelling skill). Brainrots made of many islands (stacked torso slices, hands, spines) got independent bones -> pieces rotate apart.
- Bug found late: walk bob multiplied by H twice (fixed in charrig.py but full rebuild was stopped midway; live scene now has a MIX of old/new rigs; live .blend on disk NOT saved since).
- Signature-move idea (SIG table) and STYLE table per character exist in charrig.py but were never visually verified.
Right way (Daniel): treat each brainrot as its own character (Tatatatasahur = kettle, Chimpanzinibananini = one fused chimp-top/banana-body creature, Ballerinacappuccina = ballerina with cup head), study it from all angles, hand-place a few real joints like the pack animals (body, head, arms at shoulders, legs at hips, knees where needed), merge cosmetic islands into their body part, then animate idle + walk creatively. One at a time, verified visually before the next.
GUI: Blender showing a timer showcase (driver_namespace show2_*); animation playing.
