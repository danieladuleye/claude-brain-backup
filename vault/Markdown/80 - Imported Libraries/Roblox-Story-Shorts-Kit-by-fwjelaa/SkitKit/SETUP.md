# SkitKit setup: start here

This page is written for someone who has never used AI. Do the parts in order. You only do Part 1 and
Part 2 once. After that, every new video is Part 3: one command.

**What is Claude?** Claude is an AI assistant. You type (or paste) a message, it answers, and in the
Claude Code app it can also do things on your computer for you: install programs, open Roblox Studio,
make the video. When it asks "Allow?", click **Allow**: that's it asking permission to do the step.

---

## Part 1: two things you do by hand (about 10 minutes)

**Step 1. Install the Claude app.**
1. Open your web browser and go to **claude.ai/download**.
2. Download the Windows app and install it like any other program.
3. Open it and log in with the Claude account (it needs a paid plan, Max is recommended).
4. At the top of the app, click the tab called **Code**. That's where SkitKit works.

**Step 2. Open Roblox Studio once.**
1. Open **Roblox Studio** and log in (skip this if you've used Studio on this PC before).
2. Close Roblox Studio again. Setup needs it closed: it switches on the connection between Studio and
   Claude for you.

The kit file **Roblox-Story-Shorts-Kit-by-fwjelaa.zip** can stay where you downloaded it (your
**Downloads** folder or your **Desktop**). You don't unzip it yourself, Claude does. The setup message
for Part 2 is also in **START HERE - SkitKit setup.txt**, the small file that came with the zip.

---

## Part 2: the setup message (Claude does everything, about 15 minutes)

1. Make sure Roblox Studio is closed.
2. In the Claude app, Code tab, start a new session and choose your **Desktop** as the folder.
3. Copy this whole message (it's also in START HERE - SkitKit setup.txt), paste it into the message box,
   press **Enter**:

```
Please install SkitKit for me. I'm a complete beginner, so do every step yourself, explain each
step in one short plain sentence, and only stop if you really need me to click something.

1. Find the file "Roblox-Story-Shorts-Kit-by-fwjelaa.zip". It's in my Downloads folder or on my
   Desktop (the Desktop may be inside OneDrive; the name may end in (1) or (2), take the newest).
2. Extract it to C:\ so the kit ends up in C:\SkitKit (PowerShell Expand-Archive). If C:\SkitKit
   already exists, ask me before replacing it.
3. If Roblox Studio is open, ask me to save and close it, and wait until I say it's closed.
4. Run: powershell -ExecutionPolicy Bypass -File C:\SkitKit\setup\setup.ps1
   It installs Python, FFmpeg and the Python packages if they're missing, switches on Roblox
   Studio's connection and connects it to you. If Windows asks for permission, tell me what to click.
   If running the script is blocked, read it and do the same steps yourself.
5. Run: py C:\SkitKit\setup\check.py and show me the result as a short checklist with ticks.
6. If anything says FIX, fix it (C:\SkitKit\SETUP.md, "If setup fails"), then run the check again.
7. When everything is OK, tell me exactly what to do next in 3 short steps.
```

4. Claude now works for a while. Click **Allow** when it asks. You'll see it install things.
5. At the end it shows a checklist. When every line has a tick, do what it says:
   - Close the Claude app completely (also from the taskbar).
   - Open it again, Code tab, start a new session, and choose the folder **C:\SkitKit**.
   - Open Roblox Studio, click **New**, then **Baseplate**. Then **File**, **Publish to Roblox**, name it
     **Shorts**, **Create** (it stays private).
   - Check Studio's connection is on: the **Assistant** button at the top, **...**, **Settings**,
     **MCP servers**, **Studio as MCP server** on (setup already turned it on).
   - **File**, **Experience Settings**, **Security**: turn on **Allow HTTP Requests** and **Enable Studio
     Access to API Services**, then **Save**.
   - Don't minimise Roblox Studio from now on. Other windows on top of it are fine.
   - In the Claude message box type **/skitkit-start** and press Enter.

Claude puts the kit into your Studio place and builds a test scene. When it says *Ready*, setup is done
for good.

---

## Part 3: making a video (every time)

1. Open Roblox Studio with your **Shorts** place (it's under **Recent** when Studio starts), and the Claude
   app with the folder **C:\SkitKit**.
2. In the Claude message box, type **/make-short** and then say who is who, for example:

```
/make-short xenos.rbxm is the Brother, dad.rbxm is Dad, me.rbxm is the Kid
```

3. Don't press Enter yet. Drag your files into the message box:
   - your **voice-over** (the audio of the story, any normal audio file), and
   - your **characters** as `.rbxm` files (in Studio: right-click the character, **Save to File**).

   Then press **Enter**. Drag the files from a folder on your PC: files dragged from Discord or a browser
   arrive as links Claude can't open. If that happens, tell Claude where the files are (for example
   "they're in my Downloads folder").

   No voice-over yet? Write the idea instead: `/make-short my dad thinks he's the best cook`.

4. Claude shows you the words it heard, then **one picture with a frame from every shot**. Look at it.
   - Happy? Type **record it**.
   - Something wrong? Say it plainly: *"shot 6, make Dad look angrier"*. It fixes it and shows you again.
5. It films (a few minutes; you can use other programs, just don't click inside Studio or minimise it) and tells you
   where the finished video is: `C:\SkitKit\films\<name>\out\`.

Characters you've added once stay. Next time you only need the voice-over.

---

## If setup fails

| What you see | What to do |
| --- | --- |
| "winget is not recognized" | Install **App Installer** from the Microsoft Store, then paste the setup message again |
| Python or FFmpeg still missing after setup | Close the Claude app, open it again, paste the setup message again (Windows needs a restart of the app to see new programs) |
| "Roblox Studio MCP switch on: FIX" | Open Roblox Studio, log in, close it, then paste the setup message again |
| "Roblox Studio connector (mcp.bat): FIX" or "Roblox Studio is open" | Save and close Roblox Studio, then paste the setup message again |
| Claude can't find the zip | Drag the zip file into the Claude message box and say "this is the kit" |
| "/skitkit-start" does nothing | You opened the wrong folder. Start a new session and choose **C:\SkitKit** |
| Claude says it can't see Studio | Open Roblox Studio first, then close and reopen the Claude app |
| Anything else | Tell Claude exactly what you see, in your own words. It knows this kit |

More detail: `GUIDE.md` in the same folder.
