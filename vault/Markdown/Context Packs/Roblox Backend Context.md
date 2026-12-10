# Roblox Backend Context

Read [[Client Server Responsibilities|03 - Architecture/Client Server Responsibilities]], [[Roblox Remote Security|05 - Security/Roblox Remote Security]] and [[Production Data Persistence Checklist|06 - Data & Persistence/Production Data Persistence Checklist]]. Server owns reward outcomes, money, inventory and persistence. Validate every remote and prompted interaction. Transactions need idempotency. Avoid racing writes and stale requests. Test two clients, respawn and sudden disconnect.
