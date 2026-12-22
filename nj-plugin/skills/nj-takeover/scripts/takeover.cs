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
  // A bump is forgiven; a push (120 px in 0.4 s) or a slow deliberate move (300 px in 3 s) is not.
  public class Motion {
    readonly List<KeyValuePair<long, double>> q = new List<KeyValuePair<long, double>>(); readonly double scale;
    public Motion(double s) { scale = s; }
    public bool Add(long ms, double px) {
      q.Add(new KeyValuePair<long, double>(ms, px)); q.RemoveAll(e => ms - e.Key > 3000);
      return q.Where(e => ms - e.Key <= 400).Sum(e => e.Value) > 120 * scale || q.Sum(e => e.Value) > 300 * scale;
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
  static IntPtr gate; static HwndSource gateSource; static Hook mouseProc, keyProc; static Motion motion; static PT lastRemote; static bool haveRemote;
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
      File.AppendAllText(System.IO.Path.Combine(dir, "log.txt"), t + "  " + st + (why == "" ? "" : ": " + why) + (st == "disconnected" ? "  " + seen : "") + "  |  " + what.Replace("\r", " ").Replace("\n", " ") + Environment.NewLine, Encoding.UTF8);
    }
  }

  // ---------- guard thread ----------
  static void Over(string st, string why) {   // any thread; only the first caller wins
    lock (heldKeys) { if (state == St.Over) return; state = St.Over; }
    SetWindowText(gate, "nj-takeover over");
    ThreadPool.QueueUserWorkItem(z => {
      // The screen server cannot look at the permission, so it goes. Its task first, or Windows would start it again a minute later.
      if (mcp && st != "ended") try {
        using (var q = Process.Start(new ProcessStartInfo("schtasks.exe", "/End /TN \"nj-employee screen\"") { UseShellExecute = false, CreateNoWindow = true })) q.WaitForExit(3000);
        foreach (var p in Process.GetProcessesByName("windows-mcp")) p.Kill();
      } catch (Exception e) { lock (pen) File.AppendAllText(System.IO.Path.Combine(dir, "log.txt"), "stopping windows-mcp: " + e.Message + Environment.NewLine); }
      uint[] ks, bs; lock (heldKeys) { ks = heldKeys.ToArray(); bs = heldButtons.ToArray(); }
      foreach (uint b in bs) mouse_event(b, 0, 0, 0, (UIntPtr)Tag);
      foreach (uint k in ks) keybd_event((byte)k, 0, 2, (UIntPtr)Tag);
      Say(st, why); ui.BeginInvoke(new Action(() => ShowOver(st, why)));
    });
  }
  static IntPtr OnMouse(int n, IntPtr w, IntPtr l) {
    if (n >= 0) {
      var m = (MS)Marshal.PtrToStructure(l, typeof(MS)); int msg = (int)w; long now = clock.ElapsedMilliseconds; seenTick = Environment.TickCount;
      if (IsOwner((m.flags & 1) != 0, (long)m.extra)) {
        lastOwner = now; if (state == St.Live) seen = "[mouse 0x" + msg.ToString("X") + " flags " + m.flags + " mark " + (long)m.extra + "]";
        if (state == St.Live) {
          if (msg == 0x200) {
            PT c; bool remote = (m.flags & 1) != 0;   // a remote view sends places, not moves: compare with its own last place
            if (remote) { c = haveRemote ? lastRemote : m.pt; lastRemote = m.pt; haveRemote = true; } else GetCursorPos(out c);
            if (motion.Add(now, Math.Sqrt(Math.Pow(m.pt.X - c.X, 2) + Math.Pow(m.pt.Y - c.Y, 2)))) Over("disconnected", "you moved the mouse");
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
        } else if (msg == 0x202 || msg == 0x205) { lock (heldKeys) heldButtons.Remove(msg == 0x202 ? 4u : 0x10u); ui.BeginInvoke(new Action(() => Press(false))); }
      }
    }
    return CallNextHookEx(IntPtr.Zero, n, w, l);
  }
  static IntPtr OnKey(int n, IntPtr w, IntPtr l) {
    if (n >= 0) {
      var k = (KB)Marshal.PtrToStructure(l, typeof(KB)); bool down = (int)w == 0x100 || (int)w == 0x104; long now = clock.ElapsedMilliseconds; seenTick = Environment.TickCount;
      if (IsOwner((k.flags & 0x10) != 0, (long)k.extra)) {
        lastOwner = now; if (state == St.Live) seen = "[key flags " + k.flags + " mark " + (long)k.extra + "]";
        if (down && k.vk == 0x1B && (state == St.Asking || state == St.Settling)) Over("declined", "you pressed Esc");
        else if (down && state == St.Live && !(k.vk >= 0xAD && k.vk <= 0xB7)) Over("disconnected", "you pressed a key");   // volume and media keys are not a stop
      } else if (state == St.Live) { lastAgent = now; lock (heldKeys) { if (down) heldKeys.Add(k.vk); else heldKeys.Remove(k.vk); } }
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
      else if (c == 4 || c == 5) { ui.Invoke(new Action(() => Veil(c == 4))); DwmFlush(); DwmFlush(); }            // our own screenshots stay clean
      return (IntPtr)1;
    });
    mouseProc = OnMouse; keyProc = OnKey; IntPtr mod = GetModuleHandle(null);
    IntPtr a = SetWindowsHookEx(14, mouseProc, mod, 0), b = SetWindowsHookEx(13, keyProc, mod, 0);
    if (a == IntPtr.Zero || b == IntPtr.Zero) gate = IntPtr.Zero;    // no guard, no takeover
    ((ManualResetEvent)ready).Set(); Dispatcher.Run();
    UnhookWindowsHookEx(a); UnhookWindowsHookEx(b);
  }

  // ---------- identity ----------
  static Brush B(string c) { var b = new SolidColorBrush((Color)ColorConverter.ConvertFromString(c)); b.Freeze(); return b; }
  static readonly Brush Night = B("#13100E"), Line = B("#4A4038"), Ink = B("#F3EEE7"), Muted = B("#B5ABA0"), Amber = B("#F2A93B");
  static FontFamily Face(string name) {
    foreach (string d in new[] { Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData) + "\\Microsoft\\Windows\\Fonts\\", Environment.GetFolderPath(Environment.SpecialFolder.Fonts) + "\\" })
      if (Directory.Exists(d) && Directory.GetFiles(d, "thmanyah*").Length > 0) return new FontFamily(new Uri(d), "./#" + name + ", Segoe UI");
    return new FontFamily("Segoe UI");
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
      var p = mk(Ink); if (writes) p.Visibility = Visibility.Hidden; list.Add(new Stroke1 { P = p, Len = len, W = w }); sum += len;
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
  static Window card, follower; static Border face; static TextBlock count, left; static double wait; static long askedAt; static bool still; static double dpi = 1;
  static Window Glass(double w, double h) {
    return new Window { WindowStyle = WindowStyle.None, AllowsTransparency = true, Background = Brushes.Transparent, ShowInTaskbar = false, Topmost = true, ShowActivated = false, Focusable = false, ResizeMode = ResizeMode.NoResize, Width = w, Height = h, UseLayoutRounding = true };
  }
  static void Through(Window w, bool on) {
    IntPtr h = new WindowInteropHelper(w).Handle; int s = GetWindowLong(h, -20) | 0x80 | 0x08000000;
    SetWindowLong(h, -20, on ? s | 0x20 : s & ~0x20);
  }
  static Button Btn(string s, bool main, Action go) {
    var t = T(s, sans, 14, main ? Night : Ink, FontWeights.Bold); t.TextWrapping = TextWrapping.NoWrap; t.HorizontalAlignment = HorizontalAlignment.Center; t.VerticalAlignment = VerticalAlignment.Center;
    var b = new Button { Content = t, Height = 40, Focusable = false, Cursor = System.Windows.Input.Cursors.Hand };
    var bg = new FrameworkElementFactory(typeof(Border)); bg.SetValue(Border.CornerRadiusProperty, new CornerRadius(9)); bg.SetValue(Border.BackgroundProperty, main ? Amber : Night);
    bg.SetValue(Border.BorderBrushProperty, main ? Amber : Line); bg.SetValue(Border.BorderThicknessProperty, new Thickness(1.2)); bg.AppendChild(new FrameworkElementFactory(typeof(ContentPresenter)));
    b.Template = new ControlTemplate(typeof(Button)) { VisualTree = bg };
    b.MouseEnter += (o, e) => b.Opacity = .86; b.MouseLeave += (o, e) => b.Opacity = 1;
    System.Windows.Automation.AutomationProperties.SetName(b, s); b.Click += (o, e) => go(); return b;
  }
  static void Fill(UIElement content, double width) {
    face.Child = content; face.Width = width; card.SizeToContent = SizeToContent.WidthAndHeight; card.UpdateLayout(); Seat();
    if (!still) face.BeginAnimation(UIElement.OpacityProperty, new DoubleAnimation(.2, 1, TimeSpan.FromMilliseconds(160)));
  }
  static System.Windows.Forms.Screen screen;
  static void Seat() { var a = screen.WorkingArea; card.Left = a.Right / dpi - card.ActualWidth - 8; card.Top = a.Bottom / dpi - card.ActualHeight - 8; }
  static void ShowAsk() {
    var g = new StackPanel(); var top = new Grid();
    var sig = Signature(150, true); count = T("", display, 38, Amber, FontWeights.Bold); count.HorizontalAlignment = HorizontalAlignment.Right; count.VerticalAlignment = VerticalAlignment.Center;
    if (sig != null) top.Children.Add(sig); else { top.Children.Add(T("AGENT", sans, 12, Amber, FontWeights.Bold)); }
    top.Children.Add(count); g.Children.Add(top);
    if (sig == null) { bar = new Rectangle { Height = 3, Fill = Amber, HorizontalAlignment = HorizontalAlignment.Left, Width = 1 }; g.Children.Add(bar); }
    var h = T(L("Claude is taking your mouse", "كلود سيستلم الفأرة"), display, 20, Ink, FontWeights.Bold); h.Margin = new Thickness(0, 12, 0, 0); g.Children.Add(h);
    var w = T(what, text, 15, Ink, FontWeights.Normal); w.Margin = new Thickness(0, 6, 0, 0); w.MaxHeight = 88; w.TextTrimming = TextTrimming.WordEllipsis; g.Children.Add(w);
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
    SetWindowText(gate, "nj-takeover live"); pen1 = null; bar = null;
    var g = new StackPanel { Orientation = Orientation.Horizontal }; var sig = Signature(62, false); if (sig != null) { sig.Margin = new Thickness(0, 0, 14, 0); sig.VerticalAlignment = VerticalAlignment.Center; g.Children.Add(sig); }
    var v = new StackPanel(); left = T("", sans, 13, Ink, FontWeights.Bold); v.Children.Add(left); v.Children.Add(T(L("Move the mouse to take it back", "حرّك الفأرة لتستعيدها"), sans, 11, Muted, FontWeights.Normal)); g.Children.Add(v);
    Fill(g, double.NaN); Through(card, true); BuildFollower(); Say("live", grantWhy);
  }
  static void ShowOver(string st, string why) {
    if (follower != null) { follower.Close(); follower = null; }
    if (st == "declined" || st == "locked") { ui.InvokeShutdown(); return; }
    string done = ""; string f = System.IO.Path.Combine(dir, "end-" + id + ".txt"); if (File.Exists(f)) { done = File.ReadAllText(f, Encoding.UTF8).Trim(); File.Delete(f); }
    var g = new StackPanel(); g.Children.Add(T(L("The mouse is yours", "الفأرة لك"), display, 20, Ink, FontWeights.Bold));
    string body = st == "ended" ? (done != "" ? done : L("Claude has finished.", "انتهى كلود."))
      : st == "expired" ? L("The time is up. Claude stopped.", "انتهى الوقت وتوقف كلود.") : st == "idle" ? L("Claude was not using it.", "لم يكن كلود يستخدمها.")
      : L("Claude stopped at once: " + why + ". Write «continue» in the chat to let it go on.", "توقف كلود فوراً. اكتب «كمّل» في المحادثة ليتابع.");
    var t = T(body, text, 14, Ink, FontWeights.Normal); t.Margin = new Thickness(0, 6, 0, 0); g.Children.Add(t); Fill(g, 340);
    var q = new DispatcherTimer { Interval = TimeSpan.FromSeconds(st == "disconnected" ? 6 : 3.5) }; q.Tick += (o, e) => ui.InvokeShutdown(); q.Start();
  }

  // ---------- pointer ----------
  const double CX = 160, CY = 120; static Canvas stage; static Path arc; static Border tag; static TranslateTransform tagMove; static ScaleTransform press; static double sx, sy; static IntPtr followHwnd; static Point pinned; static long pinnedUntil;
  static System.Windows.Media.Effects.Effect Edge() { return new System.Windows.Media.Effects.DropShadowEffect { Color = Color.FromRgb(0x13, 0x10, 0x0E), BlurRadius = 5, ShadowDepth = 0 }; }
  static void BuildFollower() {
    follower = Glass(CX * 2, CY * 2); follower.Title = "nj-takeover pointer"; stage = new Canvas { FlowDirection = FlowDirection.LeftToRight }; follower.Content = stage;
    press = new ScaleTransform(1, 1, CX, CY); var ring = new Canvas { RenderTransform = press };
    ring.Children.Add(new Path { Data = new EllipseGeometry(new Point(CX, CY), 21, 21), Stroke = Night, StrokeThickness = 6, Opacity = .6 });
    arc = new Path { Stroke = Amber, StrokeThickness = 3, StrokeStartLineCap = PenLineCap.Round, StrokeEndLineCap = PenLineCap.Round }; ring.Children.Add(arc); stage.Children.Add(ring);
    var row = new StackPanel { Orientation = Orientation.Horizontal }; var sig = Signature(54, false); if (sig != null) { sig.Margin = new Thickness(0, 0, 7, 0); row.Children.Add(sig); }
    var t = T("AGENT", sans, 10, Amber, FontWeights.Bold); t.VerticalAlignment = VerticalAlignment.Center; row.Children.Add(t);
    tagMove = new TranslateTransform(); tag = new Border { Background = Night, BorderBrush = Line, BorderThickness = new Thickness(1), CornerRadius = new CornerRadius(8), Padding = new Thickness(8, 4, 8, 4), Child = row, RenderTransform = tagMove };
    stage.Children.Add(tag); PT p; GetCursorPos(out p); sx = p.X; sy = p.Y; follower.Left = -9999; follower.Top = -9999; follower.Show(); followHwnd = new WindowInteropHelper(follower).Handle; Through(follower, true); Frame(null, null);
  }
  static void Arc(double part) {
    part = Math.Max(.004, Math.Min(.9999, part)); double a = part * 2 * Math.PI; var g = new StreamGeometry();
    using (var c = g.Open()) { c.BeginFigure(new Point(CX, CY - 21), false, false); c.ArcTo(new Point(CX + 21 * Math.Sin(a), CY - 21 * Math.Cos(a)), new Size(21, 21), 0, part > .5, SweepDirection.Clockwise, true, false); } g.Freeze(); arc.Data = g;
  }
  static void Press(bool on) { if (press != null) press.ScaleX = press.ScaleY = on ? .72 : 1; }
  static void MarkAt(int kind, int x, int y) { pinned = new Point(x, y); pinnedUntil = clock.ElapsedMilliseconds + 700; Frame(null, null); Mark(kind); Press(false); }
  // Told apart by shape, not colour: a disc bursts out, two rings follow each other, four corners close in.
  static void Mark(int kind) {
    if (follower == null) return; if (kind != 3) Press(true);
    if (kind == 1) Pop(new Ellipse { Fill = Amber }, 34, .25, 1, 0, .8);
    else if (kind == 2) { foreach (var e in stage.Children.OfType<Ellipse>().ToArray()) stage.Children.Remove(e); Pop(new Ellipse { Stroke = Amber, StrokeThickness = 4 }, 34, .4, 1, 0, 1); Pop(new Ellipse { Stroke = Ink, StrokeThickness = 4 }, 54, .4, 1, 90, 1); }
    else if (kind == 3) Pop(new Path { Stroke = Amber, StrokeThickness = 4, StrokeStartLineCap = PenLineCap.Round, StrokeEndLineCap = PenLineCap.Round, Data = Geometry.Parse("M0,18 L0,0 L18,0 M66,0 L84,0 L84,18 M84,66 L84,84 L66,84 M18,84 L0,84 L0,66") }, 42, 1.25, .72, 0, 1);
  }
  static void Pop(Shape s, double r, double from, double to, int delay, double opacity) {
    s.Width = s.Height = r * 2; if (s is Path) { s.Width = s.Height = double.NaN; } s.Effect = Edge(); s.Opacity = 0; var z = new ScaleTransform(still ? to : from, still ? to : from, r, r); s.RenderTransform = z;
    Canvas.SetLeft(s, CX - r); Canvas.SetTop(s, CY - r); stage.Children.Insert(0, s);
    var at = TimeSpan.FromMilliseconds(delay); var ease = new CubicEase { EasingMode = EasingMode.EaseOut };
    if (!still) { var m = new DoubleAnimation(from, to, TimeSpan.FromMilliseconds(260)) { BeginTime = at, EasingFunction = ease }; z.BeginAnimation(ScaleTransform.ScaleXProperty, m); z.BeginAnimation(ScaleTransform.ScaleYProperty, m); }
    var o = new DoubleAnimationUsingKeyFrames { BeginTime = at };
    o.KeyFrames.Add(new DiscreteDoubleKeyFrame(opacity, TimeSpan.Zero)); o.KeyFrames.Add(new LinearDoubleKeyFrame(opacity, TimeSpan.FromMilliseconds(240))); o.KeyFrames.Add(new LinearDoubleKeyFrame(0, TimeSpan.FromMilliseconds(480)));
    o.Completed += (a, b) => stage.Children.Remove(s); s.BeginAnimation(UIElement.OpacityProperty, o);
  }
  static void Veil(bool on) { if (follower != null) follower.Opacity = on ? 0 : 1; card.Opacity = on ? 0 : 1; }

  // ---------- clockwork ----------
  // Decisions run on a timer, not on drawing: nothing is drawn while the display sleeps.
  static void Beat(object o, EventArgs e) {
    long now = clock.ElapsedMilliseconds;
    if (state == St.Asking && now - askedAt >= wait * 1000) { if (silenceIsYes) Settle("no answer in " + wait + " s", 15000); else Over("declined", "no answer in " + wait + " s"); }
    else if (state == St.Settling) { if (now - lastOwner > 600 || now - settleFrom > settleMax) GoLive(); }   // never start in the middle of the owner's word or drag
    else if (state == St.Live) {
      if (File.Exists(System.IO.Path.Combine(dir, "end-" + id + ".txt"))) Over("ended", "");
      else if (now - liveAt >= minutes * 60000L) Over("expired", "the time is up");
      else if (now - lastAgent > IdleEndsMs) Over("idle", "nothing was done for 2 minutes");
      // Windows had input that the guard never saw (a window with more rights is in front, or the hook was dropped): blind means stop.
      var li = new LII { s = 8 }; GetLastInputInfo(ref li); blind = unchecked((int)li.t - seenTick) > 1000 ? blind + 1 : 0;
      if (blind >= 3) { seen = "[unseen input]"; Over("disconnected", "the guard could not see the input"); }
    }
  }
  static void Frame(object o, EventArgs e) {
    long now = clock.ElapsedMilliseconds;
    if (state == St.Asking) {
      double part = Math.Min(1, (now - askedAt) / 1000.0 / wait);
      Write(part); string n = Math.Ceiling(wait * (1 - part)).ToString(); if (count.Text != n) count.Text = n;
    } else if (state == St.Live && follower != null) {
      long all = minutes * 60000L, rest = Math.Max(0, all - (now - liveAt));
      string s = L("Claude has the mouse  ", "الفأرة مع كلود  ") + (rest / 60000) + ":" + (rest / 1000 % 60).ToString("00"); if (left.Text != s) { left.Text = s; card.UpdateLayout(); Seat(); }
      PT p; GetCursorPos(out p); if (now < pinnedUntil) { p.X = (int)pinned.X; p.Y = (int)pinned.Y; }
      SetWindowPos(followHwnd, (IntPtr)(-1), (int)(p.X - CX * dpi), (int)(p.Y - CY * dpi), 0, 0, 0x11);
      double pull = still ? 1 : .2; sx += (p.X - sx) * pull; sy += (p.Y - sy) * pull;
      var b = System.Windows.Forms.Screen.FromPoint(new System.Drawing.Point(p.X, p.Y)).Bounds; double w = tag.ActualWidth, h = tag.ActualHeight;
      bool flipX = p.X + (24 + w) * dpi > b.Right, flipY = p.Y + (24 + h) * dpi > b.Bottom;
      tagMove.X = CX + (flipX ? -20 - w : 20) + Math.Max(-22, Math.Min(22, (sx - p.X) / dpi)); tagMove.Y = CY + (flipY ? -20 - h : 20) + Math.Max(-22, Math.Min(22, (sy - p.Y) / dpi)); Arc((double)rest / all);
    }
  }

  public static void Run(string home, string folder, string reqId, string task, string where, int mins, bool stopMcp, double seconds, bool yes) {
    silenceIsYes = yes;
    AppDomain.CurrentDomain.SetData("nj-home", home); dir = folder; id = reqId; what = task; app = where; minutes = mins; mcp = stopMcp; ar = Regex.IsMatch(what, "[\u0600-\u06FF]");
    if (Locked()) { Say("locked", "the screen is locked"); return; }
    var li = new LII { s = 8 }; GetLastInputInfo(ref li); bool busy = unchecked((uint)Environment.TickCount - li.t) < 2000; wait = seconds > 0 ? seconds : busy ? 12 : 7;
    var ready = new ManualResetEvent(false); var t = new Thread(Guard) { IsBackground = true }; t.SetApartmentState(ApartmentState.STA); ui = Dispatcher.CurrentDispatcher; t.Start(ready); ready.WaitOne();
    if (gate == IntPtr.Zero) { Say("failed", "the guard could not start"); return; }
    Say("asking", ""); still = !SystemParameters.ClientAreaAnimation; display = Face("Thmanyah Serif Display"); text = Face("Thmanyah Serif Text"); sans = Face("Thmanyah Sans");
    PT p; GetCursorPos(out p); screen = System.Windows.Forms.Screen.FromPoint(new System.Drawing.Point(p.X, p.Y));
    card = Glass(400, 200); card.Title = "nj-takeover card"; card.FlowDirection = ar ? FlowDirection.RightToLeft : FlowDirection.LeftToRight;
    face = new Border { Background = Night, BorderBrush = Line, BorderThickness = new Thickness(1), CornerRadius = new CornerRadius(16), Padding = new Thickness(22, 18, 22, 18), Margin = new Thickness(14), Effect = new System.Windows.Media.Effects.DropShadowEffect { BlurRadius = 14, ShadowDepth = 3, Opacity = .45 } };
    card.Content = face; card.Left = -9999; card.Top = -9999; card.Show(); Through(card, false); dpi = PresentationSource.FromVisual(card).CompositionTarget.TransformToDevice.M11;
    ShowAsk(); askedAt = clock.ElapsedMilliseconds;
    CompositionTarget.Rendering += Frame;
    // Another always-on-top window (a floating video) may cover the card when it is clicked: stay above it.
    var top = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(200) }; IntPtr ch = new WindowInteropHelper(card).Handle; top.Tick += (o, e) => SetWindowPos(ch, (IntPtr)(-1), 0, 0, 0, 0, 0x13); top.Start();
    var end = new DispatcherTimer { Interval = TimeSpan.FromMilliseconds(100) }; end.Tick += Beat; end.Start();
    Microsoft.Win32.SystemEvents.SessionSwitch += (o, e) => { if (e.Reason == Microsoft.Win32.SessionSwitchReason.SessionLock) Over(state == St.Live ? "disconnected" : "locked", "the screen was locked"); };
    Dispatcher.Run();
  }
}
