# Performance Investigation Workflow

## Reproduce before optimizing
1. Record target device, player count, graphics setting, test scenario and observed frame time / memory symptoms.
2. Use Studio Performance Summary and MicroProfiler; distinguish sustained frame cost from spikes.
3. Isolate expensive subsystems (scripts, physics, rendering, UI, NPC paths) instead of deleting assets at random.
4. Compare a baseline trace with a modified trace under matching conditions.
5. Profile client **and** server where relevant. Repeat on a mobile-class device when mobile is supported.
6. Watch for allocation churn, connection leaks and rapidly multiplying instances during long play sessions.

## Decision heuristics
Avoid per-frame updates for timers that only need visible-second changes. Pool effects when creation costs dominate and lifecycle is well understood. For NPCs, reduce pointless path recomputations and ensure idle agents do not run high-frequency AI loops.

Source: https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler
Last verified: 2026-10-08
