# Roblox discovery, metadata, exposure and player acquisition
**Current primary:** [Roblox Discovery](https://create.roblox.com/docs/discovery), [Acquisition analytics](https://create.roblox.com/docs/production/analytics/acquisition), [Publish games / metadata](https://create.roblox.com/docs/production/publishing/publish-games-and-places), [Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails), [Analytics overview](https://create.roblox.com/docs/production/analytics). Snapshot reviewed 2026-10-15. Treat older guru algorithm formulas as historical claims.

## Understand the platform funnel
**Impressions** (the game is surfaced) → **play-through** (someone enters) → **first-play survival** (player doesn't bounce) → **meaningful play** → **play days and return** → **co-play/spend** → **sustained distribution**. Acquisition sources are not interchangeable. The Home recommendation system uses retrieval (candidate selection) and ranking (personalized ordering). Roblox explicitly says external, sponsored and search signals can help an experience be considered in retrieval, **but the ranking stage uses users acquired through Recommended For You** rather than simply taking retention from any paid/user source. Don't claim that buying ads directly increases organic rank; ad campaigns may help discovery indirectly, and effects depend on the organically acquired audience's behavior.

## Read the live key signals correctly
Official current documentation prioritizes play-through rate, first-play bounce, play days per user and playtime per user; also considers intentional co-play, among other signals. Their definitions and weights can change. Highly localized audience mix, holidays, device distribution and competition may move traffic even if game quality has not changed. **Never promise a fixed CCU/retention threshold to 'trigger the algorithm.'** Use benchmarks visible for *similar games* inside your dashboard, not influencer claims.

## Metadata is a truthful sales pitch
**Name:** Short and distinct, signals verb + fantasy. Avoid keyword-spam strings, copied names, misleading 'FREE ROBUX' claims, gratuitous title changes. **Icon:** One clear subject, readable at tiny size, promise the action. **Thumbnail:** Communicate actual gameplay or update, not an attractive scene unrelated to the game. **Description:** First sentence identifies genre and actual interaction; subsequent sentences highlight social/replay features that exist. **Category/genre:** correct taxonomy. **Preview:** enough authentic in-game content to confirm the fantasy.

## The thumbnail-read experiment
1. Prepare three *genuinely distinct* concepts of the same true gameplay, not near-identical color swaps.
2. Show each at approximately its real mobile tile size for 1–2 seconds.
3. Ask unbriefed testers: 'What action would you perform?' Log precise verb.
4. Observe whether ad/organic traffic completes the promised first action and returns.
5. Do not maximize click/play-through while ignoring bounce. A lie is a bad growth strategy.

**Asset dimensions are platform-dependent.** Roblox's thumbnail documentation specifies 16:9 thumbnails and recommends high-resolution 1920×1080 for uploaded images. Icons use different image placement/cropping; inspect on supported devices and verify Creator Hub requirements as they evolve.

## Search relevance vs Home recommendations
Search responds to intent and relevance, including semantic understanding; titles/descriptions help people locate a game matching their query. Home is personalized recommendations, not a straightforward SEO keyword position. A unique game with a clear title can benefit from both; stuffing trending terms into metadata while promising unrelated content can reduce discovery.

## Weekly discovery diagnostic
- Acquisition mix: Home, Search, sponsored, external, friends, other sources; new vs returning, device/geo splits.
- Impression-to-play through by creative and source.
- First-play bounce buckets (not just overall session length).
- Funnel: initial load → first action → first success/failure → repeat action → return.
- Return metrics by first-play source (don't mix paid, organic and lapsed without labels).
- Intentional co-play and referral/share participation.
- Notes for calendar effects and major competitor launches.

## If the game is invisible
Check (a) public eligibility/metadata quality, (b) correct genre and search relevance, (c) whether there is even a small stream of users to generate observations, (d) whether arrivals bounce quickly, (e) poor thumbnail promise vs actual gameplay, and (f) crashes, loading, device incompatibility. Paid ads can buy a *diagnostic* sample if budget allows, but do not scale unresolved churn.

## If impressions jump but conversions fall
Traffic may have expanded to less-matched users. Audit the same creative by source and device, and compare date windows. Avoid overreacting to two-day noise. The platform explicitly notes that rates can dip during discovery expansion. A temporary top-funnel dip is not sufficient evidence to rewrite the game.

## Launch and update interactions
Experience events can appear in game details and event surfaces; update posts and eligible notification flows can reach opted-in players. Use a public event page and a meaningful change in the actual game so the advertised promise is fulfilled immediately.

## Anti-patterns
'New update' every day with no content; massive giveaway bait; ads pointed at an unavailable feature; incorrect genre tag; heavy UI blocking first playable action; hiding real first action behind a long tutorial; optimizing Robux spend instead of player satisfaction; relying on fake social proof or copied IP.
