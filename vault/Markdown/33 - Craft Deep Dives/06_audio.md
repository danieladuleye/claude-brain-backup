---
tags: [research, deep-dive, game-audio, sfx, music, mixing, roblox-audio, fmod, wwise, ai-audio, verification]
status: findings
date: 2026-12-15
---

# 06 Game audio: how a deaf agent designs, verifies and ships sound

Scope: sound effects, UI sounds, music, mixing and implementation (Roblox Audio API, FMOD/Wwise
concepts), for a Claude agent that **cannot hear** but can run Python, ffmpeg and audio models.

Research only: nothing was installed or run. Licences and star counts come from the pages cited;
anything marked **[unverified]** came from a secondary source or a mirror, or could not be checked.
The web-search budget ran out near the end, so a few licences (AudioLDM2 weights, Tango, AudioGen
weights, pyloudnorm, Essentia, pyo, ThinkSound) are still open (see section 6).

Existing local skill: `~/.claude/skills/audio-design/SKILL.md` already covers buses, dB sliders,
ducking, SFX variation, beat sync and the -24/-18 LUFS targets for Godot, Unity and FMOD/Wwise. It has
**no Roblox Audio API section and no way for the agent to check its own audio without hearing it**.
Those two gaps matter most and are what this report fills.

---

## 1. How an agent that cannot hear designs and verifies audio

The idea: replace the ear with three kinds of check. **(a) Numeric measurements**: loudness, peaks,
transients and spectrum, which are exact. **(b) Learned scorers**: does the sound match the text,
is it good quality. **(c) Audio-language models used as critics**: listeners that describe the
sound in words. Gate every asset on (a), rank options with (b) and catch wrong content with (c).

### 1a. Objective metrics (exact; the agent can trust them)

| Metric | Tool | What it catches | Typical gate |
|---|---|---|---|
| Integrated loudness (LUFS), loudness range (LRA), true peak (dBTP) | `ffmpeg -af ebur128=peak=true` (BS.1770), already in the local audio-design skill | too loud or too quiet, intersample clipping | per-category LUFS (section 3), true peak at or below -1 dBTP |
| Sample peak / clipping | numpy: count samples with \|x\| >= 0.999, runs of 3 or more | digital clipping | 0 clipped runs |
| Noise floor | RMS of the quietest 10% of frames (librosa `rms`) | hiss, generator noise beds | below -60 dBFS for UI and SFX |
| Leading silence / onset | `librosa.onset.onset_detect`, first frame above -50 dBFS | sluggish UI clicks, latency | onset within 5 ms for UI and impacts |
| Transient sharpness | peak-to-RMS crest over the first 30 ms; rise time from 10% to 90% of envelope | soft "mushy" hits | short rise time for impacts and clicks |
| Spectral centroid / rolloff | `librosa.feature.spectral_centroid`, `spectral_rolloff` | too dark or too harsh, layers fighting the same band | compare against reference sounds of the same category |
| Tail / length | point where the envelope falls below -60 dB | long tails smearing UI | UI under ~100–300 ms |
| Loop seam | sample discontinuity and RMS/spectral delta between the last and first 50 ms | clicks at loop points | near-zero step, matched spectra |
| DC offset, mono compatibility | mean of samples; L+R cancellation | thumps, phasey stereo | |

