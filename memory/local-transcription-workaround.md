---
name: local-transcription-workaround
description: When YouTube captions return HTTP 429, transcribe audio locally with the faster-whisper venv at C:\Users\Eriol\Apps\whisper-venv
metadata:
  type: reference
---
YouTube often returns 429 on auto-captions; changing the player client gives "format not available". This works (set up 2026-12-15):
1. Download audio: `yt-dlp -f "ba[protocol^=m3u8]/ba/b[height<=360]" -x --audio-format mp3 -o ID.%(ext)s URL`.
2. Run `C:\Users\Eriol\Apps\whisper-venv\Scripts\python.exe -I C:\Users\Eriol\Apps\transcribe.py file1.mp3 file2.mp3`. It writes `file.txt` next to each input, with [m:ss] lines.
- The model is small.en, int8, CPU; a 10-minute video takes about a minute.
- The script decodes with ffmpeg into a numpy array, because faster-whisper's own PyAV decode breaks on this PyAV version (`metadata_errors` TypeError).
- Used for the video studies in [[video-study-backlog]]; same idea as the reel-study skill.
