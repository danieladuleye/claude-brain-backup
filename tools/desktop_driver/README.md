# Safe OS-Level Desktop Vision & Input Driver (`desktop_driver.cs`)

Lightweight Windows CLI tool for hands-on game research using standard OS-level GDI `CopyFromScreen` + Win32 `SendInput` (hardware scan codes). Never opens, reads, writes, or injects into target process memory.

- **Kill switch:** Press `F12` at any time to abort an active sequence.
- **Foreground guard:** Refuses to send keys/clicks if `RobloxPlayerBeta` is not the foreground window.

## Compile (.NET 4.0 built into Windows)
```powershell
& "C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /optimize+ /nologo /r:System.Drawing.dll /out:desktop_driver.exe desktop_driver.cs
```

## Commands
- `desktop_driver.exe info` — prints Roblox window rect & focus state
- `desktop_driver.exe snap out.jpg [grid]` — captures viewport (optional 0..1000 coordinate grid overlay)
- `desktop_driver.exe seq "click 500 500; wait 300; hold w 1200; hold right 600; snap out.jpg grid"`
