# Stats and analytics benchmarks, 2026-12-30
## Official stance
- Roblox Creator Analytics benchmarks compare you against similar games as percentiles, updated daily. There is no fixed "good" number. Retention can be filtered by acquisition source, and the benchmark set is selectable.
- Definitions: D1 = returned on day 1 after D0. Conversion = % of users who spent anything. A big influx of new users temporarily depresses cohort retention.
## Community rules of thumb (treat with caution)
- Commonly cited: D1 20% good / 30% great / 40% excellent. GameAnalytics calls these inflated (survivorship bias).
- Reported medians (unverified third-party): D1 about 10%, D7 about 1.6%.
- D7 is roughly a third to a half of D1 in healthy games; D30 is roughly a third of D7.
- Payer conversion on Roblox is usually low single digits (about 1-5%). The median paying player spends very little (GameAnalytics 2025 summary: about $0.81/yr, secondary source). Monetization spikes are tied to sessions of 19+ min.
- Session length: casual 8-15 min, top simulators/RPGs 20-40 min.
## What to track (AnalyticsService)
- Funnel events (onboarding steps), economy events (sources/sinks), custom events (feature use). Watch D1/D7/D30, playtime, ARPDAU, payer %, ARPPU, and CTR plus QPTR on the home page.
## Links
- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/retention
- https://devforum.roblox.com/t/analytics-view-retention-by-acquisition-source-and-select-your-benchmark-set/4010157
- https://devforum.roblox.com/t/analytics-track-new-user-retention-by-daily-and-weekly-cohort/3817030
- https://www.gameanalytics.com/reports/2025-roblox-report
- https://gamedevreports.substack.com/p/gameanalytics-key-roblox-and-roblox
