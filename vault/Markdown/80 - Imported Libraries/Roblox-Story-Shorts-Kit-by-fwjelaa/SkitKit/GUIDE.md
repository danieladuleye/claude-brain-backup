# SkitKit setup and user guide

SkitKit lets Claude make your Roblox story Shorts inside Roblox Studio, from an idea to a finished
1080x1920 MP4 with voice, one-word captions and sound effects. It follows your channel's format,
measured frame by frame from three of your Shorts.

You keep two checkpoints: the script, and a stills sheet with one frame per shot. Claude does
everything between them.

```
You (idea, approvals) -> Claude Code + SkitKit skill (script, shot plan, film)
                              |                         |
                    Python tools (tools/)      Roblox Studio via Studio MCP
                    voice, record, post  <---  builds sets, poses shots, plays the film
                              |
                    films/<id>/out/<id>_final.mp4  (1080x1920, 60 fps, captions, voice, SFX)
```

| In the zip | What it is |
| --- | --- |
| `GUIDE.md` | This guide |
| `.claude/skills/roblox-story-shorts/` | The Claude skill. It loads by itself when the folder is open in Claude Code |
| `studio/` | The Studio kit: puppet rigs, 48 poses, 19 faces, camera moves, 13 effects, 8 sets, 8 props, 8 characters |
| `tools/` | Voice, word timing, shot planning, stills, recorder, finishing |
| `films/` | Three finished demos with their scripts, voice and stills sheets |
| `research/BREAKDOWN.md` | The shot-by-shot study of your three Shorts |

Demos: `films/slipper` (17 s, 21 shots), `films/burglar` (18 s, 19 shots), `films/snail` (15 s, 18 shots).

## Quick start (for complete beginners): read SETUP.md

You don't need anything below to get going. The video `docs\SkitKit Tutorial.mp4` (13 minutes, with
captions; the transcript sits next to it) shows the whole thing once. `SETUP.md` is the short version:

1. Install the Claude app. Open Roblox Studio once, log in, close it.
2. Paste the **setup message** (in `START HERE - SkitKit setup.txt`, sent with the zip, and in SETUP.md)
   into Claude. It finds the zip in Downloads or on the
   Desktop, installs everything and switches on Studio's MCP server by itself.
3. Reopen Claude in the folder `C:\SkitKit` and type **/skitkit-start** once.
4. Every new video: drag in your voice-over and characters, type **/make-short** and say who is who.

The rest of this guide explains what happens underneath, and how to install by hand if the setup message
ever fails.

## 1. What you need

| Item | Why | Notes |
| --- | --- | --- |
| Windows 10 or 11 | The recorder uses Windows Graphics Capture | Mac is not supported yet |
| Roblox Studio | Where the Shorts are built and played | Keep it up to date; it ships the Studio MCP server |
| Claude Code | Runs the skill and drives Studio | Desktop app (Code tab) or the `claude` command line |
| Claude plan | Making a Short is a long session with many steps | Max 5x ($100/month) for regular uploads; Pro ($20/month) runs out quickly on full 45 s Shorts |
| Python 3.10 or newer | The voice, timing, recorder and finishing tools | python.org installer, tick "Add python.exe to PATH" |
| FFmpeg 8 or newer | Screen capture and video encoding | Older versions lack the window capture the recorder needs |
| Internet | The built-in kid voice is generated online | Not needed with your own voice-over |
| About 3 GB free disk | Speech model (first run only) and temporary captures | Captures are deleted after each film |

## 2. Install by hand (only if the setup message in SETUP.md fails)

1. **Unzip** `Roblox-Story-Shorts-Kit-by-fwjelaa.zip` to a short path, for example `C:\SkitKit`.
2. **Python packages.** In PowerShell:
   ```
   py -m pip install numpy pillow faster-whisper edge-tts
   ```
3. **FFmpeg.** Run `winget install Gyan.FFmpeg`, reopen PowerShell, and check that `ffmpeg -version`
   prints 8.0 or newer.
