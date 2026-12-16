---
tags: [pro-tips, ui, ux, hud, gfx, thumbnails, sound]
status: findings
date: 2026-12-15
---
# UI/UX, GFX (thumbnails/icons) and sound: pro rules

## Game UI/UX
Sources:
- [Unity: UX/UI basics](https://unity.com/blog/video-game-ui-ux-basics)
- [Unity mobile UI best practices](https://blog.unity.com/en/games/mobile-ui-design-best-practices-part-1)
- [HUD mistakes from a UI/UX art director](https://bootcamp.uxdesign.cc/7-obvious-beginner-mistakes-with-your-games-hud-from-a-ui-ux-art-director-d852e255184a)
- [Apple WWDC17 game UI](https://developer.apple.com/videos/play/wwdc2017/811)
- [Roblox UI/UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design)
- [GameAnalytics: UI and conversions](https://www.gameanalytics.com/blog/how-to-make-your-game-ui-shine-and-increase-conversions)

Rules:
- **Hierarchy list first.** Write down everything on screen and number it by importance. Build the top items first and the rest around them. Every screen communicates a priority order, whether you designed one or not.
- **Safe areas and anchoring before any element.** In Roblox use `ScreenGui.SafeAreaCompatibility`/`ScreenInsets`, anchor points and scale sizing.
- **Tap targets ≥ 44×44 pt** (Apple). On Roblox phones, keep the main buttons near the thumbs and off the jump/joystick zones.
- **Consistency beats novelty.** One button style, one corner radius, one stroke width, one icon style. Players build a mental map.
- **Juice is feedback with weight:** hover/press scale (about 0.95 → 1.05), a sound on every press, number popups, tweened bars, a shine sweep on buyables.
- **Readability at small size.** Test at phone resolution, check contrast, keep text short, and pair colour with an icon or shape so colourblind players can still read it.
- **Playtest by watching.** Players blame themselves for bad UI, so their struggle is your bug.
- **Monetisation UI:** the shop button is always visible and close to the reward moment; offers are tied to context.
- Already in our skills: `roblox-ui-styles`, `roblox-ui-packs`, `roblox-ui`, Figma MCP. The missing piece is a **numeric UI check**: measure padding, stroke and radius consistency across frames from the Studio tree (attributes), plus a screenshot critic.

## GFX: thumbnails and icons (Roblox)
Sources:
- [Roblox thumbnails docs](https://create.roblox.com/docs/production/promotion/thumbnails)
- [Staff tips for thumbnail personalization](https://devforum.roblox.com/t/5-tips-from-roblox-staff-to-get-the-most-out-of-thumbnail-personalization/3471689/13)
- [DevForum: icon guide](https://devforum.roblox.com/t/creating-a-proper-roblox-icon-a-guide-based-on-my-preliminary-research/1774810)
- [Optimize CTR with icons and thumbnails](https://devforum.roblox.com/t/optimize-ctr-with-icons-and-thumbnails/3316365)

Rules:
- **The icon wins the click in the feed; the thumbnails sell the game on its page.** They are separate jobs.
- Icon: 512×512. It must read at about **150 px**. One focal subject, one action, strong lighting that separates it from the background, high saturation and contrast.
- Thumbnails: 16:9 at 1920×1080, up to 10 per game. Text, if any, is a hook of about 3 words in caps.
- **Thumbnail personalization (official):** Roblox A/B tests thumbnails per user group, with an average **+8.5% qualified play-through rate** (some games +50%). Always upload several variants.
- Test, don't guess: swap one variable per week and compare CTR.
- A thumbnail is a **conversion ad, not art**.
- Already in our skills: `roblox-thumbnail(s)`, `walroo-freakify`, plus a `look.py` busyness/palette check against the top games in the niche.

## Sound design
Sources:
- [MCV: 11 top game sound tips](https://mcvuk.com/development-news/11-top-game-sound-design-tips/)
- [Game sound design primer](https://gamedeveloper.com/audio/sound-design-for-video-games-a-primer)
- [A Sound Effect game audio tips](https://asoundeffect.com/game-audio-tips)
- [MusicRadar layering](https://www.musicradar.com/how-to/12-tips-and-tricks-for-layering-sounds)
- [SFX tips for game devs](https://sfxengine.com/blog/sound-design-tips-for-game-developers)

Rules:
- **Decide the feel first.** Pickups feel rewarding (bright, rising), hits feel weighty (low thump plus crack), errors feel blunt (dull, short).
- **Layer by role, not loudness:**
  - **transient** (click or crack, a few ms) for instant response;
  - **body** (mid thump);
  - **tail** (debris, reverb, whoosh-out);
  - a **sub** layer for big hits.
  Each layer gets its own frequency space. Alignment between the layers changes the character of the sound.
- **Tight, instant transients.** Game SFX must fire on the input frame, so trim the silence before the attack to 0 ms.
- **Tame stacked peaks** with a transient shaper, light saturation or a limiter. Normalise loudness across the set.
- **Variation:** repeated sounds (footsteps, hits) get 3–5 variants plus about ±5% random pitch and volume per trigger. Rare sounds can have one.
- **Per-surface sets:** wood, metal, flesh, grass.
- UI sounds: short (< 150 ms), soft, consistent family; confirm is higher than cancel.
- Roblox: the new **Audio API** (AudioPlayer, AudioEmitter, AudioListener, Wire) replaces Sound and SoundGroup (see best practices). Randomise `PlaybackSpeed` for pitch.
- Claude can't hear, so check numerically (ffmpeg):
  - integrated LUFS per category (UI ≈ −20, SFX ≈ −16 to −14, check true peak ≤ −1 dBTP);
  - leading silence < 5 ms;
  - duration within target;
  - spectral centroid (bright vs dull) matches the intended feel.