Why the first 10–30 ms matter: practitioners say that window "decides most of the impression", so
trim leading silence and use only a click-preventing fade-in
([soundi.si](https://soundi.si/en/guide/sfx-design-tips.html)). Long reverb tails smear UI sounds
together ([soundi.si](https://soundi.si/en/guide/sfx-design-tips.html)), and sounds that survive
heavy repetition are "usually under about 100 ms" and avoid harsh highs
([flukz.org](https://flukz.org/devlog/ui-menu-sound-design-shmup/), practitioner blog).

### 1b. Learned quality and prompt-match scorers

- **CLAP score** (LAION-CLAP, licence **CC0-1.0**, ~1.4k stars as of a Nov 2024 snapshot
  [unverified count]; [ecosyste.ms](https://awesome.ecosyste.ms/projects/github.com%2FLAION-AI%2FCLAP),
  [GitHub](https://github.com/LAION-AI/CLAP)). This is the cosine similarity between the audio and
  the prompt text. Use it to **rank candidates** ("does this sound like a metal sword clang?"), not
  as an absolute quality bar.
- **Meta Audiobox Aesthetics** (`facebookresearch/audiobox-aesthetics`, 791 stars, mostly **CC-BY
  4.0** with MIT parts, so commercial use is OK with attribution;
  [GitHub](https://github.com/facebookresearch/audiobox-aesthetics),
  [paper](https://arxiv.org/abs/2502.05139)). It scores four axes: Production Quality (PQ),
  Production Complexity (PC), Content Enjoyment (CE) and Content Usefulness (CU). It works on
  speech, music and sound effects. CLI: `audio-aes input.jsonl --batch-size 100`. Scores appear to
  run 1–10 (inferred from sample output [unverified]). This is the best single "is it good"
  number for a deaf agent: gate on PQ, track CE.
- **PAM** (Microsoft, Interspeech 2024). A no-reference score in 0..1 from CLAP similarity against
  the paired prompts "the sound is clear and clean" and "the sound is noisy and with artifacts".
  It needs no reference set and correlates with human ratings across text-to-audio, text-to-music
  and TTS ([arXiv 2402.00282](https://arxiv.org/abs/2402.00282)). Cheap, and a good second opinion
  next to Audiobox.
- **FAD (Fréchet Audio Distance)** via **fadtk** (Microsoft, MIT;
  [PyPI](https://pypi.org/project/fadtk/), [GitHub](https://github.com/microsoft/fadtk)). It
  compares a *set* of generated sounds with a reference *set* (for example 50 pro UI clicks from
  Kenney or Sonniss). Use it to judge a whole SFX batch or style, not single clips. Supports
  CLAP-LAION and MS-CLAP embeddings.

### 1c. Audio-language models as critics (the agent's "ears")

- **Qwen3-Omni-30B-A3B-Captioner**: open weights, **Apache 2.0**. Takes audio only and writes a
  detailed, low-hallucination caption covering speech, environmental sounds, music and "cinematic
  sound effects". It handles one clip per call, accepts no text prompt, and its detail drops on
  long clips ([HF card](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Captioner),
  [GitHub](https://github.com/QwenLM/Qwen3-Omni)). Best use: **blind check**. Generate "wooden
  door creak", caption it without the prompt, then have Claude judge whether the caption matches
  the intent. It needs a large GPU or the Alibaba Cloud API
  ([docs](https://www.alibabacloud.com/help/en/model-studio/qwen3-omni-captioner)).
- **Qwen3-Omni Instruct/Thinking** (Apache 2.0) can be *asked questions* ("is there a click at the
  start?", "does it sound like plastic or metal?"), unlike the captioner.
- **Gemini API audio understanding**: understands non-speech sounds (birdsong, sirens), accepts
  MM:SS timestamps to analyse segments, costs 25 tokens per second of audio
  ([docs](https://ai.google.dev/gemini-api/docs/audio)). Timestamped SFX event detection is not
  documented, so test it first [unverified].
- Qwen2-Audio and SALMONN are older predecessors. Prefer Qwen3-Omni (newer, Apache 2.0); not
  re-researched here.
- **Critic rule**: a single ALM verdict is noisy. Use 2-of-3 agreement (captioner match + CLAP
  rank + Audiobox PQ) before accepting a sound, and always run the exact checks in 1a first.

### 1d. Procedural synthesis in code (the agent can design exactly what it cannot hear)

- **pyfxr** (lordmauve): Cython sfxr for Python, pip-installable, prebuilt for Windows
  ([GitHub](https://github.com/lordmauve/pyfxr)). Licence not checked [unverified]. sfxr presets
  (pickup, laser, explosion, powerup, hit, jump, blip) are parameter recipes, which makes them
  ideal for a deaf agent: deterministic, small, easy to vary.
- **jsfxr** (chr15m): JS port with presets and a library on npm
  ([GitHub](https://github.com/chr15m/jsfxr)). **gofxr** is bit-exact with jsfxr, so parameter
  strings carry across ([pkg.go.dev](https://pkg.go.dev/github.com/domano/gofxr)).
- **Spotify Pedalboard**: GPLv3, ~4.9k stars [snapshot, unverified current]. Studio-grade
  effects (compressor, EQ, reverb, distortion, pitch shift, limiter) and VST3/AU hosting from
  Python ([GitHub](https://github.com/spotify/pedalboard),
  [ecosyste.ms](https://repos.ecosyste.ms/hosts/GitHub/repositories/spotify%2Fpedalboard)). GPL
  covers the *tool*; rendered WAVs are not code, so outputs are fine to ship (standard reading,
  not legal advice).
- **DawDreamer**: GPLv3, ~0.8–1k stars. Python DAW: FAUST DSP, VST instruments and effects,
  automation, rendering offline ([GitHub](https://github.com/DBraun/DawDreamer),
  [paper](https://arxiv.org/abs/2111.09931)). FAUST code is plain text, so an LLM can write a
  synth and render it headless.
- **pyo** (DSP in Python) is a valid option too; licence not checked this session [unverified].
- Plain **numpy/scipy** is enough for UI blips, sine/FM chimes, filtered-noise whooshes and
  layered impacts.

### 1e. Papers on LLM and AI agents making sound

- **WavJourney** (Audio-AGI, 2023/TASLP 2025): the LLM writes an *audio script* (structured
  JSON timeline of speech, music and SFX with volumes and timing), which is compiled into code
  that calls TTS, TTA and TTM models and mixes the result. A compositional, explainable pipeline
  ([arXiv 2307.14335](https://arxiv.org/abs/2307.14335),
  [GitHub](https://github.com/Audio-AGI/WavJourney)). Licence: HF Space says CC-BY-NC-ND-4.0
  [unverified for the repo]. **Copy the idea, not the code.**
- **CTAG** (MIT Media Lab, ICML 2024): optimizes the 78 parameters of a virtual modular synth
  (SynthAX, JAX) with evolution strategies to **maximize CLAP similarity to a prompt**, about 300
  iterations; produces identifiable, "artistic" sound sketches
  ([arXiv 2406.00294](https://arxiv.org/abs/2406.00294)). **This is the most important pattern
  for a deaf agent**: synth parameters, CLAP as fitness, no ears needed.
- **SonicRAG** (2025): an LLM retrieves sounds from SFX libraries and recombines them with a
  mixer script, controlling loudness, onset, pitch and duration
  ([arXiv 2505.03244](https://arxiv.org/html/2505.03244v1)). This is the "library + layering
  agent" pattern.
- **LVAS-Agent** (EMNLP 2025): multi-agent video-to-audio; a Designer agent plans foreground and
  background sounds and volumes, a Generator agent refines them
  ([ACL Anthology](https://aclanthology.org/2025.emnlp-main.1133.pdf)).
- **Foley Agent** (2025): LLM-driven automatic sound design and mixing for silent video
  ([Springer](https://link.springer.com/chapter/10.1007/978-981-96-2681-6_13)).
- **SonicMaster** (AMAAI, 2025/ICML 2026, Apache-2.0): text-controlled music restoration and
  mastering ("reduce reverb", "clean distortion"), plus an automatic mastering mode
  ([arXiv 2508.03448](https://arxiv.org/abs/2508.03448),
  [project](https://amaai-lab.github.io/SonicMaster)). Useful as a final polish step for
  generated music.
- AudioGPT and LLM2Fx were not found within the search budget [open].

---

## 2. Tools, repos and models

### Text-to-SFX

| Model | Licence / commercial | Notes |
|---|---|---|
| **ElevenLabs Sound Effects** (API, now `eleven_text_to_sound_v3`) | paid API; commercial terms by plan not confirmed [unverified] | 0.1–30 s per generation, seamless looping mode, 40 credits/s when duration is set ([docs](https://elevenlabs.io/docs/overview/capabilities/sound-effects)). Official MCP: `elevenlabs/elevenlabs-mcp` with a `text_to_sound_effects` tool ([GitHub](https://github.com/elevenlabs/elevenlabs-mcp)). |
| **Stable Audio 3.0 Small SFX** (May 2026), 459M params, sound effects only, on-device | Stability AI Community License: free commercial use under $1M annual revenue ([Stability](https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models), [HF medium](https://huggingface.co/stabilityai/stable-audio-3-medium), [MarkTechPost](https://www.marktechpost.com/2026/05/26/stability-ai-releases-stable-audio-3-a-family-of-fast-latent-diffusion-models-for-audio-generation-and-editing/)) | LoRA training docs released. Check the SFX card's licence directly [unverified]. |
| **Stable Audio Open 1.0** | Community License, commercial under $1M revenue ([HF](https://huggingface.co/stabilityai/stable-audio-open-1.0), [licence](https://stability.ai/license)) | Better at SFX and field recordings than music. |
| **MMAudio** (CVPR 2025) | code **MIT** ([HF card](https://huggingface.co/hkchengrex/MMAudio), [GitHub](https://github.com/hkchengrex/MMAudio)); weights mirrored as CC0 on Illinois Databank [unverified] | Video+text to audio, synced. Good for "sound this animation clip". Tested on Ubuntu only. |
| **HunyuanVideo-Foley** (Aug 2025) | Tencent Hunyuan Community License; **not valid in EU, UK, South Korea** ([NOTICE](https://huggingface.co/tencent/HunyuanVideo-Foley/blob/main/NOTICE), [GitHub](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley)) | High-fidelity video-to-Foley. |
| **TangoFlux** | **non-commercial, research only** ([licence](https://huggingface.co/declare-lab/TangoFlux/blob/main/LICENSE.md)) | Do not ship outputs. |
| **AudioLDM2** | 2.7k stars; licence of code and weights not stated on the repo page ([GitHub](https://github.com/haoheliu/AudioLDM2)) [unverified, likely non-commercial] | Avoid for shipping until checked. |
| **AudioGen** (AudioCraft) | AudioCraft weights are **CC-BY-NC 4.0** ([model card](https://facebookresearch.github.io/audiocraft/model_cards/MUSICGEN_MODEL_CARD.html)); AudioGen assumed the same [unverified] | Non-commercial. |

### Music models

| Model | Licence | Status |
|---|---|---|
| **ACE-Step v1** (May 2025) | **Apache 2.0**, commercial OK ([HF](https://huggingface.co/ACE-Step/ACE-Step-v1-3.5B), [ComfyUI docs](https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1)) | v1.5 (Jan 2026): MIT or Apache per mirrors, check the official repo [unverified]. Best open choice for game BGM. |
| **YuE v1** | Apache 2.0 since 2025-01-30; outputs can be monetized with credit to HKUST/M-A-P ([HF](https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot/blob/main/README.md)) | **YuE2 weights reportedly CC-BY-NC 4.0** [unverified]. Lyrics-to-song. |
| **Stable Audio 3.0 Small/Medium** | Community License (<$1M) | Up to ~6 min tracks; Large is enterprise only ([TechCrunch](https://techcrunch.com/2026/05/20/stability-ai-release-a-new-audio-model-that-can-create-six-minute-songs/)). |
| **MusicGen** | code MIT, weights **CC-BY-NC 4.0** ([card](https://facebookresearch.github.io/audiocraft/model_cards/MUSICGEN_MODEL_CARD.html)) | Non-commercial: research only. |
| **Suno** | Warner settled and licensed it (Nov 2025); downloads now need a paid plan with caps; current models to be deprecated for licensed ones in 2026; **UMG and Sony still suing** ([Billboard](https://billboard.com/pro/suno-warner-music-sign-ai-licensing-deal-settle-lawsuit/), [MBW](https://www.musicbusinessworldwide.com/warner-music-group-settles-with-suno/)) | Legal risk is still open. Read the plan terms before shipping. |
| **Udio** | Pivoted to a fan-engagement platform after UMG/WMG deals; **users can no longer download creations** ([TechCrunch](https://techcrunch.com/?p=3070646)) | Not usable as a game-music source. |

### Free SFX libraries

- **Kenney audio** (UI Audio 50 files, Interface Sounds 100 files): **CC0**, commercial OK
  ([UI Audio](https://www.kenney.nl/assets/ui-audio),
  [Interface Sounds](https://kenney.nl/assets/interface-sounds)). The best reference set for UI
  sounds and for FAD.
- **Freesound**: per-sound licence (CC0, CC-BY or CC-BY-NC). API filter
  `filter=license:"Creative Commons 0"`; previews work without OAuth, originals need OAuth2
  ([API docs](https://freesound.org/docs/api/resources_apiv2.html)). Always store each sound's
  licence field.
- **Sonniss #GameAudioGDC bundles**: royalty-free, commercial use OK, **no AI training**, no
  republishing raw files ([licenseorg](https://licenseorg.com/guide/music-audio/sonniss),
  [BPB 2024](https://bedroomproducersblog.com/2024/06/27/sonniss-gdc-2024/),
  [BPB 2026](https://bedroomproducersblog.com/2026/03/16/sonniss-gdc-2026-bundle/)). The
  authoritative terms page is sonniss.com/gdc-bundle-license [not fetched]. **Do not use it as
  LoRA or fine-tune data.** Using it as a FAD reference *set* is a grey area; treat that as
  needing Daniel's decision.

### Python libraries and agent tooling

- ffmpeg `ebur128` (LUFS, LRA, true peak); librosa (onsets, centroid, rolloff, RMS); numpy/scipy;
  Pedalboard (GPLv3); DawDreamer (GPLv3); pyfxr; fadtk (MIT); laion-clap (CC0);
  audiobox-aesthetics (CC-BY 4.0).
- MCP: official **ElevenLabs MCP** (above). No dedicated "audio QA" Claude skill was found;
  that is the gap to build (action #1).

---

## 3. Veteran knowledge (what 30 years teaches)

**Layering and transients**
- Build impacts in three layers: **attack** (short, high-frequency click), **body** (low and
  low-mid thump), **tail** (debris or room). EQ so the layers do not overlap: cut highs on the
  body and lows on the attack. Start the attack a few ms before the body
  ([soundi.si](https://soundi.si/en/guide/sfx-design-tips.html)).
- Small timing shifts between transient and body layers change perceived size and punch more
  than heavy processing does ([Lior Ortega](https://www.liortega.com/post/first-person-shooter-gun-sound-design),
  practitioner).
- Weapon anatomy: mechanics, low end, close detail, far detail, tail. The player's weapon needs
  its own frequency space in fights ([Splice](https://splice.com/blog/?p=16617)). Pros layer
  heavily and reshape gun tails ([A Sound Effect, recording weapons](https://www.asoundeffect.com/recording-weapons/)).

**Variation and randomization**
- 2–5 variations for frequently played sounds; playback randomization of a few percent pitch and
  1–3 dB volume; keep ranges modest ([soundi.si](https://soundi.si/en/guide/sfx-design-tips.html)).
  The Game Audio Strategy Guide puts it at ~2 dB and a few cents
  ([excerpt](https://dokumen.pub/the-game-audio-strategy-guide-a-practical-course-1138498335-9781138498334.html)).
- Pitch alone still sounds like the same sample, so combine it with sample variation
  ([Game Developer](https://www.gamedeveloper.com/audio/how-to-make-a-casual-mobile-game---designing-sounds-and-music)).
- **Do not randomize UI button sounds** much: it makes the UI feel inconsistent (Game Audio
  Strategy Guide, above).

**UI sound rules**
- Short (often under 100 ms for repeated clicks), no harsh highs, sit quieter than gameplay SFX,
  2–3 near-identical takes for repetition
  ([flukz](https://flukz.org/devlog/ui-menu-sound-design-shmup/)).
- Put weight in the mids, because phone and laptop speakers lose lows. Check at low volume on
  small speakers ([soundi.si](https://soundi.si/en/guide/sfx-design-tips.html)). Most Roblox
  players are on mobile, so this matters.
- Consistent sound family: a positive/negative pair (confirm higher and rising, cancel lower and
  falling) and the same timbre across the menu set. This is common practice
  [no single citation found].

**Loudness targets**
- Sony: console **-24 LUFS ±2**, mobile/portable **-18 LUFS ±2**, max **-1 dBTP**
  ([Audiokinetic via search](https://audiokinetic.com/en/mastering-a-game-with-wwise-part1);
  ITU [BS.2434](https://www.itu.int/dms_pub/itu-r/opb/rep/R-REP-BS.2434-2018-PDF-E.pdf) gives the
  same −24/−18).
- IESD/GANG: console -24, **mobile -16 LUFS**
  ([IESD PDF](https://www.audiogang.org/wp-content/uploads/2015/04/IESD-Mix-Ref-Levels-v03.02.pdf));
  Meta Quest -16 ([Meta](https://developers.meta.com/horizon/documentation/unity/audio-loudness-meter-overview/)).
- **Roblox recommendation for this project** (mostly mobile): target the overall mix at **-16 to
  -18 LUFS** integrated, -1 dBTP. Asset-level starting points (a working convention to refine, not
  a published standard [unverified]): UI one-shots peak around -12 to -9 dBFS, gameplay one-shots
  normalized so short-term loudness of the hit sits 3–6 LU above music, music bed around -20 to
  -18 LUFS, ambience -26 to -22 LUFS.
- These are *session* targets measured over minutes of play, not per-file. Per file, match
  loudness within a category so the in-engine volumes stay meaningful.

**Mixing and priority**
- Overwatch "Play by Sound" (GDC 2016, Lawlor and Neumann): tried HDR audio but rejected it
  because "the loudest sound wins". They built an **importance system** that raises the
  footsteps and abilities of your greatest threat (who is aiming at you, distance) and dims
  everything else ([GDC Vault](https://gdcvault.com/play/1023010/Overwatch-The-Elusive-Goal-Play),
  [PC Gamer](https://pcgamer.com/how-overwatch-uses-sound-to-pinpoint-threats-you-cant-see)).
  **The lesson: mix by gameplay importance, not by loudness.**
- HDR audio (DICE, GDC 2009) is in effect a limiter on logical voice loudness; Wwise exposes HDR
  Threshold and Ratio ([Audiokinetic HDR](https://www.audiokinetic.com/en/blog/wwise-hdr-overview-and-best-practices-for-game-mixing),
  [Designing Sound](https://designingsound.org/2013/06/finding-your-way-with-high-dynamic-range-audio-in-wwise/)).
- Voice management: playback limits plus priority per actor-mixer or bus; "Kill if finite else
  virtual" for most sounds ([Audiokinetic](https://www.audiokinetic.com/en/how-to-get-a-hold-on-your-voices-optimizing-for-cpu-part-1)).
  On Roblox there is no middleware, so build a small voice limiter in Luau (max N concurrent per
  sound category, steal the oldest or quietest).

**Adaptive music**
- **Vertical layering**: stems fade in and out with intensity. **Horizontal resequencing**:
  switch segments at beat, bar or phrase markers, crossfade, or play a transition piece.
  **Stingers**: short phrases over the music for events
  ([Berklee](https://online.berklee.edu/takenote/?p=14985),
  [GDC 2021 Sackboy talk summary](https://www.gamedeveloper.com/audio/horizontal-resequencing-and-dynamic-transitions-for-game-music-composers-from-spyder-to-sackboy-gdc-2021-)).
  FMOD and Wwise support combining both ([Packt](https://packtpub.com/en-tr/product/game-audio-development-with-unity-5x-9781787286450/chapter/fmod-for-dyanmic-and-adaptive-audio-7/section/transition-timelines-and-stingers-ch07lvl1sec48)).
  The local `audio-design/references/adaptive-music.md` covers implementation.

**Roblox specifics (new Audio API)**
- Graph: `AudioPlayer`, `AudioEmitter` (3D speaker, `DistanceAttenuation` curve), `AudioListener`
  (virtual mic; `SoundService.ListenerLocation` = Default/None/Character/Camera),
  `AudioDeviceOutput`, connected by `Wire` (`SourceInstance` to `TargetInstance`). 2D = one wire
  from player to output; 3D = player to emitter plus listener to output. `Sound`, `SoundGroup` and
  `SoundEffect` are **discouraged** ([Audio objects](https://create.roblox.com/docs/audio/objects)).
- Effects: `AudioEqualizer`, `AudioCompressor`, `AudioReverb`, `AudioChorus`, `AudioDistortion`,
  `AudioEcho`, `AudioFlanger`, `AudioPitchShifter`, `AudioTremolo`, `AudioFader` (group
  volume = a bus), `AudioAnalyzer`. Order of a chain matters; one effect can process many
  players ([Audio effects](https://create.roblox.com/docs/audio/effects)).
- **Ducking**: `AudioCompressor` has Input, **Sidechain** and Output pins; wires on Sidechain
  drive threshold detection. The official example ducks ambience under an explosion
  ([AudioCompressor](https://create.roblox.com/docs/reference/engine/classes/AudioCompressor)).
- **Metering in engine**: `AudioAnalyzer.RmsLevel` / `PeakLevel` and `GetSpectrum()`
  (`SpectrumEnabled` must be on). Values are **always 0 on the server**; they update on the audio
  thread, so `Changed` does not fire; reports say they are empty/0 for `AudioDeviceInput`
  ([AudioAnalyzer](https://create.roblox.com/docs/reference/engine/classes/AudioAnalyzer),
  [DevForum](https://devforum.roblox.com/t/audioanalyzerrmslevelpeaklevel-is-always-0-when-listening-to-audiodeviceinput/3024582)).
  **A deaf agent can meter its own Roblox mix live from a client script during a playtest.**
- Upload: MP3/OGG/WAV/FLAC, under 20 MB and 7 minutes, at most 48 kHz, mono/stereo/3.0/5.1; 2,000
  free imports per 30 days if ID-verified (100 if not); automatic SFX/song classification;
  imported audio is private until permissions are granted; Roblox transcodes to OGG
  ([Audio assets](https://create.roblox.com/docs/building-and-visuals/audio/audio-assets)).
  Public SFX on the Creator Store must be under 10 s and pass a classifier
  ([DevForum](https://devforum.roblox.com/t/public-sound-effects-upload-are-now-available-for-creators/2980704)).
- Also available: `AudioTextToSpeech` (300 chars, 1001 voice ids, auto-localize) and
  `AudioSpeechToText` (Audio objects page).

**Common mistakes**
- Normalizing every file to 0 dBFS peak (UI ends up as loud as explosions).
- Leading silence and soft attacks on UI and hits.
- Long tails on rapidly repeated sounds.
- One sample with no variation; or too much randomization on UI.
- Treating the loudest sound as the most important (the Overwatch lesson).
- Mixing on studio monitors only (mobile speakers cut lows).
- Clipping the master with summed one-shots; no voice limits.
- Starting music stems on separate players so they drift.
- Shipping non-commercial model outputs (MusicGen, TangoFlux, AudioGen, possibly AudioLDM2).

---

## 4. Best learning resources

1. **GDC Vault / GDC YouTube audio track**: Overwatch "Play by Sound" (free on YouTube per
   [Game Developer](https://gamedeveloper.com/audio/video-how-i-overwatch-i-was-designed-so-people-could-play-by-sound-)),
   DICE HDR audio ([EA Frostbite](https://ea.com/frostbite/news/how-hdr-audio-makes-battlefield-bad-company-go-boom)),
   Sackboy horizontal resequencing (GDC 2021, link above).
2. **A Sound Effect** game audio interviews and glossary ([index](https://asoundeffect.com/gameaudio),
   [Game Audio Explained](https://asoundeffect.com/gameaudioexplained)).
3. **Audiokinetic blog and Wwise Tour videos**: mastering, HDR, voice optimization, Overwatch
   ([blog](https://www.audiokinetic.com/en/blog/wwise-hdr-overview-and-best-practices-for-game-mixing),
   [Overwatch in Wwise](https://audiokinetic.com/en/blog/overwatch-game-audio-using-wwise-1)).
   Wwise-101/201 and FMOD's free courses are the standard middleware certifications (well known;
   not re-verified this session).
4. **The Game Audio Strategy Guide** (Gina Zdanowicz and Spencer Bambrick) for practical
   variation and UI rules ([excerpt](https://dokumen.pub/the-game-audio-strategy-guide-a-practical-course-1138498335-9781138498334.html)).
   Also well known but not re-verified this session: Andy Farnell's *Designing Sound*
   (procedural audio, the most relevant book for a code-only agent) and Richard Stevens and
   Dave Raybould's *Game Audio Implementation*.
5. **Roblox Creator Hub audio section** (objects, effects, assets, class references above) and
   the Audio API DevForum thread
   ([announcement](https://devforum.roblox.com/t/new-audio-api-beta-elevate-sound-and-voice-in-your-experiences/2848873)).
6. **IESD/GANG mix reference levels**, Sony ASWG-R001, ITU BS.2434 (loudness PDFs above).
7. **Papers**: CTAG, WavJourney, SonicRAG, PAM, Audiobox Aesthetics, MMAudio (links above).

---

## 5. TOP 10 actions to make a Claude agent better at game audio (ranked by impact)

1. **Build an `audio-qa` script and skill (the agent's ears).** One Python CLI:
   `audio_qa.py file.wav --category ui|impact|loop|music|ambience`. It reports LUFS (short-term
   and integrated), true peak, clipped runs, leading silence, rise time, crest factor, centroid,
   rolloff, tail length, noise floor, DC offset and loop-seam delta, then checks them against
   per-category gates and prints PASS/FAIL with reasons. It also writes a PNG (waveform, envelope,
   log spectrogram) so Claude can *see* the sound.
   *Verify*: run it on 20 Kenney UI files (should pass) and on deliberately broken copies
   (clipped, +200 ms silence, -40 dB, DC offset). It must flag every broken copy and pass the
   clean ones.
2. **Add a Roblox Audio API section to the `audio-design` skill** (it has none): wire graph, bus
   tree with `AudioFader`, sidechain ducking on `AudioCompressor`, `AudioAnalyzer` client
   metering, upload limits, and "Sound/SoundGroup are discouraged". Include a tested Luau
   `AudioService` module (categories, per-category voice limit, pitch/volume variation, no-repeat
   picks).
   *Verify*: in Studio, build the graph with `execute_luau`, play an explosion into the sidechain
   and confirm in a client playtest that the ambience's `AudioAnalyzer.RmsLevel` falls while the
   explosion plays (only when Daniel OKs a playtest).
3. **Add a learned-critic stage: Audiobox Aesthetics + CLAP rank + PAM.** Generate N candidates,
   keep the top by CLAP-to-prompt, and reject PQ below a threshold calibrated on Kenney/Freesound
   CC0 references.
   *Verify*: on a labelled mini-set (10 good, 10 bad/noisy), the combined gate should agree with
   the labels at least 80% of the time; record the thresholds in the skill.
4. **Blind-caption check with Qwen3-Omni Captioner (or Gemini audio).** Caption without the
   prompt, then have Claude score caption-to-intent match from 0 to 2.
   *Verify*: put 5 wrong-content decoys in a batch (for example a "dog bark" labelled as a
   "door"); the critic must catch at least 4 of the 5.
5. **Procedural SFX kit (sfxr presets + numpy/Pedalboard layering).** Recipes for click, hover,
   confirm, cancel, coin, level-up, whoosh, hit and explosion as attack/body/tail layers with
   timing offsets; each recipe produces 3–5 variants from a seed.
   *Verify*: every output passes `audio_qa`; variants differ (pairwise spectral distance above a
   threshold) while staying within ±1 LU.
6. **CTAG-style optimizer loop.** Use DawDreamer/FAUST or pyfxr parameters as the genome and CLAP
   similarity plus the audio-qa gates as fitness, with about 100–300 iterations.
   *Verify*: CLAP score rises monotonically over iterations, and the final sound beats a random
   preset on CLAP and on the blind-caption check.
7. **A licence-aware generation and sourcing policy** in the skill: allow ElevenLabs SFX (check
   plan terms), Stable Audio 3 Small SFX / Open 1.0 (<$1M revenue), MMAudio, ACE-Step v1,
   Kenney, Freesound CC0; block MusicGen, AudioGen, TangoFlux, unverified AudioLDM2 and
   Udio/Suno-free outputs; record source, licence and prompt in a sidecar `.json` per asset.
   *Verify*: a script rejects any asset without a sidecar or with a blocked licence.
8. **WavJourney-style "audio script" for scenes and music.** Claude writes a JSON timeline
   (layers, start times, gain, pitch, fades, bus) and a renderer mixes it with Pedalboard and
   loudness-normalizes per category.
   *Verify*: the render matches the script (onsets within ±10 ms of the script times via
   `onset_detect`), and the stem sum passes the true-peak gate.
9. **Session-level mix gate.** Capture a 2–5 minute gameplay recording (Roblox `video_capture`
   or screen capture with audio) and run `ebur128`: integrated -16 to -18 LUFS, true peak at or
   below -1 dBTP, LRA logged. Also simulate a phone speaker (high-pass ~300 Hz, low-pass ~8 kHz)
   and check that key cues are still above the bed by at least 3 LU.
   *Verify*: the report is produced for a real session and the phone-speaker version still shows
   cue onsets.
10. **Write veteran rules into the vault and skill as checkable rules**: UI under 300 ms (under
    100 ms for repeated clicks), onset within 5 ms, 2–5 variants, ±1–3 dB and a few percent pitch
    (none or tiny on UI), three-layer impacts, mix by importance not loudness, adaptive music
    techniques.
    *Verify*: `audio_qa` lints a whole folder against these rules, and a 10-question quiz from
    this note (answered without the note) scores 10/10.

---

## 6. Open items (search budget ran out)

- Licences to confirm: AudioLDM2 code and weights, Tango, AudioGen weights explicitly, pyo,
  pyfxr, pyloudnorm, Essentia (believed AGPL [unverified]), ThinkSound, ACE-Step 1.5,
  Stable Audio 3 Small SFX card, ElevenLabs commercial terms by plan, Sonniss official licence
  page.
- Not researched: AudioGPT, LLM2Fx, Qwen2-Audio/SALMONN details, FMOD transition-marker specifics,
  Audiokinetic mastering article (403 on fetch).
