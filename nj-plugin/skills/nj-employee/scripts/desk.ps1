# Run a local .ps1 on the remote PC and print its output. The exit code is the script's own.
#   & desk.ps1 job.ps1                      over SSH: files, builds, installs (no desktop, no Recycle Bin)
#   & desk.ps1 job.ps1 -Screen              in the logged-in session, elevated: windows, mouse, screenshots, deletes
#   & desk.ps1 job.ps1 -Screen -AsUser      same, not elevated: browsers, and anything Explorer must notice
#   & desk.ps1 job.ps1 -With hand.ps1       put a library in front of the job
#   & desk.ps1 job.ps1 -Vars @{name='x'}    set $name inside the job
#   & desk.ps1 job.ps1 -Get <remote> -To <local>   then copy one result back
# With -Screen, a line "POPUP: ..." or "NEW WINDOW: ..." is printed the moment a window appears. Act on it first.
# The job, its log and its exit code are deleted from the remote PC when it ends.
# Settings: ~/.claude/nj-employee.json  {"host":"<ssh alias>","root":"<work folder on the remote PC>"}
param([Parameter(Mandatory)][string]$Script, [switch]$Screen, [switch]$AsUser, [int]$TimeoutSec = 100,
      [string[]]$With, [hashtable]$Vars = @{}, [string]$Get, [string]$To)
$ErrorActionPreference = 'Stop'
$cfg  = Get-Content "$HOME\.claude\nj-employee.json" -Raw | ConvertFrom-Json
$pc   = $cfg.host
$dir  = "$($cfg.root)\.agent\jobs"
$id   = [guid]::NewGuid().ToString('N').Substring(0, 8)
$job  = "$dir\$id.ps1"
$q    = { param($v) "'" + "$v".Replace("'", "''") + "'" }
$text = "`$ProgressPreference='SilentlyContinue'; [Console]::OutputEncoding=[Text.Encoding]::UTF8; `$root=$(& $q $cfg.root)`r`n"
foreach ($k in $Vars.Keys) { $text += "`$$k=$(& $q $Vars[$k])`r`n" }
if ($Screen) { $text += "`$popFile='$dir\$id.pop'`r`n" + [IO.File]::ReadAllText("$PSScriptRoot\popwatch.ps1") + "`r`n" }
foreach ($w in $With) { $text += [IO.File]::ReadAllText($(if (Test-Path $w) { (Resolve-Path $w).Path } else { "$PSScriptRoot\$w" })) + "`r`n" }
$text += [IO.File]::ReadAllText((Resolve-Path $Script).Path)
# UTF-8 with BOM, or Windows PowerShell 5.1 misreads Arabic.
$tmp = Join-Path ([IO.Path]::GetTempPath()) "$id.ps1"
# A job that may move the mouse travels with the card that asks for it (nj-takeover); it lands in jobs\scripts.
$also = if ($With -contains 'hand.ps1') { "$PSScriptRoot\..\..\nj-takeover\scripts" }
if ($also -and -not (Test-Path "$also\takeover.ps1")) { throw "the nj-takeover skill is missing next to nj-employee: no mouse job without it" }
[IO.File]::WriteAllText($tmp, $text, [Text.UTF8Encoding]::new($true))
[Console]::OutputEncoding = [Text.Encoding]::UTF8
try {
  ssh $pc "if not exist $dir mkdir $dir"
  scp -q -r $tmp @($also | Where-Object { $_ }) "${pc}:/$($dir -replace '\\','/')/"
  if ($LASTEXITCODE -ne 0) { throw "could not copy the job to $pc" }
} finally { [IO.File]::Delete($tmp) }

if ($Screen) {
  # SSH has no desktop, so a one-off scheduled task runs the job in the logged-in session.
  $level = if ($AsUser) { 'Limited' } else { 'Highest' }
  $wrap = @"
[Console]::OutputEncoding=[Text.Encoding]::UTF8
`$ProgressPreference='SilentlyContinue'; `$n='nj-employee-$id'; `$log='$dir\$id.log'; `$rc='$dir\$id.rc'
`$p=New-ScheduledTaskPrincipal -UserId "`$env:COMPUTERNAME\`$env:USERNAME" -LogonType Interactive -RunLevel $level
`$a=New-ScheduledTaskAction -Execute 'conhost.exe' -Argument ('--headless powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "& ''$job'' *>&1 | Out-File -Encoding utf8 ''' + `$log + '''; Start-Sleep -Milliseconds 900; [IO.File]::WriteAllText(''' + `$rc + ''', [string][int]`$LASTEXITCODE)"')
Register-ScheduledTask -TaskName `$n -Action `$a -Principal `$p -Settings (New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit ([TimeSpan]::Zero)) -Force | Out-Null
try { Start-ScheduledTask -TaskName `$n; `$e=(Get-Date).AddSeconds($TimeoutSec); `$k=0; do{ Start-Sleep -Milliseconds 200; `$end=(Test-Path `$rc) -or (Get-Date) -ge `$e; if(Test-Path '$dir\$id.pop'){ `$v=@(Get-Content '$dir\$id.pop' -Encoding UTF8); while(`$k -lt `$v.Count){ `$v[`$k]; `$k++ } } } until(`$end) } finally { Unregister-ScheduledTask -TaskName `$n -Confirm:`$false }
if(Test-Path `$log){ Get-Content `$log -Encoding UTF8 }
if(-not (Test-Path `$rc)){ 'TIMEOUT: the job is still running in the screen session; its files stay until the next sweep'; exit 124 }
`$c=[int](Get-Content `$rc); foreach(`$f in '$job',`$log,`$rc,'$dir\$id.pop'){ [IO.File]::Delete(`$f) }; exit `$c
"@
  ssh $pc "powershell -NoProfile -EncodedCommand $([Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($wrap)))" 2>$null
} else {
  ssh $pc "powershell -NoProfile -ExecutionPolicy Bypass -Command `"& '$job'; `$c=`$LASTEXITCODE; [IO.File]::Delete('$job'); exit `$c`"" 2>&1 | ForEach-Object { "$_" }
}
$code = $LASTEXITCODE
if ($Get) { scp -q "${pc}:/$($Get -replace '\\','/')" $To; if ($LASTEXITCODE -ne 0) { throw "could not fetch $Get" } }
exit $code
