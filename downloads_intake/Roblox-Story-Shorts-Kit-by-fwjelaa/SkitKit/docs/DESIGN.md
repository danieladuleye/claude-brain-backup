# SkitKit design

Goal: Claude turns a story idea into a finished 9:16 Roblox story Short in the exact style of the
reference channel (see `research/BREAKDOWN.md`), working in Roblox Studio through the Studio MCP.

## Pipeline

```
idea ─► script.txt ─► voice.wav ─► words.json ─► film.luau ─► Studio preview stills ─► record ─► post ─► final.mp4
        (Claude)      (TTS or his   (faster-     (Claude: shots,   (render(t) in Edit     (gfxcapture  (captions,
                       own VO)       whisper)     cast, sets, fx)   mode + screen_capture) + barcode)  voice, SFX)
```

| Step | Tool | Output |
|---|---|---|
| 1. Script | Claude, following `skill/.../STORY.md` | `films/<id>/script.txt`, 45 s ≈ 210 words, or a demo ≈ 70 |
| 2. Voice | `tools/voice.py` (edge-tts kid voice) or his own recording | `films/<id>/voice.wav` |
| 3. Align | `tools/align.py` (faster-whisper, CPU) | `films/<id>/words.json`, word start/end |
| 4. Shot list | `tools/shotlist.py` cuts on phrases (≈4 words, 3 frames early) | `films/<id>/shots.json`, Claude refines |
| 5. Film | Claude writes `films/<id>/film.luau` (data plus small per-shot code) | Studio `ReplicatedStorage.SkitKit.Films.<id>` |
| 6. Preview | `Kit.preview(id, t)` + MCP `screen_capture` | Stills for checking framing |
| 7. Record | `Kit.record(id)` in Studio + `tools/record.py` | `films/<id>/out/picture.mp4`, exact 60 fps |
| 8. Post | `tools/post.py` | `films/<id>/out/final.mp4`, 1080x1920 with captions, voice and SFX |

## Studio side (ReplicatedStorage.SkitKit)

| Module | Job |
|---|---|
| `Util` | easing, seeded noise, keyed tracks |
| `Rig` | binds any R6 model as a puppet: reads Motor6D C0/C1, anchors the limbs, disables the motors, then poses by forward kinematics every frame. Works in Edit mode, so no Humanoid simulation and no Animator |
| `Poses` | named R6 poses (idle, point, holdUp, armsCrossed, flex, phoneEar, scream, sit, kneel, flyTumble, superman, run A/B, walk A/B, ...). A pose is a table of per-joint aims/angles in character space |
| `Faces` | expression name → decal id; one face decal per head, swapped on a frame |
| `Cam` | shot presets relative to a subject (CU, MCU, MS, WIDE, OTS, LOW, HIGH, AERIAL, INSERT) plus one move per shot (push, pull, drift, crane, tilt, whip, track, shake) |
| `Fx` | pure-of-time effects: puff blast, glint, rays, dizzy stars, speech bubble, crack + dust, speed lines, aura ring, smell trail, flash. Built from parts and billboards, so they need no ParticleEmitter (particles aren't deterministic) |
| `Sets` | quick set builders: room, street, sign/poster text, window, door, desk, sofa, lockers, sky backdrop |
| `Cast` | builds the R6 cast from simple specs (colors, hair accessory id, shirt decal, scale), or adopts his own rig models |
| `Player` | `render(film, t)` is a pure function of t: it stages the active shot only. Preview, live play and record all call it |

Design rules:
1. **render(t) is pure.** No state carries between frames, so scrubbing, preview stills and the time-sliced recorder all produce the identical picture.
2. **Every shot stages itself.** A shot says where each actor stands, what they do, what face they wear, where the camera is. Actors not in the shot are parked off-world. This matches the format: continuity is loose and sets change every second.
3. **Edit mode only.** Nothing runs in Play mode, so the place's other scripts (CinemaKit) are untouched. The player snapshots Lighting and restores it afterwards.
4. **Own world space.** SkitKit builds everything under `Workspace.SkitKit`, far from the origin (x = 20000+), with one slot per set.

## Recording (why it's smooth)

- Studio's viewport is landscape (about 1914x870 with the Output panel closed). The film is rendered **sideways**: the camera rolls 90°, so the film's 1920 px long side runs along the window's width. `record.py` rotates it back.
- Each film frame is held for 4 render ticks, and its frame number is stamped as a 16-bit barcode in the black margin. `record.py` captures the window with ffmpeg `gfxcapture` (works while the window is covered), decodes the barcode, keeps exactly one capture per film frame, and writes an exact 60 fps file. Dropped or doubled render frames can't cause stutter.

## Post

`post.py` puts the picture, the voice and synthesized SFX (whoosh, pop, impact, sparkle) on cue times from the film, and burns one-word captions from `words.json` (white, heavy rounded font, black outline, 15 % from the top), then encodes 1080x1920 H.264 + AAC.

## Faces

A 16-expression face set drawn by `tools/faces.py` in the reference style (thick outlines, white eyes, big teeth), uploaded once through the MCP `upload_image` tool. He can swap in his own decal ids in `Faces` with no other change.

## Out of scope (for now)

- Moon Animator 2 export (save format is undocumented; needs a sample save).
- Lip-sync mouth flaps. The reference channel doesn't use them: faces swap per word instead.
