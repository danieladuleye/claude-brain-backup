# Copy-and-fill: Roblox product analytics monitoring plan

## Dashboard A — First-session experience

Sources: Roblox first-session engagement, funnels, custom success/action events; technical quality. Slices: new user date, platform, acquisition source. Charts: first-session survival by minute; percent controls-ready; first action; first success; first upgrade; second loop; median active time between stages; client error/crash/save failures. Key question: 'What part makes people stop before understanding why the game is fun?'

## Dashboard B — Progression and economy

Sources: economy events, authoritative internal wallet ledger, custom progression events. Charts: top 10 sources and sinks by share; P10/P50/P90 wallet by stage; active time-to-upgrade with never-purchased share; first-level achievement by cohort; distribution of upgrade purchases; source/sink ratio with currency outstanding. Key question: 'Does the economy serve each player level?' **Avoid aggregation across tiers that hides saturation.**

## Dashboard C — Returning player health

Sources: D1, D7, D30 mature cohorts, play days, intentional friend-play days, meaningful loops/session, progression and quests. Slices: acquisition source, device, new/returning, days since first play. Key question: 'Why would a player actively choose to return?'

## Dashboard D — Business and trust

Sources: purchase receipts, Roblox monetization, conversion, ARPPU, ARPDAU, reports/complaints, item delivery errors. Charts: daily and cohort revenue, conversion, paid vs free engagement, concentration by payer cohort, transaction failures, paid RNG actual vs disclosed odds if applicable. Key question: 'Are players choosing to spend on value rather than frustration?' Do not store PII beyond what is necessary, and do not emit sensitive fields.

## Instrumentation contract

The first full game loop is not fully tracked by a generic 'CurrencyEarned' event. Log its **entry**, **success/failure**, **reward granted**, **upgrade purchased**, and **repeat initiation**. Record stage and device with bounded categories. Distinguish requested grants from successful grants; deduplicate server receipts; log source/sink changes after server-authoritative update. Respect AnalyticsService limitations: https://create.roblox.com/docs/production/analytics/event-types .

## Weekly review meeting questions

1. Did an actual mature cohort improve, or just more visitors arrive?
2. Which first-session stage has greatest eligible-user dropoff?
3. Did gameplay actions/user improve, or only total session duration?
4. Did wallet distribution drift by stage or only mean wallet?
5. Are players returning because they have enjoyable options, or because a bonus forces attendance?
6. What is the single smallest experiment that could falsify our current explanation?
