# Put in front of every -Screen job by desk.ps1. Writes a line the moment a window appears on the PC, so a question
# waiting on the screen (quit? save? uninstall?) is seen at once and not after a timeout. Needs $popFile.
Add-Type @"
using System; using System.Collections.Generic; using System.Diagnostics; using System.IO; using System.Runtime.InteropServices; using System.Text; using System.Threading;
public class PopWatch {
 delegate bool EP(IntPtr h, IntPtr l);
 [StructLayout(LayoutKind.Sequential)] struct R { public int L, T, Rr, B; }
 [DllImport("user32.dll")] static extern bool EnumWindows(EP p, IntPtr l);
 [DllImport("user32.dll")] static extern bool EnumChildWindows(IntPtr h, EP p, IntPtr l);
 [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
 [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out R r);
 [DllImport("user32.dll")] static extern IntPtr GetWindow(IntPtr h, uint c);
 [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
 [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
 [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetClassName(IntPtr h, StringBuilder s, int n);
 static string Text(IntPtr h) { var s = new StringBuilder(400); GetWindowText(h, s, 400); return s.ToString(); }
 static List<IntPtr> Now() {
  var r = new List<IntPtr>();
  EnumWindows((h, l) => { R q; if (IsWindowVisible(h) && Text(h).Length > 0 && !Text(h).StartsWith("nj-takeover ") && GetWindowRect(h, out q) && q.Rr - q.L > 100 && q.B - q.T > 50) r.Add(h); return true; }, IntPtr.Zero);
  return r;
 }
 static string Describe(IntPtr h) {
  uint p; GetWindowThreadProcessId(h, out p); string who = "?";
  try { who = Process.GetProcessById((int)p).ProcessName; } catch (ArgumentException) { }   // it closed again already
  var c = new StringBuilder(100); GetClassName(h, c, 100);
  bool asks = GetWindow(h, 4) != IntPtr.Zero || c.ToString() == "#32770";                    // owned by another window, or a Windows dialog
  var says = new StringBuilder();
  if (asks) EnumChildWindows(h, (k, l) => { string t = Text(k); if (t.Length > 0 && says.Length < 300) says.Append(says.Length > 0 ? " | " : "").Append(t); return true; }, IntPtr.Zero);
  return (asks ? "POPUP: " : "NEW WINDOW: ") + "'" + Text(h) + "' from " + who + (says.Length > 0 ? " says: " + says.ToString().Replace("\r", " ").Replace("\n", " ") : "");
 }
 public static void Start(string file) {
  var seen = new HashSet<IntPtr>(Now());
  var t = new Thread(() => { while (true) { foreach (var h in Now()) if (seen.Add(h)) { Thread.Sleep(150); File.AppendAllText(file, Describe(h) + Environment.NewLine, new UTF8Encoding(false)); } Thread.Sleep(300); } });
  t.IsBackground = true; t.Start();
 }
}
"@
[PopWatch]::Start($popFile)