4. **Connect Roblox Studio to Claude Code.** Studio ships its own MCP server (`StudioMCP.exe`). With
   Studio closed, `py setup\mcp_config.py --studio` switches it on (it sets `"mcp-server": {"enabled":
   true}` in `%LOCALAPPDATA%\Roblox\AssistantSettings\<account>.json`, the same as the switch in
   Studio's Assistant settings, and backs the file up first) and creates `%LOCALAPPDATA%\Roblox\mcp.bat`
   if it's missing. Then register it under the exact name `Roblox_Studio`:
   ```
   claude mcp add Roblox_Studio --scope user -- cmd.exe /c "cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat"
   ```
   No `claude` command (desktop app only)? Add this inside `mcpServers` in `%USERPROFILE%\.claude.json`:
   ```json
   "Roblox_Studio": { "type": "stdio", "command": "cmd.exe", "args": ["/c", "cd /d %LOCALAPPDATA%\\Roblox && .\\mcp.bat"] }
   ```
   Restart Claude Code, open Studio, and ask Claude "list my open Roblox Studio windows". It should
   answer with your place's name.
5. **Open the SkitKit folder in Claude Code.** Desktop app: Code tab, open `C:\SkitKit`. Command line:
   `cd C:\SkitKit` then `claude`. The skill sits in `.claude/skills/roblox-story-shorts/`, so Claude
   Code loads it for this folder by itself; you can also call it with `/roblox-story-shorts`. The
   folder's `.claude/settings.json` pre-approves the kit's own commands.

Keep the server name exactly `Roblox_Studio`: the skill's tool permissions use it. The skill only
works inside the SkitKit folder, because it runs the tools and Studio code stored there.

## 3. First run in Studio (about 10 minutes)

No place file is needed: SkitKit builds its sets, props and characters from code into whatever place
you open.

1. Open Roblox Studio on a fresh Baseplate and save it as `Shorts.rbxl`. Keep it just for Shorts.
2. In Claude Code, type: **"Set up SkitKit in my open Studio place and build the snail demo."**
3. Type: **"Show me a stills sheet of the snail demo."**
4. Optional, to check the recorder: **"Record and finish the snail demo."** About 3 minutes, then
   `films/snail/out/snail_final.mp4`.

What the install puts in your place: `ReplicatedStorage.SkitKit` (the kit), `Workspace.SkitKit`
(sets, cast, props) and `ServerStorage.SK_Sync`. It touches nothing else. HttpEnabled goes on for a
second while it syncs and back off after, and your Lighting is restored after every preview or recording.

## 4. Making a Short

Tell Claude the idea in plain words. It runs eight steps and stops for you twice.

- "Make a 45-second Short: my dad vs the tooth fairy. Dad is Gorilla, he never talks. End with Dad finally saying one word."
- "Write three script ideas in my style about my principal, then make the one I pick."
- "Here is my script and my voice-over in films/ep14. Animate it."

| Step | Claude does | You check |
| --- | --- | --- |
| 1. Script | Hook, the rule, 3 to 5 escalating beats, an "I said, bro" comeback, literal gag shots, a callback ending. About 210 words for 45 s | Read it; ask for changes until it's funny |
| 2. Voice | Kid voice with word timings, or aligns your recording | Listen to `films/<id>/voice.wav` |
| 3. Shot plan | One shot per phrase, cut 3 frames before the words, about 50 shots for 45 s | Nothing |
| 4. Film | Writes every shot: set, characters, poses, faces on the stressed words, props, effects, camera move | Nothing |
| 5. Build | Builds new sets, props and characters in Studio | Nothing |
| 6. Stills | One frame per shot on a contact sheet | Look at `films/<id>/out/stills.png`; name the shots to change |
| 7. Record | Plays the film in Studio and captures it at exactly 60 fps | Keep Studio open; don't click in it |
| 8. Finish | One-word captions, voice and cartoon sound effects | Watch `films/<id>/out/<id>_final.mp4` |

Changes afterwards work the same way: "Shot 7, lower camera", "make Dad glare on 'slowly'", "swap the
bus for a train", "re-record and finish". Recording takes about 2.5 minutes per 15 seconds of film.

## 5. Making it yours

1. **Re-upload the images to your account.** Ask: "Re-upload the SkitKit face and effect images to my
   Roblox account and update the kit." The included IDs belong to the kit maker's account.
2. **Your characters.** Put your R6 rigs into `Workspace.SkitKit.Cast` and say who is who: "My model
   DadRig is Dad, KidRig is Kid." Any R6 rig works, custom meshes included, as long as it has the
   standard R6 parts and joints. SkitKit turns each rig into a puppet (joints off, parts anchored), so
   keep an untouched copy of your originals elsewhere.
3. **Your faces.** "Use these face IDs: smug = ..., deadpan = ..., scream = ...". Faces can be set per
   character. New drawings in the kit's style: ask Claude to edit `tools/faces.py`.
4. **Your voice.** Save the narration as `films/<id>/voice.wav` with the text in
   `films/<id>/script.txt`, then ask Claude to align and animate it.
5. **New sets and props.** Ask by name ("add a hospital room"). Claude adds them to the library for
   every later Short. It can also insert Creator Store models, with scripts removed.

## 6. Swapping characters (main character, little brother, Dad)

Every character is a slot with a fixed name. Put your own R6 rig into a slot and every Short that
uses that slot uses your character.

| Slot | Who it is | Notes |
| --- | --- | --- |
| `Kid` | Main character, the narrator ("I said, bro...") | In almost every Short |
| `Brother` | Little brother | The demo uses your "xenos twin" rig here |
| `Dad` | Gorilla Dad | `DadBig` (1.9x) and `DadHuge` (3.6x) are rebuilt from the same rig automatically |
| `Bully`, `Grandma`, `Cousin`, `Burglar`, `NewKid` | One-off characters | Any new name works too ("add a Principal slot") |

Three ways to swap one in, easiest first:

1. **Send Claude the file.** Drop the character's `.rbxm` into Claude Code and say "Use this as Dad."
2. **From Studio.** Right-click your character, Save to File (`.rbxm`), then do step 1. Studio can't
   hand a file to Claude directly, which is why the export step exists.
3. **By hand** (what Claude runs for you):
   ```
   python tools/rbxm.py luau my_dad.rbxm studio/rigs/my_dad.luau
   ```
   then in Studio: `K.SetLib.useRig("Dad", "my_dad")`.

What a rig needs: R6 (Head, Torso, both arms, both legs). Clothing, face, hair and accessories are
kept; custom meshes are fine. R15 rigs aren't supported yet. Rigs saved mid-animation (arms raised,
root part turned) are corrected when they load. Scripts inside the file are removed. A swapped-in rig
stays in its slot until you swap it again; rebuilding sets never replaces it.

