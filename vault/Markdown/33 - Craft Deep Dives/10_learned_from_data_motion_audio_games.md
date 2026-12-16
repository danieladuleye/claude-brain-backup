---
tags: [research, deep-dive, learned-from-data, motion-quality, audio-aesthetics, vfx-clarity, game-feel, retention, agent-skills, scorers]
status: findings
date: 2026-12-15
hardware_target: RTX 5060 laptop, 8 GB VRAM
related: [01_animation, 04_vfx_shaders, 06_audio, 00_self_teaching_meta, 08_MASTER_PLAN]
---

# 10 What models and big datasets learned: motion, audio, VFX, game design

Goal: take models and studies built on **thousands to millions of human judgements or professional
examples**, pull out **what they learned** as rules Claude can apply, and say which can run locally
as a scorer on an 8 GB laptop GPU.

Research only: nothing was downloaded, installed or run. Numbers come from the cited pages. **[unverified]**
marks anything from a secondary source, an abstract only, or my own estimate (VRAM estimates are mine
unless a page states them).

---

## 1. Motion and animation

### 1.1 MotionCritic + MotionPercept (ICLR 2025)

- **Trained on:** MotionPercept, 18,260 multiple-choice questions covering 73,040 generated motions
  (MDM and FLAME output, 60 frames at 24 fps). Each question shows 4 candidates and the annotator picks
  the best (or "all good" / "all bad"). That gives 46,740 training pairs and 5,823 test pairs; about
  52.6k preference annotations in total. https://arxiv.org/html/2407.02272v2
- **Human agreement:** 10 annotators on 312 questions: 82.37% of questions unanimous, about 90%
  pairwise agreement. Only 2.29% of groups were undecidable. https://arxiv.org/html/2407.02272v2
- **What annotators were told counts as bad motion:** jitter, foot skating, limb distortion,
  ground penetration, unnatural poses, physiologically impossible motion, severe tilt or loss of
  balance, and drifting. https://arxiv.org/html/2407.02272v2
- **How well it matches people:** 85.07% accuracy on MDM test pairs and 81.43% on FLAME. Classic
  hand-made metrics do much worse: person-ground contact 71.78%, physical foot contact 64.79%, root
  velocity error 59.47%, PoseNDF (pose plausibility) 55.13%, MoBERT 49.40% (a coin flip).
  https://arxiv.org/html/2407.02272v2
- **Learned lesson:** no single physics check (foot contact, root velocity, pose prior) explains
  human preference. Ground contact is the best single heuristic (about 72%), but a learned
  whole-motion critic beats it by 13 points. Fine-tuning MDM against the critic for 800 steps (0.23%
  of pretraining cost) reduced jitter, twisting and floating. Pushed too far, FID rose from 0.13 to
  0.50, so **over-optimising a critic damages realism and diversity** (reward hacking).
  https://arxiv.org/html/2407.02272v2
- **Input:** SMPL body motion (24 joint rotations + root translation). Model: 3-layer DSTformer plus
  an MLP, outputs one scalar. A pretrained checkpoint is provided (Google Drive / Hugging Face).
  https://github.com/ou524u/MotionCritic
- **Licence:** paper CC BY 4.0; the repo page names no licence [unverified]. Its training data
  derives from AMASS/HumanML3D-trained generators, so treat it as **non-commercial-research use**
  for safety [unverified]. https://arxiv.org/abs/2407.02272
- **8 GB?** Yes, very likely. A small transformer scoring 60-frame clips; the code falls back to CPU.
  https://github.com/ou524u/MotionCritic
- **Use for Daniel:** realistic humanoid rigs only, after retargeting the clip to SMPL. It does
  not understand R6/blocky or stylised cartoon timing.

### 1.2 HumanML3D and AMASS (the reference corpora)

- **HumanML3D:** 14,616 motions with 44,970 text descriptions (5,371 distinct words), 28.59 hours,
  built from AMASS + HumanAct12, 20 fps, clips 2–10 s. https://github.com/yc2768/humanml3d
