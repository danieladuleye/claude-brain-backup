# Engineering & Game Design Learnings Log (2026-12-21)

Verified in live Roblox Studio playtests (`New game idea`, PlaceId `95166932374498`) and live hands-on playtests of *Build An Island!* & *Mini City Tycoon*.

## 1. Infinite Stylized 3-Part Swimmable Ocean (Zero Terrain)
- **3-Layer Part Stack + 1 Seamless Caustic Texture (`rbxassetid://6126332496`):**
  - `WaterBottom` (`Y = -12.75`, `CanCollide = true`, dark ocean blue, 36×36 floor caustics scrolling `(+0.85, -0.65)`)
  - `WaterMid` (`Y = -0.85`, `Transparency = 0.42`, `CanCollide = false`, 36×36 mid waves scrolling `(-1.55, +1.0)`)
  - `WaterTop` (`Y = -0.30`, `Transparency = 0.85`, `CanCollide = false`, 24×24 surface waves scrolling `(+2.1, +1.35)` + `UnderWaves` on `Bottom` face)
- **Seamless Infinite Follow:** Use a `ChunkSize` that is an exact multiple of every texture's `StudsPerTile` (e.g., `2016` = multiple of 24 & 36, LCM 72) and recycle a pooled 3×3 grid (27 parts covering `6048×6048` studs) when crossing chunk boundaries — zero GC, zero seams.
- **StreamingEnabled Gotcha:** Wrap the ocean in a `Model` with `ModelStreamingMode = Enum.ModelStreamingMode.Persistent`, otherwise Roblox streams out the center chunks when swimming >2000 studs away.
- **Snappy Jump-Out Physics:** `JUMP_OUT_SPEED = 72` + `JUMP_OUT_FORWARD = 14` triggered on `UserInputService.JumpRequest` clears +10 studs cleanly above the water surface so players never get stuck on island ledges/docks.

## 2. Satisfying Build / Placement System Patterns
- **True Non-Uniform Pixar Squash & Stretch:** `Model:ScaleTo()` only scales uniformly. To achieve real non-uniform squash `(1.20, 0.72, 1.20)` → rebound `(0.93, 1.12, 0.93)` → settle `(1, 1, 1)` with zero ground clipping, give every building a bottom-aligned pivot (`Y = 0` local) and scale each part's local offset & size around that bottom pivot on `RenderStepped`.
- **Soothing Musical Combo Pitch:** Escalating `PlaybackSpeed` along a pentatonic ladder (`1.00 → 1.50`, resetting after 1.65s idle) on `Land` + `Popup` SFX makes rapid road/tree drag-painting feel like *Townscaper*.
- **Auto-Connecting Road Prefab:** Keep one single `Road` model with 4 cardinal `Arms` (`N/S/E/W`) toggled by server neighbor checks (`±8` studs) — handles Straight, Corner, T-Junction, and 4-Way Crossroad seamlessly without needing 5 separate assets.
- **Auto-Face Road:** Scanning nearby placed `Road` models and orienting the building's `-Z` front door straight toward the closest road eliminates 90% of manual rotation friction on mobile & PC.
- **Live 3D `ViewportFrame` Cards:** Cloning each template into a `WorldModel` inside a `ViewportFrame` with an isometric camera gives instant clean 3D previews without pre-rendering PNG icons.

## 3. Roblox Studio MCP & Workflow Gotchas
- **Sequential Mutating `execute_luau` Only:** Never run two mutating `execute_luau` calls in parallel on the same Studio instance — `ChangeHistoryService` recordings collide and roll back one of the edits.
- **HTTP 401 in Studio:** If Studio shows mass `Authentication required to access Asset` / `PublishService 401` / `DataStore 401`, it's an expired Studio login token — signing out and back into Studio clears all of them.
- **Keep `UIListLayout.SortOrder = Enum.SortOrder.LayoutOrder`** explicitly whenever adding buttons in code, otherwise default `Name` sorting scrambles button order alphabetically.

## 4. Reference Game Design Takeaways (*Build An Island!* × *Mini City Tycoon*)
- Full illustrated teardown: [`HANDS_ON_PLAYTEST_BIBLE.md`](./HANDS_ON_PLAYTEST_BIBLE.md)
- Finalized Release v1 GDD: [`START_YOUR_OWN_COUNTRY_V1_GDD.md`](./START_YOUR_OWN_COUNTRY_V1_GDD.md)
- Note: *Mini City Tycoon* also features **Snow** weather alongside Rain, Sunny, Night (glowing windows), and Tornadoes, plus Giant↔Tiny scale toggle, Sprint, Driving, and visiting other players' plots.
