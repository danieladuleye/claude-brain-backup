---
name: roblox-story-shorts
description: "Makes finished 9:16 Roblox story Shorts (narrated kid-POV skits, R6 characters, face swaps, a cut every ~0.9 s, one-word captions) in Roblox Studio through the Studio MCP, using the SkitKit pipeline. Use when the user asks for a new Short, a story/skit animation, a scene in this channel's style, or to record/caption/re-render an existing SkitKit film."
allowed_tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
  - mcp__Roblox_Studio__execute_luau
  - mcp__Roblox_Studio__screen_capture
  - mcp__Roblox_Studio__upload_image
  - mcp__Roblox_Studio__list_roblox_studios
  - mcp__Roblox_Studio__insert_asset
  - mcp__Roblox_Studio__search_asset
---

# Roblox Story Shorts (SkitKit)

Turns an idea into a finished Short: script -> voice -> word timings -> shot list -> film module ->
Studio stills -> exact-60-fps recording -> captions + voice + SFX -> `films/<id>/out/<id>_final.mp4`.
Everything happens in Edit mode; nothing runs in Play mode.

## When to use
- "Make a Short about ...", "new episode", "do one with Dad / the principal / Santa"
- "Animate this script", "re-record the slipper one", "fix shot 7"
- "Use this .rbxm as Dad / the brother / the main character" (library.md, Cast)
- A scene in this channel's style even without a full story (use 3 to 6 shots)

## Workflow (details and exact commands: workflow.md)
1. **Script** in the channel's voice (story.md): hook line, the rule, 3 to 5 escalating beats, at
   least one "I said, bro, ..." comeback, literal cutaway gags, twist + callback ending. ~210 words for
   45 s; ~70 for a 15 s demo. Write it to `films/<id>/script.txt`.
2. **Voice**: `python tools/voice.py films/<id>/script.txt` (edge-tts kid voice, word timings) or, for
   a real voice-over, `python tools/align.py films/<id>/voice.wav --script films/<id>/script.txt`.
3. **Plan**: `python tools/shotlist.py films/<id>/words.json` proposes cuts (one per phrase, 3 frames
   early). Merge or split by meaning; the table is a start, not the answer.
4. **Film module**: write `studio/films/<id>.luau` (film-format.md). Reuse sets/props/cast from
   SetLib (library.md); add new ones to SetLib, never inline in the film. Give the film a `setup()`.
5. **Sync + build**: `python tools/sync.py --serve` (background), then in Studio
   `require(game.ServerStorage.SK_Sync:Clone())()` and `K.setup("<id>")`.
6. **Check stills** before recording: `python tools/stills.py times films/<id>`, start
   `stills.py run` in the background, call `K.record(id, {times = {...}, hold = 12})`, then read
   `films/<id>/out/stills.png`. Fix framing and repeat. Never record a film whose stills you haven't seen.
7. **Record**: background `record.py capture ... --crop` (crop from the stills run), then
   `K.record("<id>", {hold = 3})`; then `record.py decode` -> `out/picture.mp4`.
8. **Post**: `python tools/post.py films/<id>` -> captions, voice, SFX cues -> final MP4.

## Style rules that matter most (full bible: style.md)
- A new shot every ~0.9 s (0.15 to 1.9 s). The camera ALWAYS moves (default slow push-in).
- Faces carry the acting: swap on the stressed word, 1 to 3 swaps per talking shot.
- Poses snap in 4 to 8 frames (`blend = 0.07 to 0.13`, ease `snap`), deliberate moves are slow
  (`blend 0.6+`, ease `smooth`). Launched characters tumble rigidly to a dot.
- Low angles on characters (`tilt 8 to 14`), MCU for talking, CU/ECU for punchlines, WIDE for scale.
- Every exaggeration gets its own literal cutaway shot.
- Captions: one word, all caps, white Fredoka One, thick black outline, ~15 % from the top (post.py).

## Gotchas
- **require() caches modules.** Always work through a fresh clone: `SK_Sync` makes
  `ServerStorage.SK_Tmp`; use `require(game.ServerStorage.SK_Tmp.Kit)` after every sync.
- **Yaw 0 faces +Z (the camera side of a set).** +90 faces +X. Sets are open toward +Z; place
  cameras there. A camera "in front" of an actor who faces a wall ends up outside the room.
- **Cameras clip into furniture.** If a still shows a flat colour or wood grain, the camera is inside
  something. Use `dir = V(x, 0, z)` to choose the side, or `from`/`at`.
- **Framing is computed at the shot's first frame.** A subject that stands up or flies off leaves the
  frame unless the camera has `follow = true` (pan) or `track = true` (travel).
- **Low angle + crossed arms hides the face** (R6 arms block it). Use `idle` for low CUs.
- **Signs read from +Z.** `Sets.sign` puts text on the +Z face. A sign facing a wall is blank.
- **Big rigs need explicit `dist`.** Framing presets assume a 5-stud character; DadBig/DadHuge
  need `dist` and `look` offsets.
- **Textures load async.** Faces/GUIs used for the first time render stale or blank; `K.record`
  preloads and warms every shot up automatically. Don't bypass it with your own loops.
- **Studio renders the Edit viewport at ~12 to 15 fps when it isn't focused** while scripts tick at 60.
  Anything that holds a frame by `task.wait()` ticks skips frames; `K.record` waits on
  `RunService.PreRender` (one per rendered frame). Measured 2026-10-24.
- **Sets live in 600-stud slots along X.** Ground/water wider than ~590 studs bleeds into the next
  set (the ocean once tinted the city road blue). Extend outdoor ground along Z, never X.
- **Studio must not be minimised while taking stills or recording** (covered is fine): Windows Graphics
  Capture gets nothing from a minimised window. `record.py capture` restores it by itself; if a capture
  still comes back empty, check the window first. Don't click in the viewport.
- **Never edit the place's other content** (e.g. CinemaKit). SkitKit lives in its own folders and
  restores Lighting after every run (`ServerStorage.SK_LightSnap`).

## Files
- workflow.md: every command, MCP snippet and timing for steps 1 to 8
- style.md: the reference channel's format, measured frame by frame
- film-format.md: the film module schema with a complete worked example
- library.md: poses, faces, fx, camera presets, sets, props, cast