- **AMASS:** 40+ mocap datasets unified into SMPL; official page says "45 hours and growing", a
  catalogue lists about 344 subjects [unverified]. https://amass.is.tue.mpg.de/ ;
  https://leooo-huang.github.io/awesome-human-activity-recognition/datasets/skeleton/amass/
- **Licence:** AMASS is non-commercial research only and forbids training networks for commercial use.
  https://amass.is.tue.mpg.de/license.html
- **Learned lesson:** these are the "what real human motion looks like" distribution. Useful as a
  reference for **measuring** our clips (joint speed ranges, contact patterns), not as shippable
  animation.

### 1.3 LaFAN1 (Ubisoft La Forge, SIGGRAPH 2020)

- **Data:** 5 subjects, 77 sequences, 496,672 frames at 30 fps (about 4.6 hours) of production mocap.
  Licence CC BY-NC-ND 4.0 (no commercial, no derivatives).
  https://github.com/ubisoft/ubisoft-laforge-animation-dataset
- **Findings:** a learned in-betweener beat plain interpolation **even on 5-frame transitions** on this
  data, while on the simpler Human3.6M walking set interpolation was competitive for short gaps. Models
  were trained up to 30-frame (1 s) gaps and tested on 5/15/30/45. https://arxiv.org/abs/2102.04942
- **Learned lesson:** linear/spline interpolation is fine for short gaps in simple locomotion; for
  gaps over about 0.5 s or with varied action, interpolation looks robotic and needs hand-made
  in-betweens (or a learned in-betweener). The benchmark always reports "interpolation" and
  "zero-velocity" baselines: **always compare our result to those two trivial baselines.**
  https://arxiv.org/abs/2102.04942

### 1.4 Perception research (what people actually notice)

| Finding | Number | Source |
|---|---|---|
| People notice very small foot sliding | under 21 mm in most conditions | https://diglib.eg.org/handle/10.2312/SCA.SCA11.287-294 (abstract via search) |
| Any foot-slide fix is preferred over sliding, whatever the size of correction | always preferred | same |
| Simple limb-lengthening fix preferred to IK + trajectory smoothing | preferred | same [unverified, metadata only] |
| Camera motion raises the foot-slip detection threshold (masks it) | qualitative | https://core.ac.uk/works/153922345 |
| Errors in jumps: horizontal velocity errors easier to spot than vertical; added acceleration easier to spot than deceleration | qualitative | https://ri.cmu.edu/?p=8709 |
| Same error is more visible on more human-like characters; seeing anticipation before a jump matters | qualitative | https://dblp.uni-trier.de/rec/journals/cgf/ReitsmaAP08.html |
| Realistic characters benefit from **amplified** facial motion; cartoon characters benefit from **damped** motion | qualitative | https://ri.cmu.edu/?p=121989 |
| Shape stylisation drives perceived realism and expression strength; material drives appeal | qualitative | https://history.siggraph.org/?p=210417 (Zell et al. 2015) |
| Photoreal cat: no exaggeration slightly more appealing (n.s.); among exaggerated, high beat low; 82 participants | n=82 | https://docs.lib.purdue.edu/dissertations/AAI30502856 |
| Small squash exaggeration on bouncing balls reads as plausible as none | qualitative | https://jlupub.ub.uni-giessen.de/handle/jlupub/20984 |
| Perceived weight: motion drives perceived effort, but the **visual size** of the lifted object strongly drives perceived weight | qualitative | https://www.cs.ucdavis.edu/~neff/papers/PerceptionOfPhysicalityErrors_TAP_2024.pdf |

**Learned lessons for animation:**
1. Foot contact is the cheapest, most noticed error. 21 mm is about 0.06 Roblox studs [my
   conversion at 1 stud = 0.28 m, unverified scale]: effectively **zero tolerance** for planted-foot
   drift during locomotion on realistic rigs.
2. Timing/velocity in the horizontal direction is judged more harshly than vertical. Jump arcs can be
   cheated vertically (hang time) more than horizontally.
