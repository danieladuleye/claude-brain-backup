"""Writes "START HERE - SkitKit setup.txt" (sent next to the zip) from the setup message in SETUP.md."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build():
    s = (ROOT / "SETUP.md").read_text(encoding="utf-8")
    a = s.index("```\nPlease install SkitKit") + 4
    msg = s[a:s.index("```", a)].rstrip("\n")
    line = "-" * 90
    return f"""SKITKIT SETUP - START HERE

You got 3 files: this one, the video "SkitKit Tutorial.mp4" and Roblox-Story-Shorts-Kit-by-fwjelaa.zip.
Watch the video first (about 14 minutes). Then do the two parts below.
You don't unzip anything yourself. Claude does it.


PART 1 - two things you do by hand (about 10 minutes)

1. Install the Claude app.
   Go to claude.ai/download, install the Windows app, open it and log in.
   At the top of the app, click the tab called "Code".

2. Open Roblox Studio once and log in. Then close it again.


PART 2 - Claude sets everything up (about 15 minutes)

1. Make sure Roblox Studio is closed.
2. In the Claude app, Code tab, start a new session and choose your Desktop as the folder.
3. Copy everything between the two lines below, paste it into the Claude message box,
   and press Enter.
4. Click "Allow" whenever Claude asks. That's Claude asking permission for the next step.

{line}
{msg}
{line}

At the end, Claude shows a checklist and tells you the next 3 steps (the video shows them too).
After that, every new video is one command. Everything is explained in C:\SkitKit\SETUP.md.

Two things to remember:
- Don't minimise Roblox Studio while Claude works. Other windows on top of it are fine.
- Drag your voice-over and character files in from a folder on your PC, not from Discord.
"""


if __name__ == "__main__":
    txt = build()
    for p in [ROOT / "START HERE - SkitKit setup.txt"] + [Path(a) for a in sys.argv[1:]]:
        p.write_text(txt, encoding="utf-8", newline="\r\n")
        print("wrote", p)
