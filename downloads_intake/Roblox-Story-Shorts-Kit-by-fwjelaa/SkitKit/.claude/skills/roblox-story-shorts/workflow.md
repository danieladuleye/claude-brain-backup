# Workflow: every step, exactly

Paths are relative to the SkitKit project folder. `<id>` is a short film id (`slipper`, `ep12_santa`).

## 0. Once per session

```bash
python tools/sync.py --serve            # run in the background; serves the project on 127.0.0.1:8792
```

In Studio (MCP `execute_luau`, Edit mode). The first time in a place, paste `studio/install.luau`
(it creates `ServerStorage.SK_Sync` and pulls the kit). After that, every sync is:

```lua
local res = require(game.ServerStorage.SK_Sync:Clone())()   -- pulls studio/*.luau, makes ServerStorage.SK_Tmp
local K = require(game.ServerStorage.SK_Tmp.Kit)
return res
```

Check `list_roblox_studios` first: several Studio windows or Claude sessions may share the MCP.
Only touch the place the user named.

## 1. Script

Write `films/<id>/script.txt`. First line maps voices:

```
# voices: narrator=en-US-AnaNeural rate=+55% pitch=+0Hz | newkid=en-US-AndrewNeural rate=+45% pitch=+18Hz
The new kid says he's the fastest in school.
I said, bro, you lost a race to a snail.
He said,
newkid: The snail had a skateboard.
```

One line per spoken chunk. `name:` switches voice. See story.md for how to write it.

## 2. Voice + timings

```bash
python tools/voice.py films/<id>/script.txt        # -> voice.wav + words.json (needs internet: edge-tts)
# or, with a real recording:
python tools/align.py films/<id>/voice.wav --script films/<id>/script.txt
```

Target 4.2 to 5 words/s (the channel runs 4.4 to 5). Raise `rate=` if voice.py prints less.

## 3. Shot plan

```bash
python tools/shotlist.py films/<id>/words.json     # prints shots + writes shots.json
```

Each row = one phrase. Merge two rows when the picture shouldn't change; split one when the line has
a visual turn ("into our house | at 3 AM" = window, then clock). Note the word offsets: face swaps and
pose snaps go on stressed words (`word@0.35` = 0.35 s into the shot).

## 4. Film module

Write `studio/films/<id>.luau` (film-format.md). Checklist per shot:
- set exists in SetLib (or add a builder there), actors placed in that set's coordinates
- camera has a subject and one move; talking shots MCU/CU with `tilt` 8 to 14
- face swaps on stressed words; snaps `blend = 0.07 to 0.13`
- props shown only where they belong (`from`/`to`), thrown ones use `release` + `vel`
- an fx where the reference would have one (glint, rays, puff, stars, bubble, say, crack, shards)
- SFX cues in `cues` for whooshes, hits, sparkles, the "dun" on a reveal

## 5. Build in Studio

```lua
local res = require(game.ServerStorage.SK_Sync:Clone())()
local K = require(game.ServerStorage.SK_Tmp.Kit)
return res .. "\n" .. K.setup("<id>")          -- K.setup("<id>", true) rebuilds sets/props/cast
```

Quick look at one frame (portrait framing in the landscape viewport, then MCP `screen_capture`;
the film is the middle 9:16 slice of the capture):

```lua
return require(game.ServerStorage.SK_Tmp.Kit).preview("<id>", 3.2, { fresh = true })
```

## 6. Stills contact sheet (do this before every recording)

```bash
python tools/stills.py times films/<id>                       # copy the printed { ... } list
python tools/stills.py run films/<id> --seconds 20            # background
```

```lua
task.wait(1.2)
local K = require(game.ServerStorage.SK_Tmp.Kit)
return K.record("<id>", { times = { 0.5, 1.33, ... }, hold = 3 })
```

Read `films/<id>/out/stills.png`. Each tile is one shot at 60 % of its length. Typical fixes:
flat colour or wood grain = camera inside geometry; head cut off = wrong framing or subject moved
(`follow`/`track`); blank sign = text facing away; missing actor = not in that shot's `actors`.
The decode prints `film rect (x0, y0, x1, y1)`: use it for the recording crop below.

## 7. Record

Crop = film rect plus the barcode column on its left: `x0 - 70, y0, x1 + 1, y1` (even numbers).
`--auto` stops the capture by itself when Studio shows the green "done" screen; `--seconds` is only a
safety limit. Studio renders the Edit viewport at about 12 to 15 fps while it isn't focused, and
`hold = 2` means two RENDERED frames per film frame, so a 15 s film takes about 2 to 3 minutes.

```bash
python tools/record.py capture films/<id>/out/cap.mkv --seconds 400 --crop 284,144,1566,826 --crf 8 --auto
```

```lua
task.wait(2.5)
return require(game.ServerStorage.SK_Tmp.Kit).record("<id>", { hold = 2 })
```

Progress: `workspace:GetAttribute("SK_RecState")` (`calib` / `rec` / `done`) and `SK_RecFrame`.
Then:

```bash
python tools/record.py decode films/<id>/out/cap.mkv films/<id>/out/picture.mp4 --frames <N>
```

`--frames` = duration x 60 (K.record prints it). The decoder keeps exactly one capture per film frame
and reports any missing frames; zero missing means a perfect 60 fps picture. Several overlapping
captures can be decoded together: `cap.mkv,cap2.mkv`. Delete the captures afterwards.

Resolution: the film short side equals the Studio viewport height (682 px with the Output panel open,
about 870 with it closed). Close the Output panel and maximise Studio before recording for sharper
output; re-run a stills pass afterwards to get the new crop.

## 8. Post

```bash
python tools/post.py films/<id>           # -> films/<id>/out/<id>_final.mp4 (1080x1920, 60 fps, AAC)
```

Check it: `ffmpeg -i films/<id>/out/<id>_final.mp4 -vf "fps=2,scale=180:-1,tile=8x5" -frames:v 1 check.png`.

## Restore / clean up

```lua
require(game.ServerStorage.SK_Tmp.Kit).stop()   -- lighting back, cast parked, overlay removed
```

SkitKit content lives only in `Workspace.SkitKit`, `ReplicatedStorage.SkitKit`, `ServerStorage.SK_*`.
