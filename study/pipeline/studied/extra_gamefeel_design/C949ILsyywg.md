STUDIED 2026-12-14
# Hit Stop / Hit Pause in Unity (Time.timeScale & Coroutines)

## What the frames show
- **00:35.5–04:44.3**: Builds a centralized `HitStop` script exposing `public void Stop(float duration)`. Guarded by `if (waiting) return;` so overlapping hits don't stack/corrupt timing, it sets `Time.timeScale = 0.0f;` and starts `IEnumerator Wait(float duration)` using **`yield return new WaitForSecondsRealtime(duration);`** (crucial because normal `WaitForSeconds` freezes alongside `timeScale = 0`) before restoring `Time.timeScale = 1.0f` and `waiting = false`.
- **05:02.1–08:35.4**: Demonstrates and fixes a subtle ordering bug on destructible crates (`05:37.7–06:13.2`): spawning the shattered crate *before* waiting causes hitstop to freeze on the already-broken debris instead of letting the player feel the intact crate flashing white on impact! Solves it cleanly with `IEnumerator WaitForSpawn()` running **`while (Time.timeScale != 1.0f) { yield return null; }`** right after triggering `FindObjectOfType<HitStop>().Stop(...)`, instantiating the broken prefab only on the frame hitstop resumes.

## Technique (my words)
Global hitstop via `timeScale = 0` must always wait in **realtime** (`WaitForSecondsRealtime` or OS clock delta) rather than scaled game time, guarded by an active lock so multi-hits can't prematurely restore or stack forever. Equally important is event sequencing: render the flash/impact state *before* hitstop begins, and defer destructive swaps (ragdolls, broken props, despawns) until hitstop releases so the freeze holds on the moment of collision rather than the aftermath.

## What I take / fix
- When implementing hitstop in Roblox (per-animator `AnimationTrack:AdjustSpeed(0)` + velocity freeze rather than global `timeScale`), enforce a re-entrancy guard/timer override cleanly and measure pause duration with `os.clock()`/`task.wait()`.
- Trigger hit-flash highlights on impact frame `0`, freeze on that highlighted intact pose, and run death/shatter/knockback impulse *after* the hitstop window ends so impacts never feel detached from the break.
