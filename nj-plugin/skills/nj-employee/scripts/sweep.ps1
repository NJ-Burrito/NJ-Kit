# Runs on the remote PC in the logged-in session (there is no Recycle Bin over SSH).
# Recycles what finished jobs left: old job files, and everything in .agent\out. Never touches projects, backups or tools.
# No param(): desk.ps1 puts its own lines in front and sets $OlderThanHours.
$hours = if ($null -ne $OlderThanHours) { [double]$OlderThanHours } else { 24 }
if (-not $root) { $root = Split-Path $PSScriptRoot }
if ([Diagnostics.Process]::GetCurrentProcess().SessionId -eq 0) { 'REFUSED: no Recycle Bin in this session'; exit 1 }
Add-Type -AssemblyName Microsoft.VisualBasic
$cut = (Get-Date).AddHours(-$hours); $n = 0; $b = 0
# This job and every job still running keep their files.
$busy = @([IO.Path]::GetFileNameWithoutExtension("$PSCommandPath")) + @(Get-ScheduledTask -TaskName 'nj-employee-*' -ErrorAction SilentlyContinue | ForEach-Object { $_.TaskName.Substring(12) })
foreach ($d in "$root\.agent\jobs", "$root\.agent\out", "$root\.agent\fastget") {
  foreach ($i in @(Get-ChildItem -LiteralPath $d -Force -ErrorAction SilentlyContinue | Where-Object { $_.LastWriteTime -le $cut -and $busy -notcontains $_.BaseName })) {
    $s = if ($i.PSIsContainer) { (Get-ChildItem -LiteralPath $i.FullName -Recurse -File -Force | Measure-Object Length -Sum).Sum } else { $i.Length }
    try {
      if ($i.PSIsContainer) { [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory($i.FullName, 'OnlyErrorDialogs', 'SendToRecycleBin') }
      else { [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($i.FullName, 'OnlyErrorDialogs', 'SendToRecycleBin') }
      $n++; $b += $s
    } catch { "kept (in use): $($i.FullName)" }
  }
}
'recycled {0} item(s), {1:N1} MB' -f $n, ($b / 1MB)
exit 0
