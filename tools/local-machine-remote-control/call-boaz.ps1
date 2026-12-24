# Calls Boaz on the computer's speakers when a local Claude session needs input: which session, and why.
#
#     "Boaz, Claude needs your help. Session video creation server. A question: Sound test"
#     "Boaz, session video creation server is finished, and waits for you."
#
# Claude Code runs it by itself, as a hook, so it never asks for permission. The hooks are in ~/.claude/settings.json
# (all local sessions, every project); they run the copy of this file in ~/.claude/hooks/. After a change here, copy it there:
#     Copy-Item call-boaz.ps1 $env:USERPROFILE\.claude\hooks\
# Test (-Quiet: only writes the words, says nothing):
#     '{"session_id":"test","hook_event_name":"Notification","notification_type":"idle_prompt","cwd":"D:\\x\\my-folder"}' |
#         powershell.exe -NoProfile -ExecutionPolicy Bypass -File call-boaz.ps1 -Quiet
#
# A question sends two events: the second one within 30 seconds is skipped. Two sessions never speak at the same time.
# The last calls are in ~/.claude/hooks/call-boaz.log.
#
# Boaz said "don't call me" for one task: make an empty file ~/.claude/hooks/quiet-SESSION_ID. The next "is finished" call of that session is
# skipped and the file is deleted; questions and permissions still call.
param([switch]$Quiet)

$home_ = Join-Path $env:USERPROFILE '.claude'
$log = Join-Path $home_ 'hooks\call-boaz.log'

try { $in = [Console]::In.ReadToEnd() | ConvertFrom-Json } catch { $in = $null }
$id = if ($in.session_id) { $in.session_id } else { 'unknown' }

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
    'idle_prompt'     { "Boaz, session $name is finished, and waits for you." }
    'AskUserQuestion' { "$help A question: $(@($in.tool_input.questions)[0].header)" }
    'ExitPlanMode'    { "$help A plan to approve." }
    'permission_prompt' {
        if ($in.message -match 'permission to use (.+)$') { "$help It asks permission to use $($Matches[1] -replace '[-_]+', ' ')" }
        else { "$help It asks permission." }
    }
    default           { $help }
}
if ($Quiet) { $words; exit 0 }

$once = Join-Path $home_ "hooks\quiet-$id"
if ($in.notification_type -eq 'idle_prompt' -and (Test-Path -LiteralPath $once)) { Remove-Item -LiteralPath $once; exit 0 }

$one = New-Object System.Threading.Mutex($false, 'Local\call-boaz')
try { $mine = $one.WaitOne(30000) } catch [System.Threading.AbandonedMutexException] { $mine = $true }
if (-not $mine) { exit 0 }
try {
    $lines = @(if (Test-Path $log) { Get-Content $log -Tail 50 -Encoding UTF8 })
    $last = $lines | Where-Object { $_ -like "*$id*" -and $_ -like '*  spoken  *' } | Select-Object -Last 1
    $recent = $last -and ((Get-Date) - [datetime]::ParseExact($last.Substring(0, 19), 'yyyy-MM-dd HH:mm:ss', [cultureinfo]::InvariantCulture)).TotalSeconds -lt 30
    $did = 'skipped, just called'
    if (-not $recent -or $in.hook_event_name -eq 'PreToolUse') {
        try {
            Add-Type -AssemblyName System.Speech
            $voice = New-Object System.Speech.Synthesis.SpeechSynthesizer
            try { $voice.SelectVoice('Microsoft Zira Desktop') } catch { }
            $voice.Volume = 100
            $voice.Speak($words)
            $did = 'spoken'
        } catch { $did = "FAILED: $($_.Exception.Message)" }
    }
    $now = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss', [cultureinfo]::InvariantCulture)
    Set-Content $log ($lines + "$now  $id  $did  $words") -Encoding UTF8
} finally { $one.ReleaseMutex() }
exit 0
