# Installs the Python packages for the AI Models kit, one at a time, so one failure doesn't stop the rest.
$M = 'C:/Users/Eriol/AI Models'; $py = "$M/venv/Scripts/python.exe"; $log = "$M/logs/install.log"
$pkgs = @('soundfile','pyloudnorm','librosa','trimesh','timm','accelerate','safetensors','lpips','open_clip_torch',
          'dreamsim','onnxruntime-gpu','rembg','demucs','audiobox_aesthetics','aesthetic-predictor-v2-5','scikit-image','opencv-python')
"start $(Get-Date)" | Out-File $log -Encoding utf8
foreach ($p in $pkgs) {
  $out = & $py -m pip install -q $p 2>&1 | Out-String
  if ($LASTEXITCODE -eq 0) { "OK   $p" | Add-Content $log } else { "FAIL $p :: $($out.Trim() -split "`n" | Select-Object -Last 3)" | Add-Content $log }
}
"done $(Get-Date)" | Add-Content $log
