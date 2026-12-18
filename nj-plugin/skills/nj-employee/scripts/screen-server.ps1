# Runs on the PC, sent by screen-setup.ps1, which sets $d (folder), $x (windows-mcp.exe) and $port.
$ErrorActionPreference = 'Stop'
if (-not (Test-Path $x)) { "windows-mcp is not at $x. Install it with: uv tool install windows-mcp --python 3.14"; exit 1 }
$n = 'nj-employee screen'; $me = "$env:COMPUTERNAME\$env:USERNAME"
icacls $d /inheritance:r /grant "${me}:(OI)(CI)F" '*S-1-5-18:(OI)(CI)F' '*S-1-5-32-544:(OI)(CI)F' | Out-Null
icacls "$d\key.txt" /reset | Out-Null
if ($LASTEXITCODE) { 'could not lock the key folder'; exit 1 }
@"
`$env:WINDOWS_MCP_AUTH_KEY = [IO.File]::ReadAllText('$d\key.txt').Trim()
`$env:ANONYMIZED_TELEMETRY = 'false'; `$env:PYTHONUTF8 = '1'
& '$x' serve --transport streamable-http --host 127.0.0.1 --port $port --stateless-http --control --control-policy balanced --control-idle-timeout 5 --tools 'Snapshot,Screenshot,Click,Type,Scroll,Move,Shortcut,Wait,WaitFor,App,ControlStatus,DisplayInventory,MultiSelect,MultiEdit' *> '$d\server.log'
"@ | Set-Content "$d\start.ps1" -Encoding utf8
$a = New-ScheduledTaskAction -Execute 'conhost.exe' -Argument "--headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File $d\start.ps1"
$s = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit ([TimeSpan]::Zero) -RestartCount 10 -RestartInterval (New-TimeSpan -Minutes 1) -MultipleInstances IgnoreNew
$p = New-ScheduledTaskPrincipal -UserId $me -LogonType Interactive -RunLevel Highest
Register-ScheduledTask -TaskName $n -Action $a -Trigger (New-ScheduledTaskTrigger -AtLogOn -User $me) -Settings $s -Principal $p -Force | Out-Null
Start-ScheduledTask -TaskName $n
for ($i = 0; $i -lt 40 -and -not ($l = Get-NetTCPConnection -LocalPort $port -State Listen -ErrorAction SilentlyContinue); $i++) { Start-Sleep 1 }
"screen server listening on: $($l.LocalAddress -join ',')"
if ($l) { exit 0 } else { exit 1 }
