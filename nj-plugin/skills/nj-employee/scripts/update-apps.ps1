# Update the PC's installed programs without surprises. First look, then do:
#   & desk.ps1 update-apps.ps1 -Screen -AsUser                                       the plan only, changes nothing
#   & desk.ps1 update-apps.ps1 -Screen -TimeoutSec 5400 -Vars @{ go='yes' }          programs installed for everyone
#   & desk.ps1 update-apps.ps1 -Screen -AsUser -TimeoutSec 5400 -Vars @{ go='yes' }  then the ones installed for one user
# Left out, each learned the hard way: firmware and drivers, VPNs (they cut the line), game launchers (one was replaced by
# a starter that did not start), tunnel agents (one began running by itself), anything that is open, and a new MAJOR version.
# $also='Id.One,Id.Two' takes named programs in anyway. "OK" means the installer finished, NOT that the program works:
# open what matters afterwards and look at its window.
$never = 'BIOS|Firmware|Driver|RGB|\.Parsec|VUD$|VPN|Windscribe|WARP|Tailscale|RustDesk|OpenSSH|EpicGames|Ubisoft|Steam|\.EAapp|GOG|Riot|playit|ngrok|cloudflared|InstallationAssistant'
$take = @("$also" -split ',' | Where-Object { $_ })
$w = "$env:LOCALAPPDATA\Microsoft\WindowsApps\winget.exe"
$lines = @(& $w upgrade --accept-source-agreements --disable-interactivity 2>&1 | ForEach-Object { "$_" })
$head = $lines | Where-Object { $_ -match '\bId\s+Version\s+Available' } | Select-Object -First 1
if (-not $head) { 'nothing to update, or winget gave no list'; exit 0 }
$head = $head.Substring($head.IndexOf('Name')); $at = $head.IndexOf(' Id') + 1

# Folders of programs that are open right now: an update would close them under the owner's hands.
$open = @(Get-Process | Where-Object Path | ForEach-Object { Split-Path $_.Path } | Select-Object -Unique)
$where = @{}
foreach ($k in 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*', 'HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\*', 'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\*') {
  Get-ItemProperty $k -ErrorAction SilentlyContinue | Where-Object { $_.DisplayName -and $_.InstallLocation } | ForEach-Object { $where[$_.DisplayName] = $_.InstallLocation.Trim('"').TrimEnd('\') }
}

$ok = 0; $bad = 0; $skip = 0
foreach ($l in $lines[([array]::IndexOf($lines, ($lines | Where-Object { $_ -match '\bId\s+Version\s+Available' } | Select-Object -First 1)) + 2)..($lines.Count - 1)]) {
  if ($l.Length -le $at) { continue }
  $name = $l.Substring(0, $at).Trim(); $f = $l.Substring($at).Trim() -replace '^([\w.+-]+)\s+<\s+', '$1 ' -split '\s{1,}'
  if ($f.Count -lt 4 -or $f[0] -notmatch '\.') { continue }
  $id, $from, $to = $f[0..2]; $named = $take -contains $id; $dir = $where[$name]
  $why = if ($named) { '' } elseif ($id -match $never) { 'never in a bulk run' }
         elseif (($from -split '\.')[0] -ne ($to -split '\.')[0]) { 'new major version, ask first' }
  if (-not $why -and $dir -and @($open | Where-Object { $_ -eq $dir -or $_ -like "$dir\*" }).Count) { $why = 'open right now' }
  if ($why) { $skip++; "SKIP $id $from -> $to ($why)"; continue }
  if ($go -ne 'yes') { "PLAN $id $from -> $to"; continue }
  $o = & $w upgrade --id $id -e --silent --accept-package-agreements --accept-source-agreements --disable-interactivity 2>&1 | Out-String
  if ($LASTEXITCODE -eq 0) { $ok++; "OK   $id $from -> $to" }
  elseif ($o -match 'administrator context|requires administrator') { $skip++; "SKIP $id (needs the other kind of run: with or without -AsUser)" }
  else { $bad++; "FAIL $id $from -> $to :: $(($o -split "`n" | Where-Object { $_ -match '[a-z]{4}' } | Select-Object -Last 1).Trim())" }
}
"updated $ok, failed $bad, skipped $skip"
exit ([int]($bad -gt 0))
