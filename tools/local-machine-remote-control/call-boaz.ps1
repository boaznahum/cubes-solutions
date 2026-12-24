# Says "Boaz, Claude needs your help" on the computer's speakers when a local Claude session needs Boaz's input.
#
# Claude Code runs it by itself, as a hook, so it never asks for permission. The hooks are in ~/.claude/settings.json
# (all local sessions, every project); they run the copy of this file in ~/.claude/hooks/. After a change here, copy it there:
#     Copy-Item call-boaz.ps1 $env:USERPROFILE\.claude\hooks\
# Test:  '{"session_id":"test","hook_event_name":"test"}' | powershell.exe -NoProfile -ExecutionPolicy Bypass -File call-boaz.ps1
#
# A session calls at most once in 30 seconds (a question sends two events), and two sessions never speak at the same time.
# The last calls are in ~/.claude/hooks/call-boaz.log.

$words = 'Boaz, Claude needs your help'
$log = Join-Path $env:USERPROFILE '.claude\hooks\call-boaz.log'

try { $in = [Console]::In.ReadToEnd() | ConvertFrom-Json } catch { $in = $null }
$session = if ($in.session_id) { $in.session_id } else { 'unknown' }
$why = @($in.hook_event_name, $in.notification_type, $in.tool_name) | Where-Object { $_ }

$one = New-Object System.Threading.Mutex($false, 'Local\call-boaz')
try { $mine = $one.WaitOne(20000) } catch [System.Threading.AbandonedMutexException] { $mine = $true }
if (-not $mine) { exit 0 }
try {
    $lines = @(if (Test-Path $log) { Get-Content $log -Tail 50 })
    $last = $lines | Where-Object { $_ -like "*$session*" -and $_ -like '*spoken*' } | Select-Object -Last 1
    $recent = $last -and ((Get-Date) - [datetime]::ParseExact($last.Substring(0, 19), 'yyyy-MM-dd HH:mm:ss', [cultureinfo]::InvariantCulture)).TotalSeconds -lt 30
    $did = 'skipped, just called'
    if (-not $recent) {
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
    Set-Content $log ($lines + "$now  $session  $($why -join ' ')  $did  $($in.cwd)") -Encoding UTF8
} finally { $one.ReleaseMutex() }
exit 0
