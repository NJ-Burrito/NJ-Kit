# Once, on the laptop, after SSH works: mouse, keyboard and screenshots on the PC as the MCP server "desk".
#   & screen-setup.ps1 -Project <folder that gets the .mcp.json>
# The server listens on the PC's own localhost, needs a key, and is reached through an SSH tunnel: no port is opened.
# Its shell, registry and file tools stay off, so commands keep going through the laptop's guard hooks.
param([Parameter(Mandatory)][string]$Project, [int]$Port = 8731)
$ErrorActionPreference = 'Stop'
$cfg = Get-Content "$HOME\.claude\nj-employee.json" -Raw | ConvertFrom-Json
$pc  = $cfg.host
$far = "$($cfg.root)\.agent\screen"
$key = "$HOME\.claude\secrets\nj-employee-screen.key"
if (-not (Test-Path $key)) {
  New-Item -ItemType Directory -Force (Split-Path $key) | Out-Null
  [IO.File]::WriteAllText($key, [Convert]::ToHexString([Security.Cryptography.RandomNumberGenerator]::GetBytes(32)).ToLower())
}
[Environment]::SetEnvironmentVariable('NJ_EMPLOYEE_SCREEN_KEY', [IO.File]::ReadAllText($key), 'User')
ssh $pc "if not exist $far mkdir $far"
scp -q $key "${pc}:/$($far -replace '\\','/')/key.txt"
if ($LASTEXITCODE) { throw 'could not copy the key' }

# 1. the server, as a task in the logged-in session of the PC
& "$PSScriptRoot\desk.ps1" "$PSScriptRoot\screen-server.ps1" -Vars @{ d = $far; x = $cfg.windowsMcp; port = $Port }
if ($LASTEXITCODE) { throw 'the screen server did not start' }

# 2. the tunnel, as a task on the laptop: it comes back within 5 minutes if it drops
$a = New-ScheduledTaskAction -Execute 'conhost.exe' -Argument "--headless $env:SystemRoot\System32\OpenSSH\ssh.exe -N -L 127.0.0.1:${Port}:127.0.0.1:$Port -o ExitOnForwardFailure=yes -o ServerAliveInterval=15 -o ServerAliveCountMax=3 $pc"
$s = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew
$t = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
Register-ScheduledTask -TaskName 'nj-employee tunnel' -Action $a -Settings $s -Trigger $t -Force -ErrorAction Stop | Out-Null
if (-not (Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue)) { Start-ScheduledTask -TaskName 'nj-employee tunnel' }
for ($i = 0; $i -lt 20 -and -not (Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue); $i++) { Start-Sleep 1 }

# 3. Claude Code's side; the key itself stays out of the file
$m = "$Project\.mcp.json"
$j = if (Test-Path $m) { Get-Content $m -Raw | ConvertFrom-Json -AsHashtable } else { @{ mcpServers = @{} } }
$j.mcpServers['desk'] = [ordered]@{ type = 'http'; url = "http://127.0.0.1:$Port/mcp"; headers = @{ Authorization = 'Bearer ${NJ_EMPLOYEE_SCREEN_KEY}' } }
$j | ConvertTo-Json -Depth 8 | Set-Content $m -Encoding utf8NoBOM
"tunnel up: $([bool](Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue)) | wrote $m | restart VS Code and approve the 'desk' server"
