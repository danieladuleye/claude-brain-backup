---
title: "AI anime and stylized video generation for a Roblox developer"
topic: 11_ai_anime_video_generation
date: 2026-12-16
author: Claude research subagent (web research only; nothing installed, downloaded, or signed up for)
machine: "Windows 11, RTX 5060 Laptop 8 GB VRAM, 218 GB free disk, Python 3.14, Blender 5.3, Krita, ffmpeg"
status: draft v1
evidence_rules: "URL on each claim; [unverified] = single weak or vendor source; 'secondary' = reseller or aggregator, not the model owner"
caveat: "Model names and versions move fast. Several sources disagree on version names. Re-check price pages before spending."
---

# AI anime and stylized video for Roblox trailers, ads, cutscenes and animation references

## 0. Read this first (the five facts that change the plan)

1. **"Kling 4.5" is not confirmed to exist.** One aggregator page says Kuaishou has not officially announced it ([WaveSpeed](https://wavespeed.ai/kling-4-5-api)). A "draft" page lists 4.5 preview prices ([OrcaRouter](https://www.orcarouter.ai/blog/kling-4-5-preview-pricing-draft-480p)) but I could not confirm them from Kling [unverified]. **Kling 4.0 is real and priced**, so plan around that.
2. **Sora is gone.** OpenAI announced on 2026-03-24 that it is shutting down the Sora app and API ([Axios](https://www.axios.com/2026/03/24/openai-discontinue-sora-video-app), [CBS](https://www.cbsnews.com/news/sora-ai-openai-discontinues)). Drop it from any workflow.
3. **Wan 3.0 is cloud-only; Wan 2.2 is the newest open Wan.** Most sources say Wan 3.0 has no published weights ([The Next Web](https://thenextweb.com/news/alibaba-wan3-video-model-after-share-sale), [Fal](https://fal.ai/wan-3)); one reseller claims "open-weight" ([Scenario](https://www.scenario.com/blog/wan-3-0-alibaba-ai-video-generator-scenario)), which conflicts with the rest, so treat that as probably wrong.
4. **8 GB VRAM is a hard constraint.** Only small or heavily quantized models are realistic locally (Wan 2.2 5B, Wan 2.2 14B Q4 GGUF with a speed LoRA, small LTX variants via community tooling). Local LoRA training for video models on 8 GB is unproven.
5. **Public tests of AI video are mostly vendor or reseller content.** Almost no independent anime-specific benchmark exists. Where I name a tester, they are named. Treat rankings as opinions.

---

## 1. Cloud models: what each is for

### 1.1 Comparison table

Sources per row are in the notes below the table. "Anime" column is opinion from the named tester, not a benchmark.

| Model | Clip length | Inputs | Audio | Price per second (output) | API | Anime note |
|---|---|---|---|---|---|---|
| Kling 4.0 | 3 to 30 s | text; first frame plus optional last frame; up to 10 reference images and up to 5 reference videos; video edit | native, cannot be turned off on Segmind | 720p $0.1661, 1080p $0.2487 (Segmind, secondary) | yes, via Segmind and others | best camera-direction following in one reviewer's test |
| Kling 3.0 (Omni) | 3 to 15 s | "Elements" built from several images or a reference video | optional SFX | cheapest per 8 s clip of the group in one test | yes (secondary) | one reviewer's pick for anime storytelling and fight choreography |
| Seedance 2.0 / 2.5 | 4 to 30 s (2.5) | text, images, video, audio (stated limit 9 images, 3 video, 3 audio for 2.0) | synchronized | Atlas Cloud lists Fast about $0.022 and Pro about $0.247 per s for 2.0 (secondary, may be stale) | BytePlus ModelArk (reported Aug 2026) plus resellers | best for audio-led and reference-heavy work, anime music videos |
| Veo 3.1 | 4, 6 or 8 s | text, image, ingredients, first and last frame, scene extension | native | Standard $0.40/s at 720p and 1080p; Fast $0.10 (720p) and $0.12 (1080p); Lite $0.05 and $0.08 | Gemini API | cinematic polish; tends to add realistic texture and extra motion on anime |
| Wan 3.0 | 2 to 30 s | text, images, audio, video, documents | native | one source gives 1080p about $0.20/s list; promotional tiers exist [unverified] | Alibaba Model Studio, Fal, Vercel | no anime-specific test found |
| Sora 2 | n/a | n/a | n/a | n/a | shut down | do not use |
| Runway, Vidu, Higgsfield | see below | | | | | |

Sources for the table:
- Kling 4.0 specs and prices: [Segmind](https://blog.segmind.com/kling-4-0-api-on-segmind-text-image-reference-and-edit-with-real-costs/). Segmind is a reseller; Kuaishou's own price page was not retrievable. Segmind also notes the unified `kling-4` slug returned a 404 during its testing, so integrations need the task-specific slugs.
- Kling 4.0 vs 3.0 vs Seedance 2.5 vs Veo 3.1 clip lengths, reference limits and render times: [Flixly](https://www.flixly.ai/blog/kling-4-vs-kling-3-vs-seedance-2-5-vs-veo-3-1). Flixly is a platform vendor. It ran 3 prompts once each, 8 s, 720p, 16:9, first result only, on 2026-10-22. Render time for 8 s at 720p: Kling 4.0 3.4 to 6 min, Kling 3.0 about 2.8 min, Seedance 2.5 2.7 to 9 min, Veo 3.1 1.3 to 2.2 min. It did not test anime.
- Anime-specific claims: [Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos-which-ai-model-wins-in-2026), an anime-video vendor, 2026-08-05, no stated prompt set or scoring. Its verdicts: Kling 3.0 Omni best overall for anime storytelling (fight choreography, entrances, multi-shot dialogue) with identity drift during fast turns, occlusion and crossing characters; Seedance 2.0 best for audio-led and reference-heavy projects but conflicting references (two costume designs) confuse it; Veo 3.1 best polish but needs prompts that protect the 2D style. [unverified] as independent evidence because the author sells anime generation.
- Veo prices: [BenchLM](https://benchlm.ai/media-pricing/veo) reading Google pricing, plus [The Decoder](https://the-decoder.com/googles-veo-3-1-lite-cuts-video-generation-costs-by-more-than-half/) for the Lite and price-cut history. Older sources showed Fast at $0.15/s ([Decrypt](https://decrypt.co/?p=363077)). One secondary guide says Veo 3.1 Preview endpoints shut down 2026-10-22 [unverified], so confirm which Veo endpoint is current.
- Seedance availability: older Atlas Cloud guides said 2.0 had no API outside resellers ([Atlas Cloud](https://www.atlascloud.ai/blog/seedance-2.0-pricing-full-cost-breakdown-2026)); an August 2026 guide says BytePlus ModelArk now offers 2.0 and 2.0 mini ([AniKuku](https://anikuku.com/zh-Hans/blog/seedance-2-api-pricing-guide-2026)) [unverified, secondary]. ByteDance announced 2.0 API pricing in March 2026 ([CN Tech Post](https://cntechpost.com/2026/03/04/bytedance-announces-api-pricing-seedance-2-0)). Seedance 2.5 exists per Flixly and Atlas Cloud.
- Wan 3.0: launched in public beta 2026-08-06 on Alibaba Model Studio, 2 to 30 s, audio in the same pass ([Fal](https://fal.ai/wan-3), [Technode](https://technode.global/2026/08/10/chinas-alibaba-releases-wan3-0-ai-video-model-in-public-beta-with-30s-clips-multimodal-inputs/)); price figures are from [AlphaSignal](https://alphasignal.ai/news/alibaba-s-wan-3-0-generates-30-second-video-and-audio-through-one-api) and the search summary was inconsistent, so treat prices as [unverified].

### 1.2 Models not in the table

- **Hunyuan Video 1.5**: open weights, 8.3B parameters, Tencent Hunyuan Community License ([Hugging Face](https://huggingface.co/tencent/HunyuanVideo-1.5)). Cloud use is not the point; see local section.
- **Runway**: I did not retrieve current Runway API pricing or anime tests. Do not budget from memory. [unverified / not researched]
- **Vidu**: I did not retrieve current anime or reference-to-video pricing. [unverified / not researched]
- **Higgsfield**: it is an aggregator, not a model maker. It resells roughly 15 third-party models (Sora 2, Veo 3.1, Kling 3.0, Seedance 2.0 listed) under one credit subscription and has its own character tool "Soul ID" and camera controls ([Luma review](https://lumalabs.ai/news/higgsfield-review), [G2](https://www.g2.com/products/higgsfield/pricing)). Reported price range conflicts ($9 to $150 per seat per month in one source, $9 to $119 in another). Credits reportedly do not roll over ([Krea](https://www.krea.ai/blog/what-is-higgsfield-ai-pricing-free-plan-and-alternatives-in-2026)). Most review sources are competitors or vendors. A December 2026 piece on real per-clip cost exists ([PC Tech Mag](https://pctechmag.com/2026/12/higgsfield-ai-pricing-in-2026-what-a-video-clip-really-costs/)) but I did not read it.

### 1.3 What this means for a Roblox trailer maker

- **Short stylized shots, strict control of first and last frame:** Kling 4.0 (first plus optional last frame, up to 10 reference images). Segmind lists these inputs ([Segmind](https://blog.segmind.com/kling-4-0-api-on-segmind-text-image-reference-and-edit-with-real-costs/)).
- **Music-synced trailers:** Seedance (audio input) per [Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos-which-ai-model-wins-in-2026).
- **Cheap drafting:** Veo 3.1 Lite or Fast per the [BenchLM](https://benchlm.ai/media-pricing/veo) numbers, but expect realism leakage on anime.
- **Free to experiment:** nothing here is free; the Gemini API free tier excludes Veo 3.1 per the same BenchLM-linked summary.
- Cost arithmetic for planning (derived, not quoted): a 5 s Kling 4.0 clip at 1080p is 5 x $0.2487 = about $1.24 per take; at 720p about $0.83. If a keeper needs 4 attempts, that is roughly $5 per usable shot at 1080p. The multiplier of attempts is my assumption.

---

## 2. Running locally on 8 GB VRAM

### 2.1 Wan 2.2 (best open option)

- **Licence:** Apache 2.0, commercial use allowed ([Hugging Face TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B), [Wan2.2-Animate-14B card](https://huggingface.co/aiplexdeveloper/Wan2.2-Animate-14B/blob/main/README.md)).
- **Sizes:** T2V-A14B, I2V-A14B (both mixture-of-experts, high-noise plus low-noise model) and TI2V-5B ([The Decoder](https://the-decoder.com/?p=25873)). Also S2V-14B (speech to video) and Animate-14B (character animation).
- **ComfyUI template names:** `video_wan2_2_5B_ti2v`, `video_wan2_2_14B_t2v`, `video_wan2_2_14B_i2v`, `video_wan2_2_14B_flf2v` (first-last-frame) ([ComfyUI docs](https://docs.comfy.org/tutorials/video/wan/wan2_2)).
- **Files for 5B:** `wan2.2_ti2v_5B_fp16.safetensors`, `wan2.2_vae.safetensors`, `umt5_xxl_fp8_e4m3fn_scaled.safetensors` (same docs). File sizes in GB were not on the page; do not assume.
- **8 GB statement:** the ComfyUI docs say the 5B model "should fit well on 8GB" with native offloading (same page). They give no VRAM figure for 14B.
- **14B on 8 GB via GGUF:** community GGUF quantizations exist from bullerwins and QuantStack and need the City96 ComfyUI-GGUF custom node (same ComfyUI docs). Community guides recommend Q4 for 8 GB and Q2 or Q3 for lower ([Recapio summary](https://recapio.com/digest/wan-2-2-setup-in-comfyui-with-gguf-and-lightx2v-8gb-vram-by-aidea-lab)) [unverified]. A typical low-VRAM set is high-noise GGUF, low-noise GGUF, a Lightx2v speed LoRA, a Wan 2.1 text encoder and Wan 2.1 VAE; the speed LoRA reduces 20 steps to about 6 ([Runflow](https://www.runflow.io/blog/comfyui-wan-2-2-image-to-video), vendor).
- **Realistic clip length:** default is 81 frames at 16 fps, about 5 s ([Scenario](https://help.scenario.com/en/articles/wan-2-2-models-the-essentials/)). Scenario lists I2V at 81 to 100 frames. Expect 480p-class output on 8 GB.
- **Time per clip, anecdotal:** about 3 minutes for a 480x480 5 s clip on a warm run ([Runflow](https://www.runflow.io/blog/comfyui-wan-2-2-image-to-video), vendor); a note on a 12-minute to 189-second improvement using GGUF, Sage Attention and Lightx2v with unstated hardware ([Lilys summary](https://lilys.ai/notes/en/comfyui-tutorial-20251031/wan-setup-tutorial-gguf-lightx2v-comfyui)) [unverified]. A Civitai 8 GB workflow reloads models per run, adding about 1 min 20 s but avoiding crashes ([Civitai](https://civitai.com/models/2470813/wan-2-2-i2v-gguf-my-8gb-daily-workflow-or-upscale-rife)). No controlled benchmark on an RTX 5060 Laptop was found, so measure it yourself.
- **Workflow worth reading before building:** the Civitai "wan 22 i2v gguf my 8gb daily workflow or upscale rife" page (same link) and the community repo [Cordux/ComfyUI-Wan2.2-workflow](https://github.com/Cordux/ComfyUI-Wan2.2-workflow). I did not open or vet either; scan before use.

### 2.2 LTX family

- LTX-2.5 (Lightricks) is a 22B-parameter transformer with a Gemma 4 12B text encoder per the file names on [its model card](https://huggingface.co/Lightricks/LTX-2.5). It generates synchronized audio, frames must satisfy `num_frames % 8 == 1`, width and height divisible by 32, example 121 frames (about 5 s at 24 fps). The card gives no VRAM recommendation, only fp8, CPU offload and an NVFP4 checkpoint for Blackwell GPUs. Your RTX 5060 is Blackwell, so the NVFP4 checkpoint is relevant, but the card does not say it fits 8 GB.
- **Licence:** LTX-2.x Community License: free commercial use under USD 10M annual revenue; fine-tune transfer may need a paid licence (same card).
- **GGUF:** community conversions exist ([Unsloth LTX-2.5 GGUF](https://huggingface.co/unsloth/LTX-2.5-GGUF), [QuantStack LTX-2 GGUF](https://huggingface.co/QuantStack/LTX-2-GGUF)). One guide says the stock ComfyUI-GGUF node may not support them and a patched version is needed ([DEV guide](https://dev.to/gary_yan_86eb77d35e0070f5/how-to-install-and-configure-ltx-2-gguf-models-in-comfyui-complete-2026-guide-1d3m)) [unverified].
- **VRAM claims conflict:** about 32 GB for BF16, 16 GB FP8, 10 GB NVFP4 in one guide ([NVIDIA RTX guide for LTX-2](https://www.nvidia.com/en-gb/geforce/news/rtx-ai-video-generation-guide/) was in the results but I did not open it); another says it runs on 6 GB through WanGP, which is not ComfyUI ([Telegram post](https://t.me/s/rStableDiffusion/62682)) [unverified]. A Medium piece pushes back on 8 GB claims for LTX-2.5 ([Medium](https://medium.com/@creativeaininja/ltx-2-5-what-lightricks-open-weights-video-model-actually-does-and-how-to-run-it-a17bad9664fd)). Verdict: **LTX is a "test later" item on 8 GB, not the first choice.**

### 2.3 Hunyuan Video 1.5

- 8.3B parameters, Tencent Hunyuan Community License; model card says minimum 14 GB with offloading ([Hugging Face](https://huggingface.co/tencent/HunyuanVideo-1.5)). The ComfyUI tutorial frames it for 24 GB ([ComfyUI docs](https://docs.comfy.org/tutorials/video/hunyuan/hunyuan-video-1-5)). One outlet says the licence excludes the EU, UK and South Korea ([AlphaSignal](https://alphasignal.ai/news/tencent-s-hunyuanvideo-1-5-shrinks-open-video-ai-to-fit-14-gb-gpus?lid=8BGOljkLWmnQCRAV)) [unverified]; read the licence text. **Not recommended for this laptop.**

### 2.4 AnimateDiff

I did not research AnimateDiff in this pass. It is an older SD1.5-based approach and I have no sourced figures for sizes, times or licences. [not researched]

### 2.5 Environment risk

Python 3.14 is very new. Whether ComfyUI, PyTorch builds for Blackwell laptop GPUs and custom nodes support it was not researched. Plan on a separate Python (3.11 to 3.12 is the usual range for such stacks) in a venv or the official ComfyUI portable build rather than the system Python. [unverified, my judgement]

---

## 3. Character consistency for anime

What the sources support:

- Cloud Kling 4.0: pass up to 10 reference images and up to 5 reference videos, referenced in the prompt as `@Image1`, `@Video1` ([Segmind](https://blog.segmind.com/kling-4-0-api-on-segmind-text-image-reference-and-edit-with-real-costs/)). Kling 3.0 builds reusable characters through "Elements" ([Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos-which-ai-model-wins-in-2026)).
- Veo has "ingredients" and first/last frame ([Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos-which-ai-model-wins-in-2026)).
- Local Wan 2.2: first-last-frame workflow `video_wan2_2_14B_flf2v` ([ComfyUI docs](https://docs.comfy.org/tutorials/video/wan/wan2_2)).
- LoRA training on 8 GB: musubi-tuner recommends 24 GB or more for video, about 12 GB for images ([musubi-tuner discussion](https://github.com/kohya-ss/musubi-tuner/discussions/455)). AI Toolkit's Wan 2.2 14B example targets 24 GB with 4-bit quantization and num frames = 1 ([RunComfy guide](https://www.runcomfy.com/trainer/ai-toolkit/wan-2-2-t2v-14b-lora-training)). A community trainer claims 12 GB works ([Hugging Face](https://huggingface.co/akikoujin/WanVideo-LowVRAM-TwinEngine-Trainer-v5.7)) [unverified]. **No source confirms Wan video LoRA training on 8 GB.** The safest local route is image-only (num frames = 1) at low resolution, or train on a rented GPU.

### 3.1 Step list A: cloud consistency (recommended)

1. Draw or generate a **character sheet**: front, three-quarter, side, back, plus 3 expressions, flat background, same lighting. Use Krita for cleanup. (Method is standard practice; I did not find a source that quantifies it.)
2. Pick 3 to 6 of those as references. Kling 4.0 accepts up to 10 ([Segmind](https://blog.segmind.com/kling-4-0-api-on-segmind-text-image-reference-and-edit-with-real-costs/)).
3. Write a short fixed "identity line" (hair, eyes, outfit colours, accessories) and paste it verbatim into every prompt.
4. Generate the **start frame** of each shot as a still (image model or Roblox render), not by text-to-video.
5. Use image-to-video with an explicit last frame where the model supports it (Kling 4.0).
6. Chain shots: take the last frame of clip N, clean it in Krita, and use it as the first frame of clip N+1. This is "first/last-frame chaining". Drift accumulates, so reset to the sheet every 2 to 3 shots.
7. Avoid the failure modes the Elser AI review names: fast turns, occlusion, complex hand contact, multiple characters crossing ([Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos-which-ai-model-wins-in-2026)).
8. Log the seed, prompt and reference set per shot for reruns.

### 3.2 Step list B: local consistency on 8 GB

1. Build the sheet as above.
2. Generate start and end stills in an image workflow. IP-Adapter is a common method here but I did not retrieve a source on SDXL/anime IP-Adapter quality [not researched].
3. Run `video_wan2_2_14B_flf2v` with a Q4 GGUF at the small default size, 81 frames ([ComfyUI docs](https://docs.comfy.org/tutorials/video/wan/wan2_2)).
4. If drifting, shorten the clip and chain rather than extending.
5. Optional: train an image LoRA of the character on a cloud GPU rather than on this laptop (see the cost article [Spheron](https://www.spheron.network/blog/fine-tune-flux2-wan-lora-cost-gpu-cloud-2026/); not read).

---

## 4. Prompt formats and five worked examples

**No source I found documents prompt recipes for smear frames or impact frames.** A prompt-library entry shows only a generic sword-clash template ([Techpresso](https://academy.techpresso.co/prompts/wan-prompts)), and the Veo caveat (add "2D", protect the style) comes from [Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos-which-ai-model-wins-in-2026). Everything below is **my own untested template**, written to be tried on a first-frame image. [unverified]

Format that tends to work with these models (general structure, from vendor guides such as [Alibaba's prompt guide](https://help.aliyun.com/en/model-studio/text-to-video-prompt)): subject plus identity line, action in time order, camera, style lock, negatives where supported.

Style lock to append to all: `2D hand-drawn anime, flat cel shading, clean linework, limited animation, no 3D render look, no photorealistic texture, held poses`.

1. **Fist fight exchange (Kling 4.0, I2V, first and last frame).**
   `@Image1 is the red-haired swordsman. Two beats: he steps in and throws a straight punch, the opponent blocks and skids back two metres. Camera low side tracking, quick push-in on the contact. Hold the impact pose for 3 frames. [style lock]`
2. **Transformation (Kling 4.0 or Veo 3.1).**
   `The character crouches, clenched fists, hair lifting. Energy lines rise from the ground, white flash covers the frame for 4 frames, then reveals the second form from the reference sheet (@Image2). Camera slow push-in, then snaps back. [style lock]`
3. **Smear frame (Wan 2.2 FLF2V).** Set the first frame as the wind-up and the last frame as the end of the swing. `Sword swing with a single stretched motion smear on the blade arc, one-frame distortion, then crisp follow-through pose. [style lock]` Smear behaviour is something the model may or may not reproduce; plan to build the smear in post (ffmpeg or Krita) if it does not.
4. **Impact frame (hybrid).** Generate the hit pose with the model, then **hand-make the impact frame**: 1 to 2 frames of inverted or high-contrast black and white with radial speed lines, inserted in Blender's sequencer or ffmpeg. Models have no documented reliable control for this. [unverified]
5. **Dialogue cutscene (Seedance with audio reference).** `Medium close-up, @Image1 speaks to camera, subtle head tilt, blinking, wind in hair, eyes stay on lens, background held static.` Use an audio clip as input as Seedance accepts it ([Elser AI](https://www.elser.ai/blog/kling-vs-seedance-vs-veo-for-anime-videos-which-ai-model-wins-in-2026)).

Tip with a source: Wan's last-frame feature works as a visual target that motion steers toward and requires a first frame ([Scenario](https://help.scenario.com/en/articles/wan-2-2-models-the-essentials/)); write the prompt so the transition between the two end frames is as smooth as possible ([Telegram note](https://t.me/s/rStableDiffusion/62682)) [unverified].

---

## 5. Post-production

- **Interpolation (RIFE):** RIFE is the ECCV 2022 method ([GitHub](https://github.com/megvii-research/ECCV2022-RIFE), [paper](https://arxiv.org/abs/2011.06294v8)). The repo notes its v4.7 to 4.10 models were optimized for anime scenes. A Practical-RIFE issue says 4.7 has fewer artifacts than 4.6 but the remaining ones tend to be worse ([issue 34](https://github.com/hzwer/Practical-RIFE/issues/34)). Brightness flicker is a known issue across interpolators in a Topaz forum thread ([Topaz forum](https://community.topazlabs.com/t/discussion-about-frame-interpolation/40230?page=2)). Anime is usually animated "on twos" (12 distinct drawings per second); interpolating it to 60 fps often looks wrong [unverified, general knowledge]. For a trailer, interpolate only the Wan clips from 16 fps to 24 fps, or do nothing and retime. Test v4.6 vs 4.7+ on one clip.
- **Upscaling:** Real-ESRGAN `realesr-animevideov3` is the model built for anime video, x4 with x1 to x3 usable ([model docs](https://www.github.com/cdkutusu1/Real-ESRGAN/blob/master/docs/anime_video_model.md), [guide](https://mintlify.com/xinntao/Real-ESRGAN/guides/anime-videos)). The script can call ffmpeg itself; if multi-process ffmpeg errors occur, extract frames first (same sources). Your install in `D:/Assets/06 Libraries` was not inspected by me. Check that this specific model file is present before relying on it.
- **Flicker cleaning:** I found no sourced fix. Practical options (my judgement, [unverified]): temporal median or deflicker filter in ffmpeg, regenerate with a fixed first frame, or paint over problem frames in Krita. Test on one clip before batch processing.
- **Audio:** Kling 4.0 on Segmind always returns stereo AAC with generated dialogue and SFX and has no switch to disable it ([Segmind](https://blog.segmind.com/kling-4-0-api-on-segmind-text-image-reference-and-edit-with-real-costs/)). For a trailer, replace or remix audio in your editor so music and voices are licensed and consistent. Blender's sequencer ([blender-video-editing skill](file:///C:/Users/Eriol/.claude/skills)) can do the assembly [unverified path].
- **Pipeline sketch:** generate -> pick keeper -> RIFE only if needed -> Real-ESRGAN anime model -> deflicker -> hand-made impact frames and smears -> edit with licensed audio -> ffmpeg encode.

---

## 6. How studios and indie animators mix AI with hand-drawn keys

What has been accepted and what has been punished, from reported cases:

- **Netflix and Wit Studio, "The Dog and the Boy" (2023):** AI-generated backgrounds, justified by a labour shortage, drew heavy criticism that it avoided paying artists ([Fortune](https://fortune.com/2023/02/02/netflix-japan-ai-anime-backlash-labor-shortage/), [Kotaku](https://kotaku.com/netflix-ai-anime-wit-studio-dog-and-boy-spy-family-1850062043)).
- **Toei Animation (2025):** investor material described AI for storyboards, layouts, backgrounds, colouring and in-betweens; backlash followed and Toei edited the slide, denying current use but still expecting to introduce it ([Anime Corner](https://animecorner.me/toei-animation-ai-backlash-denies/)).
- **Wit Studio, "Ascendance of a Bookworm" (April 2026):** viewers spotted generative AI in the opening; the studio apologized after an internal investigation and said the opening would be replaced ([GamesRadar](https://www.gamesradar.com/entertainment/anime-shows/attack-on-titan-studio-apologizes-and-heads-back-to-the-drawing-board-after-using-generative-ai-in-an-anime-opening/)).
- **Pattern:** disclosure plus replacing human key art is what triggers backlash. A Netflix Pokemon producer argues that not using AI for animation is "inhumane" ([Creative Bloq](https://www.creativebloq.com/ai/ai-art/not-using-ai-for-animation-is-inhumane-netflix-pokemon-producer-says)), showing the industry is split. I found no source on indie animators' norms [not researched].
- **Safest practice for a Roblox dev** (my judgement): human-authored character design and key poses; AI for in-between motion, background plates and drafts; disclose AI use in credits or description. The [Roblox generative AI page](https://create.roblox.com/docs/generative-AI) says creators are responsible for what they deliver, even if AI-generated.

---

## 7. Licensing and platform policy risk

### 7.1 Roblox

- Independent advertising must be clearly identified as advertising and must not mimic Roblox's own disclosure labels ([Roblox ad standards](https://create.roblox.com/docs/production/promotion/comply-with-advertising-standards)).
- The Advertising Integrations Policy (formerly Independent Ads Policy) changed, with a stated effective date of 2026-05-04; non-compliance can mean content removal or account suspension ([DevForum](https://devforum.roblox.com/t/new-advertising-policies-standards/4527365)).
- I found **no Roblox rule specifically labelling AI-generated video ads or trailers**. Check the pages above directly before launching a paid ad.

### 7.2 Tool licences

- **Kling:** paid plans reportedly carry commercial rights and watermark removal; free output is personal use and watermarked ([License.org](https://licenseorg.com/blog/ai-video-licensing-2026), secondary). A HackerNoon checklist says the opposite for commercial use ([HackerNoon](https://hackernoon.com/can-you-use-ai-generated-video-commercially-heres-the-checklist-tool-by-tool)). One guide says Kling's terms require AI labelling [unverified]. Read the official [Kling user policy](https://kling.ai/docs/user-policy) before a paid ad.
- **Wan 2.2:** Apache 2.0, commercial OK (see section 2.1).
- **LTX-2.x:** free commercial under USD 10M revenue (section 2.2).
- **Hunyuan 1.5:** custom licence with possible regional exclusions (section 2.3).
- **Veo, Seedance, Runway:** I did not read their terms. [not researched]
- **IP risk:** the sources did not cover copyright rules for AI output or anime-lookalike content. Avoid prompting "in the style of" named series or characters. [my judgement]
- **US copyright:** I did not research whether AI-only video is copyrightable. Hand-made key art and edits strengthen your claim. [not researched]

---

## 8. Recommendations

### 8.1 Ranked

**Best cloud option: Kling 4.0** (via Kling directly or a reseller). Reasons: first plus optional last frame, up to 10 reference images and 5 reference videos, 3 to 30 s clips, native audio, API pricing published at 720p $0.1661/s and 1080p $0.2487/s ([Segmind](https://blog.segmind.com/kling-4-0-api-on-segmind-text-image-reference-and-edit-with-real-costs/)). Backups: Seedance 2.5 for music-driven trailers, Veo 3.1 Lite or Fast for cheap drafts. Do not wait for "Kling 4.5".

**Best local option: Wan 2.2 in ComfyUI** with 14B I2V or FLF2V in Q4 GGUF plus a speed LoRA, falling back to the 5B TI2V model if memory-bound. Apache 2.0 licence and documented templates make it the safest legal and technical choice. LTX-2.5 is second to test; Hunyuan 1.5 is not suited to 8 GB.

### 8.2 Ten-step setup plan for a Claude

| # | Step | Needs Daniel's approval? |
|---|---|---|
| 1 | Re-verify Kling 4.0 prices and the official commercial-use and AI-label clauses on kling.ai pages. Read only. | No |
| 2 | Inspect `D:/Assets/06 Libraries` for Real-ESRGAN, confirm `realesr-animevideov3` exists, and list ffmpeg and RIFE availability. Read only. | No |
| 3 | Write one-page character sheet and identity-line template for the game's main character using existing assets. | No |
| 4 | Create a cloud account and add a payment method (Kling or reseller). | **Yes** (account creation and spending) |
| 5 | Set a monthly spend cap, and generate 3 test shots with the five prompts in section 4. Log cost per keeper. | **Yes** (spends money) |
| 6 | Pick a Python 3.11 or 3.12 venv or the official ComfyUI portable build, outside the system Python. Check Blackwell GPU wheel support from official docs first. | No for research; **Yes** to install |
| 7 | Download Wan 2.2 5B, then 14B Q4 GGUF, the ComfyUI-GGUF node and the speed LoRA; scan any custom node and workflow with SkillSpector first (per CLAUDE.md). Needs disk space of tens of GB (sizes unverified). | **Yes** (download and install) |
| 8 | Run one 81-frame test clip at the small default size, and record the time on this laptop. | **Yes** (long GPU run) |
| 9 | Build the post chain: Real-ESRGAN anime model, optional RIFE, ffmpeg deflicker, hand-made impact frames. Test on one clip. | No (after step 7 approval) |
| 10 | Write a short policy note: disclosure line for AI use, Roblox ad labelling check, and commit the findings to the brain-backup repo. | No for notes; **Yes** before publishing any ad |

---

## 9. Gaps and warnings

- Not researched: Runway and Vidu pricing and anime quality, AnimateDiff, IP-Adapter for anime, Veo/Seedance/Runway terms, AI-video copyright status, indie animator norms.
- Independent benchmarks were not found; most comparisons come from vendors (Flixly, Elser AI, Atlas Cloud, WaveSpeed, Segmind, Scenario). Treat the rankings as hypotheses to confirm with your own 3-shot test.
- Model names conflict across sources (Seedance 2.0 vs 2.5, Kling 3.0 vs 4.0, LTX-2 vs 2.5). Always record the exact model slug when generating.
- No prices or times above were measured by me. Derived numbers (section 1.3) are arithmetic on quoted prices.
