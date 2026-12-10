# Roblox Thumbnail Studio Capture and Testing Pipeline

Reviewed 2026-10-11. The repeatable approach is to stage a real moment from the actual experience, capture it with a deliberate camera, then finish the image without promising a game state or visual quality the player cannot actually see.

Community workflow review added 2026-10-15 from RoClicks and the user-provided long-form thumbnail prompt. These are art-direction and production references, not proof of CTR. Roblox policy, live Creator Analytics, the connected Studio place, and real player behavior remain authoritative.

## 1. Start with the game's strongest honest moment

Write the intended player promise in a few words. Pick one instant that communicates the mechanic, fantasy, and stakes: a card reveal, a boss encounter, a vehicle drift, a pet interaction, a builder's before/after. Use models, animations, UI, VFX, and environments that are already in the game or are genuinely shipping. Do not invent a reward, UI button, character, map, or gameplay feature for the image.

Build a small shot list before opening Studio:

| Shot | Communicates | Keep readable |
|---|---|---|
| Hero | The fantasy and main character/object | Silhouette, eyes/face, clear foreground/background separation |
| Action | The core mechanic in motion | One action verb, one focal point, legible direction/motion |
| Reward/progression | What the player earns or changes | Actual reward, scale, rarity language, and interface state |
| World | The place players enter | One distinctive landmark, lighting, and an obvious path into the scene |

Make 2-4 meaningfully different compositions, not color swaps of the same crop. At thumbnail size, each should still show the subject, action, and game genre.

## 2. Stage a controlled capture scene in Studio

1. Duplicate the project or use a local staging place. Do not rearrange production objects in a published place just for marketing art.
2. Bring in the exact current game assets and scripts needed for the shot. Use the actual character rig, equipment, effect, UI state, and environment from the game where possible.
3. Hide unrelated editing helpers and clear temporary test objects. Do not hide a required UI affordance or imply that a feature exists when it does not.
4. Pose real rigs with Animation Editor/animation assets or a controlled test script. For an action shot, capture a frame from the actual running effect; don't hand-build a fake system that cannot run in the experience.
5. Compose camera, depth layers, silhouette, and negative space. Keep the strongest shape away from the bottom edge because Roblox may overlay metadata there. Leave room for small-scale legibility, not a text paragraph.
6. Set the real game's lighting and post-processing first. A separate capture-only camera and mild studio lights are fine, but compare the final look against actual gameplay on a representative device.
7. For live gameplay framing, start a solo playtest and use Studio freecam (`Left Shift + P`). Reposition for a clean angle; the official documentation recommends freecam for cinematic capture.
8. Capture the game view at high resolution. Preserve a clean original capture and note the place/version, camera position, lighting changes, asset IDs, and any capture-only setup.

### Eclipse posing path

For a staged action pose, prefer Eclipse Animator once its Studio plugin is installed and verified. Eclipse Video can hold synchronized motion reference and Eclipse Blender can support Blender-to-Roblox rig or animation transfer when Studio posing alone is too limited. As of 2026-10-15, Eclipse Video 1.7.7 is installed and running, Eclipse Blender 1.5.13 is enabled in Blender 4.5.4, and Eclipse Animator v1.0953 is owned but its local Studio plugin installation is still unverified. Check the Eclipse toolbar and complete a simple round-trip before relying on it for production.

Pose for a readable verb and silhouette at the final camera angle. Capture anticipation or peak action, not a neutral stance or the aftermath. Keep the actual rig type, accessories, proportions, equipment, and animation behavior intact.

## 3. Finish in Photoshop, Photopea, or another editor

