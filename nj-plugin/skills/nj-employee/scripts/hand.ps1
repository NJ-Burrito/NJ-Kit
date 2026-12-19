# The real mouse on the primary screen. Use: & desk.ps1 job.ps1 -Screen -AsUser -With hand.ps1
#   $h=[Hand]::All('- Paint')[0]; if(-not [Hand]::Take($h,$true,2000,45)){ 'busy'; exit 1 }
#   [Hand]::Real($process.Id)   [Hand]::Picture($h,file)   [Hand]::Close($h)     no focus needed
#   $h=Open-OwnWindow $exe $arguments '- Opera'       opens a window and returns it, or throws. Only ever move or use a window you got this way
#   [Hand]::Windows()   [Hand]::Place($h,x,y,w,h)   [Hand]::Wheel(-3)   [Hand]::ShotAll(file)     every window / both screens (left screen = negative x)
#   [Hand]::Click(x,y)   [Hand]::Line([int[]](x1,y1,x2,y2,...))   [Hand]::Shot(file)   [Hand]::Fg()   [Hand]::Title()
# Throws 'you moved the mouse' the moment the person takes over. Check Fg() before every action.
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
 public static bool Front(IntPtr h,bool place){ if(place){ ShowWindow(h,9); MoveWindow(h,100,60,1400,850,true); ShowWindow(h,3); } keybd_event(0x12,0,0,UIntPtr.Zero); bool ok=SetForegroundWindow(h); keybd_event(0x12,0,2,UIntPtr.Zero); Thread.Sleep(500); return ok; }
 static int lx=-1,ly; static void Check(){ Point c; GetCursorPos(out c); if(lx>=0&&(Math.Abs(c.X-lx)>30||Math.Abs(c.Y-ly)>30)) throw new Exception("you moved the mouse"); }
 [DllImport("user32.dll")] static extern int GetSystemMetrics(int i);
 // Real input events: Paint and other drawing apps ignore SetCursorPos while a button is down.
 static void To(int x,int y){ Check(); int w=GetSystemMetrics(0),t=GetSystemMetrics(1); mouse_event(0x8001,(int)((x*65536L+32768)/w),(int)((y*65536L+32768)/t),0,UIntPtr.Zero); lx=x; ly=y; }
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
 // Brings a window forward only after the person has been idle for a moment. False = they are busy, nothing was taken.
 public static bool Take(IntPtr h,bool maximize,int idleMs,int waitSec){ var end=DateTime.Now.AddSeconds(waitSec); while(DateTime.Now<end){ if(GetForegroundWindow()==h) return true; if(IdleMs()>idleMs) Front(h,maximize); Thread.Sleep(150); } return GetForegroundWindow()==h; }
 // One line per visible titled window: handle, process, place, title.
 public static string[] Windows(){ var o=new System.Collections.Generic.List<string>(); EnumWindows((h,l)=>{ if(IsWindowVisible(h)&&T(h).Length>0){ uint p; GetWindowThreadProcessId(h,out p); RC r; GetWindowRect(h,out r); o.Add(h+" pid "+p+" ["+r.L+","+r.T+","+r.Rr+","+r.B+"] "+T(h)); } return true; },IntPtr.Zero); return o.ToArray(); }
 public static void Place(IntPtr h,int x,int y,int w,int t){ ShowWindow(h,9); MoveWindow(h,x,y,w,t,true); }
 public static void Wheel(int notches){ Check(); for(int i=0;i<Math.Abs(notches);i++){ mouse_event(0x800,0,0,unchecked((uint)(notches>0?120:-120)),UIntPtr.Zero); Thread.Sleep(120); } }
 public static void ShotAll(string f){ using(var b=new Bitmap(GetSystemMetrics(78),GetSystemMetrics(79))){ using(var g=Graphics.FromImage(b)) g.CopyFromScreen(new Point(GetSystemMetrics(76),GetSystemMetrics(77)),Point.Empty,b.Size); b.Save(f); } }
 public static void Reset(){ lx=-1; }
 public static void Glide(int x,int y){ Point a; GetCursorPos(out a); double d=Math.Sqrt((x-a.X)*(x-a.X)+(y-a.Y)*(y-a.Y)); int n=Math.Max(1,(int)(d/48)); for(int i=1;i<=n;i++){ To(a.X+(x-a.X)*i/n,a.Y+(y-a.Y)*i/n); Thread.Sleep(5); } }
 public static void Click(int x,int y){ Glide(x,y); Thread.Sleep(25); mouse_event(2,0,0,0,UIntPtr.Zero); Thread.Sleep(20); mouse_event(4,0,0,0,UIntPtr.Zero); Thread.Sleep(70); }
 public static void Line(int[] p){ Glide(p[0],p[1]); Thread.Sleep(25); mouse_event(2,0,0,0,UIntPtr.Zero); try{ Thread.Sleep(25); for(int k=2;k<p.Length;k+=2) { Glide(p[k],p[k+1]); Thread.Sleep(12); } } finally { mouse_event(4,0,0,0,UIntPtr.Zero); Thread.Sleep(25); } }
 public static void Shot(string f){ using(var b=new Bitmap(GetSystemMetrics(0),GetSystemMetrics(1))){ using(var g=Graphics.FromImage(b)) g.CopyFromScreen(Point.Empty,Point.Empty,b.Size); b.Save(f); } }
}
"@
[void][Hand]::SetProcessDPIAware()
# A browser or an app that is already running may reuse the owner's window. Guessing which one is new once moved theirs.
function Open-OwnWindow([string]$Exe, [string[]]$Arguments, [string]$TitleEnd, [int]$TimeoutSec = 20) {
  $before = [Hand]::All($TitleEnd)
  if ($Arguments) { Start-Process $Exe -ArgumentList $Arguments } else { Start-Process $Exe }
  $end = (Get-Date).AddSeconds($TimeoutSec)
  do { Start-Sleep -Milliseconds 200; $new = @([Hand]::All($TitleEnd) | Where-Object { $_ -notin $before }) } until ($new.Count -or (Get-Date) -gt $end)
  if ($new.Count -ne 1) { throw "expected one new window ending in '$TitleEnd', found $($new.Count): touch nothing" }
  $new[0]
}