3. Style affects which way to push: cartoon/R6 rigs tolerate and benefit from exaggeration in body
   timing, but facial motion on cartoon faces should be calmer. Realistic rigs want fuller motion
   (avoid "dead" mocap), not cartoon squash.
4. Show anticipation before ballistic actions; viewers judge physics better and more favourably when
   they see wind-up.

---

## 2. Audio

### 2.1 Meta Audiobox Aesthetics (2025)

- **Trained on:** about 500 hours / 97k clips, split evenly across speech, sound and music, each
  rated 3 times on a 1–10 scale by 158 screened raters (kept only if Pearson > 0.7 against an expert
  golden set on the objective axes). Clips were loudness-normalised before rating.
  https://arxiv.org/html/2502.05139v1
- **Four axes:** Production Quality (PQ: clarity, fidelity, dynamics, frequency balance, spatial
  image), Production Complexity (PC: how many sound components are layered), Content Enjoyment (CE),
  Content Usefulness (CU: would a creator use it as source material). https://arxiv.org/html/2502.05139v1
- **Accuracy:** on natural sound effects, PQ predictor correlates 0.728 with human PQ, CE 0.763,
  PC 0.758; on music PQ 0.887, PC 0.905. https://arxiv.org/html/2502.05139v1
- **What it learned:**
  - A single "overall MOS" mostly tracks **enjoyment** (music OVL vs CE 0.848), so one-number ratings
    hide technical problems. Keep the axes separate. https://arxiv.org/html/2502.05139v1
  - **Complexity is independent of quality:** more layers do not mean a better sound. For speech PC
    even correlates negatively. https://arxiv.org/html/2502.05139v1
  - Sound effects are the weakest domain (r about 0.73–0.76), so treat SFX scores as a coarse filter.
  - Third-party tests on music report label/semantics mismatches and a bias toward female vocals
    [unverified, secondary]. https://cyanite.ai/blog/meta-audiobox-aesthetics-review/
- **Licence:** CC-BY 4.0 (WavLM parts MIT). https://github.com/facebookresearch/audiobox-aesthetics
- **8 GB?** Yes: WavLM-base-sized encoder (12 layers, 768 dims), 16 kHz mono, 10 s windows;
  `pip install audiobox_aesthetics` then `audio-aes input.jsonl`. https://github.com/facebookresearch/audiobox-aesthetics

### 2.2 CLAP / LAION-Audio-630K, AudioSet, MusicCaps

- **LAION-Audio-630K:** 633,526 audio-text pairs, 4,325 hours, mostly Freesound. Metadata MIT; audio
  is per-clip CC (about 254k CC0, rest CC-BY / CC-BY-NC), so it is not blanket commercial-safe.
  https://arxiv.org/html/2211.06687v4 ;
  https://huggingface.co/datasets/Meranti/CLAP_freesound/blob/main/README.md
- **What CLAP learned:** a shared text-audio embedding. Use it to check "does this whoosh sound like
  the words 'heavy metal sword swing'?" (text-audio similarity), not to judge quality.
- **AudioSet:** about 2 million 10 s YouTube clips with ontology labels; licence CC BY 4.0 per a
  secondary source [unverified counts and licence]. https://arxiv.org/html/2311.10057v3
- **MusicCaps:** 5,521 ten-second music clips from AudioSet, each with an aspect list and free-text
  caption written by musicians; CC BY-SA 4.0 per mirrors [unverified]. https://simonwillison.net/2023/Jan/27/exploring-musiccaps
- **Learned lesson from MusicCaps:** musicians describe music by genre, instrumentation, mood, tempo
  and recording quality. Prompting and self-review should use that same vocabulary.

### 2.3 PAM (Microsoft, Interspeech 2024)

- Uses MS-CLAP (trained on 4.6M audio-text pairs) zero-shot: compare "the sound is clear and clean"
  against an **antonym** prompt "the sound is noisy and with artifacts". A single prompt does **not**
  correlate with human MOS; the two-prompt antonym form does. https://arxiv.org/html/2402.00282v1
