# Copy one large file or folder from the remote PC to the laptop through a temporary Cloudflare tunnel.
#   & fastget.ps1 '<file or folder on the PC>' '<folder on the laptop>'     needs cloudflared.exe on the PC (setting: cloudflared)
# Worth it when the two machines only reach each other through a relay; for small files scp is quicker to start.
# Only an encrypted copy is ever on the public address. The key travels over SSH and dies with the copy.
param([Parameter(Mandatory)][string]$From, [Parameter(Mandatory)][string]$To, [int]$MaxMinutes = 30)
$ErrorActionPreference = 'Stop'
$ssl = 'C:\Program Files\Git\usr\bin\openssl.exe'
$cfg = Get-Content "$HOME\.claude\nj-employee.json" -Raw | ConvertFrom-Json
$pc  = $cfg.host
$id  = [guid]::NewGuid().ToString('N')
$far = "$($cfg.root)\.agent\fastget\$id"
$job = Join-Path ([IO.Path]::GetTempPath()) "fastget-$id.ps1"
$tmp = Join-Path ([IO.Path]::GetTempPath()) "fastget-$id"
New-Item -ItemType Directory -Force $tmp, $To | Out-Null

@'
$ErrorActionPreference='Stop'; $from='__FROM__'; $d='__FAR__'; $pub="$d\public"; $web=$null; $cf=$null
try {
  if (-not (Test-Path -LiteralPath $from)) { throw "not found: $from" }
  New-Item -ItemType Directory -Force $pub | Out-Null; [IO.File]::WriteAllText("$pub\index.html",'')
  $r=New-Object byte[] 32; [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($r); $key=[BitConverter]::ToString($r).Replace('-','').ToLower(); [IO.File]::WriteAllText("$d\key",$key)
  # .NET zip, not tar: Windows' tar cannot take an Arabic name. Stored, not compressed.
  Add-Type -AssemblyName System.IO.Compression,System.IO.Compression.FileSystem; $no=[IO.Compression.CompressionLevel]::NoCompression; $utf=[Text.Encoding]::UTF8
  if (Test-Path -LiteralPath $from -PathType Container) { [IO.Compression.ZipFile]::CreateFromDirectory($from,"$d\plain.zip",$no,$true,$utf) }
  else { $z=[IO.Compression.ZipFile]::Open("$d\plain.zip",'Create',$utf); try { [void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($z,$from,(Split-Path $from -Leaf),$no) } finally { $z.Dispose() } }
  & 'C:\Program Files\Git\usr\bin\openssl.exe' enc -aes-256-cbc -pbkdf2 -salt -in "$d\plain.zip" -out "$pub\data.bin" -pass "file:$d\key"; if($LASTEXITCODE){ throw 'encryption failed' }
  $hash=(Get-FileHash "$d\plain.zip" -Algorithm SHA256).Hash
  $l=New-Object Net.Sockets.TcpListener ([Net.IPAddress]::Loopback),0; $l.Start(); $port=$l.LocalEndpoint.Port; $l.Stop()
  $web=Start-Process python -ArgumentList "-m http.server $port --bind 127.0.0.1 --directory $pub" -PassThru -WindowStyle Hidden -RedirectStandardError "$d\web.log"
  $cf=Start-Process '__CF__' -ArgumentList "tunnel --no-autoupdate --url http://127.0.0.1:$port" -PassThru -WindowStyle Hidden -RedirectStandardError "$d\cf.log"
  $e=(Get-Date).AddSeconds(45); do { Start-Sleep -Milliseconds 300; $t="$(Get-Content "$d\cf.log" -Raw -ErrorAction SilentlyContinue)"; $u=[regex]::Match($t,'https://[a-z0-9-]+\.trycloudflare\.com').Value } until (($u -and $t -match 'Registered tunnel connection') -or $cf.HasExited -or (Get-Date) -gt $e)
  if (-not $u -or $t -notmatch 'Registered tunnel connection') { throw 'the tunnel did not open' }
  # Ask Cloudflare's own name servers until the address exists: a laptop that asks too early gets "not found" cached.
  $h=([uri]$u).Host; $ns=@(Resolve-DnsName trycloudflare.com -Type NS | Where-Object NameHost | ForEach-Object NameHost)[0]; $e=(Get-Date).AddSeconds(60)
  do { $seen=Resolve-DnsName $h -Type A -Server $ns -DnsOnly -ErrorAction SilentlyContinue; if (-not $seen) { Start-Sleep -Milliseconds 500 } } until ($seen -or (Get-Date) -gt $e)
  if (-not $seen) { throw 'the tunnel address never appeared' }
  [IO.File]::WriteAllText("$d\ready.tmp","OK|$u|$hash|$key|$((Get-Item "$pub\data.bin").Length)"); [IO.File]::Move("$d\ready.tmp","$d\ready")
  $e=(Get-Date).AddMinutes(__MAX__); while (-not (Test-Path "$d\done") -and (Get-Date) -lt $e) { Start-Sleep -Milliseconds 300 }
} catch { New-Item -ItemType Directory -Force $d | Out-Null; [IO.File]::WriteAllText("$d\ready","FAIL|$($_.Exception.Message)") }
finally {
  foreach ($p in $cf,$web) { if ($p -and -not $p.HasExited) { Stop-Process -Id $p.Id -Force; $p.WaitForExit() } }
  # This run's own temporary copies, never the original.
  foreach ($f in "$d\key","$d\plain.zip","$pub\data.bin") { if (Test-Path $f) { [IO.File]::Delete($f) } }
  if ((Test-Path "$d\done") -and (Test-Path "$d\ready")) { [IO.File]::Delete("$d\ready") }  # it holds the key
}
exit 0
'@.Replace('__FROM__', $From.Replace("'", "''")).Replace('__FAR__', $far).Replace('__CF__', $cfg.cloudflared).Replace('__MAX__', "$MaxMinutes") | Set-Content $job -Encoding utf8

$run = Start-Job { param($tool, $job) pwsh -NoProfile -File $tool $job 2>&1 } -ArgumentList "$PSScriptRoot\desk.ps1", $job
try {
  do { $r = (ssh $pc "type $far\ready 2>nul") -join '' } until ($r -or $run.State -ne 'Running')
  if (-not $r) { throw "the PC stopped early: $(Receive-Job $run)" }
  $ok, $url, $hash, $key, $size = $r -split '\|'
  if ($ok -ne 'OK') { throw "the PC: $url" }
  [IO.File]::WriteAllText("$tmp\key", $key)
  # A new address needs a moment to resolve everywhere; curl retries until it does.
  $speed = curl.exe -fsS --retry 20 --retry-delay 1 --retry-all-errors -o "$tmp\data.bin" -w '%{speed_download}' "$url/data.bin"
  if ($LASTEXITCODE -or (Get-Item "$tmp\data.bin").Length -ne [long]$size) { throw 'download failed or incomplete' }
  ssh $pc "echo 1 > $far\done"
  & $ssl enc -d -aes-256-cbc -pbkdf2 -in "$tmp\data.bin" -out "$tmp\plain.zip" -pass "file:$tmp\key"
  if ($LASTEXITCODE -or (Get-FileHash "$tmp\plain.zip" -Algorithm SHA256).Hash -ne $hash) { throw 'the copy does not match the original; nothing was written' }
  [IO.Compression.ZipFile]::ExtractToDirectory("$tmp\plain.zip", (Resolve-Path $To).Path, $true)
  'copied and verified: {0} ({1:N1} MB at {2:N2} MB/s)' -f (Join-Path $To (Split-Path $From -Leaf)), ([long]$size / 1MB), ([double]$speed / 1MB)
} finally {
  ssh $pc "if exist $far echo 1 > $far\done"
  $null = Wait-Job $run -Timeout 30; Remove-Job $run -Force
  foreach ($f in "$tmp\key", "$tmp\data.bin", "$tmp\plain.zip", $job) { if (Test-Path $f) { [IO.File]::Delete($f) } }
  [IO.Directory]::Delete($tmp)
}
