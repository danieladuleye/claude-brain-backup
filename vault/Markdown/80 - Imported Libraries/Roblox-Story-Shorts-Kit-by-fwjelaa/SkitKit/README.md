# SkitKit: Roblox story Shorts, made by Claude

SkitKit lets Claude (Claude Code + the Roblox Studio MCP) produce finished vertical Roblox story Shorts
in the style of the reference channel. The style was measured frame by frame: narrated kid-POV skits,
R6 characters, a face swap on every stressed word, a new shot every ~0.9 s, a camera that never stops
moving, cartoon effects, and one-word captions.

You give it an idea ("Dad vs the tooth fairy"). Claude writes the script, voices it, plans the shots,
builds sets and characters in Studio, animates every shot, checks stills, records an exact 60 fps
picture, and finishes it with captions, voice and sound effects.

## What's in the box

| Folder | What |
|---|---|
| `SETUP.md` | Start here: beginner setup in two pasted messages, then /make-short for every video |
| `docs/SkitKit Tutorial.mp4` | The video tutorial (13 min, captions), plus its transcript and notes |
| `GUIDE.md` | Full guide: what happens underneath, manual install, troubleshooting |
| `setup/` | The self-installer (setup.ps1) and health check (check.py) |
| `.claude/skills/roblox-story-shorts/` | The Claude skill (loads automatically when this folder is open in Claude Code) |
| `studio/SkitKit/` | The Studio kit (Luau): R6 puppet rigs, 40+ poses, 19 faces, camera presets and moves, 13 effects, set builders, 8 sets, 8 props, 8 cast members, player and recorder |
| `studio/films/` | The three demo films as film modules (also a format reference) |
| `tools/` | voice (TTS + word timings), align (your own voice-over), shotlist, sync, stills, record, post, faces |
| `assets/` | The face set and effect sprites (PNG) plus their Roblox asset ids |
| `films/` | The demos: script, voice, timings, stills sheets and the final MP4s |
| `research/BREAKDOWN.md` | The frame-by-frame study of the reference Shorts (154 shots logged) |

## Demos
- `films/slipper/out/slipper_final.mp4`: "Grandma's slipper never misses" (17 s, 21 shots)
- `films/burglar/out/burglar_final.mp4`: "A burglar broke in at 3 AM" (18 s, 19 shots)
- `films/snail/out/snail_final.mp4`: "The new kid lost a race to a snail" (15 s, 18 shots)

## Requirements
- Windows 10/11, Roblox Studio with the Studio MCP connected to Claude Code
- Python 3.10+ with `numpy`, `Pillow`, `faster-whisper`, `edge-tts` (`pip install numpy pillow faster-whisper edge-tts`)
- FFmpeg 8 or newer on PATH (the recorder uses Windows Graphics Capture: `gfxcapture`)

## Set up (once)
1. Put this folder anywhere, open it in Claude Code, and keep Roblox Studio open on the place you want to use.
2. Ask Claude: "Set up SkitKit in this place." It runs `python tools/sync.py --serve`, creates the
   `SK_Sync` module, and pulls the kit into `ReplicatedStorage.SkitKit`.
3. Optional but recommended: use your own faces and characters (below).

## Make a Short
Ask Claude, in plain words:
- "Make a 45-second Short: my dad vs the tooth fairy."
- "Use my script in films/ep14/script.txt and my voice-over films/ep14/voice.wav."
- "Re-do shot 6 of the slipper film with a lower angle, then re-record."

Claude follows the skill: script, voice, shot plan, film module, stills check, recording, post.
Output: `films/<id>/out/<id>_final.mp4` (1080x1920, 60 fps).

While it records, keep Studio open (it can be covered by other windows, not minimised) and don't
click in the viewport. Close the Output panel and maximise Studio first for the sharpest picture.

## Your own faces and characters
- **Faces**: edit or replace the drawings in `tools/faces.py`, or use your existing face decals. Put
  the ids in `studio/SkitKit/Faces.luau` (`Faces.IDS`, or per character in `Faces.CAST`).
- **Characters**: put your R6 rigs (any meshes, any proportions) into `Workspace.SkitKit.Cast` with the
  names your films use (`Kid`, `Dad`, ...). The kit reads each rig's joints, so it animates them as is.
- **Voice**: record your narration, then `python tools/align.py films/<id>/voice.wav --script films/<id>/script.txt`.

## How it works (short version)
Every film is a list of shots; each shot stages its own set, actors, poses, faces, props, effects and
camera. `render(t)` is a pure function of time, so a preview still, live playback and the recording
always match. The recorder plays the film in Studio's Edit mode with the camera rolled 90° (the full
viewport width becomes the video's height), holds each frame for two rendered frames, and stamps the
frame number as a barcode in the margin. `tools/record.py` captures the Studio window and rebuilds
the film frame by frame, so throttled or uneven rendering can't cause stutter.
Details: `docs/DESIGN.md`.

## Limits
- Lip-sync mouth flaps aren't used (the reference channel swaps faces instead).
- No Moon Animator 2 export yet: its save format is undocumented. It can be added from one sample
  Moon save file.
- Picture sharpness follows the Studio viewport height (about 680 to 870 px before upscaling to 1080).