- Reported LCC about 0.59 on one benchmark [unverified, leaderboard]. https://www.wizwand.com/paper/68fa72001e209131cea5406b
- **Learned lesson (general):** when using any CLIP/CLAP-style model as a judge, **score against
  a paired opposite**, never a single positive prompt.
- **8 GB?** Yes (CLAP-sized) [unverified estimate].

### 2.4 FAD and listening tests

- FAD's original correlation with human ratings was only 0.52, and scores swing with the embedding
  model and reference set, so FAD numbers are not comparable across setups. https://arxiv.org/pdf/1812.08466 ;
  https://arxiv.org/abs/2311.01616v2
- DCASE 2023 Foley synthesis used FAD only to shortlist 4 finalists; a **human listening test**
  decided the final ranking. One baseline copied training samples outright, which FAD rewards.
  https://dcase.community/challenge2023/task-foley-sound-synthesis ; https://arxiv.org/pdf/2311.08667
- **Learned lesson:** set-level metrics shortlist; per-clip aesthetic scores filter; a human (Daniel)
  makes the final call for anything audible.

### 2.5 Game audio: what players notice

- Meta-analysis: sound effects give a consistent benefit to affective experience (g = 0.46); music's
  added effect is uncertain [secondary summary, unverified]. https://jyx.jyu.fi/bitstreams/d94aa2c8-af44-4ba3-a530-181f6dd744b0/download
- Zelda study: worst performance with music and SFX both off. https://blog.oup.com/2014/04/whats-the-secret-to-high-scores-on-video-games/
- Spatial mismatch between a collision sound and the visible impact lowers perceived causality.
  https://www.math.ucla.edu/~cffjiang/research/sound/causalsound2018vr.pdf
- Loudness norms: about −24 ±2 LKFS for console games, −18 ±2 LKFS for portable devices; peaks
  ≤ −1 dBTP in a WHO-ITU example [the peak figure is from a secondary blog].
  https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2434-2018-PDF-E.pdf ;
  https://voxbooster.com/blog/game-loudness-lufs-compliance-statistics-2026/

---

## 3. VFX and readability

### 3.1 Riot Games clarity work

- Clarity is defined as the player's ability to understand what is happening and respond to it.
  https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/
- 2017 VFX style guide ranks goals: (1) visual clarity for gameplay, (2) minimise clutter, (3) support
  theme, (4) delight. **Visual impact must match gameplay impact** (a basic attack must not look like
  an ultimate). Saturation and contrast decide the focal point. https://nexus.leagueoflegends.com/en-us/2017/10/dev-leagues-vfx-style-guide/ ;
  https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf
- VFX updates fix gameplay errors first (wrong hitbox indicators), then readability/noise, then theme.
  https://www.leagueoflegends.com/en-us/news/dev/dev-behind-the-scenes-of-vfx-updates/
- These are distilled from years of player reports, not a public dataset; no numbers published.

### 3.2 Salience

- Peripheral vision detects motion changes better than form changes; motion onsets pull the eye.
  But motion alone does not always capture attention: onset and change matter.
  https://isle.hanover.edu/Ch08Motion/Ch08MotionThresholds.html ; https://pubmed.ncbi.nlm.nih.gov/6695503/
- Combining features (motion + colour) is the usual way to make a cue noticeable across the field of
  view; effects depend on load. https://core.ac.uk/download/226127391.pdf [abstract-level only]

### 3.3 Video-quality models as effect-capture scorers

- **DOVER (ICCV 2023):** separates aesthetic and technical quality; SRCC 0.91 on KoNViD-1k, 0.89 on
  LSVQ (tens of thousands of human-rated user videos). Swin-Tiny + ConvNeXt-Tiny backbones; ships a
  DOVER-Mobile checkpoint and ONNX. Its technical branch is FAST-VQA. https://github.com/teowu/DOVER ;
  https://arxiv.org/abs/2211.04894v3
- **Licence:** check the repo; S-Lab licence is non-commercial for some VQA work [unverified].
- **8 GB?** Yes (Tiny backbones, mobile variant runs on CPU) [estimate].
- **Caution:** trained on natural user videos. It will flag blur, banding, compression and stutter
  in a capture (useful: dropped frames, smeared flipbooks) but it has no idea whether an effect is
  **readable in gameplay**. Use only as a technical floor.

