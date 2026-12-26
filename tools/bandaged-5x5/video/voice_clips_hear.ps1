# Does Windows hear the right sentence in every clip of voice_clips.py? Prints the ones it doesn't: make those again.
#     powershell.exe -NoProfile -ExecutionPolicy Bypass -File voice_clips_hear.ps1 FOLDER
# FOLDER has sentences.txt and wav\: every clip as 16 kHz mono wav with a second of very soft noise round it, made by ffmpeg (voice_clips_job.sh)
# Never perfect silence: after that Windows misses soft beginnings (f, th, r) and hears nothing (2026-12-26: 330 of 411 heard, with the noise 408).
param([string]$d)
Add-Type -AssemblyName System.Speech
$rows = Get-Content "$d\sentences.txt" -Encoding UTF8 | Where-Object { $_ } | ForEach-Object { ,($_ -split "`t") }
$say = @{}; $rows | ForEach-Object { $say[($_[2] -replace '[.,:?!]', '' -replace '\s+', ' ' -replace '^2 ','two ' -replace '^3 ','three ' -replace '^4 ','four ' -replace '^5 ','five ' -replace '^6 ','six ' -replace '^7 ','seven ' -replace '^8 ','eight ').Trim()] = $_[0] }
function New-Listener($sentences) {
  $r = New-Object System.Speech.Recognition.SpeechRecognitionEngine ([Globalization.CultureInfo]'en-US')
  $c = New-Object System.Speech.Recognition.Choices; $sentences | ForEach-Object { $c.Add([string]$_) }
  $b = New-Object System.Speech.Recognition.GrammarBuilder; $b.Culture = 'en-US'; $b.Append($c)
  $r.LoadGrammar((New-Object System.Speech.Recognition.Grammar $b))
  $r
}
function Get-End($sentence) { (($sentence -split ' ') | Select-Object -Last 3) -join ' ' }
$words = @{}; $say.Keys | ForEach-Object { $words[$say[$_]] = $_ }
$all = New-Listener $say.Keys
$ok = 0
foreach ($x in $rows) {
  $wav = "$d\wav\" + ($x[0] -replace 'm4a$', 'wav'); $want = $words[$x[0]]
  $all.SetInputToWaveFile($wav); $h = $all.Recognize()
  if ($h -and $h.Text -eq $want) { $ok++; if ($h.Confidence -lt 0.6) { "unsure  {0:n2}  {1}" -f $h.Confidence, $x[2] }; continue }
  # a second hearing among only the sentences with the same end (one to eight tiles ...): with many choices Windows mixes up "four"
  $like = @($say.Keys | Where-Object { (Get-End $_) -eq (Get-End $want) })
  if ($like.Count -gt 1) {
    $few = New-Listener $like; $few.SetInputToWaveFile($wav); $h2 = $few.Recognize()
    if ($h2 -and $h2.Text -eq $want) { $ok++; "second hearing {0:n2}  {1}  (first heard: {2})" -f $h2.Confidence, $x[2], $h.Text; continue }
  }
  "OTHER   {0:n2}  {1}  heard: {2}" -f $h.Confidence, $x[2], $h.Text
}
"$ok of $($rows.Count) as wanted"
