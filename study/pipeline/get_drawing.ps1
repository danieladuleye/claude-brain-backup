# downloads the tier0 drawing-fundamentals study set (480p + English subs), one folder per video, resume-safe
$py = "C:\Users\Eriol\AppData\Local\Python\pythoncore-3.14-64\python.exe"
$root = "D:\Assets\05 Guides and Research\Animation Study\studied\tier0_drawing"
New-Item -ItemType Directory -Force $root | Out-Null
$ids = @(
 '4KfmA6cEpU0','qQ9LRsU8Mfs','2szSyXx8cZQ',            # construction / basics
 '3oxYqRg9-Dk','CQ6FUSquTQE','bU4kUxgGEkc',            # gesture
 'vUSWfeY7xAs','Pj-sHRh8Ep4','BX0N3Aj3VCE','YcM5PHft0EQ', # hands
 'A6KMT4Potss','OUODCm4SMN8',                          # heads (Loomis)
 'e7ZW2SgrRTE','lCaf9RHEfpc','2DVbargQCaY',            # bodies / proportions
 'g9ge4XBNRwA','BYlW8XC0MlI',                          # perspective
 '7m3wGbPMSUY','xZYpXKqY4iA','38Mn_Unv4Uw',            # line weight / confidence
 'zYeURjH_ytY','t-crXRMju-Y','iNbrwNspDFE',            # dynamic poses
 'XFmj3hWDBWE','7RDY3z3JxhM'                           # anime moving pose, eyes
)
foreach ($id in $ids) {
  $d = Join-Path $root $id
  if (Test-Path (Join-Path $d "$id.mp4")) { continue }
  New-Item -ItemType Directory -Force $d | Out-Null
  & $py -I -m yt_dlp -q --no-warnings --no-playlist -f "bv*[height<=480][ext=mp4]+ba[ext=m4a]/b[height<=480]" --merge-output-format mp4 `
     --write-auto-subs --sub-langs en --sub-format vtt --write-info-json -P $d -o "%(id)s.%(ext)s" "https://www.youtube.com/watch?v=$id" 2>$null
  "done $id"
}