Faces: give your face decal IDs per character ("Dad's glare face is rbxassetid://..."). Claude tests
each on the head first, because a face drawn off-centre looks wrong on the Roblox head.

Talking: whoever speaks nods their head on the beat of the words. Claude turns this on for every shot
where a character's own line is heard; shouting nods harder.

## 7. Recording tips and troubleshooting

Maximise Studio and close its Output panel before recording: the video's width equals the Studio
viewport's height (about 680 px with Output open, about 870 closed), scaled up to 1080.
Studio can sit behind other windows while it records, but never minimise it, and don't click in the
viewport. The recorder numbers every frame, so a slow PC never causes stutter; it only takes longer.

| Problem | Fix |
| --- | --- |
| Claude can't see Studio | Studio must be open; the server must be named `Roblox_Studio`; restart Claude Code |
| "SYNC FAILED" | Ask Claude to start `python tools/sync.py --serve` |
| Voice step fails with error 403 | `py -m pip install -U edge-tts` |
| A shot is one flat colour or wood grain | The camera is inside furniture. Name the shot and ask Claude to move the camera |
| A face or sign shows blank | Re-run the recording; if it stays blank, re-upload the images (section 5, step 1) |
| The decoder reports missing frames | Studio was minimised, or the capture ended early. Record again |
| Studio lighting looks wrong after a crash | Ask Claude to "stop SkitKit and restore the lighting" |

## 8. Reference

Claude runs these for you; they are listed so you know what happens.

| Command | What it does | Output |
| --- | --- | --- |
| `python tools/voice.py films/<id>/script.txt` | Kid voice + word timings | `voice.wav`, `words.json` |
| `python tools/align.py films/<id>/voice.wav --script films/<id>/script.txt` | Timings for your own recording | `words.json` |
| `python tools/shotlist.py films/<id>/words.json` | Proposed cuts, one per phrase | `shots.json` |
| `python tools/sync.py --serve` | Serves the kit so Studio can pull it | runs in the background |
| `python tools/stills.py run films/<id>` | Contact sheet, one frame per shot | `out/stills.png` |
| `python tools/record.py capture ... --auto`, then `decode` | Records Studio, rebuilds exact 60 fps | `out/picture.mp4` |
| `python tools/post.py films/<id>` | Captions, voice, sound effects | `out/<id>_final.mp4` |
| `python tools/make_zip.py` | Packs the kit for backup | a zip on the Desktop |

How the skill works: Claude Code reads `.claude/skills/roblox-story-shorts/SKILL.md` whenever you ask
for a Short. It lists the eight steps and the known pitfalls and points to `story.md` (writing),
`style.md` (your channel's measured style), `film-format.md` (how a film is written) and `library.md`
(everything in the kit). To change how Claude makes your Shorts, edit those files in plain English,
for example add "Dad always enters from the left" to `style.md`.
