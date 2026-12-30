# Live ops and update cadence, 2026-12-30
## Rules of thumb
- Cadence that top games use: a small update weekly (often Fri/Sat, aligned with weekend peak), a big update every 2-4 weeks, seasons/battle passes every 4-8 weeks.
- Each update gets a countdown, a changed thumbnail/icon, an update-log in the title ("[UPDATE]") and a pushed notification (Experience Notifications, opt-in).
- Limited-time events: 3-7 days, with a clear end timer and catch-up options. Recurring holiday beats (Halloween, Christmas, Summer).
- Use ConfigService for live values, feature flags and A/B tests without a server restart (see the rbx-configs-experimentation skill).
- Analyse each update in a D-7 vs D+7 window: CCU, D1, ARPDAU, session length. Roll back what hurts.
- Keep a backlog for 8 weeks ahead. Never ship untested on a Friday night without a rollback flag.
- Community: Discord or group shouts on update day, and codes as re-engagement hooks.
## Links
- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/cloud-services/configs
- https://create.roblox.com/docs/production/promotion/experience-notifications
