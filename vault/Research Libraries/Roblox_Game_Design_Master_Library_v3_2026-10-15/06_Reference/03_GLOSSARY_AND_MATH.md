# Game-design glossary and compact quantitative reference

**Core loop:** the series of meaningful, repeated actions that builds progression. Different from any small action animation.

**Micro-loop:** action, response and correction during moment-to-moment play.

**Meta-loop:** long-term progress across multiple runs or days (account, collection, mastery, community).

**Fantasy:** who/what the player imagines doing, summarized as a verb and situation; not merely visual skin.

**Game feel:** tactile response of controls, movement, animations, feedback and presentation as experienced by player.

**Juice:** polish that amplifies legible actions and their consequences. Excess juice can make the game less usable.

**FTUE:** first-time user experience; everything from join and control discovery to understanding/finishing the first loop.

**Affordance:** visible clue about how an element can be used, such as a handle looking grab-able.

**Signifier:** cue that signals what to interact with, like a highlight or button glyph.

**Telegraph:** readable clue about an incoming attack or event, giving the player time to respond.

**Agency:** ability to make choices that produce meaningful, understandable consequences.

**Skill ceiling:** maximum mastery possible. A simple-to-enter game can have a high ceiling if good decisions matter.

**Dominant strategy:** a generally optimal option that removes reasons to choose alternatives.

**Tension:** anticipation built by interesting uncertainty, risk, stakes or time limits. Not interchangeable with friction.

**Friction:** time/confusion/inputs that obstruct the intended experience without creating a worthwhile decision.

**RNG:** random number generation. Distinguish outcome selection from reveal timing and player's perception.

**EV / expected value:** `EV(X)=Σp_i × x_i`, an average over many draws; not what a single user will necessarily obtain.

**Variance:** how much possible outcomes spread around mean. High variance can create rare highs and long unrewarded streaks.

**Sink:** currency/resource removed from active supply through an action (purchase, upgrade, crafting).

**Faucet/source:** action or mechanic that creates new currency/resources.

**Inflation:** growth of currency supply relative to meaningful things to buy; destroys effective scarcity.

**Softcap:** gradual diminishing marginal returns on a statistic, rather than a hard maximum.

**Pity system:** a guarantee/increasing chance or fail-safe after unsuccessful draws; must be modeled, not merely claimed.

**Prestige:** voluntary reset of short-term progression in exchange for meta-progress.

**D1/D7/D30:** fraction of an install/first-session cohort returning one/seven/thirty days later, subject to platform definition.

**CCU:** concurrent users, a point-in-time count; not equivalent to daily unique users or long-term retention.

**DAU:** daily active users; a count of unique daily users, not total visits.

**PTR:** play-through rate from organic recommended-for-you impression to play under Roblox's current definitions.

**First-play bounce:** proportion of new users ending their initial session quickly; Roblox currently highlights under-60 and 61–180-second segments.

**ARPPU:** average revenue per paying user in a period (revenue divided by number of paying users), not per total user.

**Payer conversion:** paying users divided by eligible users in a defined cohort/window.

**Cohort:** group of players sharing a defined property (e.g., first joined in same week on mobile via Home).

**Funnel:** ordered stages where loss between adjacent steps reveals a problem location, not necessarily the root cause.

**Experiment guardrail:** metric that must not worsen unacceptably while optimizing a primary target.

**Selection bias:** people who choose an action are not randomly comparable to those who don't.

**Survivorship bias:** studying only successful launched titles hides the designs that followed similar rules and failed.

**Instrumented event:** explicitly logged and validated player action or state transition used for analytics.

**LiveOps:** continuous maintenance, fixes, content updates, events and communication for an ongoing experience.

**Negative feedback loop:** design/system forces that reduce runaway advantage and support recovery.

**Positive feedback loop:** accumulated power improves future power gathering. Useful for progression, can create a snowball.

## Mini calculations

**Funnel step completion:** `users_completed_stage_k / users_eligible_for_stage_k`, with strict event window/cohort definition.

**Loss across a step:** `1 - stage_k_plus_1_users / stage_k_users`, only with consistently de-duplicated users and an appropriate window.

**At least one success in n independent attempts:** `1 - (1-p)^n`.

**Expected income/minute:** `(P(success)*reward_success + P(fail)*reward_failure - cost_per_attempt) / mean_duration_minutes`. Formula assumes stable rates and no simultaneous earnings.

**Estimated upgrade time:** `(price - current_balance)/expected_net_income_per_minute` when numerator positive and income positive. Approximate only.

**Daily retained fraction:** `returning_unique_first_day_cohort_players / eligible_first_day_cohort_players`, aligned to your analytics platform's temporal definitions.

**Goodhart's warning:** optimizing a proxy (time connected, clicks, monetization conversion) can harm the underlying player enjoyment it was intended to represent.
