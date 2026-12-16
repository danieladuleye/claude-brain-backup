# Production Data Persistence Checklist

## Architecture
- Keep one or a few deterministic keys per player as the schema allows.
- Load once per session; mutate server-local state in memory, not DataStore on every click.
- Add schema `version` and migrations; preserve unknown data cautiously when possible.
- For concurrent writes or updates depending on previous data, prefer `UpdateAsync` to avoid blind overwrites.
- Implement session ownership/locking if multiple servers can touch a profile.
- Save periodically, on leave, on shutdown, and at important state transitions, without exhausting budgets.
- Queue saves by key to avoid old retries overwriting newer changes.
- Use bounded retries with exponential backoff + jitter for transient errors; inspect error classes.
- Handle unknown write outcomes and ensure purchase grants are idempotent.
- Test with mocked failures, multiple sessions, rejoin, schema upgrades and shutdown.

## `UpdateAsync` warnings
Callback must not yield. Be prepared for it to run more than once. Be careful not to award side effects inside the callback (side effects would repeat if retried).

## Never ship until
A player can disconnect during a save, join another server, and not dupe or lose paid inventory; receipt handling must be durable and idempotent.

Source: https://create.roblox.com/docs/cloud-services/data-stores/best-practices
Last verified: 2026-10-08
