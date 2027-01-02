# A session needs Boaz: the question stands in the chat. No answer in 3 minutes: the speakers. None in 3 more: the phone. (Boaz, 2026-12-30)
#
#     "Boaz, Claude needs your help. Session video creation server. A question: Sound test"
#
# It costs no tokens: a hidden copy of this script waits, looks every 5 seconds whether Boaz has answered, and ends when they have.
# A question written in the chat has no hook, so the session starts the clock itself, just before it writes the question:
#     powershell.exe -NoProfile -ExecutionPolicy Bypass -File call-boaz.ps1 -Ask "May I delete the old films?"
# Only for a decision that stops the work; an offer or "tell me if" is no reason. An answer that needs nothing is silent.
#
# Claude Code runs it by itself, as a hook, so it never asks for permission. The hooks are in ~/.claude/settings.json
# (all local sessions, every project); they run the copy of this file in ~/.claude/hooks/. After a change here, copy it there:
#     Copy-Item call-boaz.ps1 $env:USERPROFILE\.claude\hooks\
# Test (-Quiet: only writes the words, says nothing):
#     '{"session_id":"test","hook_event_name":"Notification","notification_type":"permission_prompt","cwd":"D:\\x\\my-folder"}' |
#         powershell.exe -NoProfile -ExecutionPolicy Bypass -File call-boaz.ps1 -Quiet
#
# A question sends two events: the second one within 30 seconds is skipped. Two sessions never speak at the same time.
# The last calls are in ~/.claude/hooks/call-boaz.log.
#
# -Minutes: the length of each wait. -NoPhone: call.py check in place of the call (for a test).
param([switch]$Quiet, [string]$Ask, [string]$Watch, [double]$Minutes = 3, [switch]$NoPhone)

$home_ = Join-Path $env:USERPROFILE '.claude'
$log = Join-Path $home_ 'hooks\call-boaz.log'

$python = 'D:\dev\code\python\cube-solutions\not-worktrees\video-python\Scripts\python.exe'
$phone = 'D:\dev\code\python\cube-solutions\video-creation-hw-server\tools\manager\call.py'

function Write-Call($id, $did, $words) {
    $now = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss', [cultureinfo]::InvariantCulture)
    $lines = @(if (Test-Path $log) { Get-Content $log -Tail 80 -Encoding UTF8 })
    Set-Content $log ($lines + "$now  $id  $did  $words") -Encoding UTF8
}
function Get-Session($id) {                    # the newest running copy of the session, or nothing
    $all = foreach ($f in Get-ChildItem (Join-Path $home_ 'sessions') -Filter *.json -ErrorAction SilentlyContinue) {
        try { $s = Get-Content $f.FullName -Raw -Encoding UTF8 | ConvertFrom-Json } catch { continue }
        if ($s.sessionId -eq $id -and (Get-Process -Id $s.pid -ErrorAction SilentlyContinue)) { $s }
    }
    $all | Sort-Object updatedAt | Select-Object -Last 1
}
function Test-Answered($n) {                   # why the waiting is over, or nothing
    try { $now = Get-Content $n.file -Raw -Encoding UTF8 | ConvertFrom-Json } catch { return 'taken away' }
    if ($now.token -ne $n.token) { return 'a newer question' }
    $s = Get-Session $n.id
    if (-not $s) { return 'session closed' }
    if ($n.dialog -and $s.status -eq 'waiting') { $script:seen = $true; return }
    if ($n.dialog -and $script:seen) { return 'answered' }
    if ($n.transcript -and (Test-Path -LiteralPath $n.transcript)) {
        foreach ($l in Get-Content -LiteralPath $n.transcript -Tail 60 -Encoding UTF8) {
            $human = $l -like '*"kind":"human"*'                                # written by Boaz: here, in the app or on the phone
            if (-not $human -and -not ($n.dialog -and $l -like '*"type":"tool_result"*')) { continue }
            try { $d = $l | ConvertFrom-Json } catch { continue }
            if ($d.type -notin 'user', 'attachment' -or -not $d.timestamp) { continue }
            if ([datetimeoffset]::Parse($d.timestamp, [cultureinfo]::InvariantCulture) -gt [datetimeoffset]::Parse($n.asked, [cultureinfo]::InvariantCulture)) { return 'answered' }
        }
    }
}
function Wait-Answer($n, $minutes) {
    $end = (Get-Date).AddMinutes($minutes)
    while ((Get-Date) -lt $end) { $why = Test-Answered $n; if ($why) { return $why }; Start-Sleep 5 }
}
function Invoke-Voice($words) {
    $one = New-Object System.Threading.Mutex($false, 'Local\call-boaz')      # two sessions never speak at the same time
    try { $mine = $one.WaitOne(30000) } catch [System.Threading.AbandonedMutexException] { $mine = $true }
    if (-not $mine) { return 'speakers busy' }
    try {
        Add-Type -AssemblyName System.Speech
        $voice = New-Object System.Speech.Synthesis.SpeechSynthesizer
        try { $voice.SelectVoice('Microsoft Zira Desktop') } catch { }
        $voice.Volume = 100; $voice.Speak($words); 'spoken'
    } catch { "FAILED: $($_.Exception.Message)" } finally { $one.ReleaseMutex() }
}

