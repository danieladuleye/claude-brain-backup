---
description: Make a finished Short from your voice-over (or an idea) and your characters
argument-hint: who is who, e.g. "xenos.rbxm is the Brother, dad.rbxm is Dad" - or a story idea
---
Make one finished SkitKit Short. Follow the roblox-story-shorts skill for every step
(.claude/skills/roblox-story-shorts/SKILL.md, then workflow.md, film-format.md and library.md).

What they told you: $ARGUMENTS
Look for their files: attached to this conversation or as file paths in what they typed. A voice-over
(mp3, m4a, ogg, wav, mp4...) and/or character files (.rbxm). Files dragged in from Discord or a browser
arrive as `.url` links you can't open: then look in their Downloads folder (newest files first) or ask
once where the files are.

The person you're helping may have never used AI. Keep every message to them short and plain: what you're
doing now, what they need to look at, what to type next. Don't show code or file contents unless asked.
They only decide two things: the words (if you wrote the script) and the stills sheet.

1. **Ready check.** Make sure the sync server is running (`py tools/sync.py --serve` in the background)
   and Claude can see their Studio place. If SkitKit isn't installed in this place yet, do what
   /skitkit-start does first (without the demo).
2. **Name.** Pick a short film id from the story (lowercase letters and underscores) and create `films/<id>/`.
3. **Characters.** For every attached .rbxm: `py tools/rbxm.py luau <file> studio/rigs/<name>.luau`, sync,
   then `K.SetLib.useRig("<Slot>", "<name>")` with the slot they named (Kid = main character, Brother,
   Dad, or a new name). If they didn't say which slot, ask once with the choices. Make a quick preview of
   each new character and check it stands upright, faces forward and holds things in its hands; Rig.bind
   fixes most saved-pose problems, tell them if a rig is not R6.
4. **Words.**
   - Voice-over attached: convert it with ffmpeg to `films/<id>/voice.wav` (mono, 48 kHz), transcribe it
     with `py tools/align.py films/<id>/voice.wav`, write the sentences to `films/<id>/script.txt`, and
     show them the words in a few lines ("This is what I heard:").
   - Only an idea: write the script in the channel's style (story.md), show it, change it until they're
     happy, then `py tools/voice.py films/<id>/script.txt`.
5. **Film.** Plan the shots (`tools/shotlist.py`), write `studio/films/<id>.luau` (reuse sets, props and
   cast from SetLib; add new ones to SetLib), give every speaking actor `talk`, build it in Studio
   (`K.setup("<id>")`).
6. **Stills.** Make the stills sheet and check it yourself first: fix any shot with the camera inside a
   wall, a hidden face, a character out of frame or a wrong prop before they see it. Then open
   `films/<id>/out/stills.png` for them and ask once: "Here's a picture from every shot. Type 'record it',
   or tell me what to change (for example 'shot 4, closer')." If they wrote "no stops", skip the question.
7. **Record and finish** (workflow.md steps 7 and 8). Check the final video's contact sheet. Delete the
   capture files. Tell them where the video is: `films/<id>/out/<id>_final.mp4`, and open the folder.

Never change anything in Studio outside Workspace.SkitKit, ReplicatedStorage.SkitKit and ServerStorage.SK_*.
