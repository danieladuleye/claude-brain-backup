---
tags: [deep-dive, learned-from-data, aesthetics, preference-models, scorers, 2d-art, 3d, ui, thumbnails, colour]
status: findings
date: 2026-12-15
---
# What models trained on human judgements learned about visual work

**Question:** Which models and datasets were trained on thousands to millions of human judgements or professional examples of visual work? What did they learn that Claude can use directly as rules? Which of them run as local scorers on the RTX 5060 laptop (8 GB VRAM)?

**Short answer:** About 20 sources, with roughly 6 million human judgements between them. They agree on a small set of rules:
- **Images:** clear subject, good focus and sharpness, controlled light, saturated but not overcooked colour, and no anatomy errors.
- **3D:** geometry first (no floaters or holes), then texture, then a match to the prompt.
- **UI:** contrast, alignment and proximity.
- **Colour:** similar hues with lightness contrast between figure and ground.
- **Thumbnails:** a match to the gameplay, and A/B testing instead of guessing.

Most of the scorers fit in 8 GB. The two 7B VLM judges (HPSv3, Q-Align) need 4-bit quantisation.

Not every PDF could be read, so some numbers come from abstracts or secondary sources. Those are marked **[unverified]**.

---

## 1. Image preference and aesthetics

### AVA: Aesthetic Visual Analysis (2012)
- **Trained on:** more than 250,000 photos from DPChallenge photo contests. Each photo has many 1–10 votes, plus about 60 semantic labels and photographic-style labels. ([CVPR 2012](https://mlanthology.org/cvpr/2012/murray2012cvpr-ava))
- **What it learned:** the best "why" data in AVA is in its 2.93 million critique comments (27,557 members, about 11.5 comments per image). Marchesotti et al. regressed score on the bigrams in those comments. ([arXiv 1412.4940](https://arxiv.org/html/1412.4940))
  - **Praised:**
    - "lovely composition": β = +0.30
    - "great lighting": +0.23
    - "great color": +0.22
    - "great composition": +0.20
    - "well executed": +0.21
  - **Penalised:**
    - "too small": −0.34
    - "too blurry": −0.32
    - "wrong challenge": −0.26 (does not fit the brief)
    - "better focus": −0.23
    - "poor focus": −0.21
    - "too dark": −0.20
  - Lighting and colour were the attributes easiest to recognise from pixels. Abstract ideas ("interesting idea") were the hardest. ([same](https://arxiv.org/html/1412.4940))
- **Rule:** penalties come from technical failures (focus, blur, darkness, a subject that is too small) and from missing the brief. Fix those before polishing style.
- **Licence:** research use only [unverified]. **8 GB:** this is a dataset, not a model.

### AADB: Aesthetics and Attributes Database (2016)
- **Trained on:** 10,000 images, each rated by 5 Mechanical Turk workers (190 workers in total).
- **The 11 attributes:**
  - balancing element
  - content
  - colour harmony
  - depth of field
  - lighting
  - motion blur
  - object emphasis
  - rule of thirds
  - vivid colour
  - repetition
  - symmetry

  ([ar5iv 1606.01621](https://ar5iv.labs.arxiv.org/html/1606.01621))
- **What it learned:** which attributes matter depends on the content. Vivid colour and rule of thirds matter for landscapes but not for close-up portraits. Adding attributes as side information improved ranking. ([same](https://ar5iv.labs.arxiv.org/html/1606.01621))
  - The paper reports no single global correlation per attribute. Later attribute studies find object emphasis, content, colour harmony and light track overall score most closely [unverified].
- **Rule:** choose the checklist to fit the subject. For a character or prop shot, check object emphasis and depth of field. For an environment shot, check vivid colour and the thirds and balance of the frame.
- **Licence:** research use [unverified].

### PARA (CVPR 2022) and EVA (2020)
- **PARA:**
  - **Trained on:** 31,220 images rated by 438 people (about 25 per image).
  - **Labels:** 9 objective attributes (aesthetics, quality, composition, colour, depth of field, content, light, object emphasis, scene) and 4 subjective ones (emotion, difficulty, content preference, willingness to share).
  - **Finding:** individual taste is large, and the subjective attributes (emotion, content preference) mirror aesthetic preference. ([arXiv 2203.16754](https://arxiv.org/pdf/2203.16754))
- **EVA:**
  - **Trained on:** 4,070 images, about 30 raters each.
  - **Labels:** ratings for light and colour, composition and depth, quality and semantics, plus how much each one influenced the overall rating. ([summary in 2311.14410](https://arxiv.org/pdf/2311.14410))
- **Rule:** no single score captures "good". Score light and colour, composition and depth, technical quality, and content as separate checks.

### LAION Aesthetic Predictor v2 (2022)
- **Trained on:**
  - SAC, about 176,000 ratings of AI-generated images
  - LAION-Logos, about 15,000 logos rated 1–10
  - AVA, about 250,000 photos

  ([LAION blog](https://laion.ai/blog/laion-aesthetics/))
- **Model:** a linear head on CLIP ViT-L/14 embeddings (checkpoint `sac+logos+ava1-l14-linearMSE.pth`). LAION filtered its datasets at 4.5, 5, 6 and 6.5+ [unverified for 6.5].
- **What it learned:** a single global "prettiness" direction in CLIP space. It is weak on prompt fidelity and weak on 3D (see MATE-3D below: SRCC 0.15).
- **Licence:** Apache-2.0 / MIT [unverified]. **8 GB:** yes, about 1 GB.

### Aesthetic Predictor V2.5 (2024)
- **Model:** SigLIP-based (so400m), scored 1–10. The author says 5.5+ is "great". It was retrained to cover more domains, including illustrations. ([GitHub](https://github.com/discus0434/aesthetic-predictor-v2-5))
- **Licence:** AGPL-3.0 (fine as a local scorer; do not ship it inside a product). **8 GB:** yes, about 2 GB.
- **Use:** the default quick aesthetic gate for 2D art and renders. Do not use it to judge whether an image matches its prompt.

### Pick-a-Pic / PickScore (2023)
- **Trained on:** more than 500,000 real user choices between text-to-image outputs (v1 splits: about 584k train, 17k val, 14k test). A later version has more than 1 million. ([arXiv 2305.01569](https://ar5iv.arxiv.org/html/2305.01569); [HF card](https://huggingface.co/datasets/yuvalkirstain/pickapic_v1/blob/refs%2Fpr%2F1/README.md))
- **Accuracy:**

  | Scorer | Accuracy |
  |---|---|
  | PickScore | 70.5% |
  | Humans | 68.0% |
  | Zero-shot CLIP-H | 60.8% |
  | LAION aesthetic | 56.8% |

  ([same](https://ar5iv.arxiv.org/html/2305.01569))
- **What it learned:**
  - Preference depends on the prompt as well as the look: aesthetic-only scorers sit near chance on prompt-conditioned picks.
  - Known bias: PickScore favours **oversaturated** colour. ([HPSv3 paper](https://arxiv.org/html/2508.03789v2))
- **Licence:** MIT [unverified]. **8 GB:** yes (CLIP-H, about 2–3 GB fp16).

### ImageReward (NeurIPS 2023)
- **Trained on:** 136,892 expert pairwise comparisons over 8,878 real DiffusionDB prompts. ([arXiv 2304.05977](https://arxiv.org/html/2304.05977v4))
- **What it learned:**
  - The guidelines rank **fidelity and harmlessness above prompt alignment**.
  - The most common flaw was **body problems (bad anatomy): 21.14%** of images, highest in People and Arts. Repeated or duplicated elements came to 3.16%. Fuzziness clustered in abstract prompts.
  - Annotator agreement was only 65.3% (73.4% against an ensemble), so single human judgements are noisy too.
  - Accuracy: ImageReward 65.1%, BLIP 57.8%, LAION aesthetic 57.4%, CLIP 54.8%.

  ([same](https://arxiv.org/html/2304.05977v4))
- **Licence:** Apache-2.0 [unverified]. **8 GB:** yes (BLIP ViT-L, about 2 GB).

### HPDv2 / HPSv3 (ICCV 2025)
- **Trained on:** HPDv3, 1.08 million text-image pairs and 1.17 million pairwise comparisons, rated by 9–19 annotators per pair. It includes real high-quality photos and Midjourney images, so the scale reaches above typical AI output. ([arXiv 2508.03789](https://arxiv.org/html/2508.03789v2))
- **Model:** Qwen2-VL-7B.
- **Accuracy on the HPDv3 test set:**

  | Scorer | Accuracy |
  |---|---|
  | HPSv3 | 76.9% |
  | PickScore | 65.6% |
  | HPSv2 | 65.3% |
  | ImageReward | 58.6% |

  Annotator convergence was 76.5% on HPDv3 against 59.9% on HPDv2.
- **What it learned:**
  - Raters weigh aesthetics, prompt alignment and overall coherence together.
  - HPSv2 could be **reward-hacked by "adding meaningless accessories"**, so more stuff is not more quality.
  - "Chain-of-Human-Preference" (generate several, keep the top-scored image, re-noise it, repeat) beat the ImageReward-driven variant in 87% of 100 user-study pairs.
- **Licence:** Apache-2.0 per the HF card ([HF](https://huggingface.co/MizzenAI/HPSv3/blob/main/README.md)).
- **8 GB:** 7B fp16 is about 16 GB, so it needs 4-bit (about 5–6 GB) [unverified]. HPSv2 (CLIP-H) fits easily.

### MPS: Multi-dimensional Preference Score (CVPR 2024)
- **Trained on:** 918,315 preference choices over 607,541 images, rated on 4 separate dimensions: **aesthetics, semantic alignment, detail quality, overall**. ([arXiv 2405.14705](https://arxiv.org/abs/2405.14705))
- **What it learned:** a single overall score hides trade-offs. An image can win on aesthetics and lose on detail. MPS is CLIP plus a "preference condition" module.
- **Release:** only the overall-preference weights appear to be public [unverified]. **8 GB:** yes.

### Q-Align / OneAlign (ICML 2024)
- **Trained on:** IQA (image quality), IAA (image aesthetics, including AVA) and VQA (video quality) sets.
- **Method:** it teaches an LMM to answer in text levels ("excellent / good / fair / poor / bad"), the way human raters do, then converts the level probabilities to a score. ([HF paper page](https://huggingface.co/papers/2312.17090))
- **VRAM (from the paper's table):**

  | Precision | VRAM |
  |---|---|
  | 4-bit | 5,396 MB |
  | 8-bit | 8,944 MB |
  | fp16 | 16,204 MB |

  4-bit accuracy is nearly the same as fp16 (KonIQ 0.937 against 0.941). ([HF/paper snippet](https://huggingface.co/q-future/one-align))
- **8 GB:** **yes, at 4-bit.** It is the best "technical quality plus aesthetic" judge in a single model. AVA SRCC is about 0.82 [unverified].
- **Licence:** MIT/Apache [unverified].

### DreamSim / NIGHTS (NeurIPS 2023)
- **Trained on:** about 20,000 synthetic image triplets with human "which is more similar" votes. ([GitHub](https://github.com/ssnl/dreamsim))
- **Agreement with humans (2AFC):**

  | Backbone | Agreement |
  |---|---|
  | Ensemble | 96.2% |
  | OpenCLIP B/32 | 95.5% |
  | DINO B/16 | 94.6% |
  | CLIP B/32 | 93.9% |

  Single-branch models are about 3× faster.
- **What it learned:** humans judge similarity on **foreground objects, layout, pose and semantic content**, not only low-level texture and colour. ([arXiv 2306.09344](https://arxiv.org/html/2306.09344v3))
- **Caveat:** 96% is measured on the unanimous-vote subset. On all non-tie triplets the ensemble scores 80.7%, and human majority labels only reproduce 70.1% of the time. ([NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/139285))
- **Use:** the "how close to the reference" score in 1:1 follows. Pair it with silhouette IoU.
- **8 GB:** yes (under 2 GB). **Licence:** MIT [unverified].

---

## 2. 3D: what makes humans prefer one asset over another

### 3D Arena (Hugging Face, 2025)
- **Trained on:** 123,243 votes from 8,096 users across 19 generators. Raters see a render and a wireframe side by side, with the polygon count shown. ([arXiv 2506.18787](https://arxiv.org/html/2506.18787v1))
- **What it learned:**
  - **Textured beats untextured by 144 Elo** (win rate 56.9% against 32.4%). This is the biggest single effect. A strong untextured model (Hi3DGen) still beat several textured ones, so texture cannot rescue bad geometry.
  - **Gaussian splats beat meshes by 16.6 Elo.** On a controlled comparison (TRELLIS splat against TRELLIS mesh), the gap was 78 Elo. Shading and presentation count.
  - **Polygon count barely matters:** r = 0.147. Meshes of **5k–20k polys won 58.8–60.9%** of votes, with diminishing returns above that. Mean output was 172k polys and median 64k, so most outputs are far over budget for nothing.
  - The authors argue votes reward visual impact (render, texture, brightness) more than clean topology. Production QA (topology, UVs) must stay a separate gate.

### GPTEval3D (CVPR 2024)
- **Method:** GPT-4V compares two assets, shown as a 2×2 grid of **RGB plus normal-map renders**, on 5 criteria. The results become Elo ratings. ([arXiv 2401.04092](https://arxiv.org/html/2401.04092v2))
- **The 5 criteria:**
  - text-asset alignment
  - 3D plausibility (no Janus problem, no floaters)
  - texture details
  - geometry details
  - texture-geometry coherency
- **Agreement with human Elo (Kendall τ):**

  | Criterion | τ |
  |---|---|
  | Alignment | 0.821 |
  | Texture | 0.821 |
  | Geometry | 0.795 |
  | Plausibility | 0.641 |
  | Texture-geometry coherency | 0.564 |
  | Average | 0.710 |

- **What it learned:**
  - Showing **normals next to colour** is what lets a judge see geometry.
  - VLM judges are weakest on plausibility and on whether texture and geometry agree. Do not rely on them there.
  - Later work found GPT-4o worse than a trained evaluator. ([3DGen-Bench](https://arxiv.org/html/2503.21745v2))

### MATE-3D / HyperScore (ICCV 2025)
- **Trained on:** 1,280 textured meshes from 8 prompt categories, each rated by 21 people on 4 dimensions: 107,520 annotations. ([arXiv 2412.11170](https://arxiv.org/html/2412.11170v2))
- **What it learned:**
  - **Geometry tracks overall quality most closely** (because of incomplete shapes and floaters). **Prompt alignment tracks it least.**
  - Geometry and texture influence each other strongly.
  - Quality falls as the prompt gets harder (Basic, then Refined, then Complex). Multi-object "grouped" prompts often give overlapping or missing objects.
  - **Image metrics transfer badly to 3D:**

    | Metric | SRCC with overall |
    |---|---|
    | LAION aesthetic | 0.150 |
    | CLIPScore | 0.510 |
    | ImageReward | 0.623 |
    | HyperScore (trained) | 0.792 |

- **8 GB:** HyperScore is CLIP-based, so likely yes [unverified]. **Licence:** check the [project page](https://mate-3d.github.io/).

### 3DGen-Bench / 3DGen-Arena (2025)
- **Trained on:** 1,020 prompts and 11,220 assets from 9 text-to-3D and 13 image-to-3D models, with about 68k preference votes and 56k score annotations from the public and experts. The vote count is disputed: 13.8k in the paper's table. ([arXiv 2503.21745](https://arxiv.org/html/2503.21745v2); [3D Arena critique](https://arxiv.org/html/2506.18787v1))
- **Dimensions:** geometry plausibility, geometry details, texture quality, alignment.
- **Scorers:** 3DGen-Score (CLIP-based, so 8 GB is likely fine) and 3DGen-Eval (MLLM-based).

### Hi3DEval (NeurIPS 2025)
- **Method:** hierarchical scoring of the **whole object plus semantic parts**. Material is scored for physical realism (albedo, saturation, metallicness), not only looks. The annotations are partly produced by agents and aligned to humans. ([arXiv 2508.05609](https://arxiv.org/html/2508.05609v1); [project](https://zyh482.github.io/Hi3DEval))
- **Rule:** score each part separately (head, hands, weapon) so you can find where it fails. A single whole-object score hides the broken part.

### Objaverse quality annotations
Community quality and aesthetic filters exist for Objaverse, but I could not verify a peer-reviewed human-annotated quality set [unverified]. Use 3D Arena, MATE-3D and 3DGen-Bench instead.

---

## 3. UI

### UIClip (UIST 2024)
- **Trained on:**
  - **JitterWeb:** about 300,000 crawled web pages, each degraded several times by "jitter" functions that change colour, font size, layout and contrast according to design principles.
  - **BetterApp:** 1,200 pairwise ratings by design professionals.
  - Base model: CLIP B/32.

  ([project](https://uimodeling.github.io/uiclip); [arXiv 2404.12500](https://arxiv.org/html/2404.12500v1))
- **Accuracy:** 75.1% overall, 73.9% on human pairs, 87.1% at catching jitter defects. Large VLMs were **at about chance** on design-quality pairs. ([summary](https://arxiv.org/html/2404.12500v1))
- **What it learned:** designers' ratings follow **CRAP**, especially **contrast, alignment and proximity**. The model flags poor contrast and bad alignment.
- **8 GB:** yes (B/32, under 1 GB). **Licence:** paper CC BY 4.0; check the model licence on [HF biglab](https://huggingface.co/biglab) [unverified].

### UICrit (UIST 2024)
- **Trained on:** 3,059 critiques with quality ratings on 983 Rico mobile UIs, from 7 designers with 1+ years of professional experience. The public release reportedly has 11,344 critiques. ([arXiv 2407.08850](https://arxiv.org/html/2407.08850v3); [GitHub](https://github.com/google-research-datasets/uicrit))
- **What it learned:**
  - **What designers complain about, in order:**
    1. layout (696)
    2. colour contrast (655)
    3. button usability (601)
    4. learnability (601)
    5. text readability (591)

    Each is about a fifth of all critiques.
  - Average ratings were about 6/10, so good real apps are still only "6".
  - **Zero-shot LLM critique is mostly wrong:** only 13.1% of Gemini comments were valid. Screenshot-only bounding boxes had IoU 0.004.
  - **Few-shot examples picked by visual similarity plus visual prompting raised LLM critique quality by 55%.**
- **Rule for Claude:** never critique UI zero-shot. Retrieve 3–5 similar critiqued UIs as examples and point to elements by ID or layout coordinates, never guessed pixel boxes.

### Rico / WebUI
Rico has about 66k Android screens; WebUI has about 400k web pages [unverified]. They are mostly structure data for training, not taste labels. Their value here is as the base for UICrit and UIClip.

---

## 4. Thumbnails and click-through

### Roblox (first-party data)
- **Personalisation lift:**
  - Thumbnail Personalisation, a multi-armed bandit on **qualified play-through rate**, gave **+8.5% on average** in testing and about 50% for some games. ([Roblox docs](https://create.roblox.com/docs/production/promotion/thumbnails); [GamesBeat](https://gamesbeat.com/roblox-will-let-game-devs-personalize-thumbnails-to-attract-more-players/))
  - Later: **+12% average across 8,000+ experiences, up to +56%.** ([DevForum staff tips](https://devforum.roblox.com/t/5-tips-from-roblox-staff-to-get-the-most-out-of-thumbnail-personalization/3471689))
  - Keeping traffic on the winning thumbnail added only +0.19%. ([DevForum](https://devforum.roblox.com/t/thumbnail-personalization-now-remembers-your-existing-winning-thumbnails/3793665))
- **Staff rules:**
  - Keep **up to 5** active thumbnails.
  - Make them **meaningfully different** (gameplay type, characters, environment, player motivation).
  - Do not restart a test before **7 days**.
  - Avoid clickbait, which can trigger low-quality warnings.
- **Specs:** **16:9 at 1920×1080**. Keep key elements **away from the bottom edge**, where the player count covers them. Must reflect real gameplay.

### YouTube (large datasets, mostly not peer-reviewed)
- **1of10, 300k+ viral 2025 videos:** faces and no-face thumbnails perform **about the same overall**. Niche matters more. Multi-face beat single-face. Faces helped mainly larger channels. ([SEJ](https://www.searchenginejournal.com/do-faces-help-youtube-thumbnails-heres-what-the-data-says/563944/))
- **vidIQ, 500 breakout thumbnails:** 69% have faces (80% of the top 50), 72% have text, 56% have high contrast. This is descriptive only, not causal. ([vidIQ](https://vidiq.com/research/youtube-thumbnail-study/))
- **Academic (Bui et al. 2024):** faces correlate positively with success, but the effect depends on genre. Happy faces help **gaming** and hurt sports. ([IDEAS](https://ideas.repec.org/h/elg/eechap/21469_7.html))
- **Basic pixel stats predicted nothing:** brightness, saturation and hue had no strong correlation with views on Fortnite videos. ([GitHub](https://github.com/codencoding/Red-Means-Go))
- **Rule:** low-level image stats do not drive clicks. Subject, expression and the match to the content do. Test variants instead of trusting a formula.

---

## 5. Colour harmony and preference

### O'Donovan, Agarwala, Hertzmann (SIGGRAPH 2011)
- **Trained on:**
  - 104,426 Kuler five-colour themes
  - 383,938 COLOURlovers themes
  - 10,743 Kuler themes chosen for Mechanical Turk ratings

  ([paper](https://www.dgp.toronto.edu/~donovan/color/colorcomp.pdf); [secondary](https://github.com/solomonBoltin/beautiful/issues/21))
- **Model:** LASSO regression on 334 colour features. The weights are published (`weights.csv`).
- **What it learned:**
  - Hue templates are popular but were "never rigorously evaluated" before this paper. MTurk raters liked monochrome themes more than the Kuler and COLOURlovers communities did. ([project](https://dgp.toronto.edu/~donovan/color); [supplement](https://www.dgp.toronto.edu/~donovan/color/supplemental.pdf))
  - From the paper body [unverified, PDF unreadable here]: hue-template fit adds little predictive power. Highly rated themes use **few, closely spaced hues**. Cyan and blue are favoured and yellow-green is avoided.
- **Licence:** the code and weights are on the [project page](https://dgp.toronto.edu/~donovan/color); check before redistributing. **8 GB:** trivial (CPU).

### Palmer and Schloss, Berkeley Color Project (PNAS 2010)
- **Trained on:** 48 people rating 32 colours (8 hues × saturated, light, muted, dark). ([UCI copy](https://sites.socsci.uci.edu/~kjameson/ECST/Palmer_Schloss_ColorPreference.pdf); [PubMed](https://pubmed.ncbi.nlm.nih.gov/20421475/))
- **What it learned:**
  - The **peak is at saturated blue** and the **trough at chartreuse (yellow-green)**.
  - **More saturated is preferred.** Light and muted are about equal.
  - Liking for the objects a colour is associated with explains **80% of the variance** (blue = sky and clean water, brown and olive = rot).

### Schloss and Palmer (2011), colour pairs
- **What it learned:**
  - Harmony and preference **rise with hue similarity**. Preference also rises with **lightness contrast**.
  - Very contrasting hue pairs are judged neither harmonious nor preferred. A figure colour is liked more when it contrasts in hue with its ground.
  - Harmony explains about 48% of pair preference, against 20% from the component colours.
  - People slightly prefer **warmer, lighter figures on cooler, darker grounds**.

  ([Springer](https://link.springer.com/article/10.3758/s13414-010-0027-0); [Palmer lab](https://palmerlab.berkeley.edu/Harmony.html))

---

## 6. What runs locally on the RTX 5060 (8 GB)

| Scorer | Craft | Approx. VRAM | Licence |
|---|---|---|---|
| Aesthetic Predictor V2.5 (SigLIP) | 2D, renders | about 2 GB | AGPL-3.0 |
| LAION aesthetic v2 | photos, renders | about 1 GB | permissive [unverified] |
| PickScore / HPSv2 / MPS (CLIP-H) | prompt-to-image preference | 2–3 GB each | MIT/Apache [unverified] |
| ImageReward (BLIP) | fidelity and anatomy | about 2 GB | Apache [unverified] |
| DreamSim (single branch) | likeness to reference | under 1 GB | MIT [unverified] |
| UIClip (CLIP B/32) | UI quality | under 1 GB | check HF |
| Q-Align OneAlign 4-bit | technical quality plus aesthetic | 5.4 GB | check repo |
| HPSv3 4-bit (Qwen2-VL-7B) | best image preference | about 5–6 GB [unverified] | Apache-2.0 |
| HyperScore / 3DGen-Score | 3D from multi-view renders | likely under 4 GB [unverified] | check repos |
| O'Donovan LASSO | 5-colour palettes | CPU | check |

Run them one at a time, not all at once. Load, score and unload so the GPU stays free for Blender and Studio.

---

## Rules Claude should apply from this data

These rules are testable. Each one names the check that proves it.

### General scoring discipline
1. **Never trust one score.** Use a separate score for each dimension: aesthetics, alignment, detail and technical quality (MPS, EVA, MATE-3D). A pass needs every dimension at or above target, not a high average.
2. **Watch for reward hacking.**
   - If a score rises after *adding* props, accessories or effects, recheck by eye against the reference (HPSv2 was hacked by "meaningless accessories").
   - If saturation rises more than 15% between versions, recheck as well (PickScore oversaturation bias).
3. **Generate several, keep the top-scored, refine from it** (the HPSv3 CoHP loop). Keep at least 4 candidates for each round.
4. **Agreement ceiling:** human raters agree with each other only 65–77% of the time on single pairs (ImageReward, HPDv3). Treat a difference of 1–2% on any scorer as a tie.
5. **Image scorers do not judge 3D.** Never use LAION aesthetic (SRCC 0.15) or CLIPScore (0.51) as the 3D gate.

### 2D art and renders
6. **Fix the "penalty" list first:** subject too small, blur or poor focus, too dark, and a mismatch with the brief (the strongest negative AVA bigrams). Check:
   - subject bounding box at least 25% of the frame area for character or prop art
   - Laplacian-variance sharpness above the reference's
   - mean luminance between 0.25 and 0.75 unless the style is deliberately dark
7. **Anatomy check on every character image:** hands, limbs and face (21% of AI images had body problems). Zoom-crop each one and inspect it.
8. **No duplicated elements** (3% failure rate). Count heads, weapons and eyes.
9. **Object emphasis:** the subject must be the highest-contrast or most saturated region. Check with a saliency map or local contrast (AADB object emphasis).
10. **Choose composition rules by content:** thirds and vivid colour for environments; emphasis and depth of field for close-ups (AADB).
11. **Aesthetic V2.5 at least 5.5** before showing 2D art. Below 5.0 means rework.
12. **Prompt fidelity:** HPSv3 or PickScore against the brief text must beat the previous version. Aesthetics without alignment loses on Pick-a-Pic (aesthetic-only scorer 56.8%).

### Colour
13. **Palettes use 1–3 closely spaced hue families**, with contrast carried by **lightness**, not by clashing hues (Schloss and Palmer 2011; O'Donovan [unverified]). Test: hue spread of dominant colours 90° or less, and an L* range of 40 or more.
14. **Figure lighter and warmer, ground darker and cooler** by default for characters on backgrounds (Schloss and Palmer).
15. **Saturated blue is the safest dominant hue.** Treat chartreuse and olive as accents only (Palmer and Schloss 2010).
16. **Prefer saturated over muted** for game art, but stop before clipping: no channel above 98% across more than 5% of the subject.
17. **Score candidate palettes** with the O'Donovan LASSO weights and keep the top of 10 generated variants.

### 3D models
18. **Geometry first:** no floaters, holes or Janus faces before any texturing. Geometry tracks overall quality most closely (MATE-3D). Gate it with `blender-asset-qa`.
19. **Always texture before review.** Textured models win 57% against 32% (+144 Elo), but texture does not rescue bad geometry.
20. **Polygon sweet spot for hero props: 5k–20k triangles.** Above that, returns fall off (3D Arena r = 0.147). Roblox budgets still apply.
21. **Review sheets must show RGB plus normals** in a 2×2 or 3×3 multi-view grid (GPTEval3D). Colour alone hides geometry.
22. **Do not trust any VLM, including me, on plausibility or texture-geometry coherence** (τ 0.64 and 0.56). Use measured checks: normals, non-manifold edges, UV-to-feature alignment.
23. **Score parts separately** (head, torso, hands, props), following Hi3DEval. Report the worst part, not the average.
24. **Presentation counts:** render with proper lighting and shading for review (splats beat meshes on presentation alone). Compare at **equal lighting** to the reference, or the comparison is invalid.
25. **Likeness:** silhouette IoU plus DreamSim distance against the reference views. DreamSim keys on layout, pose and foreground, so match pose before you score.

### UI
26. **Check CRAP in this order: contrast, alignment, proximity, repetition** (UIClip, UICrit). Test:
    - WCAG contrast at least 4.5:1 for body text and 3:1 for large text
    - all element edges on a 4 or 8 px grid
    - related items closer together than unrelated ones
27. **The top designer complaints:** layout, contrast, button usability, learnability, readability. Run that 5-item checklist on every screen.
28. **Never critique UI zero-shot.** Retrieve 3–5 visually similar UICrit examples first (+55% quality; zero-shot critiques were only 13% valid).
29. **Point to UI problems by element name or ID,** never by guessed pixel boxes (IoU 0.004).
30. **UIClip score of each new screen must be at least the previous version's.** VLM judges are at chance on subtle pairs.

### Roblox thumbnails
31. **1920×1080, 16:9.** Nothing important in the bottom roughly 15% (player-count overlay).
32. **Always ship 3–5 thumbnails** that differ in **gameplay type, character, setting or motivation**, never only colour tweaks. Hold them for at least 7 days.
33. **Show real gameplay.** Clickbait and misrepresentation are penalised.
34. **Do not optimise brightness or saturation numbers for CTR.** Low-level stats did not predict views. Optimise subject clarity, expression and the match to the game.
35. **Faces or characters:** use an expressive, positive character for gaming (Bui et al.). Several characters can beat one (1of10). The decision still comes from Roblox personalisation data, not theory.
36. **Use qPTR from the Thumbnail Performance table as the ground truth.** Treat any model score as a pre-filter only.
