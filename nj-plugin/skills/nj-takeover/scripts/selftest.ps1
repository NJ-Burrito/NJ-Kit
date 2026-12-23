# Proves the guard on this computer in about a minute. It moves the real mouse: it asks with the card first and stops when the owner moves the mouse.
#   powershell -NoProfile -ExecutionPolicy Bypass -File selftest.ps1 [-Pictures <folder>]
# The owner's hand is played by events that carry the mark of a remote view; a hardware mouse cannot be played by software.
param([string]$Pictures, [switch]$Again)
$ErrorActionPreference = 'Stop'
$t = "$PSScriptRoot\takeover.ps1"
# The test moves the real mouse, so it asks like everybody else: the real card, with its full time, before the first move.
$said = & $t -What 'Self test of the takeover: the mouse moves by itself for about a minute, on an empty window' -App 'nj-takeover' -Minutes 2 -Again:$Again
if ($LASTEXITCODE) { "NOT RUN: $said"; exit 1 }
[void](& $t -End -Done 'The self test starts now. Move the mouse to stop it.')
$env:NJ_TAKEOVER_DIR = Join-Path ([IO.Path]::GetTempPath()) "nj-takeover-test-$PID"
New-Item -ItemType Directory -Force $env:NJ_TAKEOVER_DIR | Out-Null
$ps = "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe"
Add-Type -ReferencedAssemblies System.Drawing @"
using System; using System.Drawing; using System.Runtime.InteropServices; using System.Threading;
public static class Play {
 [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern IntPtr FindWindow(string c,string t);
 [DllImport("user32.dll")] static extern void mouse_event(uint f,int x,int y,uint d,UIntPtr e);
 [DllImport("user32.dll")] static extern void keybd_event(byte k,byte s,uint f,UIntPtr e);
 [DllImport("user32.dll")] static extern int GetSystemMetrics(int i);
 [DllImport("user32.dll")] static extern short GetAsyncKeyState(int k);
 public const uint Agent=0x4E4A, Owner=100;
 [StructLayout(LayoutKind.Sequential)] struct LII { public uint s,t; }
 [DllImport("user32.dll")] static extern bool GetLastInputInfo(ref LII i);
 public static int Idle(){ var i=new LII(); i.s=8; GetLastInputInfo(ref i); return unchecked((int)((uint)Environment.TickCount-i.t)); }
 public static bool Pad(){ return FindWindow(null,"nj-takeover test pad")!=IntPtr.Zero; }
 public static bool Live(){ return FindWindow(null,"nj-takeover live")!=IntPtr.Zero; }
 public static bool Drawn(){ return FindWindow(null,"nj-takeover click")!=IntPtr.Zero||FindWindow(null,"nj-takeover card")!=IntPtr.Zero||FindWindow(null,"nj-takeover done")!=IntPtr.Zero; }
 // The owner's real hand moves the pointer away from where the test left it: stop everything.
 [StructLayout(LayoutKind.Sequential)] struct PT { public int X,Y; } [DllImport("user32.dll")] static extern bool GetCursorPos(out PT p); static int lx=-1,ly;
 public static void At(int x,int y,uint who){ PT c; GetCursorPos(out c); if(lx>=0&&Math.Abs(c.X-lx)+Math.Abs(c.Y-ly)>350) throw new Exception("STOPPED: the pointer was moved from "+lx+","+ly+" to "+c.X+","+c.Y+" by another hand"); lx=x; ly=y; mouse_event(0x8001,(int)((x*65536L+32768)/GetSystemMetrics(0)),(int)((y*65536L+32768)/GetSystemMetrics(1)),0,(UIntPtr)who); }
 public static void Path(int x,int y,int dx,int steps,int ms,uint who){ for(int i=0;i<=steps;i++){ At(x+dx*i/steps,y,who); Thread.Sleep(ms); } }
 // Real processor cycles: the usual counter is sampled and misses work shorter than a tick.
 [DllImport("kernel32.dll")] static extern bool QueryProcessCycleTime(IntPtr h,out ulong c);
 public static double Cycles(IntPtr h){ ulong c; if(!QueryProcessCycleTime(h,out c)) throw new Exception("no cycle count"); return c; }
 public static void Circles(int ms){ var w=System.Diagnostics.Stopwatch.StartNew(); while(w.ElapsedMilliseconds<ms){ double a=w.ElapsedMilliseconds/350.0; At(500+(int)(300*Math.Cos(a)),500+(int)(300*Math.Sin(a)),Agent); Thread.Sleep(5); } }
 public static void Button(uint f,uint who){ mouse_event(f,0,0,0,(UIntPtr)who); }
 public static void Key(byte k,bool up,uint who){ keybd_event(k,0,up?2u:0u,(UIntPtr)who); }
 public static bool Down(int k){ return (GetAsyncKeyState(k)&0x8000)!=0; }
 public static int GoneAfter(int max){ var s=System.Diagnostics.Stopwatch.StartNew(); while(Live()&&s.ElapsedMilliseconds<max) Thread.Sleep(1); return Live()?-1:(int)s.ElapsedMilliseconds; }
 // The system arrow as it looks now, as one number: is it the owner's own or the agent's?
 [DllImport("user32.dll")] static extern IntPtr LoadCursor(IntPtr m,int id);
 [DllImport("user32.dll")] static extern bool DrawIconEx(IntPtr dc,int x,int y,IntPtr h,int w,int t,int s,IntPtr b,int f);
 [DllImport("user32.dll")] static extern bool GetCursorInfo(ref CI i);
 [StructLayout(LayoutKind.Sequential)] struct CI { public int s,f; public IntPtr h; public int x,y; }
 public static long Arrow(){ using(var b=new Bitmap(96,96)){ using(var g=Graphics.FromImage(b)){ g.Clear(Color.Gray); IntPtr d=g.GetHdc(); DrawIconEx(d,0,0,LoadCursor(IntPtr.Zero,32512),0,0,0,IntPtr.Zero,3); g.ReleaseHdc(d); } long s=17; for(int y=0;y<96;y++) for(int x=0;x<96;x++) s=unchecked(s*31+b.GetPixel(x,y).ToArgb()); return s; } }
 [DllImport("user32.dll")] static extern bool SystemParametersInfo(uint a,uint b,IntPtr p,uint f);
 public static void Restore(){ SystemParametersInfo(0x57,0,IntPtr.Zero,0); }
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern IntPtr FindWindowEx(IntPtr p,IntPtr a,string c,string t);
 public static int Cards(){ int n=0; foreach(var t in new[]{"nj-takeover card","nj-takeover done"}){ IntPtr h=IntPtr.Zero; while((h=FindWindowEx(IntPtr.Zero,h,null,t))!=IntPtr.Zero) n++; } return n; }
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern IntPtr GetProp(IntPtr h,string n);
 public static bool Hold(){ return GetProp(FindWindow(null,"nj-takeover live"),"nj-hold")!=IntPtr.Zero; }
 public static bool Halo(){ return FindWindow(null,"nj-takeover halo")!=IntPtr.Zero; }
 [DllImport("user32.dll")] static extern bool GetIconInfo(IntPtr h,out II i);
 [StructLayout(LayoutKind.Sequential)] struct II { public bool icon; public int x,y; public IntPtr m,c; }
 public static bool Dark(int x,int y){ using(var b=new Bitmap(1,1)){ using(var g=Graphics.FromImage(b)) g.CopyFromScreen(x,y,0,0,b.Size); return b.GetPixel(0,0).GetBrightness()<.3; } }
 public static void Shot(string f,int x,int y,int w,int h){ using(var b=new Bitmap(w,h)){ using(var g=Graphics.FromImage(b)) { g.CopyFromScreen(x,y,0,0,b.Size); var i=new CI(); i.s=Marshal.SizeOf(i); II k; if(GetCursorInfo(ref i)&&i.f==1&&GetIconInfo(i.h,out k)){ IntPtr d=g.GetHdc(); DrawIconEx(d,i.x-x-k.x,i.y-y-k.y,i.h,0,0,0,IntPtr.Zero,3); g.ReleaseHdc(d); } } b.Save(f); } }
}
"@
[void][Play]::SetProcessDPIAware()
$script:bad = 0; $own = [Play]::Arrow()
function Check($name, $ok, $seen) { if ($ok) { "PASS $name" } else { $script:bad++; "FAIL $name :: $seen" } }
function Ask([string]$more = '', [string]$silence = 'yes') { $o = & $ps -NoProfile -ExecutionPolicy Bypass -Command "& '$t' -What 'Self test: a few clicks on the empty desktop' -App Desktop -Minutes 1 -Seconds 1 -NoAnswer $silence $more; exit `$LASTEXITCODE"; [pscustomobject]@{ Out = "$o"; Code = $LASTEXITCODE } }
function Snap($name, $x, $y, $w, $h) { if ($Pictures) { New-Item -ItemType Directory -Force $Pictures | Out-Null; [Play]::Shot("$Pictures\$name.png", $x, $y, $w, $h) } }
function Quiet { for ($i = 0; $i -lt 90 -and [Play]::Drawn(); $i++) { Start-Sleep -Milliseconds 100 } }
try {
  Add-Type -Path "$PSScriptRoot\takeover.cs" -ReferencedAssemblies PresentationCore, PresentationFramework, WindowsBase, System.Xaml, System.Windows.Forms, System.Drawing, UIAutomationTypes, UIAutomationProvider
  Check 'a hardware event is the owner, an untagged or tagged injected one is not' ([Takeover]::IsOwner($false, 0) -and [Takeover]::IsOwner($true, 100) -and -not [Takeover]::IsOwner($true, 0) -and -not [Takeover]::IsOwner($true, 0x4E4A)) ''
  $m = New-Object Takeover+Motion 1.0; $bump = $false; foreach ($i in 0..9) { $bump = $bump -or $m.Add($i * 40, 30) }
  $m = New-Object Takeover+Motion 1.0; $push = $false; foreach ($i in 0..9) { $push = $push -or $m.Add($i * 30, 40) }
  $m = New-Object Takeover+Motion 1.0; $slow = $false; foreach ($i in 0..39) { $slow = $slow -or $m.Add($i * 70, 26) }
  $m = New-Object Takeover+Motion 1.0; $rest = $false; foreach ($i in 0..60) { $rest = $rest -or $m.Add($i * 1000, 60) }
  Check 'motion: a bump and rare touches pass, a push and a slow move do not' (-not $bump -and $push -and $slow -and -not $rest) "$bump $push $slow $rest"

  # Its own blank window on top: no click or key of the test may reach the owner's programs.
  $pad = Start-Process $ps -PassThru -WindowStyle Hidden -ArgumentList '-NoProfile -Sta -Command "Add-Type -A System.Windows.Forms,System.Drawing; $f=New-Object Windows.Forms.Form; $f.Text=''nj-takeover test pad''; $f.TopMost=$true; $f.WindowState=''Maximized''; $f.BackColor=''White''; $p=New-Object Windows.Forms.Panel; $p.Dock=''Left''; $p.Width=1000; $p.BackColor=''#202428''; $f.Controls.Add($p); [void]$f.ShowDialog()"'
  for ($i = 0; $i -lt 100 -and -not [Play]::Pad(); $i++) { Start-Sleep -Milliseconds 100 }
  if (-not [Play]::Pad()) { throw 'the blank test window did not open' }
  [Play]::At(500, 500, [Play]::Agent); $r = Ask; $a = [Windows.Forms.Screen]::PrimaryScreen.WorkingArea; Start-Sleep -Milliseconds 300; Snap 'live' ($a.Right - 520) ($a.Bottom - 120) 520 120
  Check 'the cursor wears the mark and the frame is up' ([Play]::Arrow() -ne $own -and [Play]::Halo()) 'the arrow did not change'; Snap 'screen' 0 0 ([Windows.Forms.Screen]::PrimaryScreen.Bounds.Width) ([Windows.Forms.Screen]::PrimaryScreen.Bounds.Height)
  Check 'no answer, set to yes: the takeover starts' ($r.Code -eq 0 -and [Play]::Live()) $r.Out
  $h = Get-Process -Id ([IO.File]::ReadAllText("$env:NJ_TAKEOVER_DIR\state.json") | ConvertFrom-Json).pid; $c0 = [Play]::Cycles($h.Handle); [Play]::Circles(3000); $hz = (Get-ItemProperty 'HKLM:\HARDWARE\DESCRIPTION\System\CentralProcessor\0').'~MHz' * 1e6; $cpu = [math]::Round(([Play]::Cycles($h.Handle) - $c0) / $hz / 3 * 100, 1)
  Check "it is light: under 8 % of one core while the mouse moves (now $cpu %)" ($cpu -gt 0 -and $cpu -lt 8) "$cpu %"
  [Play]::Path(500, 400, 500, 25, 8, [Play]::Agent); Start-Sleep -Milliseconds 300
  [Play]::Button(2, [Play]::Agent); [Play]::Button(4, [Play]::Agent)
  Start-Sleep -Milliseconds 90; Snap 'left' 800 240 520 330
  Check 'the agent''s own moves and clicks do not trip the guard' ([Play]::Live()) (& $t -Status)
  Start-Sleep -Milliseconds 700; [Play]::Button(2, [Play]::Agent); [Play]::Button(4, [Play]::Agent); Start-Sleep -Milliseconds 60; [Play]::Button(2, [Play]::Agent); [Play]::Button(4, [Play]::Agent); Start-Sleep -Milliseconds 170; Snap 'double' 800 240 520 330
  Start-Sleep -Milliseconds 700; [Play]::At(60, 700, [Play]::Agent); Start-Sleep -Milliseconds 400; [Play]::At(1000, 400, [Play]::Agent); Start-Sleep -Milliseconds 400; [Play]::Button(8, [Play]::Agent); [Play]::Button(16, [Play]::Agent); Start-Sleep -Milliseconds 150; Snap 'right' 800 240 520 330; [Play]::Key(0x1B, $false, [Play]::Agent); [Play]::Key(0x1B, $true, [Play]::Agent); Start-Sleep -Milliseconds 200; Snap 'typing' 800 240 520 330
  [Play]::Path(1000, 400, 200, 5, 60, [Play]::Owner); $hold1 = [Play]::Hold(); Check 'a small bump by the owner is forgiven' ([Play]::Live()) (& $t -Status)
  [Play]::Key(0xA0, $false, [Play]::Agent); [Play]::Button(2, [Play]::Agent); Start-Sleep -Milliseconds 60; $held = [Play]::Down(0xA0)
  Start-Sleep -Milliseconds 3000; $hold2 = [Play]::Hold()
  [Play]::Path(700, 400, 700, 10, 10, [Play]::Owner); $ms = [Play]::GoneAfter(1000); Start-Sleep -Milliseconds 700
  Check 'the agent waits while the owner moves, and goes on after' ($hold1 -and -not $hold2) "during $hold1 after $hold2"
  Check 'a push by the owner cuts the permission' ($ms -ge 0) 'still live'
  Check 'the owner has the old cursor back, no frame' ([Play]::Arrow() -eq $own -and -not [Play]::Halo()) "arrow back $([Play]::Arrow() -eq $own) frame $([Play]::Halo())"
  Check 'a held key and button are let go' ($held -and -not [Play]::Down(0xA0) -and -not [Play]::Down(1)) "held $held shift $([Play]::Down(0xA0)) left $([Play]::Down(1))"
  Check 'the closing card is above an always-on-top window' ([Play]::Dark($a.Right - 200, $a.Bottom - 60)) 'covered'
  Snap 'over' ($a.Right - 520) ($a.Bottom - 330) 520 330
  $r = Ask; Check 'after that it does not ask again by itself' ($r.Code -eq 11) "$($r.Code) $($r.Out)"
  Quiet

  $r = Ask '-Again'; [Play]::Key(0x41, $false, [Play]::Owner); [Play]::Key(0x41, $true, [Play]::Owner)
  Check 'a key of the owner cuts it at once' ([Play]::GoneAfter(500) -ge 0) 'still live'; Quiet
  $j = Start-Process $ps -PassThru -WindowStyle Hidden -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$t`" -What `"فحص ذاتي: نقرات قليلة على نافذة فارغة`" -App `"نافذة الفحص`" -Seconds 20 -NoAnswer yes -Again"; $null = $j.Handle
  for ($i = 0; $i -lt 100 -and -not [Play]::Drawn(); $i++) { Start-Sleep -Milliseconds 100 }; Start-Sleep -Milliseconds 600
  Snap 'card' ($a.Right - 520) ($a.Bottom - 400) 520 400
  [Play]::Key(0x1B, $false, [Play]::Owner); [Play]::Key(0x1B, $true, [Play]::Owner); $null = $j.WaitForExit(8000)
  Check 'Esc declines and nothing starts' ($j.ExitCode -eq 10 -and -not [Play]::Live()) "$($j.ExitCode)"; Quiet

  # The two buttons, pressed by the owner's hand. Places are measured from the corner of the screen at 100% scale.
  foreach ($b in @(@('Approve', 313, 0), @('Decline', 131, 10))) {
    [Play]::At(500, 500, [Play]::Agent); $j = Start-Process $ps -PassThru -WindowStyle Hidden -ArgumentList "-NoProfile -ExecutionPolicy Bypass -File `"$t`" -What `"Self test of the $($b[0]) button`" -App Desktop -Seconds 20 -NoAnswer yes -Again"; $null = $j.Handle
    for ($i = 0; $i -lt 100 -and -not [Play]::Drawn(); $i++) { Start-Sleep -Milliseconds 100 }; Start-Sleep -Milliseconds 500
    [Play]::At($a.Right - $b[1], $a.Bottom - 87, [Play]::Owner); Start-Sleep -Milliseconds 80; [Play]::Button(2, [Play]::Owner); Start-Sleep -Milliseconds 40; [Play]::Button(4, [Play]::Owner); $null = $j.WaitForExit(6000); $s = "$(& $t -Status)"
    Check "the $($b[0]) button works" ($j.HasExited -and $j.ExitCode -eq $b[2] -and $s -like $(if ($b[2]) { 'declined you declined*' } else { 'live you approved*' })) $s
    if ([Play]::Live()) { [void](& $t -End) }; Quiet
  }
  $r = Ask '-Again' 'no'; Check 'no answer, set to no: nothing starts' ($r.Code -eq 10 -and -not [Play]::Live()) $r.Out; Quiet
  $r = Ask '-Again'; [void](& $t -End -Done 'Self test finished.'); $r2 = Ask '-Again'; Check 'a new card sends the old one away' ($r2.Code -eq 0 -and [Play]::Cards() -eq 1) "$([Play]::Cards()) cards"; [void](& $t -End -Done 'Self test finished.'); Check 'the agent gives it back' (-not [Play]::Live() -and "$(& $t -Status)" -like 'ended*') (& $t -Status); Quiet
  $r = Ask '-Again'; $id = ([IO.File]::ReadAllText("$env:NJ_TAKEOVER_DIR\state.json") | ConvertFrom-Json).pid; Stop-Process -Id $id -Force; Start-Sleep -Milliseconds 400
  Check 'a killed helper leaves no permission and nothing on the screen' (-not [Play]::Live() -and -not [Play]::Drawn() -and -not [Play]::Halo()) (& $t -Status)
  for ($i = 0; $i -lt 50 -and [Play]::Arrow() -ne $own; $i++) { Start-Sleep -Milliseconds 100 }; Check 'and the old cursor comes back by itself' ([Play]::Arrow() -eq $own) 'the mark stayed'
} catch { "FAIL $_"; 'what the guard saw:'; Get-Content "$env:NJ_TAKEOVER_DIR\log.txt" -Tail 2; $script:bad++ } finally { if ([Play]::Arrow() -ne $own -and -not [Play]::Live()) { [Play]::Restore() }; if ([Play]::Down(0xA0)) { [Play]::Key(0xA0, $true, [Play]::Agent) }; if ([Play]::Down(1)) { [Play]::Button(4, [Play]::Agent) }; Quiet; if ($pad -and -not $pad.HasExited) { Stop-Process -Id $pad.Id -Force }; if ([Play]::Live()) { [void](& $t -End) } ; [IO.Directory]::Delete($env:NJ_TAKEOVER_DIR, $true) }
if ($script:bad) { "FAIL: $script:bad check(s)"; exit 1 } else { 'PASS: all checks'; exit 0 }
