---
tags: [animation, roblox, rigging, blender, moon-animator, ikcontrol, procedural, vfx, youtube, github]
status: Curated 2026-12-03. All YouTube URLs and GitHub repos verified live.
---

# Roblox Rig & Animation Study Library (YouTube, GitHub, Official Engine Pipeline)

Related: [[Anatomy, Joints and Motion Reference]], [[R15 Animation Investigation Checklist]], [[Blender to Roblox Export Checklist]]
Linked Non-Roblox Vault: [Creative Studio — 2D & Anime Animation](file:///C:/Users/Eriol/Documents/Assets/Creative%20Studio/00%20-%20Navigation/START%20HERE.md) · `obsidian://open?vault=Creative%20Studio`

## 1. Core Roblox Rig & Animation Architecture (Verified Engine Rules)
- **Joints:** Legacy rigs use `Motor6D` (`Part1.CFrame = Part0.CFrame * C0 * Transform * C1:Inverse()`, animate `Transform`, never `C0`). Modern R15 avatar rigs use `AnimationConstraint` (supports both kinematic animation and physical simulation/ragdoll).
- **Playback:** Always load animations through `Animator:LoadAnimation(Animation)` (never deprecated `Humanoid:LoadAnimation()`). Non-humanoid rigs need an `AnimationController` with an `Animator` child.
- **Animation Data Formats:** `KeyframeSequence` (traditional pose keyframes) and `CurveAnimation` (`Vector3Curve` + `EulerRotationCurve` / `RotationCurve`, supports partial hierarchy matching & `FaceControls`).
- **Procedural & IK:** `IKControl` (parented under `Humanoid` or `AnimationController`, requires `Type`, `ChainRoot`, `EndEffector`, `Target`) overrides animation chains for foot planting, hand grabbing, and look-at. Combine with `Spring` / `Motor6D.Transform` in `PreSimulation` / `Heartbeat` for procedural sway, recoil, and breathing.
- **Skinned MeshPart Rigs:** Export from Blender as FBX with root at `(0,0,0)`, transforms applied, `Add Leaf Bones` OFF, `<= 4` bone weights per vertex, zero weight on root bone.
- **2D Flipbook Particles:** `ParticleEmitter.FlipbookLayout` (`Grid2x2`, `Grid4x4`, `Grid8x8`) + `FlipbookMode` (`Loop`, `OneShot`, `PingPong`, `Random`) turns Krita/Blender-drawn 2D FX sheets into crisp Roblox VFX.

## 2. Curated YouTube Library (Roblox Rigs, Moon Animator, Blender, IK & Game Feel)
*(Machine-readable batch files live in `D:\Assets\05 Guides and Research\Animation Study\urls_rbx_*.txt` and `urls_extra_gamefeel_design.txt`.)*

### Roblox Tier 1 — Animation Editor, Curve Editor, Motor6D, Custom Rigs & Moon Animator 2 (28 videos | `--fps 0.25`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_rbx_rigs_editors.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `MUvY0VM_tP8` | 7:16 | Bloxademy | Advanced Animation Curves in Roblox — FloatCurve & Keyframes (Recorded Bloxademy Workshop) | https://www.youtube.com/watch?v=MUvY0VM_tP8 |
| `7cMjUAtkB8k` | 3:21 | distovi | How to Animate Combos in Roblox Studio in 3 minutes (Beginner Friendly) | https://www.youtube.com/watch?v=7cMjUAtkB8k |
| `V_eAgUjjX0A` | 0:18 | Mr. Squiggly | How To Make Any Animation Smoother! - Moon Animator | https://www.youtube.com/watch?v=V_eAgUjjX0A |
| `OLMgwlzPsxs` | 1:31 | Sir8Baller | How To EASILY Convert R15 Animations To R6 Animations In Roblox Studio | https://www.youtube.com/watch?v=OLMgwlzPsxs |
| `WR6VH4x5VTw` | 0:32 | CVswhndja | Animation Practice 2 - Moon Animator 2 | https://www.youtube.com/watch?v=WR6VH4x5VTw |
| `L3NSd5dP9cg` | 0:49 | Mr. Squiggly | "3 Moon Animator Tips" - Tutorial | https://www.youtube.com/watch?v=L3NSd5dP9cg |
| `kBKwmw2hcSk` | 13:12 | just7 | Eclipse \| Official Tutorial | https://www.youtube.com/watch?v=kBKwmw2hcSk |
| `NTozMAiqm38` | 0:30 | Mr. Squiggly | "How To Make Linear Animations" - Moon Animator (OLD) | https://www.youtube.com/watch?v=NTozMAiqm38 |
| `ILaV0JYHzwY` | 6:25 | DAS | How to animate properly (Roblox Moon Animator 2) | https://www.youtube.com/watch?v=ILaV0JYHzwY |
| `Rm0rGajT5e4` | 3:13 | Snale | Roblox Graph Editor Tutorial 2022 (for default animator) | https://www.youtube.com/watch?v=Rm0rGajT5e4 |
| `3BsXEUXd-IM` | 6:31 | Rice | PERFECT Wiggles in Graph editor Explained \| Roblox Blender Tutorial | https://www.youtube.com/watch?v=3BsXEUXd-IM |
| `h-POiqC120Y` | 16:12 | Stewiepfing | Tweening Is Holding You Back.. \| Roblox Studio | https://www.youtube.com/watch?v=h-POiqC120Y |
| `s3ScAAWGd6k` | 8:48 | Kyks | ECLIPSE Animator Is FINALLY Out! (Beginner’s Guide) | https://www.youtube.com/watch?v=s3ScAAWGd6k |
| `267aFypaeWU` | 12:07 | Nisky | Roblox ANIMATION Guide #1 - Moon Animator (2026) | https://www.youtube.com/watch?v=267aFypaeWU |
| `q8tGNMo_jHg` | 4:41 | six | Moon Animator 2 Basics - Official Tutorial | https://www.youtube.com/watch?v=q8tGNMo_jHg |
| `LkM9WpXf8MY` | 10:57 | Neige | How to EASILY animate walking with moon animator! | https://www.youtube.com/watch?v=LkM9WpXf8MY |
| `Cu7Xl-cZVBU` | 4:14 | doc7090 | Roblox Animation for Beginners - part 4 "Animation Workflows" | https://www.youtube.com/watch?v=Cu7Xl-cZVBU |
| `5CwwDMHVWow` | 3:58 | BErralGuy | how to import/export animations on moon animator  | https://www.youtube.com/watch?v=5CwwDMHVWow |
| `d2Tgk7Japp4` | 4:23 | AhdexDev | These Moon Animator 2 Shortcuts Will Save You HOURS! (Roblox Animation Tips for Beginners & Pros) | https://www.youtube.com/watch?v=d2Tgk7Japp4 |
| `PjrUlyRiP-M` | 1:15 | WhatatoadFilms | How to animate legs the right way! [  Moon Animator tutorial] | https://www.youtube.com/watch?v=PjrUlyRiP-M |
| `1bTQDw-tex4` | 2:45 | SyruprootXD | How to Rig Models in Roblox Studio! (2025) | https://www.youtube.com/watch?v=1bTQDw-tex4 |
| `BBdqX86Egfs` | 4:54 | EpicallyPNG | How To Make a Custom Character Rig in ROBLOX STUDIO!! [Tutorial] | https://www.youtube.com/watch?v=BBdqX86Egfs |
| `Yubs06JgYJM` | 10:19 | daniel474 | How To ANIMATE MODELS in Roblox Studio In 5 Minutes! | https://www.youtube.com/watch?v=Yubs06JgYJM |
| `MLzFG-J9e4A` | 4:39 | Hedgey | How to Rig Models on Roblox Studio [2022, still works in 2026][Simple 4-Minute Tutorial, sorta] | https://www.youtube.com/watch?v=MLzFG-J9e4A |
| `sTLrmOQgsDs` | 5:23 | ErExx | How to Animate Models in Roblox Studio! | https://www.youtube.com/watch?v=sTLrmOQgsDs |
| `x2MFFBvIF6Y` | 20:31 | GnomeCode | CUSTOM CHARACTERS - How to create, rig and animate | https://www.youtube.com/watch?v=x2MFFBvIF6Y |
| `FlkMmKmyXUA` | 8:59 | PeteTheSpeed | HOW TO MOTOR6D! [ROBLOX TUTORIAL] Custom Characters, items, etc. | https://www.youtube.com/watch?v=FlkMmKmyXUA |
| `DPpAsjUr278` | 6:46 | Roox4 | How To EASILY Make Procedural Animations In Roblox | https://www.youtube.com/watch?v=DPpAsjUr278 |

### Roblox Tier 2 — Blender to Roblox R6/R15/Skinned Mesh, Mixamo & Pet/Animal Rigs (19 videos | `--fps 0.25`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_rbx_blender_mixamo_pets.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `g2hUOvvGsX8` | 4:36 | MrWonderHow | Roblox Studio + Mixamo Tutorial \| Part 1 – Rig Custom Character and Import Animations | https://www.youtube.com/watch?v=g2hUOvvGsX8 |
| `X140xvLc_Rs` | 11:21 | Sw1tch | Import Blender Animations Into Roblox R6 AND R15  Rigs [2026] | https://www.youtube.com/watch?v=X140xvLc_Rs |
| `NI7GXKLwk6U` | 38:28 | Mykaiju | How to animate and import animations from Blender to Roblox Studio [Skinned Mesh rig] | https://www.youtube.com/watch?v=NI7GXKLwk6U |
| `EMIgcjLVafU` | 9:12 | anchor | How To Create Your First Blender Animation For Roblox [BEGINNERS] | https://www.youtube.com/watch?v=EMIgcjLVafU |
| `MBZMdyVEh8A` | 11:57 | BroblocodeX | STOP animating Roblox manually! (100+ FREE Adobe Mixamo R15 Animations) | https://www.youtube.com/watch?v=MBZMdyVEh8A |
| `5opE-bOD16c` | 1:50 | The Meg and Mo Show | Convert R15 Animations to R6 in Seconds! MegMo Animator Roblox Studio Plugin | https://www.youtube.com/watch?v=5opE-bOD16c |
| `P7FblStzmTo` | 14:04 | Common Sense Machines | CSM-How to create a custom character and import a rig into Roblox Studio | https://www.youtube.com/watch?v=P7FblStzmTo |
| `eo365FXAMO4` | 6:31 | MrWonderHow | How to Animate R6 in Blender & Import to Roblox Studio Easily | https://www.youtube.com/watch?v=eo365FXAMO4 |
| `WI6adMt2aUY` | 5:38 | Rool-Studio | How to Animate Roblox Characters in Blender (2026 Tutorial) | https://www.youtube.com/watch?v=WI6adMt2aUY |
| `rplF-mKRX2A` | 2:34 | Air Project | How to export Mixamo Animations into Roblox Studio \| Tutorial | https://www.youtube.com/watch?v=rplF-mKRX2A |
| `fZyjs5YgISY` | 5:52 | MrWonderHow | How to import custom NPC with animation from mixamo to roblox studio | https://www.youtube.com/watch?v=fZyjs5YgISY |
| `2YOjyt_iQGE` | 12:01 | TheCodeTutor | Animation importing from Mixamo to Roblox Studio | https://www.youtube.com/watch?v=2YOjyt_iQGE |
| `PxJVmfZXWj8` | 2:51 | complexequilibria | How to import custom models and animations in Roblox Studio | https://www.youtube.com/watch?v=PxJVmfZXWj8 |
| `V0AtCS4wmig` | 20:05 | DatBoiEle | How To Make ANY Roblox game look like Unreal Engine (Custom Rig + Smooth Camera) {Tutorial} | https://www.youtube.com/watch?v=V0AtCS4wmig |
| `dlx_kf6jT08` | 11:06 | SyphoDev | How to Make Roblox Animations With AI (R6 + R15, Claude Opus 5.5) | https://www.youtube.com/watch?v=dlx_kf6jT08 |
| `x7mb93MN_bg` | 5:31 | What Make Art | How to Rig a Four-Legged Animal in Blender \| Rigify Quadruped Tutorial | https://www.youtube.com/watch?v=x7mb93MN_bg |
| `R6YItpiE3HI` | 10:45 | EasierThanYouThink | How to animate an animal in Roblox Studio (2026) | https://www.youtube.com/watch?v=R6YItpiE3HI |
| `qUGQf9x_BR8` | 10:22 | JackDeveloper | How to Make PETS Like Grow a Garden in Roblox Studio | https://www.youtube.com/watch?v=qUGQf9x_BR8 |
| `AO_1dhoYtPQ` | 28:20 | Yapitsmeagain | Speed model \|\| Roblox UGC Animal/furry ears Modeling and Texturing tutorial! | https://www.youtube.com/watch?v=AO_1dhoYtPQ |

### Roblox Tier 3 — IKControl, Procedural Motion, Combat/Sword/Viewmodel & Flipbook VFX (25 videos | `--fps 0.5`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_rbx_ik_procedural_combat.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `iWRlgOw8fW4` | 6:03 | Paul1Rb | Inverse Kinematics \| Roblox Studio IK guide | https://www.youtube.com/watch?v=iWRlgOw8fW4 |
| `8fV-XOOj6O4` | 59:03 | Suphi Kaner | Inverse Kinematics, HingeConstraint - Roblox Scripting Tutorial | https://www.youtube.com/watch?v=8fV-XOOj6O4 |
| `LeMQfVy-YC8` | 10:28 | Rustysillyband | How to USE Inverse Kinematics in Roblox Studio | https://www.youtube.com/watch?v=LeMQfVy-YC8 |
| `mT0CuN_qULE` | 1:01 | ᑲᥣ᥆᥊᥊ᥱrᥲᥒіო ⚛️ | How to Get WORKING IK Rigs in Moon Animator! | https://www.youtube.com/watch?v=mT0CuN_qULE |
| `R6vt5UkPxEE` | 1:01 | Zyphyrr | IK RIG IN ROBLOX STUDIO? TUTORIAL MOON ANIMATOR 2 | https://www.youtube.com/watch?v=R6vt5UkPxEE |
| `ccIma-C9Smw` | 4:17 | SkiperGuy | Making a Procedurally Animated Robot Lizard in Roblox | https://www.youtube.com/watch?v=ccIma-C9Smw |
| `HuI4YK3JjkY` | 10:39 | rnk | How To Make A Procedural Movement System \| Roblox Studio | https://www.youtube.com/watch?v=HuI4YK3JjkY |
| `Dg-SRAZZJqg` | 17:55 | Stewiepfing | The Secret Behind Natural Smooth Motion.. \| Roblox Studio | https://www.youtube.com/watch?v=Dg-SRAZZJqg |
| `bzS9B3-iVH0` | 3:51 | distovi | How to make an Attack Animation in 4 Minutes [Roblox Blender Tutorial] | https://www.youtube.com/watch?v=bzS9B3-iVH0 |
| `vPHa4poXS7I` | 26:51 | VuukStudios | How To Make A Sword Combat System In Roblox Studio [FULL TUTORIAL] | https://www.youtube.com/watch?v=vPHa4poXS7I |
| `UURYhAVph5g` | 11:29 | MonkeyDev | How to make WEAPON animations in ROBLOX STUDIO! [Moon Animator Tutorial] | https://www.youtube.com/watch?v=UURYhAVph5g |
| `X8L-mP92zcA` | 6:37 | YorusDevs | How I made all my Roblox sword animations with Opus 5.5 | https://www.youtube.com/watch?v=X8L-mP92zcA |
| `x4lyeA72mDU` | 4:53 | Built2Last | Sword Combat System \| Roblox Studio Tutorial | https://www.youtube.com/watch?v=x4lyeA72mDU |
| `KneO6y3FebM` | 24:36 | Thundey | How to Animate a Sword Slash [Moon Animator] | https://www.youtube.com/watch?v=KneO6y3FebM |
| `2FwaIG87LYo` | 2:06 | doc7090 | Roblox Animation for Beginners X INKTOBER ANIM #29 - part 6 "M1 Comboes" | https://www.youtube.com/watch?v=2FwaIG87LYo |
| `ba5HC3V6eqA` | 12:50 | Madlad | How to animate GUNS with Characters using Moon Animator \| Roblox Studio | https://www.youtube.com/watch?v=ba5HC3V6eqA |
| `1AYMuNefJzY` | 5:31 | Quenzi | How to make Roblox FPS Animation in Blender! | https://www.youtube.com/watch?v=1AYMuNefJzY |
| `HqzW8OD8s-c` | 11:25 | Call of Bloxia | DOUBLE MAG RELOAD ANIMATION TUTORIAL (FE Gun Kit Viewmodel) ft. @DoomsDev | https://www.youtube.com/watch?v=HqzW8OD8s-c |
| `QKuk_Mau09I` | 2:34 | Dogmath | roblox flipbooks (sprite sheets) tutorial in under 3 minutes | https://www.youtube.com/watch?v=QKuk_Mau09I |
| `qnqUiSYm4rk` | 9:40 | MoldySugar | How to Make 2D VFX for your UI \| Roblox Tutorial | https://www.youtube.com/watch?v=qnqUiSYm4rk |
| `u5PSBEUan_8` | 5:55 | Jam Pro | The Essential Roblox Flipbook Guide | https://www.youtube.com/watch?v=u5PSBEUan_8 |
| `TdU0A8etl1o` | 12:27 | Paul1Rb | Roblox Flipbook Particles Are Extremely Powerful.. | https://www.youtube.com/watch?v=TdU0A8etl1o |
| `XMaO0TJs9ug` | 0:52 | Saafir | JJS particle emitter: how to make a flipbook tutorial  (also check desc) | https://www.youtube.com/watch?v=XMaO0TJs9ug |
| `TkNZETIu0CM` | 9:24 | Develuper | How to ACTUALLY Use VFX in Roblox | https://www.youtube.com/watch?v=TkNZETIu0CM |
| `VO7-xDXWP2Y` | 18:12 | XDuel | How To Use *PARTICLE EMITTER* In JJS Full Guide | https://www.youtube.com/watch?v=VO7-xDXWP2Y |

### Extra Study Tier — Sakurai Hitstop/Animation, Screen Shake, Game Feel & Character Design (22 videos | `--fps 0.5`)
Batch file: `D:\Assets\05 Guides and Research\Animation Study\urls_extra_gamefeel_design.txt`

| ID | Length | Channel | Title | URL |
|---|---|---|---|---|
| `tycbMSjDDLg` | 5:32 | Masahiro Sakurai on Creating Games | Eight Hit Stop Techniques  [Design Specifics] | https://www.youtube.com/watch?v=tycbMSjDDLg |
| `OdVkEOzdCPw` | 4:19 | Masahiro Sakurai on Creating Games | Stop for Big Moments!  [Design Specifics] | https://www.youtube.com/watch?v=OdVkEOzdCPw |
| `zNBKzLzDKtM` | 2:57 | Masahiro Sakurai on Creating Games | Too Much is Just Right  [Animation] | https://www.youtube.com/watch?v=zNBKzLzDKtM |
| `FfPN4ZGgBpo` | 2:30 | Masahiro Sakurai on Creating Games | Emphasize Objects with Collision  [Graphics] | https://www.youtube.com/watch?v=FfPN4ZGgBpo |
| `2JXR7IASSog` | 3:40 | Masahiro Sakurai on Creating Games | Screen Shake  [Effects] | https://www.youtube.com/watch?v=2JXR7IASSog |
| `rwwF_4blK-o` | 2:42 | Masahiro Sakurai on Creating Games | Always Keep Attack Collision in Mind [Animation] | https://www.youtube.com/watch?v=rwwF_4blK-o |
| `B-P4ysHSjCg` | 4:50 | Masahiro Sakurai on Creating Games | Hit Marks [Effects] | https://www.youtube.com/watch?v=B-P4ysHSjCg |
| `fV8xIP480qk` | 4:39 | Masahiro Sakurai on Creating Games | Assigning Animations  [Animation] | https://www.youtube.com/watch?v=fV8xIP480qk |
| `h04ctTuJqEo` | 23:13 | Insodimension | Game Feel Made Simple: Screen Effects + Hit Stop + Impact Frames \| Agentic FeedbackFX \| UE5.7 | https://www.youtube.com/watch?v=h04ctTuJqEo |
| `s4HKw7Hqqd0` | 7:07 | SugarPunch | A.B.I.torial: What Is Hitstop? | https://www.youtube.com/watch?v=s4HKw7Hqqd0 |
| `ODPE91IFCVA` | 4:06 | Cobra Code | Add HITSTOP to your game in 5 minutes - Unreal Engine Blueprint Tutorial | https://www.youtube.com/watch?v=ODPE91IFCVA |
| `pG4KGyxQp40` | 3:25 | Mostly Mad Productions | Quality Screen Shake in Godot 4.4 \| Game Juice | https://www.youtube.com/watch?v=pG4KGyxQp40 |
| `216_5nu4aVQ` | 5:19 | Game Maker's Toolkit | Secrets of Game Feel and Juice | https://www.youtube.com/watch?v=216_5nu4aVQ |
| `C949ILsyywg` | 8:54 | Nebula Coding | Adding Hit Stop to Your Game | https://www.youtube.com/watch?v=C949ILsyywg |
| `CgyLIWyDXqo` | 11:13 | Sasquatch B Studios | SCREEN SHAKE in Unity using Cinemachine  \| Scalable \| Easy | https://www.youtube.com/watch?v=CgyLIWyDXqo |
| `zUATd5Lbo-w` | 16:15 | Proko | Character Design Secrets Everyone Should Know | https://www.youtube.com/watch?v=zUATd5Lbo-w |
| `CjiKlLE3NuI` | 17:44 | Proko | Level Up Your Character Design with Knight Zhang | https://www.youtube.com/watch?v=CjiKlLE3NuI |
| `rm0wi0afoKM` | 117:37 | The Drawing Codex | Quick Pro Character Design Techniques | https://www.youtube.com/watch?v=rm0wi0afoKM |
| `_WjqzN_GTcU` | 10:22 | Write for Animation by Pietro Schito | Can You Recognize a Pixar Character From One Detail? | https://www.youtube.com/watch?v=_WjqzN_GTcU |
| `mhB9McUjvgo` | 18:43 | KeshArt | How I 'Design Characters' for my Comics? - The Process (PART 2) | https://www.youtube.com/watch?v=mhB9McUjvgo |
| `LqYnqUVEJI8` | 9:15 | Ethan Becker | CHARACTER DESIGN FOR ANIMATION- GETTING THE JOB | https://www.youtube.com/watch?v=LqYnqUVEJI8 |
| `21vAuOrAbt4` | 14:54 | Whyt Manga | My CHARACTER DESIGN Tips and Trick From Experience! | https://www.youtube.com/watch?v=21vAuOrAbt4 |

## 3. Verified Roblox & Blender Animation GitHub Repositories
**Safety rule:** Scan third-party AI skill repos (`roblox-ai-skills`, `claude-roblox-blender-skill-uiverse`, `blender-skills`, etc.) with SkillSpector before installing.

| Stars | Repo | Language | License | Purpose |
|---:|---|---|---|---|
| 4,665 | [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | Python | MIT | Professional Blender 5.3 workflows as Agent Skills for Claude Code, Codex, Gemini CLI, Copilot and Cursor: modeling, UVs, PBR, baking, rigging, animation, export and QA. |
| 833 | [dphfox/Fusion](https://github.com/dphfox/Fusion) | Luau | MIT | Futuristic Luau for every universe. |
| 270 | [SyphoDev-yt/roblox-ai-skills](https://github.com/SyphoDev-yt/roblox-ai-skills) | Python | NOASSERTION | Free Claude Code skills for making Roblox games with AI: code, UI, maps, 3D models, VFX, SFX, animation. From the SyphoDev YouTube channel. |
| 263 | [Roblox/roblox-blender-plugin](https://github.com/Roblox/roblox-blender-plugin) | Python | MIT | A Blender plugin to upload selected assets in Blender to Roblox using Roblox's Open Cloud API. |
| 151 | [fraktality/spr](https://github.com/fraktality/spr) | Lua | MIT | Small and fast motion library |
| 144 | [Reselim/Flipper](https://github.com/Reselim/Flipper) | Lua | MIT | A motion library for Roblox |
| 131 | [Roblox/avatar](https://github.com/Roblox/avatar) | Lua | NOASSERTION | Avatar templates and assets available to our external developers |
| 128 | [Cautioned/Blender-Animations-Plugin](https://github.com/Cautioned/Blender-Animations-Plugin) | Python | GPL-3.0 | Addon for Roblox Blender Animation Importing and Exporting |
| 100 | [ffrostfall/crunchyroll](https://github.com/ffrostfall/crunchyroll) | Luau | MIT | A custom animation solver for Roblox |
| 78 | [zildjibian/moon-animator](https://github.com/zildjibian/moon-animator) | - | - | moon animator the roblox plugin |
| 73 | [chriscerie/roact-spring](https://github.com/chriscerie/roact-spring) | Lua | MIT | A modern spring-physics based animation library for react-lua based on react-spring |
| 70 | [Sleitnick/RbxCookbook](https://github.com/Sleitnick/RbxCookbook) | Lua | - | Useful snippets of Lua code for the Roblox platform. |
| 13 | [FuelCuckooRope/Roblox-Blender-Rig-Exporter-2026](https://github.com/FuelCuckooRope/Roblox-Blender-Rig-Exporter-2026) | - | NOASSERTION | Roblox Blender Rig Tool — Roblox Blender Rig Tool — Windows setup and configuration. Windows install walkthrough, configuration notes, and daily desktop use. |
| 7 | [VynoxGames/claude-roblox-blender-skill-uiverse](https://github.com/VynoxGames/claude-roblox-blender-skill-uiverse) | Python | MIT | Free Claude skills for Roblox creators: reference image to a clean, part-split Roblox model in Blender (Hunyuan3D + Claude). |
| 6 | [BetnixTech/Sun-Animator](https://github.com/BetnixTech/Sun-Animator) | - | - | The Sun Animator 2 is an effective Roblox plugin that simplifies the animation process. It offers an intuitive interface and a comprehensive set of capabilities, including keyframe animation, fluid tr |
| 4 | [zildjibian/moon-plus](https://github.com/zildjibian/moon-plus) | - | - | A Roblox plugin that allows you to mod Moon Animator 2. |
| 3 | [FogoEGelo/FGController](https://github.com/FogoEGelo/FGController) | - | - | An Roblox module script that make your Moon Animator animations real. |
| 2 | [Jessdevzz/ROBLOX-Dynamic-Npc-Animations](https://github.com/Jessdevzz/ROBLOX-Dynamic-Npc-Animations) | Luau | - | Revitalize boring, lame, stupid npcs with this AWESOME dynamic npc animation system! |
| 1 | [Budloks/BBrbx](https://github.com/Budloks/BBrbx) | Python | GPL-3.0 | Blender <-> Roblox Studio for rigs and animations: one-click Synchronise of rigs edited in Blender, bulk import and group upload, automatic import check, weapon resize that keeps the animation, skinne |
| 0 | [Alafa117/Procedural_Animation-IK-_RobloxStudio](https://github.com/Alafa117/Procedural_Animation-IK-_RobloxStudio) | - | - |  |
| 0 | [wig0ki/roblox-r6-procedural-animation](https://github.com/wig0ki/roblox-r6-procedural-animation) | - | - | AAA-style procedural animation system for R6 characters with IK footplacement, body sway, and smooth locomotion |
| 0 | [skyzwrl/procedural-animation](https://github.com/skyzwrl/procedural-animation) | TypeScript | MIT | two bone ik, foot planting on uneven ground, look-at with limits and verlet chains for roblox rigs |
