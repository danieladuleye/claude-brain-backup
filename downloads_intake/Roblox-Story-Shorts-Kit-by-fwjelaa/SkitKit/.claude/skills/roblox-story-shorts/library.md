# Library reference

## Poses (`SkitKit.Poses.LIB`)
Rest/talk: `rest` `idle` `talk` `talk2` `shrug` `wave` `chin` `facepalm` `laugh` `lookDown` `lookUp` `lookBack` `bow`
Pointing/holding: `point` `pointUp` `pointSelf` `holdUp` (object beside the face) `holdOut` (both hands forward) `holdOne` `grab` `reach` `handOff` `carry` `drink` `phoneEar`
Emotion: `handsUp` `handsOnHead` `defend` `armsCrossed` `flex` `dazed` `panicRun`
Action: `sneak` `windup` / `sneeze` `throwBack` / `throw` `slapBack` / `slap` `jump` `crouch` `superman` `tumble` `flail` `ko`
Sitting/kneeling: `sit` `sitRelax` `kneel`
Gait is automatic on `path` keys with `walk = true` / `run = true`.

Inline pose (any key can use one):
```lua
{ head = { yaw = 70, pitch = 2, roll = 0 },          -- +yaw turns to the character's left, +pitch looks up
  ra = { aim = Vector3.new(0.3, 0.85, -0.45), twist = 0 },   -- arm direction, character space (+X right, +Y up, -Z forward)
  la = { aim = Vector3.new(-0.12, -1, -0.05) },
  rl = { aim = ... }, ll = { aim = ... },
  lift = 0,                                           -- root up/down (sit about -0.82)
  lean = Vector3.new(-10, 0, 0) }                     -- degrees about the feet; -X pitch leans forward
```
R6 has no elbows or knees: an arm is one rigid block, so "hand near face" = aim up and inward.

## Faces (`SkitKit.Faces.IDS`)
`neutral` `deadpan` `smug` `grin` `happy` `laugh` `shocked` `scream` `terrified` `angry` `glare` `yell`
`suspicious` `goofy` `dizzy` `cry` `relieved` `sneeze_windup` `sneeze`
Drawn by `tools/faces.py` (edit the functions there, then re-upload with the MCP `upload_image` tool
and paste the ids into Faces.IDS). Per-character overrides: `Faces.CAST.Dad = { glare = "rbxassetid://..." }`.
Any `rbxassetid://` string also works directly as a face name.

## Fx (`SkitKit.Fx.kinds`)
| kind | options |
|---|---|
| `puff` | `dir` (V3, default actor facing), `reach` 9, `count` 14, `size` 1.5, `spread` 0.32, `streaks` 6 |
| `glint` | `size` 1.6, `lift` 0.55, `spin` 70 |
| `rays` | `size` 5, `count` 10, `color`, `speed` 16 |
| `stars` | `count` 3, `radius` 1, `size` 0.75, `speed` 5 |
| `bubble` | `size` 2.4, `offset` V3 or `lift` |
| `say` | `text`, `size` 2.6, `bg`, `fg`, `lift` |
| `crack` | `size` 6, `dust` 10 |
| `flash` | `color`, `from` 0.15 |
| `aura` | `color`, `radius` 2.6 (ring + highlight on the actor) |
| `trail` | `points` {V3...}, `draw` 0.7, `count` 40, `color`, `size`, `wobble` |
| `shards` | `dir`, `power`, `count` 12, `colors`, `size`, `gravity` |
| `anger` | `size` 3.2 |
| `lines` | `count` 14, `speed` 2.5 (speed lines past the lens) |

## Camera presets (`SkitKit.Cam.FRAMING`, visible height at the subject)
ECU 1.6 · CU 2.6 · MCU 4.0 · MS 5.8 · FULL 8.2 · WIDE 15 · EWS 34 studs. Default FOV 50 (film vertical).

## Sets (`SkitKit.SetLib.sets`)
| Set | Light | Key spots (set space) |
|---|---|---|
| `Home` / `HomeNight` | interior / nightIn | sofa (-6, 0, -8.3) + back window, TV (3, 3.5, -10.4), fridge (12.9, -9.4), side window (-14.6, 5.6, -2), dining table (8, 2, 1.2) day only, clock table (-11, 1.8, -9.4) |
| `HouseFront` | night | front wall z = -10, door x = 0, windows x = ±7.5, lawn z > -9 |
| `Canada` | day | welcome sign (4, 5, -7), cabin (-11, -19), pines behind |
| `Ocean` | day | water y = 0 to the horizon, wave flecks for tracking shots |
| `City` | day | road along X (z 0), buildings at z = ±21 |
| `Jail` | interior | bars at z = -2 with a door gap at x = ±1.6 (the `CellDoor` prop closes it), bench inside |
| `Track` | day | track along X (lanes z = ±2.4), finish line x = 30.5, bench (-14, 1.2, -8.6), bleachers, school z = -34 |

Building a new set: add a function to `SetLib.sets` using the `Sets` builder (`room`, `box`, `ball`,
`cyl`, `wedge`, `sign`, `window`, `door`, `outdoor`, `light`, `asset` for Creator Store models with
scripts stripped). Keep it open toward +Z.

## Props (`SkitKit.SetLib.props`)
`Slipper` `Helmet` `Shake` `Clock` `Newspaper{masthead, date, headline, sub, photo}` `Snail` (on a
skateboard) `Bus` `CellDoor`. Pivot = the grip point. Built into Workspace.SkitKit.Props.

## Cast (`SkitKit.SetLib.cast`)
`Kid` (narrator: black hair, black zip hoodie) · `Dad` / `DadBig` / `DadHuge` (muscle build, 1x / 1.9x / 3.6x) ·
`Grandma` · `Cousin` · `Burglar` · `NewKid`. Specs go through `Cast.build` (colours, torso/arm decals,
catalog hair recoloured, part-built caps/beanie/bun, `build = "big"`, `scale`).
Using the channel's own rigs (a .rbxm the user sends): `python tools/rbxm.py luau <file>.rbxm studio/rigs/<name>.luau`,
sync, then `K.SetLib.useRig("<Slot>", "<name>")` (Slot `Dad` also rebuilds DadBig/DadHuge). Swapped rigs carry
`SK_Custom` and are never replaced by `buildCast(force)`. Studio scripts can't open local files, so don't try
`InsertService:LoadLocalAsset`. `Rig.bind` reads the joints, takes the facing from the torso (some files have the
root turned) and rebuilds a hanging rest for limbs saved mid-pose.
