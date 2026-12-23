// The card, the pointer and the guard. Compiled by takeover.ps1 in Windows PowerShell 5.1, so C# 5 only.
// Two threads: the UI, and a guard thread that owns the input hooks. The guard only watches: it never swallows the owner's input.
// The hidden window "nj-takeover live" is the permission itself: every hand looks for it before every input,
// and the guard renames it in the hook call that sees the owner, before anything is drawn.
using System; using System.Collections.Generic; using System.Diagnostics; using System.IO; using System.Linq;
using System.Runtime.InteropServices; using System.Text; using System.Text.RegularExpressions; using System.Threading;
using System.Windows; using System.Windows.Controls; using System.Windows.Interop; using System.Windows.Media;
using System.Windows.Media.Animation; using System.Windows.Shapes; using System.Windows.Threading;
using Path = System.Windows.Shapes.Path;

public static class Takeover {
  // ---------- rules ----------
  public const int Tag = 0x4E4A;          // our own hands mark their events with this
  const int RustDesk = 100;               // the owner's remote view marks theirs with this (ENIGO_INPUT_EXTRA_VALUE)
  // Hardware, or the owner through RustDesk. shortcut: another remote tool looks like an agent, add its mark here when one is used.
  public static bool IsOwner(bool injected, long extra) { return !injected || extra == RustDesk; }
  // A bump is forgiven; a clear push (350 px in 0.4 s) or a long move (900 px in 3 s) is not. 120 and 300 were too touchy.
  public class Motion {
    readonly List<KeyValuePair<long, double>> q = new List<KeyValuePair<long, double>>(); readonly double scale;
    public Motion(double s) { scale = s; }
    public double Recent(long ms) { return q.Where(e => ms - e.Key <= 400).Sum(e => e.Value); }
    public bool Add(long ms, double px) {
      q.Add(new KeyValuePair<long, double>(ms, px)); q.RemoveAll(e => ms - e.Key > 3000);
      return q.Where(e => ms - e.Key <= 400).Sum(e => e.Value) > 350 * scale || q.Sum(e => e.Value) > 900 * scale;
    }
  }
  const int IdleEndsMs = 120000;

