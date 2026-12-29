# Waits for something new in ANY Mattermost chat, channel or followed thread without a token or a model: reads the
# unread marks of the sidebar and the "N replies" buttons in the desktop app's own window through accessibility.
# The chat that is open gets no unread mark, so there it compares who wrote last and when, unless the owner is looking at it.
# Read-only: no click, no key, no focus. Never starts the app, never prints or keeps a message's text.
#   mm_watch.ps1 [-Who <name pattern>] [-Minutes 480] [-Every 120] [-Settle 60] [-Fresh]   run it in the background; its exit wakes the session
# What it already reported is kept in %LOCALAPPDATA%\mm_watch.json, so starting it again neither repeats nor misses. -Fresh forgets that.
# Exit 0 = NEW lines, one per chat | 3 = time is up, nothing new | 4 = the window could not be read at all
# shortcut: a channel that is already unread and gets more plain messages keeps the same mark; seeing those needs a token or a bot account
param([string]$Who = '.', [double]$Minutes = 480, [int]$Every = 120, [int]$Settle = 60, [switch]$Fresh, [switch]$SelfTest)

function Test-Mark($n) { $n -match '( unread| \d+ mentions?)$' }
function Get-Head($n, $me) { if ($n -match '^(At .{5,60}?, )([^,]{1,80}?) (wrote|replied)\b' -and $Matches[2] -ne $me) { $Matches[1] + $Matches[2] } }   # when and who, never the text
function Compare-Look($told, $look) {
  # new marks (a higher mention count is a new mark), then more replies in the chat that is open
  $same = $told.title -eq $look.title -and -not $look.front
  @($look.marks | Where-Object { $_ -notin $told.marks }) +
  @(if ($same -and $look.replies -gt $told.replies) { "thread reply in the open chat: $($look.title)" }) +
  @(if ($same -and $look.last -and $look.last -ne $told.last) { "message in the open chat: $($look.title)" })
}

if ($SelfTest) {
  $t = @{ title = 'x'; marks = @('design private channel unread', 'sara 1 mention'); replies = 1 }
  $cases = @(
    @($t, 0), @(@{ title = 'x'; marks = @('sara 2 mentions'); replies = 1 }, 1), @(@{ title = 'x'; marks = @(); replies = 1 }, 0),
    @(@{ title = 'x'; marks = @('omar 1 mention', 'news private channel unread', 'sara 1 mention'); replies = 1 }, 2),
    @(@{ title = 'x'; marks = @(); replies = 2 }, 1), @(@{ title = 'y'; marks = @(); replies = 9; last = 'b' }, 0),
    @(@{ title = 'x'; marks = @(); replies = 1; last = 'At 11:02 sara' }, 1), @(@{ title = 'x'; marks = @(); replies = 1; last = 'At 11:02 sara'; front = $true }, 0))
  foreach ($c in $cases) { $r = @(Compare-Look $t $c[0]); if ($r.Count -ne $c[1]) { "FAIL expected $($c[1]) got $($r -join '; ')"; exit 1 } }
  foreach ($c in @('unreads filter', $false), @('Threads', $false), @('omar', $false), @('Threads 1 mention', $true), @('a private channel unread', $true)) { if ((Test-Mark $c[0]) -ne $c[1]) { "FAIL mark $($c[0])"; exit 1 } }
  $msg = 'At 11:00 AM Tuesday, December 29, Sara Al-Omar replied, yes, he wrote it'
  if ((Get-Head $msg 'omar') -ne 'At 11:00 AM Tuesday, December 29, Sara Al-Omar') { "FAIL head $(Get-Head $msg 'omar')"; exit 1 }
  if ((Get-Head $msg 'sara al-omar') -or (Get-Head 'Thread Sara' 'omar')) { 'FAIL own message or no message'; exit 1 }
  'selftest OK'; exit 0
}

Add-Type -AssemblyName UIAutomationClient, UIAutomationTypes
[Console]::OutputEncoding = [Text.Encoding]::UTF8
Add-Type -Namespace W -Name U -MemberDefinition '[DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();'
$A = [Windows.Automation.AutomationElement]; $CT = [Windows.Automation.ControlType]
function Get-Names($w, $type) { $w.FindAll('Descendants', (New-Object Windows.Automation.PropertyCondition($A::ControlTypeProperty, $type))) | ForEach-Object { $_.Current.Name } }
function Get-Look {
  $ids = @((Get-Process Mattermost -ErrorAction SilentlyContinue).Id)
  $w = $A::RootElement.FindAll('Children', [Windows.Automation.Condition]::TrueCondition) |
    Where-Object { $ids -contains $_.Current.ProcessId -and $_.Current.Name -match 'Mattermost' } | Select-Object -First 1
  if (-not $w) { return $null }
  $links = @(Get-Names $w $CT::Hyperlink)
  if (-not ($links -match '^threads')) { return $null }   # no sidebar: signed out or still loading
  $n = 0; Get-Names $w $CT::Button | ForEach-Object { if ($_ -match '(\d+) repl(y|ies)$') { $n += [int]$Matches[1] } }
  $me = "$($links | Where-Object { $_ -match ' \(you\)$' } | Select-Object -First 1)" -replace ' \(you\)$', ''
  $last = ''; Get-Names $w $CT::Group | ForEach-Object { $h = Get-Head $_ $me; if ($h) { $last = $h } }
  $front = [W.U]::GetForegroundWindow() -eq [IntPtr]$w.Current.NativeWindowHandle
  @{ last = $last; front = $front; title = $w.Current.Name; marks = @($links | Where-Object { (Test-Mark $_) -and $_ -match $Who } | Select-Object -Unique); replies = $n }
}

$file = "$env:LOCALAPPDATA\mm_watch.json"; $told = @{ title = ''; marks = @(); replies = 0 }
if (-not $Fresh -and (Test-Path $file)) { $j = Get-Content -Raw -Encoding UTF8 $file | ConvertFrom-Json; $told = @{ title = $j.title; marks = @($j.marks); replies = $j.replies; last = $j.last } }
function Save($l) { $l | ConvertTo-Json -Compress | Set-Content -Encoding UTF8 $file }

$end = (Get-Date).AddMinutes($Minutes); $seen = 0; $blind = 0
while ($true) {
  $look = try { Get-Look } catch { $null }
  if ($look) {
    $seen++; $new = @(Compare-Look $told $look)
    if ($new) {
      Start-Sleep -Seconds $Settle   # one wake for a burst of messages, not one each
      $late = try { Get-Look } catch { $null }
      if ($late) { $new = @($new + @(Compare-Look $told $late) | Select-Object -Unique); $look = $late }
      Save $look; "NEW at $(Get-Date -Format HH:mm)"; $new | ForEach-Object { "- $_" }; exit 0
    }
    $told = $look; Save $look
  } else { $blind++ }
  if ((Get-Date).AddSeconds($Every) -gt $end) { break }
  Start-Sleep -Seconds $Every
}
"NOTHING NEW: $seen looks, $blind without a readable window (closed to the tray or signed out)"
exit $(if ($seen) { 3 } else { 4 })
