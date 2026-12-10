# mirror Claude's memory, Daniel's Roblox Sauce vault and study notes into this repo, then commit + push.
# run: powershell -ExecutionPolicy Bypass -File C:\Users\Eriol\claude-brain-backup\sync.ps1 "message"
param([string]$msg = "sync")
$repo = "C:\Users\Eriol\claude-brain-backup"
$src = @{
  "memory"        = "C:\Users\Eriol\.claude\projects\C--Users-Eriol\memory"
  "vault"         = "C:\Users\Eriol\Documents\Assets\Roblox Sauce"
  "study\pipeline" = "C:\Users\Eriol\Videos\study_pipeline"
}
foreach ($k in $src.Keys) {
  # /MIR keeps deletions in sync; media, video frames and caches stay out (big, regenerable)
  robocopy $src[$k] (Join-Path $repo $k) /MIR /NFL /NDL /NJH /NJS /NP `
    /XD ".git" "frames" "visual" "clips" "__pycache__" ".trash" `
    /XF "*.mp3" "*.mp4" "*.webm" "*.wav" "*.mkv" "*.png" "*.jpg" "*.vtt" "workspace.json" "workspace-mobile.json" | Out-Null
}
Copy-Item "C:\Users\Eriol\.claude\CLAUDE.md" (Join-Path $repo "CLAUDE.md") -Force
Copy-Item "C:\Users\Eriol\Videos\VIDEO_STUDY_INDEX.md" (Join-Path $repo "study\VIDEO_STUDY_INDEX.md") -Force -ErrorAction SilentlyContinue
Copy-Item "C:\Users\Eriol\Videos\Brainrot Modelling Tutorials\rhino_design\HEAD_DESIGN.md" (Join-Path $repo "study\rhino_HEAD_DESIGN.md") -Force -ErrorAction SilentlyContinue
Copy-Item "C:\Users\Eriol\KritaMCP\*.py" (Join-Path $repo "study\krita") -Force -ErrorAction SilentlyContinue
Set-Location $repo
git add -A
git commit -q -m $msg 2>$null
git push -q 2>&1 | Select-Object -Last 2
git log --oneline -1