if ($Watch) {                                  # the hidden copy that waits
    $n = Get-Content $Watch -Raw -Encoding UTF8 | ConvertFrom-Json
    $n | Add-Member file $Watch
    $why = Wait-Answer $n $Minutes
    if (-not $why) { Write-Call $n.id (Invoke-Voice $n.words) $n.words; $why = Wait-Answer $n $Minutes }
    while (-not $why -and (Get-Date).Hour -lt 7) { $why = Wait-Answer $n 5 }          # no phone from 00:00 to 07:00
    if (-not $why) {
        foreach ($k in 'TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN') { [Environment]::SetEnvironmentVariable($k, [Environment]::GetEnvironmentVariable($k, 'User')) }
        [string[]]$what = if ($NoPhone) { @('check') } else { @('ring', $n.words) }
        $said = & $python $phone @what 2>&1 | Out-String
        Write-Call $n.id "phone $($what[0])" ($said -replace '\s+', ' ').Trim()
        $why = 'called'
    }
    Write-Call $n.id 'end' $why
    if ($why -ne 'a newer question') { Remove-Item $Watch -ErrorAction SilentlyContinue }
    exit 0
}

if ($Ask) { $in = [pscustomobject]@{ session_id = $env:CLAUDE_CODE_SESSION_ID; notification_type = 'chat'; cwd = (Get-Location).Path } }
else { try { $in = [Console]::In.ReadToEnd() | ConvertFrom-Json } catch { $in = $null } }
$id = if ($in.session_id) { $in.session_id } else { 'unknown' }
if ($in.notification_type -eq 'idle_prompt') { exit 0 }          # finished and waiting: not a reason to call

# The session's name, as in /rename; without one (or not in Latin letters, which the voice can't read), its folder.
$name = ''
foreach ($f in Get-ChildItem (Join-Path $home_ 'sessions') -Filter *.json -ErrorAction SilentlyContinue) {
    try { $s = Get-Content $f.FullName -Raw -Encoding UTF8 | ConvertFrom-Json } catch { continue }
    if ($s.sessionId -eq $id -and $s.name) { $name = $s.name }
}
if ($name -notmatch '[A-Za-z]') { $name = if ($in.cwd) { Split-Path $in.cwd -Leaf } else { 'without a name' } }
$name = ($name -replace '[-_]+', ' ') -replace '\bhw\b', 'hardware'

$help = "Boaz, Claude needs your help. Session $name."
$words = switch ("$($in.notification_type)$($in.tool_name)") {
    'AskUserQuestion' { "$help A question: $(@($in.tool_input.questions)[0].header)" }
    'ExitPlanMode'    { "$help A plan to approve." }
    'permission_prompt' {
        if ($in.message -match 'permission to use (.+)$') { "$help It asks permission to use $($Matches[1] -replace '[-_]+', ' ')" }
        else { "$help It asks permission." }
    }
    'chat'            { "$help $(($Ask -replace '["\r\n]+', ' ').Trim())" }
    default           { $help }
}
if ($Quiet) { $words; exit 0 }

$file = Join-Path $home_ "hooks\need-$id.json"
$path = if ($in.transcript_path) { $in.transcript_path } else {
    (Get-ChildItem (Join-Path $home_ 'projects') -Recurse -Filter "$id.jsonl" -ErrorAction SilentlyContinue | Select-Object -First 1).FullName }
# a question with buttons sends two events: the clock of the first one goes on
if (-not $Ask -and (Test-Path $file) -and ((Get-Date) - (Get-Item $file).LastWriteTime).TotalSeconds -lt 30) { exit 0 }
@{ id = $id; token = [guid]::NewGuid().ToString(); asked = [datetimeoffset]::UtcNow.ToString('o'); words = $words; dialog = (-not $Ask); transcript = $path } |
    ConvertTo-Json | Set-Content $file -Encoding UTF8
$more = if ($NoPhone) { ' -NoPhone' } else { '' }
Start-Process powershell.exe -WindowStyle Hidden -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`" -Watch `"$file`" -Minutes $Minutes$more"
Write-Call $id 'waiting' $words
if ($Ask) { "The clock runs: speakers after $Minutes minutes, phone after $(2 * $Minutes), unless Boaz answers. Now write the question in the chat." }
exit 0