---

## 4. Game design, feel and retention

### 4.1 Juice experiments

- **Kao 2020, n = 3,018**, action RPG in four versions: None, Medium, High, Extreme juice. None and
  Extreme both significantly lowered play time, player experience, intrinsic motivation and
  performance compared with Medium and High. https://www.goodreads.com/author_blog_posts/19932694-the-effects-of-juiciness-in-an-action-rpg-new-study ;
  https://dblp.uni-trier.de/rec/journals/entcom/Kao20.html
- **Kao, Ballou, Gerling et al. CHI 2024, n = 1,699 (pre-registered):** an amplified-feedback
  condition unexpectedly reduced motivation, likely by blurring the action→outcome link (agency).
  https://spiral.imperial.ac.uk/entities/publication/253c32f5-d124-4a23-88b5-9aaaf114608d [summary via search]
- **Hicks & Gerling (36 players):** juiciness alone met all basic psychological needs for intrinsic
  motivation; gamification did not. https://core.ac.uk/download/492524999.pdf [summary via search]
- **Juul & Begy 2016 (46 players):** no difference juicy vs non-juicy in a match-3. Juice is not
  universally helpful; genre matters. (same source)
- **Impact feel (Lin et al. 2022):** a 19-feature framework applied to the top 8 and bottom 8 Steam
  action best-sellers, ranked by an NLP model trained on player comments. **Hit stop, sound
  coherence and camera control** most influence impact feel; skipping any one undermines it.
  https://arxiv.org/abs/2208.06155
- Survey of 200+ sources splits feel into physicality (tuning), amplification (juice) and support
  (streamlining). https://arxiv.org/abs/2011.09201

### 4.2 Retention benchmarks (GameAnalytics, 16k+ titles)

- 2025 data (16,262 titles with 1k+ MAU [secondary]): **D1 median about 22%, top 25% just above 30%,
  top 10% about 40%; D7 median just under 4%, top 25% 6–7%; D30 median 0.7–0.8%, top 25%
  1.6–1.8%.** https://gamedevreports.substack.com/p/gameanalytics-mobile-and-pc-game ;
  https://investgame.net/wp-content/uploads/2026/01/2026-01-27-2026-mobile-pc-benchmarks_compressed.pdf
- These are mobile/PC; Roblox experiences differ, and Roblox shows comparable-game benchmarks only in
  the creator dashboard. https://create.roblox.com/docs/production/analytics

### 4.3 Roblox's own guidance

- Low D1 usually means confusion, frustration, or not reaching the fun fast enough. Get players to
  the fun **within 5 minutes**; brief tooltips beat long walkthroughs; give a reward on the first
  core-loop completion and show what repeat loops unlock; instrument each onboarding step as a funnel
  and fix the biggest drop. D7 = progression (short + long goals, pacing); D30 = updates (small every
  2–4 weeks, big every 2–3 months) + social systems. https://create.roblox.com/docs/production/analytics/retention ;
  https://create.roblox.com/docs/production/analytics/get-started

### 4.4 Steam review mining (Lin, Bezemer et al.)

- 10,954,956 reviews over 6,224 games. Median 13.5 h played before reviewing; negative reviews come
  sooner. 42% of reviews hold actionable info. **34% of reviews mention design negatives vs only 8%
  bugs.** https://kotaku.com/deep-study-of-10-million-steam-reviews-is-absolutely-fa-1825908713
- Early Access (1,182 games): reviews more positive during Early Access; Early Access is no guarantee
  of success. https://sail.cs.queensu.ca/data/pdfs/EMSE2017_AnEmpiricalStudyOfEarlyAccessGamesOnTheSteamPlatform.pdf
- **Learned lesson:** players punish design (grind, unfairness, pacing) far more than bugs. When
  mining a competitor's reviews, cluster the negative design complaints first.

---

