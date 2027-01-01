# Starts the hardware session again after a restart of Boaz's computer (Boaz, 2026-12-30: "start automatically with --resume and
# session id and remote control and command to take a role"). A shortcut in the startup folder of Windows runs it at logon:
#   powershell -ExecutionPolicy Bypass -File start-at-logon.ps1 -Install      puts the shortcut there;  -Uninstall takes it away
#   ... -DryRun      says what it would start, and starts nothing
# The session id is the newest session of this folder, because /clear gives a new one. Does it already run: nothing is started.
param([switch]$Install, [switch]$Uninstall, [switch]$DryRun)
$name = 'video-creation-hw-server'
$tree = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$link = Join-Path ([Environment]::GetFolderPath('Startup')) "Claude $name.lnk"
if ($Uninstall) { if (Test-Path $link) { Remove-Item $link }; "taken away: $link"; exit }
if ($Install) {
    $s = (New-Object -ComObject WScript.Shell).CreateShortcut($link)
    $s.TargetPath = Join-Path $env:LOCALAPPDATA 'Microsoft\WindowsApps\wt.exe'
    $s.Arguments = "-d `"$tree`" powershell -NoExit -ExecutionPolicy Bypass -File `"$PSCommandPath`""
    $s.WorkingDirectory = $tree
    $s.Save(); "installed: $link"; exit
}

$timer = Join-Path $tree '..\not-worktrees\speaker-wake\start.cmd'      # the chime for the Bluetooth speaker: no Claude in it
$ticks = Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -ne $PID -and $_.CommandLine -like '*speaker-wake.ps1*' }
if ($ticks) { 'speaker timer: runs already' }
elseif ($DryRun) { "speaker timer: would start $timer" }
elseif (Test-Path $timer) { Start-Process $timer -WindowStyle Hidden; 'speaker timer: started' }

$runs = Get-CimInstance Win32_Process -Filter "Name='claude.exe'" | Where-Object { $_.CommandLine -like "*--remote-control*$name*" }
if ($runs) { "The session runs already (process $($runs.ProcessId -join ', '))."; if (-not $DryRun) { exit } }

$folder = Join-Path $env:USERPROFILE ('.claude\projects\' + ($tree -replace '[^A-Za-z0-9]', '-'))
$last = Get-ChildItem (Join-Path $folder '*.jsonl') -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$say = 'The computer was restarted and you were started again by itself. You are the role hw. Run: bash tools/role.sh who. ' +
       'Only if it says that this session has no role, run: bash tools/role.sh take hw. Then do what it says: read your talk and listen again in the background. ' +
       'Background work from before the restart is gone: look what was in work and go on with it. Tell Boaz in one or two lines.'
$options = @('--name', $name, '--remote-control', $name)
if ($last) { $options = @('--resume', $last.BaseName) + $options }
"claude $($options -join ' ') `"$say`""
if ($DryRun) { exit }

Set-Location $tree
for ($i = 0; $i -lt 36; $i++) {                                         # up to 3 minutes for the network
    if (Test-Connection github.com -Count 1 -Quiet -ErrorAction SilentlyContinue) { break }
    if ($i -eq 0) { 'waiting for the network' }
    Start-Sleep 5
}
$claude = Join-Path $env:USERPROFILE '.local\bin\claude.exe'
$t = Get-Date
& $claude @options $say
if ($last -and $LASTEXITCODE -ne 0 -and ((Get-Date) - $t).TotalSeconds -lt 30) {
    'That session could not be opened again: a new one.'
    & $claude --name $name --remote-control $name $say
}
