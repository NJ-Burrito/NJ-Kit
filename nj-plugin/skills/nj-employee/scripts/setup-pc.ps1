# Run ONCE on the PC that will do the work, in PowerShell "Run as administrator":
#   powershell -ep bypass -f setup-pc.ps1 -LaptopIP <laptop's Tailscale address> -PublicKey "<laptop's .pub line>" -Gpu "<text in the PC's GPU name>"
# Opens SSH to the laptop only, over Tailscale only, by key only. The key is the public half, not a secret.
# Undo: Stop-Service sshd; Set-Service sshd -StartupType Disabled; Remove-NetFirewallRule -Name Laptop-SSH
param([Parameter(Mandatory)][string]$LaptopIP, [Parameter(Mandatory)][string]$PublicKey, [Parameter(Mandatory)][string]$Gpu)
$ErrorActionPreference = 'Stop'
if ($LaptopIP -notmatch '^100\.\d+\.\d+\.\d+$' -or $PublicKey -notmatch '^ssh-ed25519 \S+') { Write-Host 'STOP: the laptop address or the key looks wrong. Nothing was changed.'; exit 1 }

# Refuse on the wrong machine, before changing anything.
$found = (Get-CimInstance Win32_VideoController).Name -join ', '
if ($found -notlike "*$Gpu*") { Write-Host "STOP: this is not the right PC (GPU: $found). Nothing was changed."; exit 1 }
$me = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
if (-not $me.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { Write-Host 'STOP: open PowerShell as administrator. Nothing was changed.'; exit 1 }
$ts = "$env:ProgramFiles\Tailscale\tailscale.exe"
if (-not (Test-Path $ts)) { Write-Host 'STOP: install Tailscale and sign in first: winget install Tailscale.Tailscale'; exit 1 }

Write-Host '1/5 OpenSSH Server'
# From winget, not Add-WindowsCapability: Windows Update often has no source for it.
if (-not (Get-Service sshd -ErrorAction SilentlyContinue)) {
  winget install --id Microsoft.OpenSSH.Preview -e --source winget --silent --accept-package-agreements --accept-source-agreements
  if (-not (Get-Service sshd -ErrorAction SilentlyContinue)) { Write-Host "STOP: OpenSSH did not install (winget exit $LASTEXITCODE)."; exit 1 }
}
# Close every default "anyone on the network" SSH rule; step 4 adds the laptop-only one.
Get-NetFirewallRule -Direction Inbound | Where-Object { $_.DisplayName -like '*OpenSSH*' -or $_.Name -like '*OpenSSH*' } | Disable-NetFirewallRule
Start-Service sshd          # first start writes sshd_config and the host keys
Set-Service sshd -StartupType Automatic

Write-Host '2/5 Laptop key (other keys are kept)'
$ssh  = "$env:ProgramData\ssh"
$auth = "$ssh\administrators_authorized_keys"
if (-not ((Test-Path $auth) -and (Select-String -Path $auth -SimpleMatch $PublicKey -Quiet))) { Add-Content -Path $auth -Value "`r`n$PublicKey" -Encoding Ascii }
icacls $auth /inheritance:r /grant '*S-1-5-32-544:F' /grant '*S-1-5-18:F' | Out-Null
if ($LASTEXITCODE -ne 0) { throw 'could not set permissions on the key file' }

Write-Host '3/5 Key-only sign-in'
$conf = "$ssh\sshd_config"
if (-not (Select-String -Path $conf -SimpleMatch '# laptop-control' -Quiet)) {
  Copy-Item $conf "$conf.before-laptop"
  # sshd uses the first value it reads, so these go on top.
  $new = @('# laptop-control', 'PasswordAuthentication no', 'KbdInteractiveAuthentication no') + (Get-Content $conf)
  Set-Content -Path $conf -Value $new -Encoding Ascii
}
$sshd = (Get-CimInstance Win32_Service -Filter "Name='sshd'").PathName.Trim('"')
& $sshd -t
if ($LASTEXITCODE -ne 0) { Copy-Item "$conf.before-laptop" $conf -Force; Stop-Service sshd; throw 'sshd_config was invalid: restored the old one and stopped SSH' }
Restart-Service sshd

Write-Host '4/5 Firewall: the laptop only'
Get-NetFirewallRule -Name 'Laptop-SSH' -ErrorAction SilentlyContinue | Remove-NetFirewallRule
New-NetFirewallRule -Name 'Laptop-SSH' -DisplayName 'SSH from the laptop (Tailscale)' -Direction Inbound -Protocol TCP -LocalPort 22 -RemoteAddress $LaptopIP -Action Allow | Out-Null

Write-Host '5/5 Stay reachable: no sleep on mains power, Tailscale runs without a sign-in'
powercfg /change standby-timeout-ac 0
powercfg /change hibernate-timeout-ac 0
& $ts set --unattended
if ($LASTEXITCODE -ne 0) { Write-Host 'WARNING: could not set Tailscale to run unattended.' }

# Report only, never delete: no Claude sign-in may exist on this machine.
$claude = @(Get-ChildItem "$env:SystemDrive\Users\*\.claude\.credentials.json" -Force -ErrorAction SilentlyContinue)
Write-Host ''
Write-Host '===== SEND THESE LINES BACK ====='
Write-Host "computer : $env:COMPUTERNAME"
Write-Host "user     : $env:USERNAME"
Write-Host "tailnet  : $(& $ts ip -4)"
Write-Host "gpu      : $found"
Write-Host "host key : $(& ssh-keygen -lf "$ssh\ssh_host_ed25519_key.pub")"
Write-Host "claude sign-in found here: $(if ($claude) { $claude.FullName -join ', ' } else { 'none' })"