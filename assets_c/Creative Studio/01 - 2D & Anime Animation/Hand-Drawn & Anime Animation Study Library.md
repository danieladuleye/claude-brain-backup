---
tags: [animation, 2d, anime, sakuga, krita, kritapilot, youtube, github, curriculum]
status: Curated 2026-12-03. All 221 YouTube URLs and 28 GitHub repos verified live via yt-dlp and GitHub API.
---

# Hand-Drawn & Anime Animation Study Library (YouTube, GitHub, Sakugabooru, KritaPilot)

Related: [[2026-11-28 - Daniel's Backlog (queued while usage was out)]]

## 1. Environment & Tools Ready (2026-12-03)
- **KritaPilot 1.0.20** installed in `C:\Users\Eriol\Tools\kritapilot-venv` (`Scripts\kritapilot.exe`).
- **Krita plugin** installed to `C:\Users\Eriol\AppData\Roaming\krita\pykrita\kritapilot_plugin` and enabled in `C:\Users\Eriol\AppData\Local\kritarc`.
- **MCP wired** as `krita` in `C:\Users\Eriol\.claude.json` and `C:\Users\Eriol\.gemini\config\mcp_config.json`.
- **First launch note:** open Krita so the plugin creates `~/.kritapilot/token` and starts the loopback bridge on `127.0.0.1:5679` (`kritapilot doctor` verifies all links).
- **Study pack on disk:** `D:\Assets\05 Guides and Research\Animation Study\` (`youtube_curriculum.json`, `urls_tier*.txt`, `github_repos.json`, `sakugabooru_tags.json`, `fetch_sakuga_refs.py`).

## 2. How Claude Studies Videos Frame by Frame & Recreates in Krita
1. **Run `study.py` on a tier** (adjust `--fps` so short FX/sakuga clips capture every beat, and long talks stay fast):
   ```bash
   # Tutorials (10-30 min): 1 frame every 4-5s
   python ~/.claude/skills/reel-study/scripts/study.py --fps 0.25 --out <out_dir> URL [URL ...]
   # Short smears / impact / 2D FX / sakuga clips (<2 min): 1-2+ fps
   python ~/.claude/skills/reel-study/scripts/study.py --fps 2 --out <out_dir> URL [URL ...]
   # Raw Sakugabooru .mp4 cuts (1-5s): inspect every single frame at 12 or 24 fps
   python "D:/Assets/05 Guides and Research/Animation Study/fetch_sakuga_refs.py" "smears" --limit 5 --out <out_dir>/sb
   python ~/.claude/skills/reel-study/scripts/study.py --fps 12 --no-transcript --out <out_dir>/sb_study <out_dir>/sb/*.mp4
   ```
2. **Recreate the studied exercise in Krita via KritaPilot:**
   - `animation_set(fps=12, start=0, end=23)` (animate on 2s at 24fps or 1s at 12fps; hold frames for 3s pauses).
   - `keyframe(frame=N, kind="blank", layer="Rough_Genga")`, draw with `brush_stroke` / `ink_stroke`, toggle `krita_action("toggle_onion_skin")`.
   - Inspect motion spacing with `animation_contact_sheet()` and `canvas_snapshot()`, then export with `render_video("study.mp4")`.

## 3. Essential Textbooks & Reference Hubs (Free / Standard Industry Bibles)
- **The Animator's Survival Kit (Richard Williams):** Timing, spacing charts, weight, walk/run cycles, overlaps, dialogue.
- **Cartoon Animation (Preston Blair):** Simplified construction, line of action, squash & stretch, mouth charts.
- **Animator Island — 51 Great Animation Exercises:** Progressive drill list (bouncing ball -> flour sack -> pendulum -> jump -> walk -> acting).
- **Sakugabooru (`sakugabooru.com`):** Frame-by-frame archive of hand-drawn anime cuts tagged by animator (`yutaka_nakamura`, `norio_matsumoto`, `shinya_ohira`, `toshiyuki_inoue`, `hiroyuki_okiura`, `takeshi_koike`, `yoh_yoshinari`) and technique (`smears`, `impact_frames`, `yutapon_cubes`, `effects`, `fire`, `water`, `smoke`, `walk_cycle`, `fighting`).
- **Krita Animation Manual:** `https://docs.krita.org/en/user_manual/animation.html`

## 4. Curated YouTube Curriculum (221 Verified Videos Across 6 Tiers)
*(All URLs verified via `yt-dlp`. Full machine-readable lists are in `D:\Assets\05 Guides and Research\Animation Study\urls_*.txt`.)*

### Tier 1 — Foundations, 12 Principles, Timing & Inbetweening (38 videos | recommended `--fps 0.25`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_tier1_foundations.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `uDqjIdI4bF4` | 24:03 | AlanBeckerTutorials | 12 Principles of Animation (Official Full Series) | https://www.youtube.com/watch?v=uDqjIdI4bF4 |
| `I1_tZ9LhJD4` | 2:12 | AlanBeckerTutorials | 7. Arcs - 12 Principles of Animation | https://www.youtube.com/watch?v=I1_tZ9LhJD4 |
| `tYc1yUt0IeA` | 27:09 | StudioBinder | The 12 Principles of Animation Explained — The Most Important Rules for Animating | https://www.youtube.com/watch?v=tYc1yUt0IeA |
| `7An0jukOkCI` | 2:13 | AlanBeckerTutorials | 11. Solid Drawing - 12 Principles of Animation | https://www.youtube.com/watch?v=7An0jukOkCI |
| `C7M75FSwOsg` | 16:09 | Draw like a Sir | The 12 Principles of Animation EXPLAINED \| DrawlikeaSir | https://www.youtube.com/watch?v=C7M75FSwOsg |
| `_SplEuWp0Yw` | 2:31 | AlanBeckerTutorials | 12. Appeal - 12 Principles of Animation | https://www.youtube.com/watch?v=_SplEuWp0Yw |
| `v8quCbt4C-c` | 3:10 | AlanBeckerTutorials | 4. Straight Ahead & Pose to Pose - 12 Principles of Animation | https://www.youtube.com/watch?v=v8quCbt4C-c |
| `Al_k9hmd4ws` | 16:47 | Bluebiscuits | How to do Basic Animation from a beginner to a beginner | https://www.youtube.com/watch?v=Al_k9hmd4ws |
| `6UXjRCORV44` | 12:41 | NobleFrugal Studio | The #1 Animation Principle (How To In-Between) | https://www.youtube.com/watch?v=6UXjRCORV44 |
| `Or-5fyMG7ek` | 16:00 | Jesse J. Jones | How To Animate on Paper for Beginners! | https://www.youtube.com/watch?v=Or-5fyMG7ek |
| `ynBENQJBQbE` | 16:16 | BaM Animation | How to Start Animating Your Characters : 4 Principles | https://www.youtube.com/watch?v=ynBENQJBQbE |
| `H6zogr_1NsM` | 0:16 | Hanah Clair  | Traditional 2D Hand Drawn Morph Animation | https://www.youtube.com/watch?v=H6zogr_1NsM |
| `QJ6aXaCJu6c` | 6:55 | STICKy MATIONS | How to Animate on Paper! (BEGINNER'S GUIDE) | https://www.youtube.com/watch?v=QJ6aXaCJu6c |
| `9ytf-Ujpr9g` | 25:05 | The Museum of Modern Art | How to Make Hand-Drawn Animation \| Straight-Ahead and Keyframing | https://www.youtube.com/watch?v=9ytf-Ujpr9g |
| `86tqKH3zxuM` | 13:03 | Toniko Pantoja | SBW - The art of Inbetweening: Timing Charts | https://www.youtube.com/watch?v=86tqKH3zxuM |
| `0rp3zXBEhCE` | 57:57 | Toniko Pantoja | SBW - Inbetweening and Timing Charts Demo | https://www.youtube.com/watch?v=0rp3zXBEhCE |
| `vsZCr0xcke0` | 24:01 | Toniko Pantoja | How to keep your 2D Animation Consistent and Solid | https://www.youtube.com/watch?v=vsZCr0xcke0 |
| `-32EGr19amE` | 13:55 | NobleFrugal Studio | All About TIMING CHARTS for Beginners - 2D Animation Guide | https://www.youtube.com/watch?v=-32EGr19amE |
| `wdPbiy-8BRo` | 16:25 | Toniko Pantoja | PWOW Workshop - Introduction to Animation Breakdowns | https://www.youtube.com/watch?v=wdPbiy-8BRo |
| `JxgmJanVR2U` | 15:32 | Toniko Pantoja | The best practice for beginning animators | https://www.youtube.com/watch?v=JxgmJanVR2U |
| `-IRHVx5zBD0` | 15:06 | Toniko Pantoja | How I approach DIALOGUE in Animation | https://www.youtube.com/watch?v=-IRHVx5zBD0 |
| `0r3d2eMw8Ws` | 0:28 | David Nethery | Animation on ONES , TWOS , and THREES compared | https://www.youtube.com/watch?v=0r3d2eMw8Ws |
| `sKHCl7yoQpE` | 16:11 | Scott Petersen | In betweening lesson - by traditional animator Scott T. Petersen | https://www.youtube.com/watch?v=sKHCl7yoQpE |
| `5sn_Gxdox3g` | 4:49 | James Hance | Procreate Dreams - Making frame by frame animation a little easier | https://www.youtube.com/watch?v=5sn_Gxdox3g |
| `HOkQYYJsJig` | 3:30 | Kuzillon | Create SMOOTHER animation with FEWER FRAMES | https://www.youtube.com/watch?v=HOkQYYJsJig |
| `E-sF_1FgpJw` | 15:11 | Alex Grigg // Animation for Anyone | How to Keyframe Like a Pro! (Animation process for any software) | https://www.youtube.com/watch?v=E-sF_1FgpJw |
| `4kS9mKvDk-c` | 6:07 | Into Animation | The Animator's Survival Kit \| A Valuable Lesson | https://www.youtube.com/watch?v=4kS9mKvDk-c |
| `vRAF-bqPtjA` | 0:40 | United Guardian | Animator's survival kit lessons that I studied | https://www.youtube.com/watch?v=vRAF-bqPtjA |
| `KEdcOR179_Q` | 0:37 | Eduardo Quintana | UNPLUG! | https://www.youtube.com/watch?v=KEdcOR179_Q |
| `iWAwfXsYMrA` | 8:27 | The Royal Ocean Film Society | Richard Williams- Animating Movement | https://www.youtube.com/watch?v=iWAwfXsYMrA |
| `gmOiTG8CUe0` | 2:08 | AnimatorsSurvivalKit | THE ANIMATOR'S SURVIVAL KIT logo - now in glorious 4k | https://www.youtube.com/watch?v=gmOiTG8CUe0 |
| `-Kd0XVB8zkI` | 1:24 | Caxanime | «The Animator's Survival Kit - Animated» Richard Williams | https://www.youtube.com/watch?v=-Kd0XVB8zkI |
| `NilxCCPrYoA` | 0:33 | Marc'll'n :): | Animation exercises for Beginners level 1 | https://www.youtube.com/watch?v=NilxCCPrYoA |
| `b2c581ioISw` | 28:11 | Animation Juice | How to Animate a Bouncing Ball Along a Motion Path in Flash | https://www.youtube.com/watch?v=b2c581ioISw |
| `VMr5p3iWW4Q` | 0:52 | Tyler [T-Pac] Pacana | Flour Sack Animation Assignment | https://www.youtube.com/watch?v=VMr5p3iWW4Q |
| `Xg5Cq5c5gvA` | 11:37 | Cullan Sanders | Animation Lessons: The Bouncing Ball With A Tail | https://www.youtube.com/watch?v=Xg5Cq5c5gvA |
| `SNI3cW0z-GI` | 0:12 | Sergey Stepanov | 2D animation exercises #2 - bouncing ball with tail \| Упражнение по 2Д анимации №2 | https://www.youtube.com/watch?v=SNI3cW0z-GI |
| `vbbnXqwDuQU` | 0:32 | Aiharazee302 | pendulum  bouncing ball  flour sack waving flag short animation 2D. | https://www.youtube.com/watch?v=vbbnXqwDuQU |

### Tier 2 — Walk/Run Cycles, Posing, Line of Action, Foreshortening & Overlap (43 videos | recommended `--fps 0.25`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_tier2_body_mechanics.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `2y6aVz0Acx0` | 3:53 | AlanBeckerTutorials | ALAN BECKER - Animating Walk Cycles | https://www.youtube.com/watch?v=2y6aVz0Acx0 |
| `GKe4jc25Dj8` | 18:20 | Dan Root - Animation Tips | How to Animate a Basic Walk Cycle 🚶 | https://www.youtube.com/watch?v=GKe4jc25Dj8 |
| `WZwp5y875ns` | 0:21 | Nic Animation | FlipaClip \| Walk Cycle Animation | https://www.youtube.com/watch?v=WZwp5y875ns |
| `tsDtF1IXPyQ` | 4:01 | Allen Stark Tutorial | Stick Figures Walk Cycle Tutorial! | https://www.youtube.com/watch?v=tsDtF1IXPyQ |
| `cwX0Z1GB5rg` | 1:05 | Kuzillon | How to animate a walk cycle! | https://www.youtube.com/watch?v=cwX0Z1GB5rg |
| `fzaSRNTbJX8` | 4:56 | Kuzillon | How to animate an animal WALK cycle | https://www.youtube.com/watch?v=fzaSRNTbJX8 |
| `nKvBYXzRszw` | 11:41 | moderndayjames | How to Animate Run Cycles | https://www.youtube.com/watch?v=nKvBYXzRszw |
| `J1sFBDQt8J0` | 6:50 | Pixel Overload | The secrets to good Pixel Art animation! (Animation tutorial) | https://www.youtube.com/watch?v=J1sFBDQt8J0 |
| `kLPqW3g9yPs` | 3:08 | Micah Buzan ANIMATION | Animation Tutorial: The Wave Principle | https://www.youtube.com/watch?v=kLPqW3g9yPs |
| `qDLfYpzrniI` | 10:00 | The Art of Aaron Blaise | Animation Fundamentals - Overlapping Action | https://www.youtube.com/watch?v=qDLfYpzrniI |
| `eIgIaHXnG8U` | 11:13 | Dong Chang | How to animate hair and secondary action | https://www.youtube.com/watch?v=eIgIaHXnG8U |
| `rCuAM5q-lUY` | 26:30 | TipTut | The Wave Principle \| Basics for Beginners Animation Theory | https://www.youtube.com/watch?v=rCuAM5q-lUY |
| `FdrnsmDNOwY` | 4:23 | Kuzillon | How to animate HAIR & FUR in wind! | https://www.youtube.com/watch?v=FdrnsmDNOwY |
| `8kXOxtjoOFY` | 14:07 | TheFlyingPanda | Animating the Wave Principle | https://www.youtube.com/watch?v=8kXOxtjoOFY |
| `vVg9fM0I2bA` | 2:08 | Dsource Ekalpa India | Principles of Animation - Follow Through and Overlapping Action | https://www.youtube.com/watch?v=vVg9fM0I2bA |
| `gEdgDsmXaMQ` | 22:16 | TipTut | This Technique Changed the Way I Animate \| Tutorial | https://www.youtube.com/watch?v=gEdgDsmXaMQ |
| `G9ufRhWNeB8` | 10:02 | ? | How to draw FORESHORTENING \| Perspective Tutorial \| Drawlikeasir | https://www.youtube.com/watch?v=G9ufRhWNeB8 |
| `cd_mL8ZcLu4` | 4:16 | ? | Upgrading Camera Movement In 2D Animation. | https://www.youtube.com/watch?v=cd_mL8ZcLu4 |
| `18WH1xjC4TU` | 9:12 | ? | I Learned DYNAMIC PERSPECTIVE from the GOATs | https://www.youtube.com/watch?v=18WH1xjC4TU |
| `ddKwkqNG-Uc` | 10:09 | ? | MASTER PERSPECTIVE in 7 steps by studying Omao | https://www.youtube.com/watch?v=ddKwkqNG-Uc |
| `0hUJSdSmSCM` | 10:04 | ? | Tips for drawing characters in complex poses and perspective | https://www.youtube.com/watch?v=0hUJSdSmSCM |
| `MNA1oBmWRY4` | 10:02 | ? | How to Rotate a Box in Perspective | https://www.youtube.com/watch?v=MNA1oBmWRY4 |
| `qGs8-xBForM` | 9:09 | ? | The Secret of Simple Forms | https://www.youtube.com/watch?v=qGs8-xBForM |
| `LXjSduaOXEk` | 8:23 | ? | How to draw Perspective \| Beginner Tutorial \| DrawlikeaSir | https://www.youtube.com/watch?v=LXjSduaOXEk |
| `lKScqfdcN_s` | 7:40 | Pierrick Picaut | Pose & Flow : The 2 Essentials of Great Action Animation | https://www.youtube.com/watch?v=lKScqfdcN_s |
| `WWVD7pwDpJA` | 7:53 | AnimSchool | How to Push Your Animation Poses | https://www.youtube.com/watch?v=WWVD7pwDpJA |
| `qO1DZCi27Xg` | 3:54 | Joshua  Adeoye | How PRO ANIMATORS make MODEL SHEETS | https://www.youtube.com/watch?v=qO1DZCi27Xg |
| `EOb1BijMBjU` | 26:25 | Toniko Pantoja | Approaching Full Figure Animation and finding your shorthand style | https://www.youtube.com/watch?v=EOb1BijMBjU |
| `mLNpqL8Q9Ao` | 103:07 | Animate with Arran | Sony Animator's Ultimate guide to Body Posing | https://www.youtube.com/watch?v=mLNpqL8Q9Ao |
| `x-EHFaGoMKI` | 8:48 | moderndayjames | Figure Drawing for Animators | https://www.youtube.com/watch?v=x-EHFaGoMKI |
| `pUsTaB8iZg8` | 13:47 | Toniko Pantoja | Figure Drawing Exercises for Action Animators and Story Artists | https://www.youtube.com/watch?v=pUsTaB8iZg8 |
| `3yh9zZHeRjA` | 7:37 | SK Animation | Animation Tutorial: Line of Action | https://www.youtube.com/watch?v=3yh9zZHeRjA |
| `ZqIZZkATs1w` | 6:11 | moderndayjames | How to Draw Foreshortening | https://www.youtube.com/watch?v=ZqIZZkATs1w |
| `19dIqWdgpzY` | 10:36 | moderndayjames | WORLD BUILDING I: Set Design, Camera Mechanics, and Lighting | https://www.youtube.com/watch?v=19dIqWdgpzY |
| `S1eR1rcPlHc` | 12:51 | moderndayjames | CLOTH AND DRAPERY 1: Cloth, Folds, Junctions, and Armor | https://www.youtube.com/watch?v=S1eR1rcPlHc |
| `sXgaNuxf1vk` | 11:45 | moderndayjames | Learn Art Tactically | https://www.youtube.com/watch?v=sXgaNuxf1vk |
| `xGhYfLQWbp0` | 10:24 | moderndayjames | ELEMENTS OF CHARACTER: Gesture, Forms, and Animation | https://www.youtube.com/watch?v=xGhYfLQWbp0 |
| `vkfXzY_KnJ4` | 123:25 | The Art of Aaron Blaise | 4 Tips That will give your Animation Weight! | https://www.youtube.com/watch?v=vkfXzY_KnJ4 |
| `wnjet_kvkUo` | 28:59 | Proko | Procreate Dreams - Animation Tutorial with Aaron Blaise | https://www.youtube.com/watch?v=wnjet_kvkUo |
| `GQtQFWGr0m4` | 19:54 | Yoann Bomal | Les 12 Règles d'Or de l'Animation - Squash & Stretch (avec Aaron Blaise et Tony Bancroft) | https://www.youtube.com/watch?v=GQtQFWGr0m4 |
| `5bUZc45wtXw` | 3:33 | The Art of Aaron Blaise | Animating a Walk | https://www.youtube.com/watch?v=5bUZc45wtXw |
| `xNQUGUFtmpU` | 13:41 | Marco Bucci | Get Better At Animation QUICKLY With This Exercise | https://www.youtube.com/watch?v=xNQUGUFtmpU |
| `8vdmpBppo4M` | 3:37 | The Art of Aaron Blaise | Animation - Adding Happiness | https://www.youtube.com/watch?v=8vdmpBppo4M |

### Tier 3 — Anime Pipeline (Genga, Douga, 2s/3s, Cleanup, Cel Shading, Compositing & Sakuga) (42 videos | recommended `--fps 0.5`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_tier3_anime_sakuga.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `iOB7t6KtIFE` | 12:43 | Dong Chang | What is Genga? How to draw Genga. How to get work in Anime drawing Genga. | https://www.youtube.com/watch?v=iOB7t6KtIFE |
| `s1yY4Z27dHs` | 20:32 | Dong Chang | How I Animate a Scene from Beginning to End | https://www.youtube.com/watch?v=s1yY4Z27dHs |
| `Q-KSts1WAXE` | 15:33 | Dong Chang | Tips for drawing professional Genga and getting work in the industry | https://www.youtube.com/watch?v=Q-KSts1WAXE |
| `mR7FJ8wxn7U` | 44:34 | Dong Chang | How to animate in Clip Studio Paint 2025: Japan's favorite animation software | https://www.youtube.com/watch?v=mR7FJ8wxn7U |
| `7jmrUpEFpRc` | 28:34 | Dong Chang | The Complete Beginner's Tutorial to Digital Animation in Clip Studio Paint: Animating a Head Turn | https://www.youtube.com/watch?v=7jmrUpEFpRc |
| `D0tux0QoeUE` | 15:32 | Dong Chang | How anime is made | https://www.youtube.com/watch?v=D0tux0QoeUE |
| `AtJ38axsaTo` | 11:44 | Dong Chang | Animating Dynamically and the Sakuga TU/TB | https://www.youtube.com/watch?v=AtJ38axsaTo |
| `06HpVWJ6Iqk` | 3:55 | Rj Animations Too | How to Animate Genga Drawings in less than 4 min | https://www.youtube.com/watch?v=06HpVWJ6Iqk |
| `8tDcizzdN4g` | 24:07 | Dong Chang | What's the best software for Anime? Trying out all the 2D animation software | https://www.youtube.com/watch?v=8tDcizzdN4g |
| `2Gklh2Z3p78` | 2:26 | Dong Chang | WTF is 2nd Key Animation (The different types of animators) | https://www.youtube.com/watch?v=2Gklh2Z3p78 |
| `cob2P5UJ5B4` | 10:25 | Dong Chang | Anime(tion) Timesheets and Camerawork - Part 1: Basics, Pan, Tsukepan, Memoripan,T.U, QT.U, SL, DT.U | https://www.youtube.com/watch?v=cob2P5UJ5B4 |
| `rXFvmRMQiMw` | 8:13 | Spywi's Mind Palace | The Genius Trick Anime Studios Use to Animate Less (And Still Look Amazing) | https://www.youtube.com/watch?v=rXFvmRMQiMw |
| `iMV9Tlpo1wY` | 13:01 | SinChi  | Every (Anime) Animation Technique Explained in 12 Minutes | https://www.youtube.com/watch?v=iMV9Tlpo1wY |
| `0VmpeKf8dDM` | 25:18 | Marc Hendry | The Unknown Art of Animation Cleanup (Tutorial, ANY Software) | https://www.youtube.com/watch?v=0VmpeKf8dDM |
| `ptmtIPtGQvU` | 12:39 | Spywi's Mind Palace | Anime Animators Do THIS with Red & Blue Lines While Animating | https://www.youtube.com/watch?v=ptmtIPtGQvU |
| `myr32dNNihk` | 8:03 | Spywi's Mind Palace | I Finally Cracked How Anime Studios Color Cels - Recreated the Process in Clip Studio Paint | https://www.youtube.com/watch?v=myr32dNNihk |
| `Qa0U194FHPo` | 0:36 | Vercreek | 110221 | https://www.youtube.com/watch?v=Qa0U194FHPo |
| `VzL_8MY4bjw` | 4:40 | ShiroNezumi Animation | I Tried Animating The Chisa Scene - CLIP STUDIO PAINT [Wuthering Wave Animation  TimeLapse] | https://www.youtube.com/watch?v=VzL_8MY4bjw |
| `e2_ReXZHsUE` | 9:53 | Dong Chang | More Anime Compositing in After Effects | https://www.youtube.com/watch?v=e2_ReXZHsUE |
| `jv4axtpnZps` | 44:47 | Manu Mercurial | Animation Post Production Like a PRO (After Effects Beginner Tutorial) | https://www.youtube.com/watch?v=jv4axtpnZps |
| `-IWSJamdVp4` | 14:16 | Manu Mercurial | How to Color Your Animation and Comic/Webtoon Like a PRO (Cel Shading Tutorial) | https://www.youtube.com/watch?v=-IWSJamdVp4 |
| `ZeqrStH6laQ` | 7:03 | ? | The Beauty Of Sakuga.. | https://www.youtube.com/watch?v=ZeqrStH6laQ |
| `C09ZMD9_D9I` | 0:24 | ? | 【Animation Practice】Speed/Scale Contrast (Sakuga Study: Yutaka Nakamura) | https://www.youtube.com/watch?v=C09ZMD9_D9I |
| `Z8Hzg7uvpIc` | 0:13 | ? | [Key animation] One piece: 1072 \| Bahi JD | https://www.youtube.com/watch?v=Z8Hzg7uvpIc |
| `wNSudTF1EAI` | 0:30 | ? | Malika Animated Pilot - Fight Scene Animatic Test (WIP) | https://www.youtube.com/watch?v=wNSudTF1EAI |
| `q51kVH4XDRU` | 23:07 | ? | How To Animate Anime Sakuga In 2-Steps \| Toon Boom Animation Tutorial | https://www.youtube.com/watch?v=q51kVH4XDRU |
| `F4Z2DpUveUw` | 0:34 | ? | Cobra Combo \| Animation Sakuga (FlipaClip) | https://www.youtube.com/watch?v=F4Z2DpUveUw |
| `CtO_XE2Nrho` | 0:20 | ? | [ IMPACT  FRAMES ] | https://www.youtube.com/watch?v=CtO_XE2Nrho |
| `2nAga9s8aRg` | 24:29 | Howard Wimshurst Animation | The Undisputed Master of Fight Scenes and Action Animation (Analysis) - Yutaka Nakamura | https://www.youtube.com/watch?v=2nAga9s8aRg |
| `JzWZGVfn9nM` | 0:28 | Shito _エムシト | Yutaka nakamura key animation | https://www.youtube.com/watch?v=JzWZGVfn9nM |
| `lWTNI5mFDX0` | 3:11 | Broadcast Cn 作画 Sakuga | Yutaka Nakamura 中村 豊 \| Sakuga 作画 [AMV/MAD] #2 | https://www.youtube.com/watch?v=lWTNI5mFDX0 |
| `0hctRBEPjAo` | 17:29 | Howard Wimshurst Animation | Yutaka Nakamura - Master Animator Analysis - Part 2 | https://www.youtube.com/watch?v=0hctRBEPjAo |
| `vOV7qjcnLpE` | 0:05 | Nic Animation | Yutapon Cubes practice animation | https://www.youtube.com/watch?v=vOV7qjcnLpE |
| `C-XJx5zp4P8` | 5:59 | Hobbes Sakuga | Animation Insights • Yutaka Nakamura 中村豊 | https://www.youtube.com/watch?v=C-XJx5zp4P8 |
| `SHTOTDWvkZo` | 7:53 | Howard Wimshurst Animation | Shinya Ohira - Master Animator \| Sakuga Studies | https://www.youtube.com/watch?v=SHTOTDWvkZo |
| `i6Z9m_0-DVo` | 15:12 | Howard Wimshurst Animation | The Genius Behind Naruto's Fight Scene Animations - Norio Matsumoto | https://www.youtube.com/watch?v=i6Z9m_0-DVo |
| `EMsX-mj_8ZA` | 4:55 | Howard Wimshurst Animation | What is Sakuga Animation? | https://www.youtube.com/watch?v=EMsX-mj_8ZA |
| `V3rZRyzC3Qg` | 131:12 | Rj Animations Too | How to Animate Impact Frames - How to Make an Anime | https://www.youtube.com/watch?v=V3rZRyzC3Qg |
| `44CJdqTjnqM` | 9:16 | Rj Animations Too | How to Clean Up and Color Your Animations | https://www.youtube.com/watch?v=44CJdqTjnqM |
| `LYXRGBOSSPI` | 155:51 | Rj Animations Too | How to Animate Genga (FREE ANIMATION CLASS) | https://www.youtube.com/watch?v=LYXRGBOSSPI |
| `IlSRyPgceAo` | 20:58 | Rj Animations Too | The 12 Principles of Animation in Less than 21 Min | https://www.youtube.com/watch?v=IlSRyPgceAo |
| `gf8nrq_Rpx0` | 8:39 | Rj Animations Too | How I Draw Bodies Step by Step! | https://www.youtube.com/watch?v=gf8nrq_Rpx0 |

### Tier 4 — Smears, Impact Frames & 2D FX (Fire, Smoke, Water, Explosions, Lightning) (28 videos | recommended `--fps 1.0`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_tier4_smears_2dfx.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `5v0IZSr9-j0` | 6:37 | Kuzillon | Animate action with SMEAR FRAMES | https://www.youtube.com/watch?v=5v0IZSr9-j0 |
| `GQ33c-6FQ2k` | 1:43 | LiterallyGem | [Animation] trying out different smear frames! | https://www.youtube.com/watch?v=GQ33c-6FQ2k |
| `EMXSFQ4pdUM` | 9:53 | NobleFrugal Studio | Types of Frames in Animation | https://www.youtube.com/watch?v=EMXSFQ4pdUM |
| `HiqEBf-gn-I` | 0:19 | polyolk | impact frame test - Flipaclip Animation | https://www.youtube.com/watch?v=HiqEBf-gn-I |
| `jW0lT1kZlWA` | 4:08 | Zane Little | I found the first impact frame ever | https://www.youtube.com/watch?v=jW0lT1kZlWA |
| `ktUPZ8m9rGk` | 3:38 | Ruben Schultze-Seehof | Mastering Impact Frames: The Key to Animating Dynamic Scenes! | https://www.youtube.com/watch?v=ktUPZ8m9rGk |
| `KEuD0s0qdl8` | 1:14 | WTFX | ARCANE ⚡ 2DFX  \| Special Effects Animation | https://www.youtube.com/watch?v=KEuD0s0qdl8 |
| `Tx6U84oM9Mo` | 14:05 | Armanimation | Spine 2D: VFX #3 \| Magic \| Teleport \| Lightning \| Tornado \| Explosion | https://www.youtube.com/watch?v=Tx6U84oM9Mo |
| `L-Uji2oiQSw` | 1:34 | The SPA Studios | Quentin Cordonnier \| WATER ANIMATION 2D FX | https://www.youtube.com/watch?v=L-Uji2oiQSw |
| `YL8aNbkJN2U` | 5:47 | Garvit Bhatnagar | How to Animate Fire, Water & Smoke on mobile \| Flipaclip tutorial | https://www.youtube.com/watch?v=YL8aNbkJN2U |
| `w8mHmW6GgHM` | 14:27 | Ben Marriott | 2D Smoke & Explosions in After Effects Tutorial | https://www.youtube.com/watch?v=w8mHmW6GgHM |
| `VOYvgmqiCFI` | 5:29 | DucVu FX | 2D FX Animation Tutorial: 6 Mindset Shifts That Transformed My Workflow | https://www.youtube.com/watch?v=VOYvgmqiCFI |
| `mmKOizI73PM` | 4:03 | The SPA Studios | How to ANIMATE A 2D FX Magical Explosion | https://www.youtube.com/watch?v=mmKOizI73PM |
| `1e_SEpzW_lw` | 4:54 | MR CONCEPTER | 2D Smoke & Explosions in Alight Motion Tutorial | https://www.youtube.com/watch?v=1e_SEpzW_lw |
| `-t3Rp-dV1EM` | 3:00 | DucVu FX | How to Make VFX EXPLOSIONS in 2D Animation | https://www.youtube.com/watch?v=-t3Rp-dV1EM |
| `JKi9pCBefKY` | 7:48 | DucVu FX | Unity 2D Tutorial - Stylized Explosion Effects for Game Developers | https://www.youtube.com/watch?v=JKi9pCBefKY |
| `Cw4jHMlwltM` | 3:06 | DucVu FX | How To Animate A 2D FX Smoke With Dynamic Motion | https://www.youtube.com/watch?v=Cw4jHMlwltM |
| `u_eEcDjVpkg` | 1:22 | DucVu FX | 2D FX Animation Reel 2024 – My Best Work Yet! | https://www.youtube.com/watch?v=u_eEcDjVpkg |
| `Ue1wxBeKBZ4` | 7:07 | DucVu FX | Unity Tutorial For Beginners: Fire Impact VFX Tutorial Step by step | https://www.youtube.com/watch?v=Ue1wxBeKBZ4 |
| `8pKR9drPfQ0` | 2:36 | DucVu FX | Spine 2D Tutorial: How to make Weapon Slash Effect | https://www.youtube.com/watch?v=8pKR9drPfQ0 |
| `dTYsXQ-8Dcs` | 0:16 | DucVu FX | Spine 2D VFX Animation Works - 2D Slash FX - DucVu FX | https://www.youtube.com/watch?v=dTYsXQ-8Dcs |
| `3p2kbKpKLeI` | 6:33 | Micah Buzan ANIMATION | How To Animate SMOKE Using The Wave Principle | https://www.youtube.com/watch?v=3p2kbKpKLeI |
| `BLeKEfn_zRg` | 19:13 | Micah Buzan ANIMATION | 2D Animation Course - Animating FIRE Tutorial (Part 1) | https://www.youtube.com/watch?v=BLeKEfn_zRg |
| `fKzhJxAEkGM` | 2:24 | Micah Buzan ANIMATION | How to Animate FIRE  - 2D Animation Course | https://www.youtube.com/watch?v=fKzhJxAEkGM |
| `u8cqbED-fdc` | 2:56 | Micah Buzan ANIMATION | How to ANIMATE FIRE using ONLY 4 FRAMES | https://www.youtube.com/watch?v=u8cqbED-fdc |
| `9nbb2DO9Ibk` | 16:35 | Micah Buzan ANIMATION | Animating Clouds | https://www.youtube.com/watch?v=9nbb2DO9Ibk |
| `FBjZ9aotOSM` | 2:45 | Micah Buzan ANIMATION | 2D FX Animation Demo Reel | https://www.youtube.com/watch?v=FBjZ9aotOSM |
| `DJNIddM4jqY` | 1:50 | Micah Buzan ANIMATION | 2D FX Animation Reel - Micah Buzan | https://www.youtube.com/watch?v=DJNIddM4jqY |

### Tier 5 — Krita, Blender Grease Pencil & OpenToonz / Tahoma2D Execution (37 videos | recommended `--fps 0.2`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_tier5_krita_tools.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `oXMCmiT_wxA` | 14:15 | Winged Canvas | How to Animate in KRITA for Beginners! | https://www.youtube.com/watch?v=oXMCmiT_wxA |
| `-B3LDBlkFWU` | 25:39 | Jesse J. Jones | How To Animate in Krita for Beginners — UPDATED 2023! | https://www.youtube.com/watch?v=-B3LDBlkFWU |
| `T8QNN3NGFpE` | 29:29 | kdsketch | How To Animate In Krita For Beginners - FREE 2D Animation Software | https://www.youtube.com/watch?v=T8QNN3NGFpE |
| `RWIyB27vA6Q` | 1:30 | TechGuidePro | How to Animate in Krita - Beginners Guide 2026 | https://www.youtube.com/watch?v=RWIyB27vA6Q |
| `S8yHDOXCIMI` | 0:24 | icedgello | Runner \| Krita Animation | https://www.youtube.com/watch?v=S8yHDOXCIMI |
| `EHFEBZ-W3wY` | 9:23 | TutsByKai | How to Animate in Krita - 2D Animation Tutorial ( My animation process + tips ) \| TutsByKai | https://www.youtube.com/watch?v=EHFEBZ-W3wY |
| `l47vgwz2od4` | 50:55 | Munkaa | Full Animation Process In Krita - From Start To Finish -  For Beginners! | https://www.youtube.com/watch?v=l47vgwz2od4 |
| `vru5pSWHVGk` | 17:09 | Ed Tadeo | KRITA 5.0 Beta Tutorial - Camera Movement | https://www.youtube.com/watch?v=vru5pSWHVGk |
| `9QmUWdG7PEY` | 14:05 | Ed Tadeo | KRITA 5.0 BETA: Camera Zoom-In/Out Tutorial | https://www.youtube.com/watch?v=9QmUWdG7PEY |
| `OmltgJfacgo` | 15:25 | Ed Tadeo | Krita 5.0 Beta Tutorial - Ease In & Ease Out Background | https://www.youtube.com/watch?v=OmltgJfacgo |
| `QTCw45A9774` | 0:39 | Ed Tadeo | Waking Up - Animated with Krita | https://www.youtube.com/watch?v=QTCw45A9774 |
| `wCeIrwkvP68` | 12:56 | Ed Tadeo | Let's Animate Ep. 5 - Krita: Wolverine 🐺 | https://www.youtube.com/watch?v=wCeIrwkvP68 |
| `84X47nFCR8Q` | 75:31 | Ed Tadeo | LIVE STREAM: Krita Animation | https://www.youtube.com/watch?v=84X47nFCR8Q |
| `c8j5MMoryIc` | 46:52 | kdsketch | How To Animate in Krita - My Storyboard, Lipsync and Camera Process | https://www.youtube.com/watch?v=c8j5MMoryIc |
| `yRfypDLO5jE` | 9:46 | kdsketch | FREE 2D ANIMATION SOFTWARE / HOW TO ANIMATE IN KRITA! | https://www.youtube.com/watch?v=yRfypDLO5jE |
| `Iq5VnJ2c-eY` | 3:51 | kdsketch | How to Animate a Boiling Line / TVPaint | https://www.youtube.com/watch?v=Iq5VnJ2c-eY |
| `o4Dge4pm4rU` | 2:34 | BlazeRKGK | Krita has animation tweens apparently (Animation curves tutorial) | https://www.youtube.com/watch?v=o4Dge4pm4rU |
| `KgUNxszaqMs` | 8:11 | Wobbe Koning | Animating in Krita: Transform Mask | https://www.youtube.com/watch?v=KgUNxszaqMs |
| `EJcDSt29FHw` | 8:23 | Just Paint | 🔴How to do Tween Animation in krita - learn to use the animation curves. | https://www.youtube.com/watch?v=EJcDSt29FHw |
| `bbOd6WMhH-Y` | 2:36 | Andre | Krita Animation Tutorial - Part 8: Transform Masks for Moving Multiple Frames | https://www.youtube.com/watch?v=bbOd6WMhH-Y |
| `ELkewKErOI0` | 0:14 | Matrix | 「 Tweening & frame-by-frame animation test 」[ Krita ] | https://www.youtube.com/watch?v=ELkewKErOI0 |
| `ZkqZRe9IXQ8` | 12:28 | Micah Buzan ANIMATION | 2D Blender Grease Pencil Basics: Start Animating In 10 Minutes | https://www.youtube.com/watch?v=ZkqZRe9IXQ8 |
| `5epzCprCdGc` | 50:05 | Jesse J. Jones | Blender 2D Animation Tutorial for Beginners (Grease Pencil Tutorial) | https://www.youtube.com/watch?v=5epzCprCdGc |
| `yaOEsAOnq7s` | 2:43 | PolyPaint | Blender 2D Animation Basics for Beginners - Grease pencil guide | https://www.youtube.com/watch?v=yaOEsAOnq7s |
| `ngmHw0apHsI` | 9:31 | PolyPaint | Blender 2D Animation Basics for Beginners - Grease Pencil UI, Tools & Your First Sketch | https://www.youtube.com/watch?v=ngmHw0apHsI |
| `sB2dH7WciiQ` | 27:40 | Envato | How to Create a 2D Flying Bird \| Blender Grease Pencil Tutorial | https://www.youtube.com/watch?v=sB2dH7WciiQ |
| `cprYwZ9sFSo` | 30:17 | kdsketch | EVERYTHING You Need to Animate with Blender Grease Pencil (Beginner Guide) | https://www.youtube.com/watch?v=cprYwZ9sFSo |
| `8fMj429jL2s` | 9:48 | PolyPaint | Blender 2D Animation Basics for Beginners - Grease Pencil Effects and Compositing | https://www.youtube.com/watch?v=8fMj429jL2s |
| `i38307sEZKY` | 15:21 | Yellowcake | How to rig GREASE PENCIL objects in Blender! | https://www.youtube.com/watch?v=i38307sEZKY |
| `6nYkPkssAes` | 17:10 | NobleFrugal Studio | Tahoma2D - Beginner's Journey (Ver. 1.6) 2026 Tutorial | https://www.youtube.com/watch?v=6nYkPkssAes |
| `PDcddYKM5cI` | 8:29 | NobleFrugal Studio | First Look at Tahoma - Free 2D Animation Software | https://www.youtube.com/watch?v=PDcddYKM5cI |
| `QWW0mSGIJbA` | 16:09 | NobleFrugal Studio | How to ANIMATE from START to FINISH in Opentoonz 1.6 (ft. XPPen Artist 16 2nd) | https://www.youtube.com/watch?v=QWW0mSGIJbA |
| `H_Btu8QpceQ` | 10:41 | NobleFrugal Studio | This FREE APP Has Unique Animation Features! | https://www.youtube.com/watch?v=H_Btu8QpceQ |
| `-PhFx0hFyyc` | 15:13 | NobleFrugal Studio | How to Use OPENTOONZ 1.7.1 - 2024 Start Guide ft. XPPen Artist 22 Plus | https://www.youtube.com/watch?v=-PhFx0hFyyc |
| `pqzrBA2k7tw` | 8:51 | NobleFrugal Studio | Tahoma Basics #1 - New Brush Tool & Drawing Assistants | https://www.youtube.com/watch?v=pqzrBA2k7tw |
| `9SLhbSD0Yqg` | 7:23 | NobleFrugal Studio | How to get FREE Opentoonz Brushes for Animation! | https://www.youtube.com/watch?v=9SLhbSD0Yqg |
| `wouSLP3AI88` | 10:43 | NobleFrugal Studio | First Look at Opentoonz 1.5 - FREE 2D Animation Software | https://www.youtube.com/watch?v=wouSLP3AI88 |

### Tier 6 — Acting, Lip Sync, Storyboarding, Howard Wimshurst, Ethan Becker & Full Courses (33 videos | recommended `--fps 0.2`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_tier6_acting_story_courses.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `6l3mVMqYJ4g` | 2:39 | Kuzillon | Lip Sync Guide! │What every animator should know | https://www.youtube.com/watch?v=6l3mVMqYJ4g |
| `qVNjayDznUs` | 2:44 | The SPA Studios | James Baxter’s tips on dialogue and lip sync I | https://www.youtube.com/watch?v=qVNjayDznUs |
| `3pjPJ1YI3GE` | 7:26 | ChitChad | Automated Lip Sync in Adobe Animate \| Tutorial | https://www.youtube.com/watch?v=3pjPJ1YI3GE |
| `b8OAlOy6QNU` | 8:29 | The Art of Aaron Blaise | Aaron's Art Tips Season2 E14 - How to Animate Dialogue, Lip Sync | https://www.youtube.com/watch?v=b8OAlOy6QNU |
| `pHEuRKGKDEQ` | 0:52 | Pixi-Gags | What's DISNEY SECRET to Lip-Sync ANIMATION ? | https://www.youtube.com/watch?v=pHEuRKGKDEQ |
| `p5CGz0ntZBE` | 1:06 | Pixi-Gags | How to Animate EMOTIONS in 6 Steps | https://www.youtube.com/watch?v=p5CGz0ntZBE |
| `FobYdp19LR0` | 11:42 | Toniko Pantoja | Common MISTAKES beginning storyboard artists make for animation | https://www.youtube.com/watch?v=FobYdp19LR0 |
| `AyDbN1hpFzA` | 12:18 | Toniko Pantoja | How to Storyboard Smarter | https://www.youtube.com/watch?v=AyDbN1hpFzA |
| `PJ4a2XKJJEU` | 12:08 | Toniko Pantoja | Friendly Storyboarding advice for beginning storyboard artists | https://www.youtube.com/watch?v=PJ4a2XKJJEU |
| `ndwaYmJxZBQ` | 20:53 | Toniko Pantoja | Should storyboards be fully animated pieces? | https://www.youtube.com/watch?v=ndwaYmJxZBQ |
| `CbNltOMG-IU` | 15:59 | Toniko Pantoja | Perspective for Animation and Storyboarding (Part 1 - The Basics) | https://www.youtube.com/watch?v=CbNltOMG-IU |
| `cWhlMczAbEI` | 15:27 | Toniko Pantoja | How I turn my crappy storyboards into a polished animatics | https://www.youtube.com/watch?v=cWhlMczAbEI |
| `3J6Pyp_kFZk` | 16:45 | Toniko Pantoja | Common mistakes beginning storyboard artists make (PART 2) | https://www.youtube.com/watch?v=3J6Pyp_kFZk |
| `FF_4dlLMl6s` | 1:12 | Howard Wimshurst Animation | Getting Started in 2D Animation - Online Course | https://www.youtube.com/watch?v=FF_4dlLMl6s |
| `UA-5Gf_tc1Y` | 15:00 | Howard Wimshurst Animation | How I Think of Camera Angles and Movement in 2D Animation | https://www.youtube.com/watch?v=UA-5Gf_tc1Y |
| `E64CCpU7myg` | 14:20 | Howard Wimshurst Animation | Getting Started in 2D Animation: Animation Course Explained | https://www.youtube.com/watch?v=E64CCpU7myg |
| `ncM8NsvCd6s` | 15:37 | Howard Wimshurst Animation | How To Merge 2D Animation With Live Action Film | https://www.youtube.com/watch?v=ncM8NsvCd6s |
| `z7lrDxsMCXI` | 28:51 | Howard Wimshurst Animation | How to Make Your Animations More Fluid | https://www.youtube.com/watch?v=z7lrDxsMCXI |
| `jFfAFqw4WUI` | 7:47 | Howard Wimshurst Animation | How to Start an Animation \| Flash Tutorial | https://www.youtube.com/watch?v=jFfAFqw4WUI |
| `v9CHlUxnoT8` | 16:37 | Howard Wimshurst Animation | How to Animate a Transformation | https://www.youtube.com/watch?v=v9CHlUxnoT8 |
| `K6nK4K2-nsk` | 27:23 | Howard Wimshurst Animation | Avoiding Plagiarism as an Animator in 2022 - Deep Dive | https://www.youtube.com/watch?v=K6nK4K2-nsk |
| `emcO79uteN4` | 14:12 | Ethan Becker | DRAWING BETTER FASTER- HOW TO PRACTICE THE RIGHT WAY | https://www.youtube.com/watch?v=emcO79uteN4 |
| `uCwrYiU54ZM` | 10:16 | Ethan Becker | SAD-ist: 3 secret tips for BEGINNER animators \| ALWAYS ONLY DRAW TWO POSES [animator reviews SADIST] | https://www.youtube.com/watch?v=uCwrYiU54ZM |
| `BPeij68ve68` | 0:51 | Ethan Becker | where IDIOT art students go wrong with OC's #shorts | https://www.youtube.com/watch?v=BPeij68ve68 |
| `F-8rY-WiIt8` | 18:54 | Ethan Becker | INSTAGRAM: 4 QUICK STEPS TO FIND YOUR ART STYLE [ft. Ramon] ALWAYS compare yourself to other artists | https://www.youtube.com/watch?v=F-8rY-WiIt8 |
| `NEvMHRgPdyk` | 15:35 | Ethan Becker | 3 STEPS TO INSTANTLY FIND YOUR STYLE\| NEVER draw from IMAGINATION! | https://www.youtube.com/watch?v=NEvMHRgPdyk |
| `n-7NyFkdMbs` | 48:20 | TipTut | How to Animate \| COMPLETE FREE COURSE | https://www.youtube.com/watch?v=n-7NyFkdMbs |
| `JtlVx-dNHcw` | 170:23 | TipTut | Intro to Adobe Animate: THE FULL COURSE \| Beginners Complete Tutorial | https://www.youtube.com/watch?v=JtlVx-dNHcw |
| `-woaDyBXkyU` | 173:22 | TipTut | Intro to Adobe Animate: FULL COURSE [Ep.1 - 4] \| Animation Tutorial | https://www.youtube.com/watch?v=-woaDyBXkyU |
| `E-doxha22QI` | 18:07 | TipTut | Adobe Animate: The Absolute Basics [#1] \| Beginners Tutorial | https://www.youtube.com/watch?v=E-doxha22QI |
| `0itiuHreY3A` | 21:13 | Alex Grigg // Animation for Anyone | The Adobe Animate CC Crash Course (Beginner Friendly!) | https://www.youtube.com/watch?v=0itiuHreY3A |
| `dd1goyY3eXg` | 33:25 | TipTut | 12 Principles of Animation: The Complete Series | https://www.youtube.com/watch?v=dd1goyY3eXg |
| `7huMYp7WpsI` | 55:29 | TipTut | Intro to Adobe Animate [1/4] \| Beginners Tutorial | https://www.youtube.com/watch?v=7huMYp7WpsI |

## 5. Verified GitHub Repositories (28 Repos)
**Safety rule:** Any agent skill or plugin repo (`reanimate`, `reelmimic`, `spine-animation-ai`, `creator-generalist`, `KRITA-SakugaKR`, etc.) MUST be scanned with SkillSpector before installing.

| Stars | Repo | Language | License | Purpose |
|---:|---|---|---|---|
| 10,986 | [Acly/krita-ai-diffusion](https://github.com/Acly/krita-ai-diffusion) | Python | GPL-3.0 | Streamlined interface for generating images with AI in Krita. Inpaint and outpaint with optional text prompt, no tweaking required. |
| 10,862 | [KDE/krita](https://github.com/KDE/krita) | C++ | GPL-3.0 | Krita official repository — free and open source painting and 2D frame-by-frame animation studio. |
| 8,429 | [opentoonz/opentoonz](https://github.com/opentoonz/opentoonz) | C++ | NOASSERTION | OpenToonz - An open-source full-featured 2D animation creation software |
| 3,174 | [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) | JavaScript | MIT | A Claude Code skill that reverse-engineers any animation frame by frame, then proves the copy moves the same. |
| 2,503 | [synfig/synfig](https://github.com/synfig/synfig) | C++ | GPL-3.0 | This is the Official source code repository of Synfig Studio animation software |
| 2,149 | [friction2d/friction](https://github.com/friction2d/friction) | C++ | GPL-3.0 | Friction Graphics |
| 2,033 | [edenfunf/reelmimic](https://github.com/edenfunf/reelmimic) | JavaScript | MIT | Open-source AI video style cloning for 2D animation. Give it a reference video or YouTube link; Claude Code or Codex agents rebuild its pacing, shots and transitions as a new original animation. |
| 1,943 | [pencil2d/pencil](https://github.com/pencil2d/pencil) | C++ | GPL-2.0 | Pencil2D — lightweight open-source tool for traditional 2D hand-drawn bitmap & vector animation. |
| 859 | [Wicklets/wick-editor](https://github.com/Wicklets/wick-editor) | JavaScript | GPL-3.0 | A free and open-source tool for creating games, animations and everything in-between! |
| 701 | [tahoma2d/tahoma2d](https://github.com/tahoma2d/tahoma2d) | C++ | NOASSERTION | 2D and Stop Motion Animation Software |
| 442 | [opentoonz/dwango_opentoonz_plugins](https://github.com/opentoonz/dwango_opentoonz_plugins) | C++ | BSD-3-Clause | Official Dwango plugins for OpenToonz (style transfer, incident-light simulation). |
| 440 | [jaisurya-dev-art/rigby2d](https://github.com/jaisurya-dev-art/rigby2d) | JavaScript | Apache-2.0 | Open-source 2D skeletal animation editor for games and film. AutoRig layered PSDs, animate with meshes, IK and physics, lip-sync from audio, render video, export JSON/.skel. JavaScript, Rust, Godot, Unity and more runtimes. Built-in MCP server for AI assistants. Docs: rigby2d.com/docs |
| 350 | [Falano/kritaSpritesheetManager](https://github.com/Falano/kritaSpritesheetManager) | Python | MPL-2.0 | a Krita plugin to export animations as spritesheets |
| 225 | [zhenglinpan/Awesome-Animation-Research](https://github.com/zhenglinpan/Awesome-Animation-Research) | - | MIT | Papers, datasets, and resources related to 2D cartoon video research. Contributions welcome. |
| 220 | [yoloytang/Awesome-AI4Animation](https://github.com/yoloytang/Awesome-AI4Animation) | - | - |  [ICCVW 2025] This repository includes latest papers, projects and datasets on GenAI for Cel-Animation. Accepted by ICCV 2025 AISTORY Workshop. |
| 94 | [ShannonHG/krita-spritesheet-generator](https://github.com/ShannonHG/krita-spritesheet-generator) | Python | MIT | A Krita plugin capable of exporting animations as spritesheets. |
| 89 | [KytraScript/SakugaDataset](https://github.com/KytraScript/SakugaDataset) | - | MIT | Official Repository for Sakuga-42M Dataset |
| 52 | [MarkMoHR/Awesome-2D-Animation](https://github.com/MarkMoHR/Awesome-2D-Animation) | - | - | :books: A collection of tools, datasets and papers about inbetweening and 2D animation. |
| 27 | [Ayatsuri2D/ayatsuri_2d](https://github.com/Ayatsuri2D/ayatsuri_2d) | Rust | GPL-3.0 | 操り２DーReal-time 2D puppet animation and rigging. A cross-platform open alternative to Live2D Cubism, with full end to end moc3 support from v3 to v5.3 |
| 13 | [graphics-research-group/SketchAnim](https://github.com/graphics-research-group/SketchAnim) | Jupyter Notebook | - | (SCA 2024) SketchAnim: Real-time sketch animation transfer from videos [Computer Graphics Forum (CGF) 2024] |
| 11 | [jowinjohnchemban/kritapilot](https://github.com/jowinjohnchemban/kritapilot) | Python | MIT | KritaPilot: the Krita MCP server and AI assistant. AI agents (Claude, ChatGPT, Gemini, Cursor) and an AI Chat inside Krita paint, edit and generate art, photos, animation and video - with free models built in. |
| 9 | [Cre-Pan/Frame-By-Plane](https://github.com/Cre-Pan/Frame-By-Plane) | Python | NOASSERTION | Blender 5.2 LTS add-on for image sequences, Grease Pencil, PSD/Procreate layers, 2.5D multiplane animation, effects and compositing. |
| 8 | [konero/KritaToOpenToonz](https://github.com/konero/KritaToOpenToonz) | Python | GPL-3.0 | Export animations created with Krita directly to OpenToonz scene files (.png, .tnz), which keeps layer stacking order and all timing intact. |
| 7 | [RxLaboratory/OCA-Krita](https://github.com/RxLaboratory/OCA-Krita) | Python | GPL-3.0 | Export Animation keyframes from Krita to a JSON format + PNG |
| 6 | [konero/KritaToXDTS](https://github.com/konero/KritaToXDTS) | Python | GPL-3.0 | Export animated paint layers as image sequences with timing data saved in the Toei Digital Exposure Sheet format (.xdts) compatible with Clip Studio Paint, OpenToonz, and more. |
| 4 | [spikysaurus/Blender-SakugaGP](https://github.com/spikysaurus/Blender-SakugaGP) | Python | GPL-3.0 | SakugaGP is a Free Grease Pencil addon made by 2D Animator for 2D Animators |
| 3 | [spikysaurus/KRITA-SakugaKR](https://github.com/spikysaurus/KRITA-SakugaKR) | Python | GPL-3.0 |  |
| 0 | [ishandutta2007/Awesome-2D-Animation-Motion-Graphic-Frameworks](https://github.com/ishandutta2007/Awesome-2D-Animation-Motion-Graphic-Frameworks) | - | MIT | Top 2D Animation Motion Graphic Frameworks (Opensource)  Star if you like it!  |