  // ---------- Windows ----------
  [StructLayout(LayoutKind.Sequential)] public struct PT { public int X, Y; }
  [StructLayout(LayoutKind.Sequential)] struct MS { public PT pt; public uint data, flags, time; public UIntPtr extra; }
  [StructLayout(LayoutKind.Sequential)] struct KB { public uint vk, scan, flags, time; public UIntPtr extra; }
  [StructLayout(LayoutKind.Sequential)] struct LII { public uint s, t; }
  delegate IntPtr Hook(int n, IntPtr w, IntPtr l);
  [DllImport("user32.dll", SetLastError = true)] static extern IntPtr SetWindowsHookEx(int id, Hook p, IntPtr m, uint t);
  [DllImport("user32.dll")] static extern IntPtr CallNextHookEx(IntPtr h, int n, IntPtr w, IntPtr l);
  [DllImport("user32.dll")] static extern bool UnhookWindowsHookEx(IntPtr h);
  [DllImport("kernel32.dll", CharSet = CharSet.Unicode)] static extern IntPtr GetModuleHandle(string n);
  [DllImport("user32.dll")] static extern bool GetCursorPos(out PT p);
  [DllImport("user32.dll")] static extern bool GetLastInputInfo(ref LII i);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern bool SetWindowText(IntPtr h, string s);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern uint RegisterWindowMessage(string s);
  [DllImport("user32.dll")] static extern bool ChangeWindowMessageFilterEx(IntPtr h, uint m, uint a, IntPtr z);
  [DllImport("user32.dll")] static extern int GetWindowLong(IntPtr h, int i);
  [DllImport("user32.dll")] static extern int SetWindowLong(IntPtr h, int i, int v);
  [DllImport("user32.dll")] static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int w, int t, uint f);
  [DllImport("user32.dll")] static extern uint GetDoubleClickTime();
  [DllImport("user32.dll")] static extern void mouse_event(uint f, int x, int y, uint d, UIntPtr e);
  [DllImport("user32.dll")] static extern void keybd_event(byte k, byte s, uint f, UIntPtr e);
  [DllImport("user32.dll")] static extern IntPtr OpenInputDesktop(uint f, bool i, uint a);
  [DllImport("user32.dll")] static extern bool CloseDesktop(IntPtr h);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern bool GetUserObjectInformation(IntPtr h, int i, StringBuilder s, int n, out int need);
  [DllImport("dwmapi.dll")] static extern int DwmFlush();

  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern IntPtr FindWindowEx(IntPtr p, IntPtr after, string c, string t);
  [DllImport("user32.dll")] static extern bool PostMessage(IntPtr h, uint m, IntPtr w, IntPtr l);
  // A goodbye card of the last takeover may still be up: it leaves before this one comes. One card on the screen, never two.
  static void ClearOld() {
    for (int i = 0; i < 20; i++) { IntPtr h = IntPtr.Zero; bool any = false; while ((h = FindWindowEx(IntPtr.Zero, h, null, "nj-takeover done")) != IntPtr.Zero) { any = true; PostMessage(h, 0x10, IntPtr.Zero, IntPtr.Zero); } if (!any) return; Thread.Sleep(30); }
  }

  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern bool SetProp(IntPtr h, string n, IntPtr v);
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern IntPtr RemoveProp(IntPtr h, string n);
  // Two hands on one mouse: while the owner's moves, "nj-hold" is on the permission window and every hand of an agent waits, so nobody pulls against it.
  static volatile bool held; static int worstWait; static long worstHook, unwearMs;
  static void Hold(bool on) { if (held == on) return; held = on; if (on) SetProp(gate, "nj-hold", (IntPtr)1); else RemoveProp(gate, "nj-hold"); }

  [DllImport("user32.dll")] static extern IntPtr BeginDeferWindowPos(int n);
  [DllImport("user32.dll")] static extern IntPtr DeferWindowPos(IntPtr d, IntPtr h, IntPtr after, int x, int y, int w, int t, uint f);
  [DllImport("user32.dll")] static extern bool EndDeferWindowPos(IntPtr d);
  // The frame comes, rises and goes in one step of the screen. One after the other was seen as flicker.
  static readonly Dictionary<IntPtr, PT> place = new Dictionary<IntPtr, PT>();
  static void Together(bool show, bool move) {
    var all = place.ToArray(); IntPtr d = BeginDeferWindowPos(all.Length);
    foreach (var p in all) d = DeferWindowPos(d, p.Key, (IntPtr)(-1), show ? p.Value.X : -20000, show ? p.Value.Y : -20000, 0, 0, move ? 0x11u : 0x13u);
    EndDeferWindowPos(d);
  }

  static bool Locked() {
    IntPtr d = OpenInputDesktop(0, false, 1); if (d == IntPtr.Zero) return true;
    var s = new StringBuilder(100); int n; bool ok = GetUserObjectInformation(d, 2, s, 200, out n); CloseDesktop(d);
    return !ok || s.ToString() != "Default";
  }

  // ---------- shared ----------
  enum St { Asking, Settling, Live, Over }
  static volatile St state = St.Asking;
  static readonly Stopwatch clock = Stopwatch.StartNew();
  static long lastOwner = -99999, lastAgent, liveAt;
  static IntPtr gate; static HwndSource gateSource; static IntPtr mouseHook, keyHook; static Hook mouseProc, keyProc; static Motion motion; static PT lastRemote; static bool haveRemote;
  static readonly HashSet<uint> heldKeys = new HashSet<uint>(); static readonly HashSet<uint> heldButtons = new HashSet<uint>();
  static long lastDown = -99999; static PT lastDownAt;
  static Dispatcher ui; static string dir, id, what, app; static int minutes; static bool mcp, ar, silenceIsYes;
  static readonly object pen = new object(); static string seen = ""; static volatile int seenTick; static int blind;

  static void Say(string st, string why) {
    lock (pen) {
      string t = DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss");
      string j = "{\"id\":\"" + id + "\",\"state\":\"" + st + "\",\"why\":\"" + why + "\",\"mcp\":" + (mcp ? "true" : "false") + ",\"pid\":" + Process.GetCurrentProcess().Id + ",\"at\":\"" + t + "\"}";
      string f = System.IO.Path.Combine(dir, "state.json");
      for (int i = 0; ; i++) try { File.WriteAllText(f, j); break; } catch (IOException) { if (i > 20) throw; Thread.Sleep(10); }  // a reader has it open
      File.AppendAllText(System.IO.Path.Combine(dir, "log.txt"), t + "  " + st + (why == "" ? "" : ": " + why) + (st == "disconnected" ? "  " + seen + " [mouse waited at most " + worstWait + " ms, " + (worstHook * 1000.0 / Stopwatch.Frequency).ToString("0.0") + " in the guard; cursor back in " + unwearMs + " ms]" : "") + "  |  " + what.Replace("\r", " ").Replace("\n", " ") + Environment.NewLine, Encoding.UTF8);
    }
  }

  // ---------- guard thread ----------
  static void Over(string st, string why) {   // any thread; only the first caller wins
    lock (heldKeys) { if (state == St.Over) return; state = St.Over; }
    SetWindowText(gate, "nj-takeover over");
    ThreadPool.QueueUserWorkItem(z => {
      bool first = st != "declined" && st != "locked";   // those two end this process at once: write first
      if (first) ui.BeginInvoke(DispatcherPriority.Send, new Action(() => ShowOver(st, why))); else Say(st, why);
      Unwear();   // before anything else
      gateSource.Dispatcher.BeginInvoke(new Action(() => { UnhookWindowsHookEx(mouseHook); UnhookWindowsHookEx(keyHook); }));   // from now on nothing of ours is in the way of the mouse
      Reload();
      // The screen server cannot look at the permission, so it goes. Its task first, or Windows would start it again a minute later.
      if (mcp && st != "ended") try {
        using (var q = Process.Start(new ProcessStartInfo("schtasks.exe", "/End /TN \"nj-employee screen\"") { UseShellExecute = false, CreateNoWindow = true })) q.WaitForExit(3000);
        foreach (var p in Process.GetProcessesByName("windows-mcp")) p.Kill();
      } catch (Exception e) { lock (pen) File.AppendAllText(System.IO.Path.Combine(dir, "log.txt"), "stopping windows-mcp: " + e.Message + Environment.NewLine); }
      uint[] ks, bs; lock (heldKeys) { ks = heldKeys.ToArray(); bs = heldButtons.ToArray(); }
      foreach (uint b in bs) mouse_event(b, 0, 0, 0, (UIntPtr)Tag);
      foreach (uint k in ks) keybd_event((byte)k, 0, 2, (UIntPtr)Tag);
      if (first) Say(st, why); else ui.BeginInvoke(new Action(() => ShowOver(st, why)));
    });
  }
  static IntPtr OnMouse(int n, IntPtr w, IntPtr l) {   // every mouse move of the computer waits for this: how long goes to the log
    long from = Stopwatch.GetTimestamp(); if (n >= 0 && state == St.Live) worstWait = Math.Max(worstWait, unchecked(Environment.TickCount - Marshal.ReadInt32(l, 16)));
    Watched(n, w, l); if (state == St.Live) worstHook = Math.Max(worstHook, Stopwatch.GetTimestamp() - from); return CallNextHookEx(IntPtr.Zero, n, w, l);
  }
  static void Watched(int n, IntPtr w, IntPtr l) {
    if (n >= 0) {
      var m = (MS)Marshal.PtrToStructure(l, typeof(MS)); int msg = (int)w; long now = clock.ElapsedMilliseconds; seenTick = Environment.TickCount;
      if (IsOwner((m.flags & 1) != 0, (long)m.extra)) {
        lastOwner = now; if (state == St.Live) seen = "[mouse 0x" + msg.ToString("X") + " flags " + m.flags + " mark " + (long)m.extra + "]";
        if (state == St.Live) {
          if (msg == 0x200) {
            PT c; bool remote = (m.flags & 1) != 0;   // a remote view sends places, not moves: compare with its own last place
            if (remote) { c = haveRemote ? lastRemote : m.pt; lastRemote = m.pt; haveRemote = true; } else GetCursorPos(out c);
            if (motion.Add(now, Math.Sqrt(Math.Pow(m.pt.X - c.X, 2) + Math.Pow(m.pt.Y - c.Y, 2)))) Over("disconnected", "you moved the mouse"); else if (motion.Recent(now) > 12) Hold(true);
          } else if (msg == 0x201 || msg == 0x204 || msg == 0x207 || msg == 0x20B) Over("disconnected", "you clicked");
          else if (msg == 0x20A || msg == 0x20E) Over("disconnected", "you scrolled");
        }
      } else if (state == St.Live) {
        lastAgent = now;
        if (msg == 0x201 || msg == 0x204) {
          lock (heldKeys) heldButtons.Add(msg == 0x201 ? 4u : 0x10u);
          int kind = msg == 0x204 ? 3 : 1;
          if (kind == 1) {
            if (now - lastDown <= GetDoubleClickTime() && Math.Abs(m.pt.X - lastDownAt.X) < 5 && Math.Abs(m.pt.Y - lastDownAt.Y) < 5) { kind = 2; lastDown = -99999; } else { lastDown = now; lastDownAt = m.pt; }
          }
          ui.BeginInvoke(new Action(() => Mark(kind)));
        } else if (msg == 0x202 || msg == 0x205) { lock (heldKeys) heldButtons.Remove(msg == 0x202 ? 4u : 0x10u); }
      }
    }
    
  }
  static IntPtr OnKey(int n, IntPtr w, IntPtr l) {
    if (n >= 0) {
      var k = (KB)Marshal.PtrToStructure(l, typeof(KB)); bool down = (int)w == 0x100 || (int)w == 0x104; long now = clock.ElapsedMilliseconds; seenTick = Environment.TickCount;
      if (IsOwner((k.flags & 0x10) != 0, (long)k.extra)) {
        lastOwner = now; if (state == St.Live) seen = "[key flags " + k.flags + " mark " + (long)k.extra + "]";
        if (down && k.vk == 0x1B && (state == St.Asking || state == St.Settling)) Over("declined", "you pressed Esc");
        else if (down && state == St.Live && !(k.vk >= 0xAD && k.vk <= 0xB7)) Over("disconnected", "you pressed a key");   // volume and media keys are not a stop
      } else if (state == St.Live) { lastAgent = now; if (down) ui.BeginInvoke(new Action(() => Act(AKeys))); lock (heldKeys) { if (down) heldKeys.Add(k.vk); else heldKeys.Remove(k.vk); } }
    }
    return CallNextHookEx(IntPtr.Zero, n, w, l);
  }
  static void Guard(object ready) {
    // A plain hidden top-level window: readable by a job of any rights.
    gateSource = new HwndSource(new HwndSourceParameters("nj-takeover asking") { WindowStyle = 0, ExtendedWindowStyle = 0x80, Width = 1, Height = 1 });
    gate = gateSource.Handle; uint msg = RegisterWindowMessage("nj-takeover"); ChangeWindowMessageFilterEx(gate, msg, 1, IntPtr.Zero);
    gateSource.AddHook((IntPtr h, int m, IntPtr w, IntPtr l, ref bool done) => {
      if (m != (int)msg) return IntPtr.Zero;
      done = true; int c = (int)w, v = (int)l; lastAgent = clock.ElapsedMilliseconds;
      if (c >= 1 && c <= 3) ui.BeginInvoke(new Action(() => MarkAt(c, (short)(v & 0xFFFF), (short)(v >> 16))));   // a press that has no mouse event
      else if (c == 6) ui.BeginInvoke(new Action(() => Act(AKeys)));   // text put in without a key
      else if (c == 4 || c == 5) { ui.Invoke(new Action(() => Veil(c == 4))); DwmFlush(); DwmFlush(); }            // our own screenshots stay clean
      return (IntPtr)1;
    });
    mouseProc = OnMouse; keyProc = OnKey; IntPtr mod = GetModuleHandle(null);
    IntPtr a = SetWindowsHookEx(14, mouseProc, mod, 0), b = SetWindowsHookEx(13, keyProc, mod, 0);
    if (a == IntPtr.Zero || b == IntPtr.Zero) gate = IntPtr.Zero;    // no guard, no takeover
    mouseHook = a; keyHook = b; ((ManualResetEvent)ready).Set(); Dispatcher.Run();
  }

  // ---------- identity ----------
  static Brush B(string c) { var b = new SolidColorBrush((Color)ColorConverter.ConvertFromString(c)); b.Freeze(); return b; }
  static readonly Brush Ground = B("#28534F"), Line = B("#5C8783"), Paper = B("#EFEAE0"), Muted = B("#D3D4C9"), Black = B("#16171B"), Teal = B("#3D7F7A"), Fold = B("#1F4340");
  static FontFamily Face(string name) {
    foreach (string d in new[] { Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData) + "\\Microsoft\\Windows\\Fonts\\", Environment.GetFolderPath(Environment.SpecialFolder.Fonts) + "\\" })
      if (Directory.Exists(d) && Directory.GetFiles(d, "thmanyah*").Length > 0) return new FontFamily(new Uri(d), "./#" + name + ", Segoe UI");
    return new FontFamily("Segoe UI");
  }
  // The mark of the owner and its folds, each drawn in a box of 100. The top left corner of the N is the exact point.
  static Brush Face2(string a, string b) { var g = new LinearGradientBrush((Color)ColorConverter.ConvertFromString(a), (Color)ColorConverter.ConvertFromString(b), 60); g.Freeze(); return g; }
  static readonly Brush Light = Face2("#FBF8F1", "#DAD3C4"), Mid = Face2("#549C96", "#2F6964"), Deep = Face2("#1C3E3B", "#33655F");
  static DrawingGroup Glyph(string outline, params object[] faces) {   // paper edge for dark screens, black edge for white ones
    var d = new DrawingGroup(); var o = Geometry.Parse("F1 M" + outline + "Z");
    Func<Brush, double, Pen> pen = (b, w) => new Pen(b, w) { LineJoin = PenLineJoin.Round };
    d.Children.Add(new GeometryDrawing(null, pen(Paper, 7), o)); d.Children.Add(new GeometryDrawing(Black, pen(Black, 3.6), o));
    for (int i = 0; i < faces.Length; i += 2) d.Children.Add(new GeometryDrawing((Brush)faces[i], null, Geometry.Parse("M" + faces[i + 1] + "Z")));
    d.Freeze(); return d;
  }
  // The mark exactly as on nj-burrito.github.io (const SEG and its clip): do not redraw or simplify it.
  static readonly string[] Seg = { "M75.0 250.0L75.0 133.5L45.0 6.5L45.0 250.0Z", "M75.0 133.5L165.0 313.5L135.0 186.5L45.0 6.5Z", "M165.0 313.5L165.0 85.0L135.0 55.0L135.0 186.5Z", "M165.0 85.0L215.0 85.0L245.0 55.0L135.0 55.0Z", "M215.0 85.0L215.0 179.2L214.5 184.1L213.2 188.1L211.1 191.7L208.4 194.8L205.0 197.2L201.2 198.9L197.1 199.8L193.0 199.8L188.9 199.0L183.7 196.7L171.6 224.1L179.7 227.7L189.9 229.8L200.4 229.8L210.6 227.6L220.1 223.3L228.6 217.2L235.6 209.4L240.8 200.3L244.0 190.4L245.0 180.8L245.0 55.0Z" };
  static readonly Brush[] SegFill = { Paper, Ground, Paper, Ground, Paper };
  static DrawingGroup TheMark() {   // on its teal tile
    var cut = new RectangleGeometry(new Rect(0, 55, 300, 195)); var d = new DrawingGroup(); var faces = new DrawingGroup { ClipGeometry = cut };
    for (int i = 0; i < 5; i++) { var g = Geometry.Parse(Seg[i]); faces.Children.Add(new GeometryDrawing(SegFill[i], new Pen(SegFill[i], .4), g)); }
    d.Children.Add(new GeometryDrawing(Teal, null, new RectangleGeometry(new Rect(20, 20, 260, 260), 48, 48))); d.Children.Add(faces); d.Transform = new MatrixTransform(1 / 2.6, 0, 0, 1 / 2.6, -20 / 2.6, -20 / 2.6);
    d.Freeze(); return d;
  }
  static readonly DrawingGroup TileGlyph = TheMark();
  static readonly DrawingGroup KeyGlyph = Glyph("26,8 74,8 62,21 58,21 58,79 62,79 74,92 26,92 38,79 42,79 42,21 38,21", Mid, "26,8 74,8 62,21 38,21", Light, "42,21 58,21 58,79 42,79", Deep, "38,79 62,79 74,92 26,92");
  static readonly DrawingGroup ScreenGlyph = Glyph("8,18 92,18 92,82 8,82 8,18 21,31 21,69 79,69 79,31 21,31", Light, "8,18 92,18 79,31 21,31", Mid, "92,18 92,82 79,69 79,31", Light, "92,82 8,82 21,69 79,69", Deep, "8,82 8,18 21,31 21,69");
  static readonly DrawingGroup OneGlyph = Glyph("50,16 84,50 50,84 16,50", Light, "50,16 50,84 16,50", Mid, "50,16 84,50 50,84");
  static readonly DrawingGroup RightGlyph = Glyph("20,20 80,20 80,80 20,80", Mid, "20,20 80,20 80,80 20,80", Light, "20,20 60,20 20,60", Deep, "60,20 60,60 20,60");
  class Framed : Border {   // light and dark strips that meet at 45 degrees, like the folds of the mark
    protected override void OnRender(DrawingContext c) {
      double w = ActualWidth, h = ActualHeight, t = BorderThickness.Left; c.DrawRectangle(Background, null, new Rect(0, 0, w, h));
      Action<Brush, Point[]> f = (b, p) => { var g = new StreamGeometry(); using (var k = g.Open()) { k.BeginFigure(p[0], true, true); k.PolyLineTo(p.Skip(1).ToArray(), false, false); } c.DrawGeometry(b, null, g); };
      f(Teal, new[] { new Point(0, 0), new Point(w, 0), new Point(w - t, t), new Point(t, t) }); f(Fold, new[] { new Point(w, 0), new Point(w, h), new Point(w - t, h - t), new Point(w - t, t) });
      f(Teal, new[] { new Point(w, h), new Point(0, h), new Point(t, h - t), new Point(w - t, h - t) }); f(Fold, new[] { new Point(0, h), new Point(0, 0), new Point(t, t), new Point(t, h - t) });
    }
  }
  static readonly DrawingGroup ArrowGlyph = Glyph("10,6 10,84 30,65 42,92 56,86 45,60 68,60", Light, "10,6 10,84 30,65 30,55", Mid, "10,6 30,55 45,60 68,60", Deep, "30,55 30,65 42,92 56,86 45,60");
  static DrawingGroup At(DrawingGroup g, double k, double x, double y) { var d = new DrawingGroup { Transform = new MatrixTransform(k, 0, 0, k, x, y) }; d.Children.Add(g); return d; }
  static DrawingGroup Pointer(DrawingGroup hand, DrawingGroup sign) {   // a normal cursor with a small sign beside it: the logo, or what is going on
    var d = new DrawingGroup(); d.Children.Add(new GeometryDrawing(Paper, null, new RectangleGeometry(new Rect(47, 47, 50, 50), 11, 11))); d.Children.Add(At(TileGlyph, .46, 49, 49));
    if (sign != null) { d.Children.Add(new GeometryDrawing(Teal, null, new RectangleGeometry(new Rect(49, 49, 46, 46), 9, 9))); d.Children.Add(At(sign, .38, 53, 53)); }
    d.Children.Add(At(hand, .62, -.2, 1.3)); d.Freeze(); return d;
  }
  static DrawingGroup Turn(DrawingGroup g, double angle) { var d = new DrawingGroup { Transform = new RotateTransform(angle, 50, 50) }; d.Children.Add(g); d.Freeze(); return d; }
  static readonly Brush Ox = Face2("#8A2F3A", "#5A1E26");
  static readonly DrawingGroup HandGlyph = Glyph("30,6 44,6 46,40 80,50 84,60 76,92 36,92 8,60 16,50 30,58", Light, "30,6 44,6 46,40 46,66 30,58", Mid, "46,40 80,50 84,60 76,92 46,66", Deep, "8,60 16,50 30,58 46,66 76,92 36,92");
  static readonly DrawingGroup SizeGlyph = Glyph("4,50 30,24 30,41 70,41 70,24 96,50 70,76 70,59 30,59 30,76", Light, "4,50 30,24 30,76", Mid, "30,41 70,41 70,59 30,59", Deep, "70,24 96,50 70,76");
  static readonly DrawingGroup MoveGlyph = Glyph("50,2 68,22 57,22 57,43 78,43 78,32 98,50 78,68 78,57 57,57 57,78 68,78 50,98 32,78 43,78 43,57 22,57 22,68 2,50 22,32 22,43 43,43 43,22 32,22", Light, "50,2 68,22 57,22 57,43 43,43 43,22 32,22", Mid, "98,50 78,68 78,57 57,57 57,43 78,43 78,32", Light, "50,98 32,78 43,78 43,57 57,57 57,78 68,78", Mid, "2,50 22,32 22,43 43,43 43,57 22,57 22,68", Deep, "43,43 57,43 57,57 43,57");
  static readonly DrawingGroup WaitGlyph = Glyph("20,6 80,6 80,18 57,50 80,82 80,94 20,94 20,82 43,50 20,18", Mid, "20,6 80,6 80,18 20,18", Light, "20,18 80,18 57,50 43,50", Deep, "43,50 57,50 80,82 20,82", Light, "50,60 70,82 30,82", Mid, "20,82 80,82 80,94 20,94");
  static readonly DrawingGroup NoGlyph = Glyph("32,6 68,6 94,32 94,68 68,94 32,94 6,68 6,32", Ox, "32,6 68,6 94,32 94,68 68,94 32,94 6,68 6,32", Light, "22,41 78,41 78,59 22,59");
  static readonly DrawingGroup CrossGlyph = Glyph("46,4 54,4 54,46 96,46 96,54 54,54 54,96 46,96 46,54 4,54 4,46 46,46", Light, "46,4 54,4 54,96 46,96", Mid, "4,46 46,46 46,54 4,54", Mid, "54,46 96,46 96,54 54,54");
  static readonly DrawingGroup UpGlyph = Glyph("50,4 82,40 60,40 60,94 40,94 40,40 18,40", Light, "50,4 50,40 18,40", Mid, "50,4 82,40 50,40", Light, "40,40 50,40 50,94 40,94", Deep, "50,40 60,40 60,94 50,94");
  static readonly DrawingGroup PenGlyph = Glyph("8,8 36,18 92,74 74,92 18,36", Light, "8,8 36,18 18,36", Mid, "36,18 92,74 83,83 27,27", Deep, "27,27 83,83 74,92 18,36");
  static readonly DrawingGroup AskGlyph = Glyph("22,34 22,20 36,6 66,6 80,20 80,42 58,58 58,66 42,66 42,48 64,34 64,24 60,21 42,21 38,24 38,34", Light, "22,34 22,20 36,6 66,6 80,20 80,42 58,58 58,66 42,66 42,48 64,34 64,24 60,21 42,21 38,24 38,34", Light, "42,76 58,76 58,92 42,92");
  // Every cursor of Windows, in the same folds: number, drawing, its exact point.
  class Cur { public uint Id; public DrawingGroup G; public double X, Y; public Cur(uint i, DrawingGroup g, double x, double y) { Id = i; G = g; X = x; Y = y; } }
  static Cur[] Still() {
    Func<DrawingGroup, double, DrawingGroup> mid = (g, k) => { var d = At(g, k, 50 - 50 * k, 50 - 50 * k); d.Freeze(); return d; };
    return new[] {
      new Cur(32513, mid(KeyGlyph, .55), 50, 50), new Cur(32514, mid(WaitGlyph, .62), 50, 50), new Cur(32515, mid(CrossGlyph, .66), 50, 50), new Cur(32516, mid(UpGlyph, .6), 50, 22),
      new Cur(32642, mid(Turn(SizeGlyph, 45), .62), 50, 50), new Cur(32643, mid(Turn(SizeGlyph, -45), .62), 50, 50), new Cur(32644, mid(SizeGlyph, .62), 50, 50), new Cur(32645, mid(Turn(SizeGlyph, 90), .62), 50, 50),
      new Cur(32646, mid(MoveGlyph, .7), 50, 50), new Cur(32648, mid(NoGlyph, .55), 50, 50), new Cur(32631, At(PenGlyph, .62, 0, 0), 5, 5),
      new Cur(32650, Pointer(ArrowGlyph, WaitGlyph), 6, 5), new Cur(32651, Pointer(ArrowGlyph, AskGlyph), 6, 5) };
  }
  static Cur[] Doing(int form) { var sign = form == AKeys ? KeyGlyph : form == AScreen ? ScreenGlyph : null; return new[] { new Cur(32512, Pointer(ArrowGlyph, sign), 6, 5), new Cur(32649, Pointer(HandGlyph, sign), 23, 5) }; }
  static Rectangle Pic(DrawingGroup g, double size) { return new Rectangle { Width = size, Height = size, Fill = new DrawingBrush(g) { Viewbox = new Rect(0, 0, 100, 100), ViewboxUnits = BrushMappingMode.Absolute } }; }

  // ---------- the real cursors of Windows ----------
  // They wear the mark while the takeover is on. Every way out puts them back; Watch() does it when this process is killed.
  [StructLayout(LayoutKind.Sequential)] struct II { public bool icon; public int x, y; public IntPtr mask, color; }
  [DllImport("user32.dll")] static extern bool GetIconInfo(IntPtr h, out II i);
  [DllImport("user32.dll")] static extern IntPtr CreateIconIndirect(ref II i);
  [DllImport("user32.dll")] static extern bool DestroyIcon(IntPtr h);
  [DllImport("user32.dll")] static extern IntPtr CopyIcon(IntPtr h);
  [DllImport("user32.dll")] static extern bool SetSystemCursor(IntPtr h, uint id);
  [DllImport("user32.dll")] static extern bool SystemParametersInfo(uint a, uint b, IntPtr p, uint f);
  [DllImport("gdi32.dll")] static extern bool DeleteObject(IntPtr h);
  static readonly object cursors = new object(); static readonly Dictionary<uint, IntPtr>[] mine = new Dictionary<uint, IntPtr>[4]; static int worn = -1;   // three for the kind of work, the fourth never changes
  static IntPtr MakeCursor(DrawingGroup g, double hx, double hy) {
    int n = (int)Math.Round(44 * dpi); double k = n / 100.0; var v = new DrawingVisual();
    using (var c = v.RenderOpen()) { c.PushTransform(new MatrixTransform(k, 0, 0, k, 0, 0)); c.DrawDrawing(g); }
    var r = new System.Windows.Media.Imaging.RenderTargetBitmap(n, n, 96, 96, PixelFormats.Pbgra32); r.Render(v);
    var px = new byte[n * n * 4]; new System.Windows.Media.Imaging.FormatConvertedBitmap(r, PixelFormats.Bgra32, null, 0).CopyPixels(px, n * 4, 0);
    using (var b = new System.Drawing.Bitmap(n, n, System.Drawing.Imaging.PixelFormat.Format32bppArgb)) {
      var l = b.LockBits(new System.Drawing.Rectangle(0, 0, n, n), System.Drawing.Imaging.ImageLockMode.WriteOnly, b.PixelFormat); Marshal.Copy(px, 0, l.Scan0, px.Length); b.UnlockBits(l);
      IntPtr h = b.GetHicon(); II i; GetIconInfo(h, out i); i.icon = false; i.x = (int)Math.Round(hx * n / 100); i.y = (int)Math.Round(hy * n / 100);
      IntPtr made = CreateIconIndirect(ref i); DeleteObject(i.mask); DeleteObject(i.color); DestroyIcon(h); return made;
    }
  }
  const int AMouse = 0, AKeys = 1, AScreen = 2;
  static void Wear(int form) {
    lock (cursors) {
      if (state != St.Live || worn == form) return; bool first = worn < 0; worn = form;
      if (first) File.WriteAllText(WornFile(dir, Process.GetCurrentProcess().Id), "");
      if (first) foreach (uint k in new uint[] { 32512, 32513, 32649 }) theirs[k] = CopyIcon(LoadCursor(IntPtr.Zero, (int)k));
      if (first) foreach (var c in mine[3]) SetSystemCursor(CopyIcon(c.Value), c.Key);
      foreach (var c in mine[form]) SetSystemCursor(CopyIcon(c.Value), c.Key);
    }
  }
  // The owner's own three most seen cursors, kept in memory: they are back at once. Windows then loads the whole set again from its files, which took up to 182 ms.
  [DllImport("user32.dll")] static extern IntPtr LoadCursor(IntPtr m, int id);
  static readonly Dictionary<uint, IntPtr> theirs = new Dictionary<uint, IntPtr>();
  static void Unwear() {
    lock (cursors) { if (worn < 0) return; long t0 = clock.ElapsedMilliseconds; foreach (var c in theirs) SetSystemCursor(c.Value, c.Key); worn = -1; unwearMs = clock.ElapsedMilliseconds - t0; }
  }
  static void Reload() { string f = WornFile(dir, Process.GetCurrentProcess().Id); if (!File.Exists(f)) return; SystemParametersInfo(0x57, 0, IntPtr.Zero, 0); File.Delete(f); }
  static string WornFile(string folder, int pid) { return System.IO.Path.Combine(folder, "worn-" + pid + ".txt"); }
  static void Watch() {
    string me = typeof(Takeover).Assembly.Location; if (me == "") throw new InvalidOperationException("takeover.cs must be loaded from its compiled file");
    string c = "[void][Reflection.Assembly]::LoadFrom('" + me.Replace("'", "''") + "'); [Takeover]::After(" + Process.GetCurrentProcess().Id + ",'" + dir.Replace("'", "''") + "')";
    using (var p = Process.Start(new ProcessStartInfo("powershell.exe", "-NoProfile -NonInteractive -EncodedCommand " + Convert.ToBase64String(Encoding.Unicode.GetBytes(c))) { UseShellExecute = false, CreateNoWindow = true })) if (!p.HasExited) p.PriorityClass = ProcessPriorityClass.BelowNormal;   // it only waits
  }
  [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern IntPtr FindWindow(string c, string t);
  public static void After(int pid, string folder) {   // runs in the watcher: the helper is gone, so the owner's cursors return, unless a new takeover wears them
    foreach (var p in Process.GetProcesses()) if (p.Id == pid) p.WaitForExit();
    string f = WornFile(folder, pid); if (!File.Exists(f)) return;   // it put them back itself
    if (FindWindow(null, "nj-takeover live") == IntPtr.Zero) SystemParametersInfo(0x57, 0, IntPtr.Zero, 0);
    File.Delete(f);
  }
  static FontFamily display, text, sans;
  static TextBlock T(string s, FontFamily f, double size, Brush b, FontWeight w) { return new TextBlock { Text = s, FontFamily = f, FontSize = size, Foreground = b, FontWeight = w, TextWrapping = TextWrapping.Wrap }; }
  static string L(string en, string arabic) { return ar ? arabic : en; }

  class Stroke1 { public Path P; public double Len, W; }
  static List<Stroke1> pen1; static double penTotal;
  // The signature. Null when the install has none (a public copy): the card then shows a plain line that fills.
  static FrameworkElement Signature(double width, bool writes) {
    string f = System.IO.Path.Combine(AppDomain.CurrentDomain.GetData("nj-home").ToString(), "signature.svg");
    if (!File.Exists(f)) return null;
    var c = new Canvas { Width = 1340, Height = 518, FlowDirection = FlowDirection.LeftToRight }; var list = new List<Stroke1>(); double sum = 0;
    foreach (Match m in Regex.Matches(File.ReadAllText(f), "data-len=\"([\\d.]+)\" stroke-width=\"([\\d.]+)\"[^>]*? d=\"([^\"]+)\"")) {
      var inv = System.Globalization.CultureInfo.InvariantCulture; double len = double.Parse(m.Groups[1].Value, inv), w = double.Parse(m.Groups[2].Value, inv) * (width < 100 ? 2.6 : 1.7);
      var g = Geometry.Parse(m.Groups[3].Value); g.Freeze();
      Func<Brush, Path> mk = b => new Path { Data = g, Stroke = b, StrokeThickness = w, StrokeStartLineCap = PenLineCap.Round, StrokeEndLineCap = PenLineCap.Round, StrokeLineJoin = PenLineJoin.Round, RenderTransform = new TranslateTransform(-121, -290) };
      if (writes) c.Children.Add(mk(Line));
      var p = mk(Paper); if (writes) p.Visibility = Visibility.Hidden; list.Add(new Stroke1 { P = p, Len = len, W = w }); sum += len;
    }
    foreach (var s in list) c.Children.Add(s.P);
    if (writes) { pen1 = list; penTotal = sum; }
    return new Viewbox { Child = c, Width = width, HorizontalAlignment = HorizontalAlignment.Left, FlowDirection = FlowDirection.LeftToRight };
  }
  static Rectangle bar;
  static void Write(double part) {   // the signature signs itself while the time runs: signed = agreed
    if (bar != null) { bar.Width = Math.Max(1, 356 * part); return; }
    double at = part * penTotal;
    foreach (var s in pen1) {
      double got = Math.Max(0, Math.Min(s.Len, at)); at -= s.Len;
      s.P.Visibility = got > 0 ? Visibility.Visible : Visibility.Hidden;
      s.P.StrokeDashArray = got >= s.Len ? null : new DoubleCollection(new[] { got / s.W, 9999 });
    }
  }

  // ---------- card ----------
  static Window card; static Border face; static TextBlock count, left; static double wait; static long askedAt; static bool still; static double dpi = 1;
  static Window Glass(double w, double h) {
    var g = new Window { WindowStyle = WindowStyle.None, AllowsTransparency = true, Background = Brushes.Transparent, ShowInTaskbar = false, Topmost = true, ShowActivated = false, Focusable = false, ResizeMode = ResizeMode.NoResize, Width = w, Height = h, UseLayoutRounding = true, SnapsToDevicePixels = true }; TextOptions.SetTextFormattingMode(g, TextFormattingMode.Display); return g;
  }
  static void Through(Window w, bool on) {
    IntPtr h = new WindowInteropHelper(w).Handle; int s = GetWindowLong(h, -20) | 0x80 | 0x08000000;
    SetWindowLong(h, -20, on ? s | 0x20 : s & ~0x20);
  }
  static Button Btn(string s, bool main, Action go) {
    var t = T(s, sans, 14, main ? Black : Paper, FontWeights.Bold); t.TextWrapping = TextWrapping.NoWrap; t.HorizontalAlignment = HorizontalAlignment.Center; t.VerticalAlignment = VerticalAlignment.Center;
    var b = new Button { Content = t, Height = 40, Focusable = false, Cursor = System.Windows.Input.Cursors.Hand };
    var bg = new FrameworkElementFactory(typeof(Border)); bg.SetValue(Border.CornerRadiusProperty, new CornerRadius(3)); bg.SetValue(Border.BackgroundProperty, main ? Paper : Ground);
    bg.SetValue(Border.BorderBrushProperty, Paper); bg.SetValue(Border.BorderThicknessProperty, new Thickness(1.2)); bg.AppendChild(new FrameworkElementFactory(typeof(ContentPresenter)));
    b.Template = new ControlTemplate(typeof(Button)) { VisualTree = bg };
    b.MouseEnter += (o, e) => b.Opacity = .86; b.MouseLeave += (o, e) => b.Opacity = 1;
    System.Windows.Automation.AutomationProperties.SetName(b, s); b.Click += (o, e) => go(); return b;
  }
  // The window keeps one size and one place; only the paper inside it changes. Resizing or hiding it was seen as flicker.
  static void Fill(UIElement content, double width) { face.Child = content; face.Width = width; }
  static System.Windows.Forms.Screen screen;
  static void Seat() { var a = screen.WorkingArea; card.Left = a.Right / dpi - card.ActualWidth - 8; card.Top = a.Bottom / dpi - card.ActualHeight - 8; }
  static void ShowAsk() {
    var g = new StackPanel(); var top = new Grid();
    var sig = Signature(150, true); count = T("", display, 38, Paper, FontWeights.Bold); count.HorizontalAlignment = HorizontalAlignment.Right; count.VerticalAlignment = VerticalAlignment.Center;
    if (sig != null) top.Children.Add(sig); else { top.Children.Add(T("AGENT", sans, 12, Paper, FontWeights.Bold)); }
    top.Children.Add(count); g.Children.Add(top);
    if (sig == null) { bar = new Rectangle { Height = 3, Fill = Paper, HorizontalAlignment = HorizontalAlignment.Left, Width = 1 }; g.Children.Add(bar); }
    var h = T(L("Claude is taking your mouse", "كلود سيستلم الفأرة"), display, 20, Paper, FontWeights.Bold); h.Margin = new Thickness(0, 12, 0, 0); g.Children.Add(h);
    var w = T(what, text, 15, Paper, FontWeights.Normal); w.Margin = new Thickness(0, 6, 0, 0); w.MaxHeight = 88; w.TextTrimming = TextTrimming.WordEllipsis; g.Children.Add(w);
    var a = T((app == "" ? "" : app + "  ·  ") + L("up to " + minutes + " min", "حتى " + minutes + " د"), sans, 12, Muted, FontWeights.Normal); a.Margin = new Thickness(0, 8, 0, 0); g.Children.Add(a);
    var r = new Grid { Margin = new Thickness(0, 16, 0, 0) }; r.ColumnDefinitions.Add(new ColumnDefinition()); r.ColumnDefinitions.Add(new ColumnDefinition { Width = new GridLength(10) }); r.ColumnDefinitions.Add(new ColumnDefinition());
    var y = Btn(L("Approve", "موافق"), true, () => Settle("you approved", 3000)); var no = Btn(L("Decline  (Esc)", "رفض  (Esc)"), false, () => Over("declined", "you declined"));
    Grid.SetColumn(no, 2); r.Children.Add(y); r.Children.Add(no); g.Children.Add(r);
    var f = T(silenceIsYes ? L("No answer means yes. Move the mouse at any time to stop it.", "عدم الرد يعني الموافقة. حرّك الفأرة في أي وقت لإيقافه.") : L("No answer means no. Move the mouse at any time to stop it.", "عدم الرد يعني الرفض. حرّك الفأرة في أي وقت لإيقافه."), sans, 11, Muted, FontWeights.Normal); f.Margin = new Thickness(0, 12, 0, 0); g.Children.Add(f);
    Fill(g, 400);
  }
  static string grantWhy; static long settleFrom; static int settleMax;
  static void Settle(string why, int max) { lock (heldKeys) { if (state != St.Asking) return; state = St.Settling; } grantWhy = why; settleFrom = clock.ElapsedMilliseconds; settleMax = max; Write(1); count.Text = ""; }
  static void GoLive() {
    lock (heldKeys) { if (state != St.Settling) return; motion = new Motion(dpi); haveRemote = false; liveAt = lastAgent = clock.ElapsedMilliseconds; seenTick = Environment.TickCount; state = St.Live; }
    pen1 = null; bar = null;
    var g = new StackPanel { Orientation = Orientation.Horizontal }; var sig = Signature(62, false); if (sig != null) { sig.Margin = new Thickness(0, 0, 14, 0); sig.VerticalAlignment = VerticalAlignment.Center; g.Children.Add(sig); }
    var v = new StackPanel(); left = T(Left(minutes * 60000L), sans, 13, Paper, FontWeights.Bold); left.MinWidth = 180; v.Children.Add(left); v.Children.Add(T(L("Move the mouse to take it back", "حرّك الفأرة لتستعيدها"), sans, 11, Muted, FontWeights.Normal)); g.Children.Add(v);
    Fill(g, double.NaN); Through(card, true); Prepare(); var here = System.Windows.Forms.Screen.FromPoint(System.Windows.Forms.Cursor.Position); if (!here.Equals(framed)) SetHalo(here, false); Together(true, true); Wear(AMouse);
    var step = new DispatcherTimer(DispatcherPriority.Input) { Interval = TimeSpan.FromMilliseconds(100) }; step.Tick += (o, e) => { if (state == St.Live) Frame(o, e); else step.Stop(); }; step.Start();
    // Last: only now, with the card, the cursor and the frame on the screen, may a hand move. On the guard's thread, so an owner who was faster wins.
    gateSource.Dispatcher.Invoke(new Action(() => { if (state == St.Live) SetWindowText(gate, "nj-takeover live"); })); if (state == St.Live) Say("live", grantWhy);
  }
  static void ShowOver(string st, string why) {
    if (place.Count > 0) { Together(false, true); SetWindowPos(clicksHwnd, IntPtr.Zero, -20000, -20000, 0, 0, 0x15); }
    var gone = halo.ToList(); if (clicks != null) gone.Add(clicks); clicks = null; halo.Clear(); place.Clear(); ui.BeginInvoke(DispatcherPriority.ContextIdle, new Action(() => { foreach (var w in gone) w.Close(); }));
    if (st == "declined" || st == "locked") { ui.InvokeShutdown(); return; }
    string done = ""; string f = System.IO.Path.Combine(dir, "end-" + id + ".txt"); if (File.Exists(f)) { done = File.ReadAllText(f, Encoding.UTF8).Trim(); File.Delete(f); }
    card.Title = "nj-takeover done"; card.Closed += (o, e) => ui.InvokeShutdown();
    var g = new StackPanel(); g.Children.Add(T(L("The mouse is yours", "الفأرة لك"), display, 20, Paper, FontWeights.Bold));
    string body = st == "ended" ? (done != "" ? done : L("Claude has finished.", "انتهى كلود."))
      : st == "expired" ? L("The time is up. Claude stopped.", "انتهى الوقت وتوقف كلود.") : st == "idle" ? L("Claude was not using it.", "لم يكن كلود يستخدمها.")
      : L("Claude stopped at once: " + why + ". Write «continue» in the chat to let it go on.", "توقف كلود فوراً. اكتب «كمّل» في المحادثة ليتابع.");
    var t = T(body, text, 14, Paper, FontWeights.Normal); t.Margin = new Thickness(0, 6, 0, 0); g.Children.Add(t); Fill(g, 340);
    var q = new DispatcherTimer { Interval = TimeSpan.FromSeconds(st == "disconnected" ? 6 : 3.5) }; q.Tick += (o, e) => ui.InvokeShutdown(); q.Start();
  }

  // ---------- pointer ----------
  // Light on purpose. The pointer with its sign is Windows' own cursor: nothing runs behind the mouse, so nothing can trail it.
  // A tag in a window of its own did (2026-12-23): always a frame late. Do not bring it back. The click mark is drawn on a click only.
  const double PW = 100, PH = 60; static Window clicks; static Canvas stage; static IntPtr clicksHwnd; static Point pinned; static long pinnedUntil;
  static bool prepared;
  static void Prepare() {   // out of sight
    if (prepared) return; prepared = true;
    for (int i = 0; i < 4; i++) mine[i] = (i == 3 ? Still() : Doing(i)).ToDictionary(c => c.Id, c => MakeCursor(c.G, c.X, c.Y));
    clicks = Glass(PW, PH); clicks.Title = "nj-takeover click"; stage = new Canvas { FlowDirection = FlowDirection.LeftToRight }; clicks.Content = stage; clicks.Left = clicks.Top = -9999; clicks.Show(); clicksHwnd = new WindowInteropHelper(clicks).Handle; Through(clicks, true);
    for (int i = 0; i < 4; i++) {
      var w = Glass(10, 10); w.Title = "nj-takeover halo"; w.Left = w.Top = -9999; w.Content = new Canvas { FlowDirection = FlowDirection.LeftToRight }; w.Show(); Through(w, true); halo.Add(w);
    }
    SetHalo(System.Windows.Forms.Screen.FromPoint(System.Windows.Forms.Cursor.Position), false);
  }
  static PT Spot() { PT p; GetCursorPos(out p); if (clock.ElapsedMilliseconds < pinnedUntil) { p.X = (int)pinned.X; p.Y = (int)pinned.Y; } return p; }
  // What the agent is doing now: the sign on the cursor says it. Never which key.
  static int act; static long actUntil;
  static void Act(int a) {
    if (clicks == null) return; bool news = a != act; act = a; actUntil = clock.ElapsedMilliseconds + 900; Wear(a);
    if (news) { }
  }

  // ---------- the frame of the screen ----------
  // Four thin windows, not one large one: nothing is drawn over the work. The paper line on it is the clock and runs out clockwise.
  const double HT = 14; static readonly List<Window> halo = new List<Window>(); static readonly Rectangle[] run = new Rectangle[4]; static System.Windows.Forms.Screen framed;
  static void SetHalo(System.Windows.Forms.Screen s, bool show) {
    framed = s; var b = s.Bounds; double W = b.Width / dpi, H = b.Height / dpi; int t = (int)Math.Ceiling(HT * dpi);
    for (int i = 0; i < 4; i++) {
      bool flat = i % 2 == 0; double len = flat ? W : H; var w = halo[i]; var c = (Canvas)w.Content; c.Children.Clear();
      w.Width = flat ? W : HT; w.Height = flat ? HT : H;
      IntPtr h = new WindowInteropHelper(w).Handle; place[h] = new PT { X = i == 1 ? b.Right - t : b.Left, Y = i == 2 ? b.Bottom - t : b.Top }; SetWindowPos(h, (IntPtr)(-1), -20000, -20000, flat ? b.Width : t, flat ? t : b.Height, 0x10);
      Func<double, double, string> P = (along, deep) => { var q = i == 0 ? new Point(along, deep) : i == 1 ? new Point(W0(deep), along) : i == 2 ? new Point(along, W0(deep)) : new Point(deep, along); return q.X.ToString(System.Globalization.CultureInfo.InvariantCulture) + "," + q.Y.ToString(System.Globalization.CultureInfo.InvariantCulture); };
      c.Children.Add(new Path { Fill = flat ? Teal : Fold, Data = Geometry.Parse("M" + P(0, 0) + " " + P(len, 0) + " " + P(len - HT, HT) + " " + P(HT, HT) + "Z") });
      run[i] = new Rectangle { Fill = Paper }; c.Children.Add(run[i]);
    }
    lastLeft = -1; Clock(state == St.Live ? Math.Max(0, 1 - (clock.ElapsedMilliseconds - liveAt) / (minutes * 60000.0)) : 1); if (show) Together(true, true);
  }
  static double W0(double deep) { return HT - deep; }
  static double lastLeft = -1;
  static void Clock(double part) {   // from the top left corner; what is left of the line is what is left of the time
    double W = halo[0].Width - 2 * HT, H = halo[1].Height - 2 * HT, all = 2 * (W + H); part = Math.Round(part * all) / all; if (part == lastLeft) return; lastLeft = part; double gone = all * (1 - part);
    for (int i = 0; i < 4; i++) {
      double len = i % 2 == 0 ? W : H, cut = Math.Max(0, Math.Min(len, gone)), rest = len - cut; gone -= cut;
      if (i % 2 == 0) { run[i].Width = rest; run[i].Height = 3; Canvas.SetLeft(run[i], HT + (i == 0 ? cut : 0)); Canvas.SetTop(run[i], i == 0 ? HT - 3 : 0); }
      else { run[i].Width = 3; run[i].Height = rest; Canvas.SetTop(run[i], HT + (i == 1 ? cut : 0)); Canvas.SetLeft(run[i], i == 1 ? 0 : HT - 3); }
    }
  }
  static void MarkAt(int kind, int x, int y) { pinned = new Point(x, y); pinnedUntil = clock.ElapsedMilliseconds + 700; Mark(kind); }
  // Told apart by shape, not colour: one folded paper, two of them, a sheet with its corner turned.
  static void Mark(int kind) {
    if (clicks == null) return; if (act != AMouse) Act(AMouse);
    PT p = Spot(); SetWindowPos(clicksHwnd, (IntPtr)(-1), (int)(p.X - PW / 2 * dpi), (int)(p.Y - PH / 2 * dpi), 0, 0, 0x11);
    if (kind == 2) foreach (var e in stage.Children.OfType<Rectangle>().ToArray()) stage.Children.Remove(e);
    if (kind == 1) Pop(OneGlyph, 0, 0); else if (kind == 2) { Pop(OneGlyph, -18, 0); Pop(OneGlyph, 18, 90); } else Pop(RightGlyph, 0, 0);
  }
  static void Pop(DrawingGroup g, double dx, int delay) {   // it opens along its fold
    const double size = 54; var s = Pic(g, size); s.Opacity = 0; var z = new ScaleTransform(1, 1, size / 2, size / 2); s.RenderTransform = z;
    Canvas.SetLeft(s, PW / 2 - size / 2 + dx); Canvas.SetTop(s, PH / 2 - size / 2); stage.Children.Insert(0, s); var at = TimeSpan.FromMilliseconds(delay);
    if (!still) { z.BeginAnimation(ScaleTransform.ScaleXProperty, new DoubleAnimation(.05, 1, TimeSpan.FromMilliseconds(200)) { BeginTime = at, EasingFunction = new CubicEase { EasingMode = EasingMode.EaseOut } }); z.BeginAnimation(ScaleTransform.ScaleYProperty, new DoubleAnimation(.7, 1, TimeSpan.FromMilliseconds(200)) { BeginTime = at }); }
    var o = new DoubleAnimationUsingKeyFrames { BeginTime = at };
    o.KeyFrames.Add(new DiscreteDoubleKeyFrame(1, TimeSpan.Zero)); o.KeyFrames.Add(new LinearDoubleKeyFrame(1, TimeSpan.FromMilliseconds(260))); o.KeyFrames.Add(new LinearDoubleKeyFrame(0, TimeSpan.FromMilliseconds(480)));
    o.Completed += (a, b) => { stage.Children.Remove(s); if (stage.Children.Count == 0) SetWindowPos(clicksHwnd, IntPtr.Zero, -9999, -9999, 0, 0, 0x15); }; s.BeginAnimation(UIElement.OpacityProperty, o);
  }
  static void Veil(bool on) { if (clicks != null) clicks.Opacity = on ? 0 : 1; card.Opacity = on ? 0 : 1; foreach (var w in halo) w.Opacity = on ? 0 : 1; if (!on) Act(AScreen); }

  // ---------- clockwork ----------
  // Decisions run on a timer, not on drawing: nothing is drawn while the display sleeps.
  static void Beat(object o, EventArgs e) {
    long now = clock.ElapsedMilliseconds;
    if (state == St.Asking && now - askedAt >= wait * 1000) { if (silenceIsYes) Settle("no answer in " + wait + " s", 15000); else Over("declined", "no answer in " + wait + " s"); }
    else if (state == St.Settling) { if (now - lastOwner > 600 || now - settleFrom > settleMax) GoLive(); }   // never start in the middle of the owner's word or drag
    else if (state == St.Live) {
      if (held && now - lastOwner > 350) Hold(false);
      if (File.Exists(System.IO.Path.Combine(dir, "end-" + id + ".txt"))) Over("ended", "");
      else if (now - liveAt >= minutes * 60000L) Over("expired", "the time is up");
      else if (now - lastAgent > IdleEndsMs) Over("idle", "nothing was done for 2 minutes");
      // Windows had input that the guard never saw (a window with more rights is in front, or the hook was dropped): blind means stop.
      var li = new LII { s = 8 }; GetLastInputInfo(ref li); blind = unchecked((int)li.t - seenTick) > 1000 ? blind + 1 : 0;
      if (blind >= 3) { seen = "[unseen input]"; Over("disconnected", "the guard could not see the input"); }
    }
  }
  static string Left(long rest) { return L("Claude has the mouse  ", "الفأرة مع كلود  ") + (rest / 60000) + ":" + (rest / 1000 % 60).ToString("00"); }
  static long lastSecond = -1;
  static void Frame(object o, EventArgs e) {
    long now = clock.ElapsedMilliseconds;
    if (state == St.Asking) {
      double part = Math.Min(1, (now - askedAt) / 1000.0 / wait);
      Write(part); string n = Math.Ceiling(wait * (1 - part)).ToString(); if (count.Text != n) count.Text = n;
    } else if (state == St.Live && clicks != null) {
      long all = minutes * 60000L, rest = Math.Max(0, all - (now - liveAt));
      string s = Left(rest); if (left.Text != s) left.Text = s;
      if (rest / 1000 != lastSecond) { lastSecond = rest / 1000; if (halo.Count == 4) Clock((double)rest / all); }
      if (act != AMouse && now > actUntil) Act(AMouse);
      PT p = Spot(); if (halo.Count == 4 && !framed.Bounds.Contains(p.X, p.Y)) SetHalo(System.Windows.Forms.Screen.FromPoint(new System.Drawing.Point(p.X, p.Y)), true);
    }
  }

  public static void Run(string home, string folder, string reqId, string task, string where, int mins, bool stopMcp, double seconds, bool yes) {
    silenceIsYes = yes;
    AppDomain.CurrentDomain.SetData("nj-home", home); dir = folder; id = reqId; what = task; app = where; minutes = mins; mcp = stopMcp; ar = Regex.IsMatch(what, "[\u0600-\u06FF]");
    if (Locked()) { Say("locked", "the screen is locked"); return; }
    wait = seconds > 0 ? seconds : 10;
    var ready = new ManualResetEvent(false); var t = new Thread(Guard) { IsBackground = true, Priority = ThreadPriority.Highest }; t.SetApartmentState(ApartmentState.STA); ui = Dispatcher.CurrentDispatcher; t.Start(ready); ready.WaitOne();
    if (gate == IntPtr.Zero) { Say("failed", "the guard could not start"); return; }
    Say("asking", ""); still = !SystemParameters.ClientAreaAnimation; display = Face("Thmanyah Serif Display"); text = Face("Thmanyah Serif Text"); sans = Face("Thmanyah Sans");
    PT p; GetCursorPos(out p); screen = System.Windows.Forms.Screen.FromPoint(new System.Drawing.Point(p.X, p.Y));
    ClearOld(); card = Glass(460, 460); card.Title = "nj-takeover card"; card.FlowDirection = FlowDirection.LeftToRight;
    face = new Framed { Background = Ground, BorderThickness = new Thickness(5), Padding = new Thickness(18, 14, 18, 14), Margin = new Thickness(14) };
    face.FlowDirection = ar ? FlowDirection.RightToLeft : FlowDirection.LeftToRight; face.VerticalAlignment = VerticalAlignment.Bottom;
    var hold = new Grid(); var corner = new StackPanel { Orientation = Orientation.Horizontal, HorizontalAlignment = HorizontalAlignment.Right, VerticalAlignment = VerticalAlignment.Bottom }; corner.Children.Add(face); hold.Children.Add(corner); card.Content = hold; card.Left = -9999; card.Top = -9999; card.Show(); Through(card, false); dpi = PresentationSource.FromVisual(card).CompositionTarget.TransformToDevice.M11;
    ShowAsk(); Seat(); askedAt = clock.ElapsedMilliseconds;
    var draw = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(100) }; draw.Tick += (o, e) => { if (state == St.Asking) Frame(o, e); else draw.Stop(); }; draw.Start();   // every frame of the screen was a load for all ten seconds
    Watch(); ui.BeginInvoke(DispatcherPriority.ContextIdle, new Action(Prepare));
    // Another always-on-top window (a floating video) may cover the card when it is clicked: stay above it.
    var top = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(1000) }; IntPtr ch = new WindowInteropHelper(card).Handle; int turn = 0; top.Tick += (o, e) => { if (state != St.Live || turn % 4 == 0) SetWindowPos(ch, (IntPtr)(-1), 0, 0, 0, 0, 0x13); }; top.Tick += (o, e) => { if (++turn % 4 == 0 && state == St.Live) Together(true, false); }; top.Start();
    var end = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(100) }; end.Tick += Beat; end.Start();
    Microsoft.Win32.SystemEvents.SessionSwitch += (o, e) => { if (e.Reason == Microsoft.Win32.SessionSwitchReason.SessionLock) Over(state == St.Live ? "disconnected" : "locked", "the screen was locked"); };
    Dispatcher.Run();
  }
}