- Work on a 1920×1080, 16:9 canvas. Roblox stretches images to 16:9; nonmatching source crops can distort. Keep uploads under 3 MB when using thumbnail personalization.
- Adjust exposure, contrast, color balance, sharpness, glow, and depth selectively. Preserve the game's genuine style and material detail; don't render a flat mobile game as ultra-realistic cinematic 3D.
- Separate the actual Roblox character/subject from the scene only when the composite remains visually truthful. Use shadows, contact light, rim light, and atmospheric depth so the cutout still belongs in the game.
- Use typography only when it adds information at a glance. Check it at phone-feed size, keep it away from bottom UI overlays, and avoid claims, offers, prices, or calls to action that Roblox rules prohibit.
- AI can help brainstorm compositions, clean a mask, upscale/denoise, or extend a background behind the subject. Keep the output tied to the real game: reject generated changes to gameplay UI, rewards, character features, branded items, effects, or world details that players will not see. Keep the original capture so every pixel can be checked against the real asset.
- Export a crisp sRGB PNG or JPG, then inspect it at 10-15% zoom and on a phone-sized preview. Check crop, compression, readable silhouette, UI/metadata overlap, artifacting, and whether the frame truthfully represents the experience.

## 4. Upload, test, and learn

Roblox currently supports up to 10 image/video items for an experience detail page. Uploaded images are free; authentic uploaded videos have a quota of three per month. Images should be 16:9 and ideally 1920×1080. Upload through Creator Dashboard → experience → Configure → Places → place → Thumbnails; use the Home Page and Experience Detail Page tabs for their respective surfaces.

The Home Page supports thumbnail personalization: activate 2-5 alternatives, start the test, and retain more than one active variant so personalization can adapt to different user segments. Review impressions, qualified plays, average playtime, and qualified play-through rate after enough data accumulates. Replace variants on a major game/content update. A click is not a win if the promised experience makes players leave immediately.

For every experiment, save:

- hypothesis and one change per variant;
- exact source capture/version and final export;
- start/end dates and major game updates or traffic changes during the period;
- impressions, qualified plays, qualified play-through rate, and average playtime by variant;
- decision, uncertainty/sample-size caveat, and next test.

Do not call a noisy early result a winner. Compare like-with-like traffic and consider the qualified play outcome, not clicks alone.

### Batch and review discipline

For a first round, explore distinct truthful promise families—progression, versus, spectacle, reward, and threat—rather than ten color swaps. Assign every reference a specific job such as camera, pose, palette, lighting, or material. Keep a record of the compiled prompt and the exact attached references when generative tools are involved.

Review a numbered contact sheet around 256 px wide. Hard-fail wrong spelling, wrong ratio, copied brands or characters, real people, toy-brick drift, invented gameplay, fake UI/rewards, unsafe content, and unreadable core assets. Among the survivors, favor one dominant focal subject, clean silhouette separation, one committed lighting idea, restrained effects, an instantly readable mechanic, and a promise the first session actually delivers. Advance only the best two or three, with small named changes in round two.

## Soccer Card Shop chart study — 2026-10-13

**Evidence:** verified against Roblox's live desktop Explore feeds for Top Trending, Up-and-Coming, and Top Playing Now, plus current Roblox search results and official 16:9 thumbnails for six soccer-card competitors. Chart order and concurrent-player counts are volatile; treat this as a dated snapshot, not a permanent ranking.

The strongest recurring compositions showed an immediately understood verb, transformation, threat, or reward. Examples included a car drifting off-road, a before/after makeover, paint controls pointing to the finished picture, an attack about to land, and an oversized rare object paired with a character reaction. Most stayed readable with one to three large forms, hard silhouette separation, and little or no small text.

The soccer-card niche is visually saturated with isolated cards, rarity numbers, red arrows, roulette wheels, licensed-player likenesses, and bright green baseplates. Those conventions explain the genre quickly, but copying them makes a game look interchangeable. A static card held in front of a generic environment communicates the collectible but not the shop loop.

For Soccer Card Shop, lead with the real blue/cyan pack being torn open and the rare blue card emerging. Keep one clear Roblox reaction, the actual shop softly visible behind the reveal, and only one readable rarity cue. This gives the image an action, payoff, and setting in one frame. A card-only frame can remain a secondary variant, but the empty gray-baseplate version should not ship.

