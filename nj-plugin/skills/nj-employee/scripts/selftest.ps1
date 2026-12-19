# Proves the whole chain against the real PC: & selftest.ps1      prints PASS/FAIL per check, exit 1 on any FAIL.
$cfg = Get-Content "$HOME\.claude\nj-employee.json" -Raw | ConvertFrom-Json
$desk = "$PSScriptRoot\desk.ps1"
$t = Join-Path ([IO.Path]::GetTempPath()) "nj-employee-selftest-$PID.ps1"
$script:bad = 0
function Check($name, $ok, $seen) { if ($ok) { "PASS $name" } else { $script:bad++; "FAIL $name :: $seen" } }
function Run($code, [hashtable]$more = @{}) {
  [IO.File]::WriteAllText($t, $code)
  $o = @(& $desk $t @more) -join "`n"
  [pscustomobject]@{ Out = $o; Code = $LASTEXITCODE }
}
try {
  $r = Run 'Write-Output "مرحبا $env:COMPUTERNAME"; exit 7'
  Check 'SSH job: Arabic comes back whole' ($r.Out -like 'مرحبا ?*') $r.Out
  Check 'SSH job: exit code is the job''s own' ($r.Code -eq 7) $r.Code
  $r = Run '"$name|$([Diagnostics.Process]::GetCurrentProcess().SessionId)"; exit 3' @{ Screen = $true; AsUser = $true; Vars = @{ name = "it's" } }
  Check 'screen job: runs in the logged-in session, values arrive' ($r.Out -match "^it's\|[1-9]") $r.Out
  Check 'screen job: exit code is the job''s own' ($r.Code -eq 3) $r.Code
  $r = Run '$p=Start-Process charmap.exe -PassThru; $e=(Get-Date).AddSeconds(15); do{ Start-Sleep -Milliseconds 200; $h=[Hand]::Real($p.Id) } until($h -ne [IntPtr]::Zero -or (Get-Date) -gt $e); $f="$root\.agent\out\selftest-window.png"; New-Item -ItemType Directory -Force (Split-Path $f) | Out-Null; [Hand]::Picture($h,$f); $b=New-Object Drawing.Bitmap $f; $c=@{}; foreach($x in 1..20){ foreach($y in 1..20){ $c[$b.GetPixel([int]($b.Width*$x/21),[int]($b.Height*$y/21)).ToArgb()]=1 } }; $b.Dispose(); [Hand]::Close($h); "colours $($c.Count -gt 3) closed $($p.WaitForExit(6000))"; exit 0' @{ Screen = $true; AsUser = $true; With = 'hand.ps1' }
  Check 'a covered window is photographed without focus, then closes politely' ($r.Out -match 'colours True closed True') $r.Out
  $r = Run '$t=(Start-Process charmap.exe -PassThru); $e=(Get-Date).AddSeconds(15); do{ Start-Sleep -Milliseconds 200; $h=[Hand]::Real($t.Id) } until($h -ne [IntPtr]::Zero -or (Get-Date) -gt $e); $end=([Hand]::Windows() -match "^$h ")[0] -replace "^.*\] ",""; $mine=Open-OwnWindow charmap.exe $null $end; [Hand]::Place($mine,120,90,500,520); $at=([Hand]::Windows() -match "^$mine ")[0]; $no=try{ $null=Open-OwnWindow cmd.exe "/c exit" $end 2; "took one" }catch{ "refused" }; $h,$mine | ForEach-Object { [Hand]::Close($_) }; "new $($mine -ne $h) placed $($at -match "\[120,90,") $no"; exit 0' @{ Screen = $true; AsUser = $true; With = 'hand.ps1' }
  Check 'only a window this job opened is returned; otherwise it refuses' ($r.Out -match 'new True placed True refused') $r.Out
  $r = python "$PSScriptRoot\craft.py" --selftest 2>&1
  Check 'Craft app client' ("$r" -like '*PASS') "$r"
  $r = Run '$null=(New-Object -ComObject WScript.Shell).Popup("really quit?",3,"nj-employee popup test",4); "answered"; exit 0' @{ Screen = $true; AsUser = $true }
  Check 'a popup is reported while it waits, with its text' ($r.Out -match "(?s)POPUP: 'nj-employee popup test'.*really quit\?.*answered") $r.Out
  $r = Run '$f=@(Get-ChildItem "$root\.agent\jobs" -File | Where-Object { $_.LastWriteTime -gt (Get-Date).AddSeconds(-90) -and $_.BaseName -ne [IO.Path]::GetFileNameWithoutExtension($PSCommandPath) }); "left $($f.Count)"; exit 0'
  Check 'finished jobs leave no files' ($r.Out -eq 'left 0') $r.Out
  # The trap this skill exists to avoid: over SSH a "recycled" file is gone for good.
  $sweep = [IO.File]::ReadAllText("$PSScriptRoot\sweep.ps1")
  $r = Run $sweep
  Check 'sweep refuses over SSH (no Recycle Bin there)' ($r.Code -eq 1 -and $r.Out -like 'REFUSED*') $r.Out
  $null = Run 'New-Item -ItemType Directory -Force "$root\.agent\out" | Out-Null; Set-Content "$root\.agent\out\selftest-probe.txt" x; exit 0'
  $r = Run ($sweep.Substring(0, $sweep.LastIndexOf('exit 0')) + '$in=[bool]((New-Object -ComObject Shell.Application).NameSpace(10).Items() | Where-Object { $_.Name -like "selftest-probe*" }); "gone $(-not (Test-Path "$root\.agent\out\selftest-probe.txt")) bin $in"; exit 0') @{ Screen = $true; AsUser = $true; Vars = @{ OlderThanHours = 0 } }
  Check 'sweep recycles in the screen session, restorable' ($r.Out -like '*gone True bin True*') $r.Out
  $r = Run '"$(@(Get-ChildItem "$env:SystemDrive\Users\*\.claude\.credentials.json" -Force -ErrorAction SilentlyContinue).Count) $(@(Get-Process claude -ErrorAction SilentlyContinue).Count)"; exit 0'
  Check 'no Claude running on the PC' ($r.Out -match '^\d+ 0$') $r.Out
  if ($r.Out -notlike '0 *') { 'NOTE a Claude sign-in file exists on the PC; tell the owner, never read or copy it' }
  $web = { param($h) try { (Invoke-WebRequest 'http://127.0.0.1:8731/mcp' -Method Post -Body '{}' -ContentType 'application/json' -Headers $h -SkipHttpErrorCheck -TimeoutSec 15).StatusCode } catch { 'no answer' } }
  $c = & $web @{ Accept = 'application/json, text/event-stream' }
  Check 'screen control refuses without the key' ($c -eq 401) $c
} finally { if (Test-Path $t) { [IO.File]::Delete($t) } }
if ($script:bad) { "FAIL: $script:bad check(s)"; exit 1 } else { 'PASS: all checks'; exit 0 }
