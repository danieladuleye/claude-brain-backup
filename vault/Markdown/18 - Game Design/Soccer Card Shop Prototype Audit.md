# Soccer Card Shop Prototype Audit

Status: project-specific, evidence-backed snapshot  
Verified: 2026-10-11  
Evidence: connected Studio playtest, current configuration audit, Roblox Creator Hub genre/discovery guidance, and live Roblox chart/comparable review.

## Player fantasy

Own a soccer trading-card shop, tear open packs, discover valuable players, keep favorites for a visible collection, sell duplicates, and expand the shop.

The child-readable money shot is the pack tear and rare-card reveal. Marketing should foreground that moment while preserving the game's real card silhouette and pack colors.

## Current vertical slice

- 150 cards across 10 equally sized card families.
- 10 packs with 15 obtainable cards each.
- Solo-first build, buy, open, keep-or-sell, earn, upgrade, and collect loop.
- Collection, shop growth, rarity chase, offline earnings, quests, and social comparison surfaces.

## Success Formula verdict

- **EXPLODE — strong prototype pass, telemetry unverified.** The fantasy and reveal are legible. The true first-join tutorial hides the surrounding HUD, focuses the current instruction, and restores the main buttons and quest stack after completion. The earlier crowded-screen criticism came from observing a returning/post-tutorial state and was incorrect. The title should still sell ownership/opening rather than only selling cards.
- **LAST — design pass, telemetry unverified.** Collection completion, pack tiers, shop growth, mutations, and visible card artifacts create return goals. D1/D7 and session-depth evidence are still required.
- **EARN — design pass, telemetry unverified.** Time, pack access, collection, cosmetics, and status fit the fantasy. Preserve a complete free loop and use pity/progress protection for controlled RNG.
- **Empty-server viability — pass.** Friends should add flex, comparison, trading, and visits, not become mandatory.

## Discovery direction

Recommended title: **Open a Soccer Card Shop! ⚽**

Recommended classification: **Simulation / Tycoon**. Roblox defines Tycoon as managing a business or base, which matches the shop-building loop more closely than Sports or Board & Card Games.

Metadata must remain accurate. A clickable generic gold card that is absent from the game is weaker than a truthful thumbnail built around the actual blue Team of the Year frame and blue/cyan pack.

## Planned product expansion

- Collectible soccer balls, boots, and jerseys broaden the fantasy from a card store into a complete soccer shop.
- Plot expansion creates visible progression, aspiration, and a scalable economy sink.
- An FPL-like best-XI layer can turn collection into strategy: players select their strongest eleven and compete with other players. Support AI or asynchronous opponents so the feature still works in an empty server.
- Boss or cooperative event content can follow later if it consumes the same squad-building and shop progression rather than becoming a disconnected system.

The fantasy XI layer has the highest long-term leverage. It makes cards useful beyond rarity, creates lineup decisions and seasons, strengthens social rivalry, and creates a reason to revisit the shop economy. New merchandise categories should introduce sets, customer demand, display value, equipment effects, or collection bonuses; adding only more item counts would increase breadth without depth.

## Prototype packaging

- Thumbnail: expressive blocky shop owner opening the real blue/cyan pack; actual blue shield card silhouette rising from it; one readable `99 RATED?!` hook; shop and customers as context.
- Icon: extreme close-up of the owner reaction plus the same real blue card and pack; no extra copy beyond the card rating.
- At small size, preserve two dominant silhouettes: face and card. Avoid shelves, multiple currencies, UI panels, and excessive particles.

## Test plan

Use thumbnail personalization or controlled ads to compare truthful variants. Judge qPTR together with first-session survival so click gains do not hide promise mismatch. Track joined, loaded, began front desk, completed front desk, bought first pack, opened first pack, chose KEEP or SELL, bought first upgrade, repeated the loop, and returned on D1.

## Launch economy verification — 2026-10-12

Evidence: connected Studio source audit, deterministic four-hour stress simulation, runtime server verification, Roblox economy-event guidance, and current comparable-loop review.

- Pack prices remain a readable 100-to-100M ladder and each of the ten families contains 15 players.
- Market and customer resale are capped by the server-side family budget, preventing immediate pack-flip arbitrage.
- Offline earnings remain intentionally conservative: 2.5% efficiency, one-hour cap, $1M base cap, and 10% of the next-pack budget.
- Plot construction totals $122.5K and ten permanent upgrade families create early through endgame sinks.
- All meaningful cash sources and sinks already send server-side economy telemetry.
- The launch risk was passive compounding, not a shortage of sinks. The old three-card paybacks were 7-5,000 seconds, and the $10K tutorial grant skipped most of the opening ladder.
- Launch paybacks are now 45, 110, 240, 480, 900, 1,500, 2,400, 3,600, 5,400, and 7,200 seconds. The tutorial grant is $2K and the UI copy matches.
- In the deliberately aggressive stress test, Team of the Year moved from 2.92 hours to beyond the four-hour test window; Icon moved from 1.67 to 3.29 hours. This is an upper bound, not a retention claim.
- Runtime verification confirmed the new curve and all five badge IDs loaded on the server without launch errors.

