# Film module format

`studio/films/<id>.luau` returns a table. `render(t)` is a pure function of it: every shot stages
itself (actors not listed in a shot are parked off-world), so shots never depend on each other.

```lua
local V, CF, A = Vector3.new, CFrame.new, CFrame.Angles
local film = {
	id = "slipper",
	duration = 17.04,                                   -- = last shot's t1
	cast = { grandma = "Grandma", kid = "Kid" },        -- actor name -> model in Workspace.SkitKit.Cast
	props = { slipper = "Slipper" },                    -- prop name -> model in Workspace.SkitKit.Props
	cues = { { t = 4.76, sfx = "whoosh" }, { t = 8.45, sfx = "impact", gain = -6 } },  -- for post.py
	shots = { ... },
}
function film.setup(K, force) ... end                   -- builds sets/props/cast via K.SetLib
return film
```

## A shot

```lua
{ t0 = 4.33, t1 = 5.08, set = "Home",                   -- set name (SetLib); light = "day" overrides
	cam = { shot = "FULL", on = "grandma", angle = 75, tilt = 4, move = "push", amount = 0.1 },
	actors = {
		grandma = {
			at = V(-9.5, 0, -2), yaw = -90,              -- set space; yaw 0 faces +Z (camera side), 90 faces +X
			keys = {                                     -- pose keys: { time, pose, face=, blend=, ease= }
				{ 0, "throwBack", face = "angry" },
				{ 0.4, "throw", face = "yell", blend = 0.07 },   -- snaps over 0.07 s (default 0.12, ease "snap")
			},
		},
	},
	props = { slipper = { hand = "grandma", grip = CF(0, -0.55, 0) * A(-math.pi / 2, 0, 0),
		release = 0.43, vel = V(-58, 5, 0), spin = V(900, 0, 240) } },
	fx = { { "puff", t = 0.42, dur = 0.5, at = "grandma.front", reach = 4 } },
},
```

### Actor fields
| Field | Meaning |
|---|---|
| `at`, `yaw` | placement in set space (feet on the floor) |
| `keys` | `{ t, pose, face = , blend = , ease = }`. `pose` = library name or an inline table (see library.md). A key starts its blend at `t`. |
| `faces` | separate face track `{ {t, "name"}, ... }` (faces hold until changed) |
| `path` | root motion `{ {t, V3, yaw = , walk = true / run = true, ease = } }`; walk/run add a gait cycle by distance |
| `hop` | `{ t, h, dur }` a jump arc |
| `launch` | `{ t, vel = V3 (set space, studs/s), spin = V3 (deg/s), g = 25, pose = "tumble" }` ballistic fly-away |
| `root` | extra CFrame applied about the body centre (lie flat, superman) |
| `talk` | head nods while this actor speaks: `true`, an amount (`1.6` = shouting), or `{ from, to, amount }` in local seconds. Use it on every shot where the actor's own line is heard |
| `life` | idle-noise amount (default 1, 0 = frozen) |

### Prop fields
`at` (CFrame/V3), `path` (keyed V3 or CFrame), `spin` (deg/s), `rot` (keyed V3 degrees, e.g. a
newspaper spin that settles), `hand = "actor"` + `grip`, `head = "actor"` + `grip` (hats, helmets),
`release` + `vel` + `spin` + `g` (thrown from the hand), `from` / `to` (visibility window).
A prop in a shot can be the camera subject (`cam.on = "slipper"`) or an fx anchor (`at = "slipper"`).

### Camera fields
`shot` ECU/CU/MCU/MS/FULL/WIDE/EWS · `on` subject · `angle` around the subject (+ = subject's left) or
`dir = V3` (set-space direction to the camera) · `tilt` (+ looks up) · `dist`, `look = V3`, `fov` (50) ·
`over = "a"` (over-the-shoulder of a, looking at `on`) · `from` / `at` explicit · `move` push / pull /
drift / crane / orbit / tilt / pan / static + `amount` + `ease` · `follow` (pan with the subject) ·
`track` (travel with it) · `whipTo` + `whipAt` + `whipDur` · `roll` (dutch) · `shake` / `shakes = {{t, deg, dur}}`.

### Fx
`{ kind, t = start, dur = seconds, at = "actor" | "actor.feet" | "actor.hand" | "actor.front" | "prop" | V3, ... }`
Kinds and options: library.md.

## Worked example: a complete 3-shot scene

```lua
--!nocheck
local V = Vector3.new
local film = {
	id = "demo_bro", duration = 3.3,
	cast = { kid = "Kid", dad = "Dad" },
	cues = { { t = 2.1, sfx = "dun", gain = -8 } },
}
film.shots = {
	{ t0 = 0, t1 = 1.1, set = "Home",                                  -- "I said, bro."
		cam = { shot = "MCU", on = "kid", angle = 10, tilt = 10, move = "push" },
		actors = { kid = { at = V(3.5, 0, -5), keys = { { 0, "idle", face = "deadpan" }, { 0.55, "talk", face = "smug" } } } } },
	{ t0 = 1.1, t1 = 2.0, set = "Home",                                -- "Dad stood behind him."
		cam = { shot = "MS", on = "kid", angle = -15, tilt = 12, dist = 7, look = V(0.6, 1.5, 0), move = "push" },
		actors = {
			kid = { at = V(3.5, 0, -5), keys = { { 0, "idle", face = "shocked" } } },
			dad = { at = V(4.9, 0, -7.2), keys = { { 0, "armsCrossed", face = "glare" } } },
		} },
	{ t0 = 2.0, t1 = 3.3, set = "Home",                                -- "...slowly."
		cam = { shot = "CU", on = "dad", tilt = 8, move = "push", amount = 0.18, ease = "smooth" },
		actors = { dad = { at = V(4.9, 0, -7.2), keys = { { 0, "idle", face = "glare" } } } },
		fx = { { "bubble", t = 0.5, dur = 0.7, at = "dad", size = 1.6, offset = V(1.0, 0.75, 0) } } },
}
function film.setup(K, force)
	K.SetLib.ensure("set", "Home", force)
	K.SetLib.buildCast({ "Kid", "Dad" }, force)
	return "ok"
end
return film
```
