<#
SkitKit one-time setup. Claude runs this for you (see SETUP.md), or run it yourself:

    powershell -ExecutionPolicy Bypass -File C:\SkitKit\setup\setup.ps1

Installs whatever is missing (Python 3.10+, FFmpeg 8+, the Python packages), turns on Roblox Studio's
MCP server switch, connects it to Claude, then runs setup\check.py. Roblox Studio must be closed.
Safe to run again: it skips what is already there.
Works in Windows PowerShell 5.1 (the one every Windows PC has).
#>
param(
    [switch]$DryRun
)
$ErrorActionPreference = "Continue"
$kit = Split-Path -Parent $PSScriptRoot

function Step($msg) { Write-Host "`n== $msg" -ForegroundColor Cyan }
function Ok($msg) { Write-Host "  OK   $msg" -ForegroundColor Green }
function Warn($msg) { Write-Host "  !!   $msg" -ForegroundColor Yellow }
function Run($exe, [string[]]$argv) {
    if ($DryRun) { Write-Host "  (dry run) $exe $($argv -join ' ')"; return }
    & $exe @argv
}
function Refresh-Path {
    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
}
function Find-Python {
    foreach ($c in @("py", "python")) {
        try {
            $v = & $c -c "import sys;print('%d.%d' % sys.version_info[:2])" 2>$null
            if ($v -and ([version]$v -ge [version]"3.10")) { return $c }
        } catch {}
    }
    return $null
}
function Get-FfmpegMajor {
    try {
        $line = (& ffmpeg -version 2>$null | Select-Object -First 1)
        if ($line -match 'version n?(\d+)') { return [int]$Matches[1] }
    } catch {}
    return 0
}

Write-Host "SkitKit setup  (kit folder: $kit)" -ForegroundColor White
if ($kit -ne "C:\SkitKit") { Warn "The kit is not in C:\SkitKit. That works, but the guide assumes C:\SkitKit." }

# 1. Python ------------------------------------------------------------------------------------------
Step "Python 3.10 or newer"
$py = Find-Python
if (-not $py) {
    Warn "not found, installing Python 3.12 with winget"
    Run "winget" @("install", "-e", "--id", "Python.Python.3.12", "--scope", "user", "--silent", "--accept-package-agreements", "--accept-source-agreements")
    Refresh-Path
    $py = Find-Python
}
if ($py) { Ok "python found ($py)" } else { Warn "Python still missing. Install it from python.org (tick 'Add python.exe to PATH'), then run setup again."; if (-not $DryRun) { exit 1 } }

# 2. Python packages ---------------------------------------------------------------------------------
Step "Python packages (numpy, pillow, faster-whisper, edge-tts)"
Run $py @("-m", "pip", "install", "--upgrade", "--quiet", "numpy", "pillow", "faster-whisper", "edge-tts")
Ok "packages installed"

# 3. FFmpeg 8+ ---------------------------------------------------------------------------------------
Step "FFmpeg 8 or newer"
$ff = Get-FfmpegMajor
if ($ff -lt 8) {
    if ($ff -gt 0) { Warn "FFmpeg $ff is too old (the recorder needs 8+), installing a new one" } else { Warn "not found, installing with winget" }
    Run "winget" @("install", "-e", "--id", "Gyan.FFmpeg", "--silent", "--accept-package-agreements", "--accept-source-agreements")
    Refresh-Path
    $ff = Get-FfmpegMajor
}
if ($ff -ge 8) { Ok "ffmpeg $ff" } else { Warn "FFmpeg 8+ still not found. Close this window, open a new PowerShell and run setup again (Windows needs a fresh window after installing)." }

# 4. Roblox Studio MCP -------------------------------------------------------------------------------
Step "Connect Roblox Studio to Claude"
if (Get-Process -Name "RobloxStudioBeta" -ErrorAction SilentlyContinue) {
    Warn "Roblox Studio is open. Close it (save your work first), then run setup again (Studio can overwrite its settings when it closes)."
} elseif ($DryRun) {
    Write-Host "  (dry run) turn on Studio's MCP switch + create mcp.bat"
} else {
    & $py (Join-Path $PSScriptRoot "mcp_config.py") "--studio"
}
$added = $false
if (Get-Command claude -ErrorAction SilentlyContinue) {
    $list = (& claude mcp list 2>$null) -join "`n"
    if ($list -match "Roblox_Studio") { Ok "Claude already connected to Studio"; $added = $true }
    else {
        Run "claude" @("mcp", "add", "Roblox_Studio", "--scope", "user", "--", "cmd.exe", "/c", "cd /d %LOCALAPPDATA%\Roblox && .\mcp.bat")
        $added = $true
        Ok "Claude connected to Studio (claude command)"
    }
}
if (-not $added) {
    if ($DryRun) { Write-Host "  (dry run) add Roblox_Studio to $env:USERPROFILE\.claude.json" }
    else { & $py (Join-Path $PSScriptRoot "mcp_config.py") "--claude" }
}

# 5. Check -------------------------------------------------------------------------------------------
Step "Checking everything"
if ($py) { & $py (Join-Path $PSScriptRoot "check.py") }
Write-Host "`nNext: close the Claude app completely, open it again, open the folder $kit, open Roblox Studio, type /skitkit-start" -ForegroundColor White
