# Asks for the Google key of the Hebrew voice in its own window, and saves it on this computer, outside git and Drive:
#     ~/.config/cube-solutions/google-tts-key.txt
# The key is shown as stars and is never printed, so no Claude session sees it. A session opens the window for Boaz:
#     Start-Process powershell.exe -ArgumentList '-NoProfile','-ExecutionPolicy','Bypass','-File','"FULL PATH\save-google-key.ps1"'

$file = Join-Path $env:USERPROFILE '.config\cube-solutions\google-tts-key.txt'
$Host.UI.RawUI.WindowTitle = 'Save the Google key'
Write-Host ''
Write-Host '  Save the Google key for the Hebrew voice' -ForegroundColor Cyan
Write-Host ''
Write-Host '  1. In the browser, click "Show key" next to your key, and copy it.'
Write-Host '  2. Come back here, and click the RIGHT mouse button (or Ctrl+V) to paste. You see only stars.'
Write-Host '  3. Press Enter.'
Write-Host ''
while ($true) {
    $hidden = Read-Host '  Paste the key here' -AsSecureString
    $key = [System.Net.NetworkCredential]::new('', $hidden).Password.Trim()
    if ($key.Length -ge 30 -and $key -match '^[A-Za-z0-9._\-]+$') { break }
    Write-Host "  That doesn't look like a key ($($key.Length) characters). Copy it again, and paste it here." -ForegroundColor Yellow
}
New-Item -ItemType Directory -Force (Split-Path $file) | Out-Null
[System.IO.File]::WriteAllText($file, $key)
try { Set-Clipboard -Value ' ' } catch { }
Write-Host ''
Write-Host '  Saved. Now tell Claude: the key is there.' -ForegroundColor Green
Read-Host '  Press Enter to close this window' | Out-Null