At feed size, detailed card stats are texture rather than readable information. Prioritize the pack silhouette, rarity color, player face or character expression, and one large rating/rarity cue. Do not rely on six stat labels to carry the promise.

Avoid real-player photos, club kits, brand marks, and near-copies of commercial football-card frames unless the rights are documented. Use the game's own original player art and card language so marketing remains defensible and consistent with the shipped experience.

Test at least three truthful hypotheses rather than palette swaps:

- pack tear → rare blue-card reveal;
- shop counter reaction → card sale or value payoff;
- collection progression → common-to-legendary contrast.

Judge each on qualified play-through and early retention after the click. The reveal frame should win only if the first session quickly delivers the same pack-opening payoff.

## Soccer Card Shop production capture — 2026-10-13

**Evidence:** verified in a solo Studio playtest for place `118444757719309` (`Card game thing`). The existing owner-only preview commands provide safe, non-persistent capture states for BASIC, BOARD, WALKOUT, MEGA, RARE, EPIC, LEGENDARY, RAINBOW, and BLOOD pack openings. The client-local cutscene uses the production pack mesh, card templates, catalog data, shop environment, and reveal choreography without granting cards or changing save data.

The most reliable direct-capture sequence was:

1. trigger a production preview through `DevCommandRequest`;
2. capture the sealed pack around 1.5 seconds;
3. capture the three card backs around 4.3 seconds;
4. capture the first revealed card around 5.9 seconds;
5. capture the final three-card hold around 11.6 seconds;
6. preserve the original screenshot, then crop to 16:9 and apply only restrained color, contrast, sharpening, and a soft vignette.

This workflow produced clean 1920×1080 files below 0.6 MB without generative replacement of the actual assets. A generative edit that was asked to preserve the scene still invented new card art and changed the pack presentation, so it was rejected. For this game, direct Studio capture plus deterministic finishing is the safer default whenever exact card, pack, UI, or environment authenticity matters.

The strongest test set covers three different Success Formula promises rather than palette swaps: first-card reveal for **EXPLODE**, customer offer for **EARN**, and collection wall for **LAST**. Pack suspense is a useful curiosity challenger. Collection, customer, and automation shots prove the game is a shop-management loop instead of only a card-opening simulator.

Rights warning: the current production catalog visibly contains real-player photos, names, club kits, and marks. Those elements are genuine in-game assets, so using them is not clickbait, but their presence creates a separate rights and moderation risk. Prefer original player art for durable marketing unless permissions are documented.

## Authenticity and policy guardrail

Roblox's thumbnail documentation says images should be unique and relevant to what players encounter. Its video rules specifically require authentic, accurate gameplay and reject misleading gameplay, artificial visual enhancement beyond the real experience, external real-life overlays, voice-over, lyrics, and promotional claims. Apply that authenticity principle to images too: a polished Studio render can be cinematic, but the game assets, feature, and expected visual fidelity must be real. Keep all text minimal and descriptive.

## References

- [Roblox thumbnails and best practices](https://create.roblox.com/docs/production/publishing/thumbnails)
- [Roblox thumbnail personalization](https://create.roblox.com/docs/production/publishing/thumbnails#home-page-personalization)
- [Roblox Creator Dashboard](https://create.roblox.com/dashboard/creations)
- [Roblox Charts](https://www.roblox.com/charts)
- [Roblox discovery documentation](https://create.roblox.com/docs/discovery)

Related: [[Roblox Thumbnail Art Direction Playbook]], [[Hud's Guide to Roblox Success - Working Extract]], [[Roblox Experience Teardown and Iteration Method]], [[Roblox Interface Art Direction and Quality Gate]], apply the global Codex skill `success-formula` for concept verdicts, and see [[Asset Production Context]].

Community source map: [[RoClicks Roblox Development Field Review]].
