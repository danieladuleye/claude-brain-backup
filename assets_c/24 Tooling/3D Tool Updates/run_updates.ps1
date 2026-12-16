$ErrorActionPreference = 'Stop'
$taskRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$pythonPath = 'C:\Users\Eriol\AppData\Local\Python\pythoncore-3.14-64\python.exe'
$scriptPath = Join-Path $taskRoot 'check_updates.py'

if (-not (Test-Path -LiteralPath $pythonPath)) {
    throw "The update task's Python executable is missing: $pythonPath"
}
if (-not (Test-Path -LiteralPath $scriptPath)) {
    throw "The update script is missing: $scriptPath"
}

$process = Start-Process -FilePath $pythonPath -ArgumentList @('"' + $scriptPath + '"') -WindowStyle Hidden -Wait -PassThru
exit $process.ExitCode
