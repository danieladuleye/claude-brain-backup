# 04 — RNG, rarity, collection and probability without broken economies

Randomness can introduce surprise. It does NOT independently create good play. The player must enjoy acquiring, using, trading (if allowed), displaying, or deliberately pursuing the outcome. Good RNG produces varied stories; bad RNG becomes an opaque grind.

## Probability sanity check

For independent pulls with rare-item chance `p`:

- Probability of **no** rare in n pulls = `(1-p)^n`.
- Probability of **at least one** rare in n = `1-(1-p)^n`.
- Expected number of pulls until first rare = `1/p`.
- The **median** time to first rare is the smallest `n` with `1-(1-p)^n ≥ 0.5`, approximately `ln(0.5)/ln(1-p)`.

Example with `p=1%` (not a recommended drop rate): expected first rare = 100 pulls; after 100 pulls, chance of having received at least one = `1 - 0.99^100 ≈ 63.4%`; **36.6%** still have none. A displayed '1 in 100' is not a promise of one in 100 attempts.

If each roll costs 2 minutes, 100 pulls is ~200 active minutes. If runs are 10 seconds, only ~17 minutes. **Probability must be evaluated with time-to-pull** and how long a user actually plays.

## Expected value does not guarantee a good experience

A pack cost of 200 coins with nominal reward expectation 250 coins looks generous. But if 99% of outcomes are worth 10 and 1% worth 24,010, most players lose value. **Median, percentiles and worst-case drought** affect perceived fairness more than arithmetic mean. Distinguish value in actual gameplay, resale value and visual prestige.

## Pity and protection mechanisms

- **Hard pity:** guaranteed rare at a fixed threshold n. Simpler to explain, sets maximum drought.
- **Soft pity:** increasing probability after threshold; must calculate and disclose conditional outcomes where required.
- **Duplicate protection:** reroll or convert duplicates to materials; may alter rarity supply drastically.
- **Collection crafting:** every attempt creates progress toward a deterministic long-term reward, even with bad luck.
- **Direct goal route:** offer a nonrandom path to aspirational item, especially when random rewards are paid.

For pity with a capped n guarantee, expected attempts can be calculated as `E[N]=Σ_{k=0}^{n-1} P(N>k)`. If the chance changes with k, do not use simple `1/p` or an unchanged published base drop rate. For duplicate protection, outcomes become player-state dependent; odds must be recalculated if relevant policy requires it.

## Rarity is a stock-flow problem

`Expected new copies of item/day = eligible pulls/day × actual item probability`, plus event grants/trading changes. An item can be 1 in 10,000 yet common in a game with millions of daily pulls. Relative supply per *active collector* matters more than the headline odds.

Track: pulls per active user, outcomes by tier, per-user dry streak P50/P90/P99, duplicate share, items minted/destroyed, collection completion rate, rare item usage, and abandoned sessions after disappointments. For trading economies also monitor listing depth, realized sale price, gross transfers, transaction tax and suspicious duplications.

## Player trust and Roblox policy

**Roblox requires probability disclosures for paid randomized virtual items**, including indirect Robux-purchased currency and paid luck modifiers. Actual numeric probabilities of possible final outcomes must be clear and accurate. Restricted players must be handled with `PolicyService` (`ArePaidRandomItemsRestricted`) and relevant trading restrictions. The policy discusses specific alternative treatments. See: https://create.roblox.com/docs/production/monetization/paid-random-items . 

The presence of a free route does **not** automatically remove policy obligations from paid routes. A 1-in-N aesthetic label is not a substitute for the required actual disclosed odds where paid RNG applies.

## Responsible design

Don't manipulate players into escalating spending during disappointment. Avoid paid 'near miss' theatrics that imply a prize almost happened when it could not, fake odds, surprise purchase prompts, exploitative countdowns, and social shame for not buying. A transparent pity system, visible collection goals, useful commons, and deterministic progress can make RNG exciting without making frustration the monetization engine. Research links youth loot-box engagement to problematic gambling indicators; cross-sectional associations do not prove individual causation. Evidence: https://www.sciencedirect.com/science/article/pii/S0306460326001486 and https://pubmed.ncbi.nlm.nih.gov/31881408/ .

## Tests

1. Is the 90th-percentile first-rare time tolerable for the intended audience?
2. Does 100% duplicate conversion crash the value of crafting materials?
3. What happens with maximum purchase buffs during a 2× event?
4. Would a player still enjoy 10 attempts with only ordinary rewards?
5. Are commons satisfying to use or merely trash?
6. Are odds truthful for every permitted purchase path and user state?
