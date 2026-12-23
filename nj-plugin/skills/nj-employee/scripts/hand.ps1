# The real mouse on the primary screen. Use: & desk.ps1 job.ps1 -Screen -AsUser -With hand.ps1
#   $h=[Hand]::All('- Paint')[0]; if(-not [Hand]::Take($h,$true,2000,45)){ 'busy'; exit 1 }
#   [Hand]::Real($process.Id)   [Hand]::Picture($h,file)   [Hand]::Close($h)     no focus needed
#   $h=Open-OwnWindow $exe $arguments '- Opera'       opens a window and returns it, or throws. Only ever move or use a window you got this way
#   [Hand]::Windows()   [Hand]::Place($h,x,y,w,h)   [Hand]::Wheel(-3)   [Hand]::ShotAll(file)     every window / both screens (left screen = negative x)
#   [Hand]::Click(x,y)   [Hand]::Line([int[]](x1,y1,x2,y2,...))   [Hand]::Shot(file)   [Hand]::Fg()   [Hand]::Title()
#   Request-Takeover 'Export the poster' 'Paint' 5     FIRST: asks the person with a card, or throws. Stop-Takeover 'what was done' gives it back
#   [Hand]::Double(x,y)   [Hand]::Right(x,y)
#   [Hand]::Only($h) first: the one window the card named. A click anywhere else is refused. Front($h) sets it too. [Hand]::Hits(x,y) asks without clicking.
# Every input checks the permission first and throws the moment the person moves, clicks or types. Check Fg() before every action.
Add-Type -ReferencedAssemblies System.Drawing @"
using System; using System.Drawing; using System.Runtime.InteropServices; using System.Text; using System.Threading;
public class Hand {
 [StructLayout(LayoutKind.Sequential)] struct LII { public uint s; public uint t; }
 [DllImport("user32.dll")] static extern bool GetLastInputInfo(ref LII i);
 [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
 [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr h);
 [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr h,int c);
 [DllImport("user32.dll")] static extern bool MoveWindow(IntPtr h,int x,int y,int w,int t,bool r);
 [DllImport("user32.dll")] static extern void keybd_event(byte k,byte s,uint f,UIntPtr e);
 [DllImport("user32.dll")] static extern bool SetCursorPos(int x,int y);
 [DllImport("user32.dll")] static extern bool GetCursorPos(out Point p);
 [DllImport("user32.dll")] static extern void mouse_event(uint f,int x,int y,uint d,UIntPtr e);
 [DllImport("user32.dll")] static extern IntPtr GetForegroundWindow();
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern int GetWindowText(IntPtr h,StringBuilder s,int n);
 delegate bool EP(IntPtr h,IntPtr l); [DllImport("user32.dll")] static extern bool EnumWindows(EP p,IntPtr l); [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
 static string T(IntPtr h){ var s=new StringBuilder(300); GetWindowText(h,s,300); return s.ToString(); }
 public static string Title(){ return T(GetForegroundWindow()); }
 public static int IdleMs(){ var i=new LII(); i.s=8; GetLastInputInfo(ref i); return unchecked((int)((uint)Environment.TickCount-i.t)); }
 public static IntPtr FindEnd(string end){ IntPtr f=IntPtr.Zero; EnumWindows((h,l)=>{ if(IsWindowVisible(h)&&T(h).EndsWith(end)){ f=h; return false; } return true; },IntPtr.Zero); return f; }
 public static bool Front(IntPtr h,bool place){ Check(); if(place){ ShowWindow(h,9); MoveWindow(h,100,60,1400,850,true); ShowWindow(h,3); } keybd_event(0x12,0,0,Mark); bool ok=SetForegroundWindow(h); Only(h); keybd_event(0x12,0,2,Mark); Thread.Sleep(500); return ok; }
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern IntPtr FindWindow(string c,string t); [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern uint RegisterWindowMessage(string s); [DllImport("user32.dll")] static extern IntPtr SendMessageTimeout(IntPtr h,uint m,IntPtr w,IntPtr l,uint f,uint t,out IntPtr r);
 // The permission is a window the guard of nj-takeover renames in the moment the person takes over. Our own events carry a mark, so it can tell us apart.
 static readonly UIntPtr Mark=(UIntPtr)0x4E4A; static IntPtr Live(){ return FindWindow(null,"nj-takeover live"); }
 // While the owner's hand moves the mouse the guard sets "nj-hold": wait, do not pull against it.
 [DllImport("user32.dll",CharSet=CharSet.Unicode)] static extern IntPtr GetProp(IntPtr h,string n); static int atX=-1,atY;
 static bool Check(){ bool waited=false; IntPtr g; while((g=Live())!=IntPtr.Zero&&GetProp(g,"nj-hold")!=IntPtr.Zero){ waited=true; Thread.Sleep(15); } if(Live()==IntPtr.Zero) throw new Exception("the owner has the mouse: Request-Takeover first; if they took it back, stop and wait for their word"); return waited; }
 static void Veil(bool on){ IntPtr r,h=Live(); if(h!=IntPtr.Zero) SendMessageTimeout(h,RegisterWindowMessage("nj-takeover"),(IntPtr)(on?4:5),IntPtr.Zero,2,500,out r); }
 static void Btn(uint f){ mouse_event(f,0,0,0,Mark); }
 [DllImport("user32.dll")] static extern int GetSystemMetrics(int i);
 // Real input events: Paint and other drawing apps ignore SetCursorPos while a button is down.
 static void To(int x,int y){ Check(); atX=x; atY=y; int w=GetSystemMetrics(0),t=GetSystemMetrics(1); mouse_event(0x8001,(int)((x*65536L+32768)/w),(int)((y*65536L+32768)/t),0,Mark); }
 public static IntPtr Fg(){ return GetForegroundWindow(); }
 [StructLayout(LayoutKind.Sequential)] struct RC { public int L,T,Rr,B; }
 [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h,out RC r);
 [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h,out uint p);
 [DllImport("user32.dll")] static extern bool PrintWindow(IntPtr h,IntPtr dc,uint f);
 [DllImport("user32.dll")] static extern bool PostMessage(IntPtr h,uint m,IntPtr w,IntPtr l);
 // The window a person would see: visible, titled and of real size. A program's first handle is often a hidden helper.
 public static IntPtr Real(int pid){ IntPtr f=IntPtr.Zero; EnumWindows((h,l)=>{ uint p; GetWindowThreadProcessId(h,out p); RC r; if(p==pid&&IsWindowVisible(h)&&T(h).Length>0&&GetWindowRect(h,out r)&&r.Rr-r.L>250&&r.B-r.T>180){ f=h; return false; } return true; },IntPtr.Zero); return f; }
 // A picture of one window even when something covers it. Takes no focus, so the person can keep working.
 public static void Picture(IntPtr h,string file){ RC r; GetWindowRect(h,out r); using(var b=new Bitmap(r.Rr-r.L,r.B-r.T)){ using(var g=Graphics.FromImage(b)){ var d=g.GetHdc(); PrintWindow(h,d,2); g.ReleaseHdc(d); } b.Save(file); } }
 // Asks a program to close, as its X button does. Killing it leaves "did not shut down properly" messages.
 public static void Close(IntPtr h){ PostMessage(h,0x10,IntPtr.Zero,IntPtr.Zero); }
 public static IntPtr[] All(string end){ var r=new System.Collections.Generic.List<IntPtr>(); EnumWindows((h,l)=>{ if(IsWindowVisible(h)&&T(h).EndsWith(end)) r.Add(h); return true; },IntPtr.Zero); return r.ToArray(); }
 // Brings a window forward. The person agreed on the card, so idleness is no longer the test.
 public static bool Take(IntPtr h,bool maximize,int idleMs,int waitSec){ var end=DateTime.Now.AddSeconds(waitSec); while(DateTime.Now<end){ Check(); if(GetForegroundWindow()==h) return true; Front(h,maximize); Thread.Sleep(150); } return GetForegroundWindow()==h; }
 // One line per visible titled window: handle, process, place, title.
 public static string[] Windows(){ var o=new System.Collections.Generic.List<string>(); EnumWindows((h,l)=>{ if(IsWindowVisible(h)&&T(h).Length>0){ uint p; GetWindowThreadProcessId(h,out p); RC r; GetWindowRect(h,out r); o.Add(h+" pid "+p+" ["+r.L+","+r.T+","+r.Rr+","+r.B+"] "+T(h)); } return true; },IntPtr.Zero); return o.ToArray(); }
 public static void Place(IntPtr h,int x,int y,int w,int t){ ShowWindow(h,9); MoveWindow(h,x,y,w,t,true); }
 public static void Wheel(int notches){ Check(); for(int i=0;i<Math.Abs(notches);i++){ Check(); mouse_event(0x800,0,0,unchecked((uint)(notches>0?120:-120)),Mark); Thread.Sleep(120); } }
 public static void ShotAll(string f){ Veil(true); try{ using(var b=new Bitmap(GetSystemMetrics(78),GetSystemMetrics(79))){ using(var g=Graphics.FromImage(b)) g.CopyFromScreen(new Point(GetSystemMetrics(76),GetSystemMetrics(77)),Point.Empty,b.Size); b.Save(f); } } finally { Veil(false); } }
 static void Pull(int x,int y){ again: Point a; GetCursorPos(out a); double d=Math.Sqrt((x-a.X)*(x-a.X)+(y-a.Y)*(y-a.Y)); int n=Math.Max(1,(int)(d/48)); for(int i=1;i<=n;i++){ if(Check()) goto again; To(a.X+(x-a.X)*i/n,a.Y+(y-a.Y)*i/n); Thread.Sleep(5); } }   // with a button down: small even steps, a drawing needs them
 // Moves like a hand: slow, fast, slow, one small step per refresh of the screen. 48 px every 5 ms was seen as jumping.
 public static void Glide(int x,int y){ again: Point a; GetCursorPos(out a); double d=Math.Sqrt((x-a.X)*(x-a.X)+(y-a.Y)*(y-a.Y)),ms=Math.Min(650,140+d*.45); var w=System.Diagnostics.Stopwatch.StartNew();
  if(d>3) for(;;){ double k=Math.Min(1,w.ElapsedMilliseconds/ms); if(k>=1) break; k=k*k*(3-2*k); if(Check()) goto again; To((int)Math.Round(a.X+(x-a.X)*k),(int)Math.Round(a.Y+(y-a.Y)*k)); Pace(); }
  To(x,y); }
 [DllImport("dwmapi.dll")] static extern int DwmFlush(); static void Pace(){ var w=System.Diagnostics.Stopwatch.StartNew(); DwmFlush(); if(w.ElapsedMilliseconds<2) Thread.Sleep(8); }
 public static void Click(int x,int y){ Glide(x,y); Thread.Sleep(25); Tap(2,4); Thread.Sleep(70); }
 static void Aim(){ Check(); Point p; for(int i=0;atX>=0&&i<20;i++){ GetCursorPos(out p); if(Math.Abs(p.X-atX)+Math.Abs(p.Y-atY)<=3) return; To(atX,atY); Thread.Sleep(20); Check(); } }   // a bump may have moved the pointer: never click beside the target
 // A click lands on whatever is in front, so the window under the pointer is looked at right before every press (six clicks went into the owner's own windows, 2026-12-23).
 [DllImport("user32.dll")] static extern IntPtr WindowFromPoint(Point p); [DllImport("user32.dll")] static extern IntPtr GetAncestor(IntPtr h,uint f); static IntPtr only=IntPtr.Zero;
 public static void Only(IntPtr h){ if(h==IntPtr.Zero||!IsWindowVisible(h)) throw new Exception("Only: that window is not on the screen"); only=GetAncestor(h,2); }
 // The window itself, what it owns (dialogs), and the untitled menus and lists of its program.
 public static bool Hits(int x,int y){ if(only==IntPtr.Zero) return false; IntPtr r=GetAncestor(WindowFromPoint(new Point(x,y)),2); if(r==only||GetAncestor(r,3)==only) return true;
  uint a,b; GetWindowThreadProcessId(r,out a); GetWindowThreadProcessId(only,out b); return r!=IntPtr.Zero&&a==b&&T(r).Length==0; }
 static void Mine(){ Point p; GetCursorPos(out p); if(only==IntPtr.Zero) throw new Exception("NOT CLICKED: say which window first: [Hand]::Only($h)");
  if(!Hits(p.X,p.Y)) throw new Exception("NOT CLICKED: at "+p.X+","+p.Y+" there is '"+T(GetAncestor(WindowFromPoint(p),2))+"', not '"+T(only)+"'"); }
 static void Tap(uint down,uint up){ Aim(); Mine(); Btn(down); Thread.Sleep(20); Btn(up); }
 public static void Double(int x,int y){ Glide(x,y); Thread.Sleep(25); Tap(2,4); Thread.Sleep(60); Tap(2,4); Thread.Sleep(70); }
 public static void Right(int x,int y){ Glide(x,y); Thread.Sleep(25); Tap(8,16); Thread.Sleep(70); }
 public static void Line(int[] p){ Glide(p[0],p[1]); Thread.Sleep(25); Aim(); Mine(); Btn(2); try{ Thread.Sleep(25); for(int k=2;k<p.Length;k+=2) { Pull(p[k],p[k+1]); Thread.Sleep(12); } } finally { Btn(4); Thread.Sleep(25); } }
 public static void Shot(string f){ Veil(true); try{ using(var b=new Bitmap(GetSystemMetrics(0),GetSystemMetrics(1))){ using(var g=Graphics.FromImage(b)) g.CopyFromScreen(Point.Empty,Point.Empty,b.Size); b.Save(f); } } finally { Veil(false); } }
}
"@
[void][Hand]::SetProcessDPIAware()
# One yes covers every job until the time is up, it is given back, or the person takes over. -Again only after they said go on.
function Request-Takeover([Parameter(Mandatory)][string]$What, [string]$App = '', [int]$Minutes = 5, [switch]$Again, [switch]$Mcp) {
  $said = & "$PSScriptRoot\scripts\takeover.ps1" -What $What -App $App -Minutes $Minutes -Again:$Again -Mcp:$Mcp
  if ($LASTEXITCODE) { throw "not taken (exit $LASTEXITCODE): $said" }; $said
}
function Stop-Takeover([string]$Done = '') { & "$PSScriptRoot\scripts\takeover.ps1" -End -Done $Done }
# A browser or an app that is already running may reuse the owner's window. Guessing which one is new once moved theirs.
function Open-OwnWindow([string]$Exe, [string[]]$Arguments, [string]$TitleEnd, [int]$TimeoutSec = 20) {
  $before = [Hand]::All($TitleEnd)
  if ($Arguments) { Start-Process $Exe -ArgumentList $Arguments } else { Start-Process $Exe }
  $end = (Get-Date).AddSeconds($TimeoutSec)
  do { Start-Sleep -Milliseconds 200; $new = @([Hand]::All($TitleEnd) | Where-Object { $_ -notin $before }) } until ($new.Count -or (Get-Date) -gt $end)
  if ($new.Count -ne 1) { throw "expected one new window ending in '$TitleEnd', found $($new.Count): touch nothing" }
  $new[0]
}
