---
tags: [research, deep-dive, ui, ux, game-ui, roblox-ui, figma, accessibility, self-verification]
status: findings
date: 2026-12-15
---

# Deep dive 05: Game UI/UX design and implementation

Scope: HUDs, shops, inventories, menus, mobile-first Roblox UI (ScreenGui, UIStroke, UIGradient, StyleSheets), Figma-to-engine, UI animation and juice, icons and accessibility.

Notes on the method:
- Star counts and dates come from the live GitHub pages I fetched on 2026-12-15, unless marked otherwise.
- **[UNVERIFIED]** marks claims I could not confirm from a primary source.
- The shared web-search budget ran out near the end of the research. As a result, a few items (Hodent's pillar list, ScreenAI, Kenney licence, Vide/React-lua release dates) rest on memory or secondary sources. Each one is flagged.

---

## 1. How an agent can teach itself UI design and check its own output

The core idea: never ship a UI the agent has not **rendered, measured and critiqued**. There are three layers of checks, and the cheap, deterministic ones run first.

### 1a. Deterministic metrics (cheap, objective, run on every iteration)

| Metric | Rule / threshold | Source |
|---|---|---|
| Text contrast | 4.5:1 for normal text, 3:1 for large text (WCAG 1.4.3 AA) | https://webaim.org/standards/wcag/wcag22 |
| Non-text contrast (button edges, icons, focus) | 3:1 against adjacent colours (WCAG 1.4.11 AA) | https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ |
| Tap target | 24x24 CSS px minimum (WCAG 2.5.8 AA); 44x44 is the AAA / Apple-style target | https://www.smashingmagazine.com/2024/07/getting-bottom-minimum-wcag-conformant-interactive-element-size/ |
| Game contrast | Xbox XAG 102 also uses 4.5:1 / 3:1. It asks games to honour platform contrast settings and to offer player-set text colours | https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102 |
| Colour as sole channel | Never the only carrier of essential information (Basic level) | https://gameaccessibilityguidelines.com/full-list/ |
| Spacing consistency | Every padding, gap and margin value is on a 4/8 scale. Flag off-grid values | https://uxplanet.org/everything-you-should-know-about-8-point-grid-system-in-ux-design-b69cb945b18d |
| Alignment | Count distinct left/centre/right edge x-positions per panel. Fewer is better (an alignment-point metric of the AIM kind) | https://interfacemetrics.aalto.fi |
| Clutter / complexity | AIM metrics such as edge congestion, visual clutter, colour count and figure-ground contrast. Six automatic metrics explained about 40% of the variance in perceived complexity | https://interfacemetrics.aalto.fi ; https://acris.aalto.fi/ws/portalfiles/portal/30261274/ELEC_oulasvirta_et_al_2018_002_.pdf |
| Saliency / hierarchy | Run a UI saliency model. The primary CTA (Play, Buy) should be in the top saliency cluster | https://github.com/YueJiang-nj/UEyes-CHI2023 |
| Roblox reserved zones | Nothing important in the bottom-left or bottom-right default touch-control zones. Custom buttons go relative to the jump button | https://create.roblox.com/docs/ui/cross-platform-design |

**Roblox-specific check.** Walk the PlayerGui tree in Studio with `execute_luau`. For every GuiButton, read `AbsoluteSize`, `AbsolutePosition` and the resolved `TextColor3`/`BackgroundColor3`. Compute contrast and size against thresholds converted from device pixels. Repeat at several Device Simulator resolutions. The connected `robloxstudio` MCP already exposes `capture_device_matrix` and `set_device_simulator` for this.

### 1b. Screenshot diff against references

- **Pixel diff:** mapbox/pixelmatch (ISC, about 6-7k stars; star count from secondary snapshots) is the standard screenshot-test differ. It handles anti-aliasing and perceptual colour difference. https://github.com/mapbox/pixelmatch
- **Structural diff (better for "follow this design 1:1"):** Design2Code's metric. It matches visual elements, then scores **bounding-box match, text, position and colour**, plus a CLIP similarity score. This is far more useful than raw pixels when the agent rebuilds a reference UI. https://github.com/NoviScl/Design2Code ; https://arxiv.org/abs/2403.03163
- **Practical loop:** render the reference and the candidate at the same resolution. Then compute per-element box IoU, colour delta-E and text match. Feed the numbers, not just the images, to the critic.
- The local Figma MCP already ships `compare_renders`, `measure_nodes` and `audit_design`. They can be the diff and lint backend for Figma-side work (seen in this session's tool list).

### 1c. VLM-as-judge (useful but noisy, so constrain it)

- **"MLLM as a UI Judge"** (arXiv 2510.08783, 2025) tested GPT-4o, Claude and Llama against 500 MTurk raters on 30 UIs. Models tracked humans well on **trust and visual hierarchy**. They did poorly on "interesting" and ease of use. On subtle pairwise differences they were **about 50%, i.e. chance**. Lesson: use the VLM for gross hierarchy and clarity problems, not fine aesthetic ranking. https://www.alphaxiv.org/abs/2510.08783
- **WebDevJudge** (arXiv 2510.18560) found a significant gap between LLM judges and human experts on web-dev quality. https://arxiv.org/html/2510.18560v1
- **UICrit** (UIST 2024, Google/Berkeley): 3,059 expert critiques with bounding boxes and ratings over 983 mobile UIs. Two techniques improved LLM feedback by **55%**: few-shot retrieval of similar critiqued UIs, and visual prompting (asking the model to box each issue). Data: https://github.com/google-research-datasets/uicrit ; paper https://arxiv.org/abs/2407.08850
- **Visual prompting with iterative refinement** (arXiv 2412.16829) builds on UICrit with a draft, locate, refine loop. https://arxiv.org/pdf/2412.16829
- **UIClip** (UIST 2024, CMU/Apple): a CLIP B/32 model fine-tuned to score screenshot plus description for design quality. It beat much larger baselines at agreeing with 12 designers. MIT weights on HF: https://huggingface.co/biglab/uiclip_jitteredwebsites-2-224-paraphrased ; paper https://arxiv.org/abs/2404.12500. It is a cheap second opinion that does not use Claude.
- **PerceptUI** (arXiv 2606.05697, 2026): LLM agents as synthetic users for UX evaluation. https://arxiv.org/html/2606.05697v1

**Recommended judge protocol:**
1. Use a fixed rubric: hierarchy, clarity, consistency, feedback states, readability, thumb reach.
2. Require bounding boxes for every issue (UICrit-style).
3. Add 3-5 few-shot critiqued examples retrieved by similarity.
4. Prefer **pairwise A vs B against a reference** over absolute scores.
5. Combine with deterministic metrics. A metric failure overrides a "looks good" verdict.

### 1d. Papers to learn from (UI generation and understanding)

- **Design2Code** (NAACL 2025): 484 real pages plus Design2Code-HARD (80). The automatic metric code is reusable. https://github.com/NoviScl/Design2Code
- **WebSight**: 2M synthetic screenshot-HTML pairs, CC-BY-4.0. Its v0.2 moved to Tailwind. https://huggingface.co/blog/websight ; https://arxiv.org/abs/2403.09029
- **DesignBench** (2025): front-end generation, editing and repair benchmark. https://arxiv.org/html/2506.06251v2
- **Ferret-UI / Ferret-UI 2** (Apple): grounded UI understanding (referring and grounding elements) across phone, tablet, web and TV. Useful for automated element detection on game screenshots. https://arxiv.org/abs/2404.05719 ; https://arxiv.org/html/2410.18967v2
- **UEyes** (CHI 2023): 62 participants, 1,980 UI screenshots with eye tracking. Includes UMSI++ saliency and DeepGaze++/PathGAN++ scanpath models. https://github.com/YueJiang-nj/UEyes-CHI2023 (40 stars, licence not stated)
- **UIGaze** (arXiv 2604.26352, 2026): how closely VLMs approximate human visual attention on UIs. https://arxiv.org/pdf/2604.26352
- **DesignPref** (arXiv 2511.20513): personal preference in visual design generation. It is relevant for learning Daniel's taste. https://arxiv.org/pdf/2511.20513

### 1e. Figma MCP loops and design tokens

- **Official Figma MCP server.** Remote at `https://mcp.figma.com/mcp`, with a desktop variant. Tools include `get_design_context` (defaults to React + Tailwind), `get_variable_defs` (variables and styles: colours, spacing, type) and `get_screenshot`. The guide labels some tools desktop-only, so test them on the remote server. https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts ; https://github.com/figma/mcp-server-guide
- **Loop:**
  1. Pull tokens with `get_variable_defs`.
  2. Map them to a Roblox **StyleSheet** whose attributes are the tokens.
  3. Build the instances.
  4. Screenshot the result in Studio.
  5. Diff it against Figma's `get_screenshot`.
  6. Fix and repeat.
- **Roblox side of tokens:** UI Styling is fully released. Tokens are **attributes on a StyleSheet** referenced as `$Token`. Themes are StyleSheets with identical token sets, switched via **StyleDerive**. There is one StyleSheet per tree via **StyleLink**. Selectors work by class, tag, name, modifier (UICorner/UIStroke as pseudo-elements), GuiState (Hover, Press...) and `@StyleQuery` (media/container queries). https://create.roblox.com/docs/ui/styling ; https://devforum.roblox.com/t/full-release-ui-styling-is-officially-released/4275082 ; StyleQuery: https://devforum.roblox.com/t/full-release-stylequery-more-styling-features/4566519 ; Styling Transitions: https://devforum.roblox.com/t/full-release-styling-transitions/4646870
- **Implication:** button states (hover, press, disabled) and their transitions can now be **declarative**. The agent should emit StyleRules with GuiState selectors plus Styling Transitions, rather than per-button TweenService scripts, where that is possible.

---

## 2. Tools, repos and models

### Figma MCPs and plugins
| Tool | URL | Stars | Licence | Notes |
|---|---|---|---|---|
| Framelink / Figma-Context-MCP | https://github.com/GLips/Figma-Context-MCP | 16.4k | MIT | Read-only; simplifies Figma API output into layout and style data for coding agents |
| Figma official MCP | https://github.com/figma/mcp-server-guide | n/a | n/a | Remote and desktop; design context, variables, screenshots, Code Connect |
| cursor-talk-to-figma-mcp (Grab) | https://github.com/grab/cursor-talk-to-figma-mcp | 7.2k | MIT | **Read and write**: create frames and text, auto-layout, fills, instances, overrides, export_node_as_image. Uses a WebSocket and a plugin |
| Local `figma` MCP (already installed) | this machine | n/a | n/a | `audit_design`, `compare_renders`, `export_roblox`, `get_design_tokens`, `measure_nodes`. Note that `export_roblox` exists |

### Figma to Roblox converters (DevForum, licences vary, mostly unverified)
- Figblox (open source): https://github.com/lopi-py/figblox
- FigBloxUI: https://devforum.roblox.com/t/figbloxui-%E2%80%94-figma-to-roblox-ui-in-seconds/4446977
- UILint v2: https://devforum.roblox.com/t/plugin-uilint-v2-import-figma-ui-into-roblox-studio/4765869
- RoImport (free): https://devforum.roblox.com/t/free-figma-to-roblox-plugin-roimport/4731967
- Framewisp (paid, 7-day trial): https://devforum.roblox.com/t/framewisp-%E2%80%94-turn-a-figma-frame-into-native-roblox-ui-in-one-click/4759239
- Known caveat (Figblox author): UIPadding and UIAspectRatioConstraint inside a ScrollingFrame are buggy.

### Roblox UI libraries
| Library | URL | Stars | Licence | Note |
|---|---|---|---|---|
| Fusion | https://github.com/dphfox/Fusion | 835 | MIT | Reactive. The repo now describes itself as "a portable Luau companion library... with built-in configuration for Roblox" |
| React-lua (jsdotlua) | https://github.com/jsdotlua/react-lua | 589 | MIT | A port of React 17; Roblox's own internal pattern |
| Vide | https://github.com/centau/vide | 376 | MIT | Fine-grained reactive, Solid-like; small |
| UI Labs (storybook) | https://github.com/PepeElToro41/ui-labs | 208 | **GPL-3.0** | Live story preview without running the game. Watch the licence if you ship plugin code |
| flipbook (storybook) | https://github.com/flipbook-labs/flipbook | 130 | MIT | Supports React, Roact, Fusion and plain instances |

GUI-to-code converters for these libraries exist ("FFusion", "Vidgets"); they are third-party and unvetted: https://devforum.roblox.com/t/ffusion-convert-your-roblox-guis-into-fusion-components-free/4810694 ; https://devforum.roblox.com/t/vidgets-convert-your-roblox-guis-into-vide-components-free/4760321

Scaling plugins: AutoScale Lite/Plus (https://devforum.roblox.com/t/plugin-autoscale-plus-for-guis/601773/28) and Scalify Lite (https://devforum.roblox.com/t/scalify-lite-%E2%80%94-advanced-ui-tools/4914053).

### Icons and UI kits
- **game-icons.net**: about 4,133 game icons as SVG, **CC BY 3.0** (attribution required). https://game-icons.net/about.html ; https://icon-sets.iconify.design/game-icons/
- **Kenney** UI and icon packs: CC0 per the OpenGameArt listing for one icon set. **[UNVERIFIED for the UI pack]**, so check kenney.nl. https://opengameart.org/content/game-icons
- Icon generation: for Roblox simulator-style 3D icons, the existing local pipeline is the better route (Blender render, then Krita/PhotoCraft outline and drop shadow). Use the `krita` MCP's `remove_background`, `outline_layer` and `generate_image`. That is an inference from the installed tools, not something I found on the web.

### Saliency, metrics and accessibility checkers
- UEyes / UMSI++: https://github.com/YueJiang-nj/UEyes-CHI2023
- Aalto Interface Metrics (AIM): https://github.com/aalto-ui/aim (66 stars, MIT, Python backend); service at https://interfacemetrics.aalto.fi
- UIClip: https://huggingface.co/biglab/uiclip_jitteredwebsites-2-224-paraphrased (MIT)
- axe-core (Deque): web accessibility engine, MPL-2.0, about 7.3k stars (Snyk snapshot). It covers web and HTML mockups only, not Roblox. https://github.com/dequelabs/axe-core
- Game Accessibility Guidelines: https://gameaccessibilityguidelines.com/full-list/
- Xbox Accessibility Guidelines v3.2: https://learn.microsoft.com/en-us/gaming/accessibility/guidelines

### Claude skills for frontend and UI design
- **anthropics/skills, frontend-design** (already installed locally). Rules: ground the design in the subject; plan a compact token system (4-6 hex colours, type roles, ASCII wireframe) before code; avoid AI-default looks; one orchestrated motion moment; a quality floor of contrast, focus-visible and reduced motion. https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- **ui-ux-pro-max-skill**: MIT. It has 80 styles, 194 palettes, 74 font pairings, 141 UX guidelines and a BM25 search script that uses only the standard library. The star count is inconsistent: the live page showed about 164k, while older snapshots said about 11-12k. **[UNVERIFIED stars]**. It is web-focused, so mine its rules and palettes rather than install it wholesale. Scan it with SkillSpector first per CLAUDE.md. https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Local skills already relevant: `game-ui-ux`, `roblox-ui`, `roblox-ui-packs`, `roblox-ui-styles`, `concept-target-visual-gate`, `game-feel`, `frontend-design`.

---

## 3. Veteran knowledge

### Cognitive foundations (Celia Hodent, *The Gamer's Brain*)
- Hodent holds a PhD in psychology and worked on Fortnite at Epic, at Ubisoft and at LucasArts. Her framework splits UX into **usability** and **engage-ability**. https://www.routledge.com/The-Gamers-Brain-How-Neuroscience-and-UX-Can-Impact-Video-Game-Design/Hodent/p/book/9780367638184
- Engage-ability pillars: **motivation, emotion, game flow**. https://www.gamedeveloper.com/design/a-quick-ux-lesson-from-gdc-masterclass-teacher-celia-hodent
- Usability pillars, adapted from Nielsen: **signs and feedback, clarity, form follows function, consistency, minimum workload, error prevention and recovery, flexibility**. **[UNVERIFIED from a primary page: from memory of the book; Pocket Gamer confirms "Seven Usability Pillars" exist]** https://www.pocketgamer.biz/interview/76630/celia-hodent-on-the-importance-of-cognitive-science-and-a-ux-framework-to-improve-your-game/
- Put information **where the eyes and attention already are**, not in the screen corners. Apply Gestalt principles. (Same Pocket Gamer interview.)

### Studio lessons
- **Supercell / Clash Royale:** surface controls in the HUD instead of burying them in menus. Use swipeable tabs instead of separate menus. https://gamedeveloper.com/audio/6-examples-of-ui-design-that-every-game-developer-should-study. Popups rather than full-screen windows keep players oriented because the context stays visible behind them. https://discover.therookies.co/2020/02/24/game-design-ux-best-practices-detailed-breakdown-of-clash-royale/. Brawl Stars design talk, GDC 2019: https://gdconf.com/news/go-inside-design-supercells-new-hit-game-brawl-stars-gdc-2019
- **Blizzard / Hearthstone:** Derek Sakamoto's GDC 2015 talk on an immersive, tactile UI (the UI as a physical board) is free on GDC Vault. https://gamedeveloper.com/design/video-designing-an-immersive-user-interface-for-i-hearthstone-i-
- **Riot:** HUD work is framed around **readability and how information is digested across all stages of a game** (2025 esports HUD). The 2015 in-game HUD overhaul was also pitched as a readability evolution. https://lolesports.com/news/summer-broadcast-updates-the-hud ; https://riotgames.com/en/news/dev-clarity-in-league

### Rules of thumb (numbers an agent can enforce)
- **Spacing:** use a 4/8 pt scale (4, 8, 12, 16, 24, 32, 48, 64). Use 4 inside small components and 8 between components. Put line heights on a 4 baseline. https://www.ls.graphics/blog/why-8pt-grid-the-math-behind-clean-ui ; counterpoint for a 4 pt grid: https://uxdesign.cc/goodbye-8-point-grid-hello-4-point-grid-1aa7f2159051
- **Type scale:** use a modular ratio (1.25 "major third" for dense HUDs, 1.333 for menus). Keep 3-4 sizes per screen at most. **[Common practice; no primary source fetched]**
- **Colour 60-30-10:** 60% dominant (a neutral or background), 30% secondary (panels, text, navigation), 10% accent reserved for primary actions. The accent should be the single place the eye lands first. It is a guideline, not a law. https://www.freecodecamp.org/news/the-60-30-10-rule-in-design/ ; https://uxplanet.org/the-60-30-10-rule-a-simple-way-to-creating-catchy-user-interfaces-e9e2cf957213
- **Button states:** default, hover, pressed, disabled, selected/focused (for gamepad), plus loading. Give interactive elements a clear signifier (a GAG Intermediate guideline). In Roblox, GuiState selectors in StyleRules cover hover and press natively. https://gameaccessibilityguidelines.com/full-list/ ; https://create.roblox.com/docs/ui/styling
- **Animation durations (NN/g):**
  - About 100 ms for simple feedback.
  - 200-300 ms for a modal or panel.
  - Up to 400 ms for large travel; 500 ms starts to drag.
  - **Enter is slightly longer than exit** (for example 300 ms in, 200-250 ms out).
  - **Ease-out for entering, ease-in for exiting**; avoid linear; use ease-in-out sparingly.
  - Frequent animations should be shorter.
  
  https://www.nngroup.com/articles/animation-duration/
- **Roblox juice patterns:**
  - Hover: a `UIScale` child tweened to about 1.05-1.1.
  - Press: a squash to about 0.9-0.95, then restore.
  - Center the AnchorPoint first, or the pop is lopsided.
  - Guard or cancel running tweens.
  
  https://devforum.roblox.com/t/make-an-imagebutton-size-up-when-hovering-over/2169374 ; https://devforum.roblox.com/t/how-do-i-achieve-this-button-fluidity/2274415. **Do not tween UIStroke.Thickness on text**, per the official docs. https://create.roblox.com/docs/ui/appearance-modifiers
- **Roblox cartoony/simulator style:**
  - Chunky fonts (Luckiest Guy is the usual pick; Fredoka One and Gotham Black are common too).
  - A thick dark UIStroke on text and frames.
  - A UIGradient on **both** the fill and the stroke; they are independent.
  - Small or medium UICorner radius.
  - Light, saturated themes for playful games.
  
  https://create.roblox.com/docs/ui/appearance-modifiers ; https://robloxguidesigntutorial.pages.dev ; https://devforum.roblox.com/t/how-to-make-ui-styled-for-simulator-detailed-tutorial/2895762 ; https://devforum.roblox.com/t/ui-design-guide/2975811
- **Mobile Roblox:**
  - Two-thumb reach zones; reach differs between phone and tablet.
  - Keep the bottom corners for default controls.
  - Position custom action buttons relative to the jump button (the docs' sample: 0.8x the jump size, 20 px left).
  - Use context-sensitive buttons (show only when relevant).
  - Use ScreenInsets and avoid `None` for interactive content.
  
  https://create.roblox.com/docs/ui/cross-platform-design ; https://devforum.roblox.com/t/what-are-the-best-ui-screeninset-settings-for-buttons/3519333. The common breakpoint of a short side of 500 px or less meaning "small screen" comes from the community **[UNVERIFIED as official]**. https://devforum.roblox.com/t/the-correct-way-to-design-mobile-buttons/2494558
- **Cross-input:** every action must be reachable by gamepad, keyboard and touch. https://create.roblox.com/docs/production/publishing/adaptive-design

### Common mistakes (seen across sources)
1. Pure offset sizing, so the UI breaks on phones; or pure scale with no `UIAspectRatioConstraint`, so it stretches.
2. Buttons in the bottom corners collide with the thumbstick and jump button.
3. No pressed or disabled state, so taps feel dead (Hodent's "signs and feedback").
4. Too many accents: every button is gold, so nothing is primary (60-30-10 violated).
5. Animations too long; NN/g says long is more common than short.
6. Full-screen menus where a popup keeps context (Clash Royale).
7. Colour-only rarity or state, which fails colour-blind players (GAG Basic).
8. Off-grid, one-off padding values (eyeballed spacing).
9. AI-default aesthetics: the frontend-design skill lists them explicitly.
10. Judging with a VLM only. VLMs are at chance on subtle comparisons (MLLM-as-UI-Judge).

---

## 4. Best learning resources
1. **Game UI Database 2.0** (Edd Coates): 55,000+ screenshots and 1,700+ videos from 1,341 games. Filter by screen type, HUD element and controls. It is the reference library for few-shot retrieval. https://www.gameuidatabase.com ; https://gamedeveloper.com/design/game-ui-database-relaunches-with-new-features-video-support-and-over-55-000-screenshots
2. **The Gamer's Brain, 2nd ed.** (Hodent). https://www.routledge.com/The-Gamers-Brain-How-Neuroscience-and-UX-Can-Impact-Video-Game-Design/Hodent/p/book/9780367638184
3. **Roblox Creator Docs:** UI styling, appearance modifiers, cross-platform design, adaptive design, the UI/UX design guide and the wireframing tutorial. https://create.roblox.com/docs/ui/styling ; https://create.roblox.com/docs/production/game-design/ui-ux-design ; https://create.roblox.com/docs/tutorials/user-interface-design/wireframe-your-layouts
4. **NN/g:** animation duration and the 10 heuristics. https://www.nngroup.com/articles/animation-duration/ ; https://nngroup.com/articles/ten-usability-Heuristics/
5. **Xbox Accessibility Guidelines** and **Game Accessibility Guidelines** (both above).
6. **GDC Vault:** Hearthstone UI (Sakamoto 2015) and the Brawl Stars design talk (2019).
7. **DevForum UI guides:** "The Ultimate UI Design Guide" https://devforum.roblox.com/t/the-ultimate-ui-design-guide/1236916 ; "How to make a clean, appealing UI" https://devforum.roblox.com/t/how-to-make-a-clean-appealing-ui/1770083
8. **Datasets to mine for few-shot critique:** UICrit, UEyes, Design2Code.

---

## 5. Top 10 actions, ranked by impact

| # | Action | How to verify it worked |
|---|---|---|
| 1 | **Build a `ui-verify` gate** (a Luau script run through `execute_luau`). It walks PlayerGui and reports contrast for every text and button, tap targets under 44 px on a 390x844-class device, off-grid padding, buttons in reserved corner zones, missing pressed/disabled states, and missing UIAspectRatioConstraint on scale-sized squares. It is a hard-fail before anything is called done. | Seed a test GUI with 10 known violations; the gate must flag all 10 and pass a clean copy |
| 2 | **Multi-device screenshot matrix** (`capture_device_matrix` / Device Simulator: phone portrait and landscape, tablet, 1080p, 4K, console) on every UI change, saved as a contact sheet for the critic. | The sheet shows no clipping or overlap; a diff against the last good sheet is under threshold |
| 3 | **Encode a Roblox design-token StyleSheet template**: an 8 pt spacing scale, a 1.25 type scale, a 60-30-10 palette as `$tokens`, and GuiState hover and press rules with Styling Transitions (100 ms press, 200-300 ms panel in, about 200 ms out, ease-out in, ease-in out). Put it into the `roblox-ui-styles` skill. | New UIs reference `$tokens` only; a grep finds zero hard-coded Color3 or offset values outside the sheet |
| 4 | **UICrit-style critic prompt**: a fixed rubric, bounding box per issue, 3-5 retrieved few-shot examples (Game UI Database screenshots and Daniel's approved UIs), pairwise against the reference. | On 10 UIs with seeded flaws, the critic localizes at least 8; run it twice to check consistency |
| 5 | **Structural reference diff** (Design2Code-style: element box IoU, colour delta-E, text) for "copy this UI 1:1" tasks, with pixelmatch as a secondary check. | A score is reported per iteration and rises monotonically; the final IoU is at least 0.9 per element |
| 6 | **Figma round-trip loop**: official MCP `get_variable_defs` to StyleSheet tokens, the local `export_roblox` to build, a Studio screenshot, then `compare_renders`. Use Grab's write MCP or the local figma MCP to mock up in Figma first. | One shop screen goes Figma to Studio with the diff under threshold and no manual nudging |
| 7 | **Reference library and retrieval**: tag 200-500 screenshots (Game UI Database plus top Roblox simulator and anime games) by screen type and style in the Obsidian vault. Retrieve by similarity for both generation and critique. | Retrieval returns on-genre examples for 9 of 10 test briefs |
| 8 | **Juice library**: Hover and Press `UIScale` helpers, a number-tick counter, a reward pop with overshoot (Back easing), a shine sweep (UIGradient Offset tween) and a purchase confirm. All durations come from tokens, anchors are centered, tweens are guarded. | A capture_video of each recorded; frame-step shows no lopsided pops and no overlapping-tween jitter |
| 9 | **Accessibility pass**: a colour-blind simulation of every screenshot (deuteranopia and protanopia filters via Krita/PhotoCraft), a second channel for rarity (icon or shape plus colour), and a text-size option. | Rarity is distinguishable in all simulated views; the GAG Basic checklist passes |
| 10 | **Second-model judge**: run UIClip (a local CLIP model) as an independent quality score to catch Claude grading its own work generously, and log the disagreements. | Track the correlation of UIClip against Daniel's thumbs-up or thumbs-down over 20 UIs; drop it if it does not track |

Notes on the actions:
- Actions 1-3 give the biggest gain for the least work, because they turn taste into enforceable numbers.
- Before installing anything, scan third-party repos with SkillSpector, per CLAUDE.md.
- Check GPL-3.0 (UI Labs) before embedding its code.
