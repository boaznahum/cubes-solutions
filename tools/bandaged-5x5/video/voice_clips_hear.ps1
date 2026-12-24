# Does Windows hear the right sentence in every clip of voice_clips.py? Prints the ones it doesn't: make those again.
#     powershell.exe -NoProfile -ExecutionPolicy Bypass -File voice_clips_hear.ps1 FOLDER
# FOLDER has sentences.txt and wav\: every clip as 16 kHz mono wav with some silence round it, made by ffmpeg:
#     ffmpeg -i clips/X.m4a -af "adelay=400,apad=pad_dur=0.6" -ar 16000 -ac 1 -c:a pcm_s16le wav/X.wav
param([string]$d)
Add-Type -AssemblyName System.Speech
$rows = Get-Content "$d\sentences.txt" -Encoding UTF8 | Where-Object { $_ } | ForEach-Object { ,($_ -split "`t") }
$say = @{}; $rows | ForEach-Object { $say[($_[2] -replace '[.,:]', '' -replace '\s+', ' ' -replace '^3 ','three ' -replace '^4 ','four ' -replace '^5 ','five ').Trim()] = $_[0] }
$r = New-Object System.Speech.Recognition.SpeechRecognitionEngine ([Globalization.CultureInfo]'en-US')
$c = New-Object System.Speech.Recognition.Choices; $say.Keys | ForEach-Object { $c.Add($_) }
$b = New-Object System.Speech.Recognition.GrammarBuilder; $b.Culture = 'en-US'; $b.Append($c)
$r.LoadGrammar((New-Object System.Speech.Recognition.Grammar $b))
$ok = 0
foreach ($x in $rows) {
  $r.SetInputToWaveFile("$d\wav\" + ($x[0] -replace 'm4a$', 'wav')); $h = $r.Recognize()
  if ($h -and $say[$h.Text] -eq $x[0]) { $ok++; if ($h.Confidence -lt 0.6) { "unsure  {0:n2}  {1}" -f $h.Confidence, $x[2] } }
  else { "OTHER   {0:n2}  {1}  heard: {2}" -f $h.Confidence, $x[2], $h.Text }
}
"$ok of $($rows.Count) as wanted"
