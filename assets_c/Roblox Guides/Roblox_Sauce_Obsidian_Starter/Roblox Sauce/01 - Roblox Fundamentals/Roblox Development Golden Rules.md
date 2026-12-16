# Roblox Development Golden Rules

1. Verify ownership: game-changing state belongs on the server. The client makes requests and renders responsive feedback.
2. The server independently validates player permission, input type, bounds, rate and current world state.
3. Search for existing modules before introducing a new manager. Avoid twin sources of truth.
4. Separate feature logic from animation, audio, and display code.
5. Treat cleanup and respawn as first-class requirements.
6. Design primarily for touch, then test keyboard/mouse and gamepad, based on the game's supported devices.
7. Measure real performance before optimizing; prioritize reproducible bottlenecks.
8. Treat purchases, inventory updates and save failures as transactions with explicit outcome handling.
9. Test multiple clients, latency, rejoining, and actual devices.
10. Document what was actually tested, not only what was edited.

## Sources
- [Roblox security boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary)
- [Roblox data practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)

Last verified: 2026-10-08 (referenced official pages; general engineering principles are recommendations).