Release telemetry guardrails: target source/sink ratio of 0.9-1.15 after onboarding, separate payer and non-payer wallet p50/p90, keep mature card-claim income below 70% of total sources, and keep packs/builds/upgrades/orders above 70% of total sinks. Only retune from live D1/D7, session, tier-reach, wallet, and economy-event data.

Release badges:

- Fresh From the Wrapper — first pack — `2252948567097185`
- First Sale — first customer — `2246247618960434`
- Squad Builder — 25 base players — `2343463528221784`
- Century Club — 100 base players — `2491135650665615`
- Welcome to the Shop — first safe data load — `1561687623048823`

The 150-player completion badge was repurposed because the catalog is designed to grow. The 25- and 100-player milestones remain provisional progression beats until the final release badge set is approved.

## Related notes

- [[First Session Design Checklist]]
- [[Football Card Portrait Composition]]

## Tackle Soccer Stars map pivot — 2026-10-13

Evidence: connected Edit-mode inspection of the user-authored `Place1` map plus an Edit/runtime inspection of the open `kick a lb.rbxl` reference.

- Keep the user's compact layout: four rear storage plots, two inward-facing side plots, and one short tackle lane.
- Preserve authored border construction exactly. The Section1 green cap intentionally overhangs the brown layers, and the lower brown faces align across adjoining sections even when their centers and widths differ.
- Use low X-rail fences to make each storage plot read instantly. Repeat posts around the perimeter and leave a wide entrance facing the lobby.
- Plot fences are a spatial ownership cue. They should not become tall buildings, decorative trim, or a traversal obstacle.
- The first fence pass uses 34 simple anchored parts per plot across six plots. Recheck mobile rendering and collision once gameplay is wired; this Edit-mode pass is visual evidence only.
- Fence rails and posts are visual ownership markers and use `CanCollide = false`; all 204 fence parts were verified noncollidable in Edit mode.
- Each plot has two 8 x 0.6 x 5.5 stat pads inside its front corners: red Strength at local X -12.25 and blue Speed at local X 12.25. Their local Z is 21.65, which keeps both pads inside the plot and preserves the center entrance.

## Tackle Soccer Stars juice and platform pass — 2026-10-14

Evidence: connected Edit-mode inspection of `tackle soccer players` (`109940126300826`), both open Steal an Egg references, the existing Soccer Card Shop collection contract, Roblox Creator Hub cross-platform guidance, Edit-mode Luau compilation, and a final gameplay pass performed only after implementation was complete.

- The preferred SAE reference uses an explicit guardian state machine, a globally valid escape route, a short alert burst, chase music lifecycle, and cleanup on every terminal state. `Place1` is useful mainly for its simple pickup-to-looping-chase-audio lifecycle; its per-enemy movement/teleport behavior is not the preferred architecture.
- Collection claims now use dedicated server-confirmed `ClaimCardIncome` and `ClaimAllCollectionIncome` RemoteFunctions. The server still validates ownership, distance, displayed-copy receipt, loaded data, and cooldown before returning a structured result. Client cash feedback only follows an authoritative positive payout; rejected or failed requests expose a useful reason.
- Controller collection parity now includes visible cyan card focus, D-pad card selection, L1/R1 page turns, and R2 claim. Mouse and touch keep the authored 3D SurfaceGui interaction. Owner-only card SurfaceGuis cull after 90 studs instead of rendering at unlimited distance.
- Slide and shoot use contextual cross-platform bindings and `UserInputService.PreferredInput` for keyboard, touch, standard-gamepad, and micro-gamepad hints. The authored touch buttons remain the only touch buttons; scripts do not create duplicate permanent controls.
- Interactive ScreenGuis use `CoreUISafeInsets`. Goal/slide VFX scale down for touch, `SetLowEffects`, and Roblox reduced-motion preference. The old client-wide workspace text-scaling mutation was removed because it silently rewrote authored world/UI typography and added unnecessary descendant work.
- Chase presentation now has a local loop/fade lifecycle, SAE-style red guardian highlight, alert/warning audio, reduced-motion camera response, and guaranteed cleanup on Saved, Caught, Lost, PackPlaced, character removal, or state loss.
- Goal, shot, slide, tackle, and caught moments use capability-safe local haptic cues. Audio feedback respects the player's SFX/music attributes instead of bypassing settings.
- A duplicate `ReplicatedStorage.Game.Configs.PackConfig` differed only by trailing whitespace and made `WaitForChild` selection ambiguous. One canonical module remains; the removed duplicate is preserved under `ServerStorage.Tackle_DOPAMINE_PLATFORM_PASS_Backup_20261014`.
- Final gate: all nine touched scripts compiled successfully, both claim RemoteFunctions exist, and the canonical PackConfig count is one. The final playtest found and fixed one missing optional `Slide.Hint` wait, then restarted cleanly with no infinite-yield warning. Claim All paid 8,451 cash and a single-card claim paid 94 through the authoritative RemoteFunctions; live chase/guard feedback rendered in Android and Xbox viewport simulations. True touch/controller hardware input, physical haptics, and sustained weak-device thermal profiling remain hardware-only validation items.

