# Asks the owner for this computer's mouse and keyboard, and gives them back.
#   takeover.ps1 -What "Export the poster from Paint" -App Paint -Minutes 5      asks; returns when it is answered
#   takeover.ps1 -End -Done "The poster is on the desktop."                     gives the mouse back
#   takeover.ps1 -Status                                                       one line of state
#   -Again   ask although the owner said no or took the mouse back; only after they said so in the chat
#   -Mcp     the "desk" screen server is the hand: it is started when needed and killed when the owner takes over
# Exit: 0 yes (or already on), 10 declined, 11 the owner took it back, 12 could not ask, 13 -End or -Mcp did not take effect.
# What no answer means is the owner's own choice, in settings.json next to this file: {"noAnswer":"yes"}. Without it: no.
# A yes covers the mouse, never an action that needs its own yes.
param([string]$What, [string]$App = '', [ValidateRange(1, 30)][int]$Minutes = 5, [switch]$Mcp, [switch]$Again,
      [switch]$End, [string]$Done = '', [switch]$Status, [string]$Run, [double]$Seconds = 0, [ValidateSet('', 'yes', 'no')][string]$NoAnswer = '')
$ErrorActionPreference = 'Stop'
$dir = if ($env:NJ_TAKEOVER_DIR) { $env:NJ_TAKEOVER_DIR } else { "$env:LOCALAPPDATA\nj-takeover" }
New-Item -ItemType Directory -Force $dir | Out-Null
$utf8 = New-Object Text.UTF8Encoding $false

if ($Run) {   # the helper itself, always Windows PowerShell 5.1
  $q = [IO.File]::ReadAllText("$dir\ask-$Run.json") | ConvertFrom-Json; [IO.File]::Delete("$dir\ask-$Run.json")
  try {
    # Compiled once per version of the source, so a card costs no compiler.
    $bin = "$env:LOCALAPPDATA\nj-takeover\bin"; $dll = "$bin\takeover-$((Get-FileHash "$PSScriptRoot\takeover.cs").Hash.Substring(0, 16)).dll"
    if (-not (Test-Path $dll)) { New-Item -ItemType Directory -Force $bin | Out-Null; Add-Type -Path "$PSScriptRoot\takeover.cs" -OutputAssembly "$dll.$PID" -OutputType Library -ReferencedAssemblies PresentationCore, PresentationFramework, WindowsBase, System.Xaml, System.Windows.Forms, System.Drawing, UIAutomationTypes, UIAutomationProvider; try { [IO.File]::Move("$dll.$PID", $dll) } catch { if (-not (Test-Path $dll)) { throw } } }
    Add-Type -Path $dll
    [Takeover]::Run($PSScriptRoot, $dir, $Run, $q.what, $q.app, [int]$q.minutes, [bool]$q.mcp, [double]$q.seconds, $q.noAnswer -eq 'yes')
  } catch { [IO.File]::WriteAllText("$dir\state.json", (@{ id = $Run; state = 'failed'; why = "$_"; pid = $PID; at = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') } | ConvertTo-Json -Compress), $utf8) }
  exit
}
function Get-State {
  for ($i = 0; $i -lt 20; $i++) { try { if (-not (Test-Path "$dir\state.json")) { return }; $s = [IO.File]::ReadAllText("$dir\state.json") | ConvertFrom-Json; if ($s) { break } } catch { Start-Sleep -Milliseconds 20 } }   # it is being written
  if ($s -and $s.state -in 'asking', 'live' -and -not (Get-Process -Id $s.pid -ErrorAction SilentlyContinue)) { $s.state = 'gone' }
  $s
}
$s = Get-State
if ($Status) { if ($s) { "$($s.state) $($s.why) ($($s.at))" } else { 'never asked' }; exit 0 }
if ($End) {
  if (-not $s -or $s.state -ne 'live') { "nothing to end: $(if ($s) { $s.state } else { 'never asked' })"; exit 0 }
  [IO.File]::WriteAllText("$dir\end-$($s.id).txt", "$Done ", $utf8)
  for ($i = 0; $i -lt 30 -and (Get-State).state -eq 'live'; $i++) { Start-Sleep -Milliseconds 100 }
  $s = Get-State; if ($s.state -eq 'live') { 'NOT given back: the helper did not answer'; exit 13 }
  "the mouse is back: $($s.state)"; exit 0
}
if (-not $What.Trim()) { 'say what you will do: -What "..."'; exit 12 }
if ($s -and $s.state -in 'declined', 'disconnected' -and -not $Again -and ((Get-Date) - [datetime]$s.at).TotalMinutes -lt 10) {
  "$($s.state) at $($s.at): $($s.why). Do not ask again by yourself. When the owner says go on in the chat, repeat with -Again"
  exit $(if ($s.state -eq 'declined') { 10 } else { 11 })
}
if ($Mcp) {
  $me = New-Object Security.Principal.WindowsPrincipal ([Security.Principal.WindowsIdentity]::GetCurrent())
  if (-not $me.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { 'the screen server has more rights than this job, so it could not be stopped: run -Mcp from an elevated job (desk.ps1 -Screen without -AsUser)'; exit 12 }
  if ($s -and $s.state -in 'live', 'asking' -and -not $s.mcp) { 'the takeover that is on does not cover the screen server: end it, then ask with -Mcp'; exit 12 }
}
if (-not $s -or $s.state -notin 'live', 'asking') {
  if (-not $NoAnswer -and (Test-Path "$PSScriptRoot\settings.json")) { $NoAnswer = ([IO.File]::ReadAllText("$PSScriptRoot\settings.json") | ConvertFrom-Json).noAnswer }
  $id = [guid]::NewGuid().ToString('N').Substring(0, 8)
  [IO.File]::WriteAllText("$dir\ask-$id.json", (@{ what = $What; app = $App; minutes = $Minutes; mcp = [bool]$Mcp; seconds = $Seconds; noAnswer = $NoAnswer } | ConvertTo-Json), $utf8)
  Start-Process "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe" -WindowStyle Hidden -ArgumentList "-NoProfile -Sta -ExecutionPolicy Bypass -File `"$PSScriptRoot\takeover.ps1`" -Run $id"
} else { $id = $s.id }
$stop = (Get-Date).AddSeconds(60)
do { Start-Sleep -Milliseconds 120; $s = Get-State } until (($s -and $s.id -eq $id -and $s.state -ne 'asking') -or (Get-Date) -gt $stop)
if (-not $s -or $s.id -ne $id) { 'could not ask: the card did not open'; exit 12 }
"$($s.state): $($s.why)"
if ($s.state -eq 'live') {
  if ($Mcp -and -not (Get-NetTCPConnection -LocalPort 8731 -State Listen -ErrorAction SilentlyContinue)) {
    Stop-ScheduledTask 'nj-employee screen'; Start-ScheduledTask 'nj-employee screen'
    for ($i = 0; $i -lt 40 -and -not (Get-NetTCPConnection -LocalPort 8731 -State Listen -ErrorAction SilentlyContinue); $i++) { Start-Sleep -Milliseconds 500 }
    if ($i -ge 40) { 'the screen server did not start'; exit 13 }
  }
  exit 0
}
exit $(switch ($s.state) { 'declined' { 10 } 'disconnected' { 11 } default { 12 } })
