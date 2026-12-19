# End of every task: recycle what it left, on both machines.
#   & clean.ps1                      the remote PC, everything the finished jobs left
#   & clean.ps1 -OlderThanHours 3   while other agents still work there: their fresh files stay
#   & clean.ps1 -Local <folder>      also recycle a scratch folder on this laptop
#   & clean.ps1 -Install             once: the remote PC also sweeps itself every day, in case a task was cut short
param([string[]]$Local, [switch]$Install, [double]$OlderThanHours = 0)
$ErrorActionPreference = 'Stop'
if ($Install) {
  $root = (Get-Content "$HOME\.claude\nj-employee.json" -Raw | ConvertFrom-Json).root
  $t = Join-Path ([IO.Path]::GetTempPath()) 'nj-employee-install.ps1'
  [IO.File]::WriteAllText($t, "[IO.File]::WriteAllText(`"`$root\.agent\sweep.ps1`", [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('$([Convert]::ToBase64String([IO.File]::ReadAllBytes("$PSScriptRoot\sweep.ps1")))')))`r`n" + @"
`$me="`$env:COMPUTERNAME\`$env:USERNAME"
Register-ScheduledTask -TaskName 'nj-employee daily sweep' -Force -Principal (New-ScheduledTaskPrincipal -UserId `$me -LogonType Interactive -RunLevel Limited) -Trigger (New-ScheduledTaskTrigger -Daily -At 13:00) -Settings (New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries) -Action (New-ScheduledTaskAction -Execute 'conhost.exe' -Argument "--headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File `$root\.agent\sweep.ps1") -ErrorAction Stop | Out-Null
"daily sweep installed: `$((Get-ScheduledTask -TaskName 'nj-employee daily sweep').State)"; exit 0
"@)
  try { & "$PSScriptRoot\desk.ps1" $t } finally { [IO.File]::Delete($t) }
}
'remote PC: ' + ((& "$PSScriptRoot\desk.ps1" "$PSScriptRoot\sweep.ps1" -Screen -AsUser -Vars @{ OlderThanHours = $OlderThanHours }) -join ' ')
$code = $LASTEXITCODE
if ($Local) {
  $env:PYTHONUTF8 = '1'
  python "$HOME\.claude\skills\nj-safe-delete\scripts\trash.py" @Local
  if ($LASTEXITCODE -ne 0) { $code = 1 }
}
exit $code