## 5. Agents learning from many examples

- **Resource2Skill (Microsoft, 2026):** turns tutorial videos, repos and articles into a
  hierarchical "Skill Wiki" (text + code + visual examples + provenance). Blender, N = 80 tasks:
  GPT-5.4 29.5% → 44.1%, GPT-5.5 35.6% → 53.1%, GPT-5.4 Mini 18.7% → 28.8%, Nano 12.2% → 15.8%.
  Largest lifts were CAD (+39.3) and UE5 (+30 to +39). **Lesson: distilled skills help strong
  models most; weak models gain little.** https://microsoft.github.io/Resource2Skill/tech.html
- **BlenderLore (FreedomIntelligence):** about 22K project instances from 3K+ tutorial videos. Each
  method records source, retrieval keywords, applicability, code excerpt and a **check for the
  intended result**; reconstructions are rendered and repaired against the tutorial. Apache-2.0; no
  benchmark numbers published yet. https://github.com/FreedomIntelligence/BlenderLore
- **OpenGameEval (Roblox):** 84 tasks, 13 models, 16 attempts each. Best model 51.7% single-attempt,
  39.4% at 5-of-5; 6 tasks unsolved by all. Exploration behaviour (observation tools before edit
  tools) predicts success; top-5 models differ by 12.5 pp on scene-change tasks vs 5.0 pp on scripts.
  MIT licence. https://arxiv.org/pdf/2610.02563 ; https://github.com/Roblox/open-eval
- **VideoGameBench:** best VLMs finish 0.48% of 10 games (1.6% on paused Lite). Failure modes:
  knowing–doing gap, loops, hallucinated progress, poor spatial grounding. **Lesson: don't trust
  Claude's vision for precise spatial play/positioning; measure coordinates numerically.**
  https://arxiv.org/abs/2505.18134v2

---

## 6. Local scorer shortlist for the RTX 5060 (8 GB)

| Scorer | Craft | Runs in 8 GB | Licence | Notes |
|---|---|---|---|---|
| MotionCritic | realistic body motion | Yes [estimate] | repo unstated; data non-commercial | needs SMPL retarget |
| Audiobox Aesthetics | SFX, music, VO | Yes | CC-BY 4.0 | 4 separate axes |
| CLAP / PAM | text match, quality | Yes [estimate] | check per model | antonym prompts |
| DOVER / DOVER-Mobile | effect-capture technical quality | Yes [estimate] | check repo | technical floor only |
| Numeric checks (foot slide mm, LUFS, peak) | motion, audio | CPU | n/a | the most trustworthy signals |

---

## Rules Claude should apply from this data

### Animation (2D and 3D, Roblox and realistic rigs)
1. **Foot lock:** on any planted foot, world-space drift over the contact window must be < 20 mm
   on realistic rigs (scaled to rig height otherwise); measure it, don't eyeball it. (Prášák 2011)
2. When fixing foot slide, try **small leg-length/IK-target correction first**; any fix beats leaving
   it. (Prášák 2011)
3. Check the **eight MotionCritic failure tags** on every clip before calling it done: jitter, foot
   skating, limb distortion, ground penetration, unnatural pose, impossible joint angles, tilt/loss of
   balance, drifting root. (MotionPercept)
4. Jitter test: flag any joint whose frame-to-frame acceleration spikes above a set multiple of
   the clip median (start with 3×, tune on references). [heuristic, unverified threshold]
5. Never rely on one physics metric; ground contact alone matches humans only ~72%. Use several
   numeric checks plus a learned or reference comparison. (MotionCritic Table 1)
6. Stop optimising against any critic when diversity or reference distance gets worse: keep the
   best checkpoint, not the highest critic score. (MotionCritic FID 0.13→0.50)
7. Always compare a new in-between against plain interpolation and hold-pose baselines; if it doesn't
   clearly beat interpolation, use interpolation. (LaFAN1)
8. Gaps over about 15 frames (0.5 s) of varied action need hand keys, not splines. (LaFAN1)
9. Put **anticipation** before every jump/attack; viewers judge ballistic motion with wind-up as more
   plausible. (Reitsma et al. 2008)
