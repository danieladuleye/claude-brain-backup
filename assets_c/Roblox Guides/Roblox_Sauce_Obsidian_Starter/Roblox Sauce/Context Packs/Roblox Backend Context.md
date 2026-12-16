# Roblox Backend Context

Read [[03 - Architecture/Client Server Responsibilities]], [[05 - Security/Roblox Remote Security]] and [[06 - Data & Persistence/Production Data Persistence Checklist]]. Server owns reward outcomes, money, inventory and persistence. Validate every remote and prompted interaction. Transactions need idempotency. Avoid racing writes and stale requests. Test two clients, respawn and sudden disconnect.
