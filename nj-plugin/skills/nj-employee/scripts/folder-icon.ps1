# Give a folder on the PC its own icon. Run it NOT elevated, or Explorer ignores the refresh:
#   & desk.ps1 folder-icon.ps1 -Screen -AsUser -Vars @{ folder='<folder>'; icon='<file.ico or program.exe>' }
# Then look at it in a screenshot: Windows can report the new icon while Explorer still shows the old one.
$ErrorActionPreference = 'Stop'
if (-not (Test-Path -LiteralPath $icon)) { "no icon at $icon"; exit 1 }
$ini = "$folder\desktop.ini"
if (Test-Path -LiteralPath $ini) {
  $had = Get-Content -LiteralPath $ini -Force -Raw
  if ($had -match 'IconResource' -and $had -notlike "*$icon*" -and -not $replace) { "kept: $folder already has its own icon"; exit 0 }
  (Get-Item -LiteralPath $ini -Force).Attributes = 'Normal'
}
[IO.File]::WriteAllText($ini, "[.ShellClassInfo]`r`nIconResource=$icon,0`r`n", [Text.Encoding]::Unicode)
(Get-Item -LiteralPath $ini -Force).Attributes = 'Hidden,System'
$d = Get-Item -LiteralPath $folder
$d.Attributes = $d.Attributes -bor [IO.FileAttributes]::ReadOnly
Add-Type 'using System; using System.Runtime.InteropServices; public class ShellNote { [DllImport("shell32.dll",CharSet=CharSet.Unicode)] public static extern void SHChangeNotify(int e,uint f,string a,IntPtr b); }'
# Explorer keeps the cached picture until the folder's own time changes.
$d.LastWriteTime = Get-Date
[ShellNote]::SHChangeNotify(0x1000, 0x1005, (Split-Path $folder), [IntPtr]::Zero)
[ShellNote]::SHChangeNotify(0x2000, 0x1005, $folder, [IntPtr]::Zero)
"icon set: $folder"
exit 0