10. Horizontal speed errors in jumps show more than vertical ones: cheat hang time, not travel speed.
    (Reitsma & Pollard 2003)
11. Cartoon/R6 rigs: exaggerate body timing and squash a little; keep cartoon **facial** motion
    damped. Realistic rigs: amplify facial motion slightly, avoid squash. (Hyde et al.; Giessen)
12. Sell weight with the **object** (size, mass cues) and a slower start; motion alone sells effort,
    not mass. (Neff TAP 2024)

### Audio
13. Score every SFX with Audiobox Aesthetics and **record PQ, PC, CE, CU separately**; reject PQ
    below the median of our reference set, never on CE alone. (Audiobox paper)
14. Don't add layers to raise "complexity"; PC is independent of quality. Add a layer only if PQ or
    CE rises. (Audiobox paper)
15. Use CLAP text-audio similarity to check a sound matches its brief, with a **paired opposite
    prompt** (e.g. "heavy metallic impact" vs "light plastic tap"). (PAM)
16. Normalise game mixes to about −24 LKFS (PC/console) or −18 LKFS (mobile-first), peaks ≤ −1 dBTP;
    measure with a LUFS meter before any listening judgment. (ITU BS.2434)
17. Treat FAD and model scores as shortlisting only; final audio picks go to Daniel's ears.
    (DCASE 2023)
18. Every hit needs a sound that lands on the exact frame and position of the visual contact;
    mismatched timing or placement lowers perceived causality. (causal-sound VR study; impact feel)

### VFX
19. Effect size, brightness and saturation must scale with **gameplay impact**: a basic hit can't
    out-shine an ultimate. Rank effects by impact and check brightness/area are in the same order.
    (Riot style guide)
20. One focal point per effect: highest saturation/contrast at the hit or hitbox, low-contrast
    falloff elsewhere. (Riot)
21. Telegraphs and hit areas must match the real hitbox exactly; fix mismatch before any beauty pass.
    (Riot VFX updates)
22. Important cues need motion **onset** plus colour, not colour alone, if they appear at screen
    edges. (peripheral motion research)
23. Run DOVER on captures only as a technical floor (stutter, banding, smear); readability is judged
    by a clarity checklist, not by DOVER. (DOVER)

### Game feel and design
24. Default to **Medium–High juice**; never ship zero juice and never stack everything to max. (Kao
    2020, n=3,018)
25. Every juice element must make cause→effect clearer; cut any that hide what the player did.
    (Kao et al. CHI 2024)
26. Melee/impact checklist: hit stop + matched sound + camera response are mandatory; particles and
    shake come after. (Lin et al. impact feel)
27. In match-3/puzzle style games, test juice; it may not move anything. (Juul & Begy)

### Retention and onboarding (Roblox)
28. Player reaches the core fun within 5 minutes; measure time-to-first-loop in play tests.
    (Roblox retention docs)
29. Track every onboarding step as a funnel event; fix the largest drop first. (Roblox docs)
30. Targets: D1 ≥ 30% = top quartile, ≥ 40% = top 10%; D7 ≥ 6%; below 22% D1 is below median
    (mobile/PC data; check the Roblox dashboard for genre benchmarks). (GameAnalytics 2026)
31. Plan small updates every 2–4 weeks, big ones every 2–3 months, plus a social system before D30
    matters. (Roblox docs)
32. When mining competitor reviews, fix **design** complaints before polish; design negatives appear
    4× as often as bug complaints. (Lin et al. Steam)

### Agent method
33. Inspect the place (observation tools) before editing; exploration predicts success. (OpenGameEval)
34. Every learned skill entry stores source, when it applies, a code excerpt and a **check that
    proves the result**. (BlenderLore, Resource2Skill)
35. Never trust vision alone for positions, alignment or spatial play; read numbers from the engine.
    (VideoGameBench)
36. A lesson only enters a skill if it raises a held-out score. (Resource2Skill evaluation design;
    see 08_MASTER_PLAN)