## Tackle Soccer Ball Blender asset — 2026-10-14

Evidence: Blender 4.5.4 LTS source build and render, `audit_blender_asset.py`, logged-in Studio asset creation, close Edit-mode visual inspection, and a final runtime clone check across all four live plot balls in `tackle soccer players`.

- The first procedural equirectangular texture was rejected because its borders visibly wobbled across the sphere triangulation. Mesh `82610557456875` and texture `94306293397645` are superseded and must not be reused.
- The replacement uses dLeom's explicitly non-AI CC0 Blender soccer-ball source for real panel-aligned topology. Its two authored panel materials are baked into the source UV map, producing crisp black pentagons without procedural or AI-generated edge artifacts. Source and license provenance are recorded in `assets/soccer_ball_v1/TEXTURE_SOURCE.md`.
- The canonical replacement is centered at `2.6 × 2.6 × 2.6` studs with 2,162 vertices, 2,160 source polygons, 4,320 evaluated triangles, one UV set, and one baked leather material. The audit reported zero boundary edges, loose vertices, non-manifold edges, zero-area faces, transform issues, or warnings.
- Reproducible source, downloaded CC0 originals, Blender build script, GLB, FBX, 1024-square baked albedo, Roblox mesh JSON, audit JSON, and preview remain under `assets/soccer_ball_v1/` in the active checkout.
- Current user-owned Roblox assets are model `87146509154895` version 2, mesh `138539049848935`, and texture `98002735973741`.
- `ServerStorage.Ball.Core` is the new MeshPart with precise rendering, hull collision data, the original non-collidable gameplay contract, centered pivot, exact 2.6-stud size, and `SoccerBallSurface` pointing at the new baked albedo. The former plain Part remains preserved at `ServerStorage.TackleSoccerBall_Backup_20261014.BallBeforeTexturedMesh`.
- Final runtime evidence: `Workspace.Zones.Section1.Ball` through `Section4.Ball` all spawned with mesh `138539049848935`, ColorMap `98002735973741`, and the exact `2.6` stud size. The Output log stayed clean apart from MultiPhotobooth plugin load lines; the test was stopped and Studio returned to Edit mode.
- For user-owned mesh replacement, `MeshPart.MeshId` is read-only in plugin execution and mesh assets do not currently support `CreateAssetVersionAsync`. Upload the new EditableMesh with `CreateAssetAsync`, create its MeshPart with `CreateMeshPartAsync(Content.fromUri(...))`, preserve the gameplay properties, then version the containing Model asset.

### Nine original Tackle Soccer variants — 2026-10-14

- Built nine original, non-AI UV textures around distinct readable categories: Volt Strike (high-visibility match), Solar Flare (night match), Tidal Wave (beach), Nebula (galaxy special), Crown Gold (champion), Frostbite (winter), Street Pulse (street), Retro Wave (heritage), and Toxic Hazard (arcade rare). Brand graphics and logos were not copied.
- All variants reuse the clean production mesh `138539049848935`, exact `2.6 × 2.6 × 2.6` size, 2,162 vertices, 4,320 triangles, and one UV set. This keeps mobile memory and geometry cost predictable while the nine 1024-square ColorMaps provide the differentiation.
- Blender source, GLB pack, texture-generation script, gallery and individual renders, audit JSON, manifest, and reference notes live under `assets/soccer_ball_variants/`. `audit_blender_asset.py` reported zero warnings across all nine watertight meshes.
- Uploaded texture assets: Volt Strike `118477830289724`, Solar Flare `87208721265993`, Tidal Wave `132981071805001`, Nebula `125178755892615`, Crown Gold `132498404693982`, Frostbite `106861595282759`, Street Pulse `136099713529430`, Retro Wave `90890468480973`, and Toxic Hazard `80309176604858`.
- Uploaded user-owned model pack: `109045204692047` (`Tackle Soccer Ball Variants Pack`). The live place stores the editable set at `ServerStorage.BallSkins`; each child is a full clone of the canonical `ServerStorage.Ball` contract with only its SurfaceAppearance ColorMap changed and useful display/type/asset attributes attached.
- Final playtest ran only after the full batch was installed. All nine runtime variants matched mesh ID, ColorMap ID, and exact size; all four live section balls still spawned with the canonical mesh; Output remained clean apart from MultiPhotobooth load lines. The test was stopped and Studio returned to Edit mode.
