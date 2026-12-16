# NPC Debugging Checklist

1. Capture exact start position, goal, obstacles, collision groups and agent dimensions.
2. Print state changes with a single NPC ID; detect repeated transitions or repeated `MoveTo` calls.
3. Visualize waypoints and blocked events, and distinguish path computation failure from motion failure.
4. Check network ownership, anchoring, humanoid state, root collisions and other NPC bodies.
5. Add stuck detection using position delta over time, then recompute only when needed.
6. Make arrival conditions tolerant of small position errors; don't wait forever for exact coordinates.
7. Test concurrent NPCs, client interference, server load and interruption by player actions.

Status: engineering workflow; research and benchmark against up-to-date Creator Hub pathfinding docs before adopting specific settings.
