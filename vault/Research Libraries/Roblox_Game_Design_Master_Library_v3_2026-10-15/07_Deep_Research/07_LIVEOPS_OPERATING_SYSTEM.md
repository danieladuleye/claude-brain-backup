# LiveOps operating system: running a game after launch
**Official references:** [LiveOps essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials), [LiveOps planning](https://create.roblox.com/docs/production/game-design/liveops-planning), [Content updates](https://create.roblox.com/docs/production/game-design/content-updates), [Experience events](https://create.roblox.com/docs/production/promotion/experience-events), [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications), [Configs](https://create.roblox.com/docs/production/configs), [Experiments](https://create.roblox.com/docs/production/experiments).

## What LiveOps actually is
Not just a weekly update with a new currency. Live operations includes reliably operating the live experience: observing player behavior, collecting feedback, shipping relevant content, handling bugs, supporting communities, balancing economies, communicating changes, evaluating outcomes, and repeating sustainably. Roblox describes four components: content cadence, major updates, QoL improvements and bug fixes. A great launch without a sustainable way to extend the fantasy eventually exhausts content; a bad launch with weekly cosmetics doesn't create fun retroactively.

## Three distinct update layers
**Maintenance:** saves, anti-cheat, mobile/controller controls, performance, exploit patch, data migrations, player reports, fairness issues. Mandatory before marketing scale; can beat flashy content in long-term value.

**Content cadence:** extend existing systems cheaply: new vehicles, maps, fish, quests, decorations, weapons, pets, missions, cosmetic sets. Ideally build a *content pipeline* rather than hand-author every feature. A 'new egg' that requires rewriting major modules is a production architecture problem.

**Major expansion:** changes what players can do or how they interact: new game mode, trading, guilds, cooperative bosses, complex skills, world expansion, creator tools. Expansions should earn development cost and help at least one target cohort. More features do not automatically mean higher quality.

Roblox notes many games release content cadence updates around **two weeks to one month**, and suggests keeping a cadence release under roughly three weeks' effort for sustainability. These are examples/recommendations, not an obligation for solo developers.

## The event design brief, mandatory fields
- **Player value:** What unusual play, spectacle, discovery or expression is new?
- **Audience:** first-time, midgame, endgame, returners or community; which users are underserved?
- **Behaviour:** What action should the event make enjoyable? How does it connect to the normal loop?
- **Duration:** long enough for normal schedules and devices, not predicated on staying online all day.
- **Reward:** fair and predictable value; special cosmetic or event-specific resource; transparent odds where random.
- **Economy:** resource influx, sinks, unexpected stockpiling/price inflation, permanent progress consequences.
- **Comms:** teaser, event page, opt-in notification, in-game display, reminder, follow-up.
- **Operations:** timezone, launch/stop controls, rollback plan, data migration and owner.
- **Measurement:** participation, drop-off, average loops, return rates, payer vs free cohort, complaints, post-event retention.

## The LiveOps pipeline: T-14 to T+14 example
**T-14:** choose measurable goal, draft event concept, compare economy sources/sinks; plan time/size and analytics. **T-10:** asset work, data/event design, technical tests, player feedback poll. **T-7:** publish eligible event page; give community a clear honest reason to RSVP; create teaser; if using Roblox off-platform featuring, check current submission timing/criteria. **T-3:** QA mobile/console, load, server performance, rollback, economy exploit tests; finalize assets and capture. **T-1:** announce exact timing and requirements; ensure all features togglable through configs. **T0:** roll out, monitor telemetry and community reports. **T+1:** review crashes, drop-off, economy inflation, direct complaints; hotfix. **T+7:** compare pre/during/post normalized cohorts. **T+14:** postmortem, preserve good reusable systems, archive event.

This example is adjustable. Don't create advance hype if the feature isn't ready. Never let an arbitrary content calendar force broken patches.

## Choose events with a design taxonomy
- **System remix:** familiar actions have altered rules for a few days; strong because it costs fewer new assets.
- **Collaborative milestone:** players cooperate toward a clear goal; risk is that late joiners feel irrelevant. Include individual progress and clear rules.
- **Competition:** fair time trial/tournament for mastery; risk is exploit/latency/unequal stats. Use divisions or normalization if needed.
- **Collection hunt:** unique items found through normal play; risk is misleading rarity/exhaustion and unfair offline-time pressure.
- **Creative contest:** players create and exhibit; risk is content moderation overhead, judging transparency.
- **World event:** a visible dramatic encounter or environment transformation; risk is server performance/load and timezone exclusion.
- **Narrative chapter:** advances story and introduces mechanics; risk is costly one-and-done content.
- **Community milestone:** celebrate gameplay achievements; avoid artificial purchased engagement.

## Economy risk controls
Roblox's economy guide emphasizes currency sources/sinks and expected-value modeling. Estimate resource creation per event attempt × attempts × eligible players, break out new and veteran players, and assess the effect of event multipliers. Consider an isolated event currency and capped rewards when appropriate so temporary rewards don't permanently collapse core prices. Check edge cases (parallel claims, rejoin, exploit scripts, server rollbacks).

## Re-engagement tools: precise limitations
**Events & Updates:** Roblox event listing on experience page, opt-in event reminders, public event detail link. The official docs currently describe up to 10 ongoing/upcoming events, update announcements at most once every three days, max 60 characters, and eligible event featuring submissions. Verify current eligibility/RSVP rules rather than assuming featuring.

**Experience notifications:** opted-in users **13+**, personalized moments (e.g. player's project finished), not generic deceptive ad spam. Roblox docs mention minimum 100 visits, opt-in and rate limits including one notification per user per day from a game; delivery is not guaranteed. Use them for actual user-relevant triggers rather than false time pressure.

**Configs:** server-side runtime feature flags/values can support event activation or safe rollback without new publication. Changes must be designed and tested; do not use client input as trusted reward grant.

**Experiments:** causal A/B tests for onboarding, progression, pricing and other controlled configs, generally 14–60 days under current docs. Small games often lack power for fine-grained treatment effects; rely on qualitative tests and simple cohorts when underpowered.

## Event postmortem that actually improves future work
Record predicted vs realized: signups/RSVPs, event start attendance, eligible participation, percent completing first event action, normal core-loop activity changes, economy resource creation vs sinks, complaints/bug count, game crash and latency, payer/non-payer experience, D1/D7 among visitors and pre-event matched cohorts. Distinguish an event-driven acquisition spike from sustained retention. Then make one concrete change to your process (e.g. start QA sooner, smaller reward pool, better first event task, fewer repeated notification pushes).

## Sustainable cadence for a tiny studio
Use two alternating lanes: **stability/quality** and **content/expansion**. Keep one small backlog of reusable templates (items/maps/cosmetic themes), plus one longer feature lane. Automate routine asset generation, release checklists and smoke tests. During exams, illness or burnout, release a truthful QoL patch rather than promising an enormous event. A sustainable four-week roadmap often beats frantic weekly crashes.

## Conditions where LiveOps is not the answer
If newcomers do not understand the first action, fix FTUE; if action itself is boring, redesign; if currency resets, fix saves; if players dislike a paywall, don't sell a bigger pass. LiveOps extends something worth doing. It cannot substitute for finding the fun.
