"""nj-metabypass: drive the owner's own Chrome with real OS mouse and keyboard, at a human pace.

No Playwright, no CDP, no DevTools: the page only ever sees ordinary input events.
Coordinates given to move/click are in the last screenshot's pixels (shot stores its scale).

  human.py lock acquire|release|status
  human.py take "what you will do" [minutes] [--again]   asks the owner with a card; every input needs it (nj-takeover).
                                       --again only after they stopped it and then said go on
  human.py give "what was done"                gives the mouse back
  human.py open <url>                  Chrome, profile "NJ-Meta-Demo", new window
  human.py shot <out.png> [--scale 0.6]
  human.py move X Y | click X Y [--double] | scroll N (neg = up) | key ctrl+l
  human.py type "text" | type-secret <field>   (field from ~/.claude/secrets/instagram.json, never printed)
  human.py wait MIN MAX | clip
  human.py --selftest                  pure checks, moves nothing
"""
import json, math, os, random, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "nj-takeover" / "scripts"))
import takeover  # the card that asks for the mouse and keyboard

STATE = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "nj-metabypass"
LOCK, SCALE_FILE = STATE / "lock.json", STATE / "scale.txt"
SECRETS = Path.home() / ".claude" / "secrets" / "instagram.json"
PROFILE = "NJ-Meta-Demo"
LOCK_TTL = 2 * 3600
NEIGHBOURS = dict(zip("qwertyuiopasdfghjklzxcvbnm", "wqeryutoipsadfhgjklkxzcvbnm"))


def bezier_path(x0, y0, x1, y1, steps, rnd):
    """Curved path with a random control point; ends exactly on the target."""
    dist = math.hypot(x1 - x0, y1 - y0)
    cx = (x0 + x1) / 2 + rnd.uniform(-0.25, 0.25) * dist
    cy = (y0 + y1) / 2 + rnd.uniform(-0.25, 0.25) * dist
    pts = []
    for i in range(1, steps + 1):
        t = i / steps
        t = t * t * (3 - 2 * t)  # ease in-out
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1
        pts.append((round(x), round(y)))
    pts[-1] = (round(x1), round(y1))
    return pts


def keystrokes(text, rnd, typo_rate=0.03):
    """Key sequence with occasional adjacent-key typos fixed by backspace; replays to `text`."""
    seq = []
    for ch in text:
        low = ch.lower()
        if low in NEIGHBOURS and rnd.random() < typo_rate:
            seq += [NEIGHBOURS[low], "\b"]
        seq.append(ch)
    return seq


def replay(seq):
    out = []
    for k in seq:
        out.pop() if k == "\b" else out.append(k)
    return "".join(out)


def lock(action, now=None):
    now = now or time.time()
    STATE.mkdir(parents=True, exist_ok=True)
    held = json.loads(LOCK.read_text()) if LOCK.exists() else None
    live = held and now - held["t"] < LOCK_TTL
    if action == "status":
        return f"held by pid {held['pid']} since {time.ctime(held['t'])}" if live else "free"
    if action == "acquire":
        if live:
            sys.exit(f"REFUSED: another agent holds the Meta account (pid {held['pid']}). One agent at a time.")
        LOCK.write_text(json.dumps({"pid": os.getppid(), "t": now}))
        return "acquired"
    if action == "release":
        LOCK.unlink(missing_ok=True)
        return "released"
    sys.exit("lock acquire|release|status")


def need_lock():
    if not (LOCK.exists() and time.time() - json.loads(LOCK.read_text())["t"] < LOCK_TTL):
        sys.exit("REFUSED: take the lock first (human.py lock acquire).")


def gui():
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
    import pyautogui
    pyautogui.FAILSAFE = True  # slam the mouse into a corner to stop
    pyautogui.PAUSE = 0
    return pyautogui


def to_screen(x, y):
    s = float(SCALE_FILE.read_text()) if SCALE_FILE.exists() else 1.0
    return x / s, y / s


def human_move(pg, x, y, rnd):
    x0, y0 = pg.position()
    dist = math.hypot(x - x0, y - y0)
    dur = min(1.4, 0.25 + dist / 1800) * rnd.uniform(0.85, 1.25)
    steps = max(8, int(dur * 60))
    for px, py in bezier_path(x0, y0, x, y, steps, rnd):
        if takeover.check():
            return human_move(pg, x, y, rnd)  # from where the owner left it, not a jump back
        pg.moveTo(px, py)
        time.sleep(dur / steps)
    time.sleep(rnd.uniform(0.08, 0.3))


def type_seq(pg, seq, rnd):
    for k in seq:
        takeover.check()
        pg.press("backspace") if k == "\b" else pg.write(k)
        time.sleep(rnd.uniform(0.07, 0.22) + (rnd.uniform(0.2, 0.6) if k == " " and rnd.random() < 0.15 else 0))


def selftest():
    rnd = random.Random(7)
    p = bezier_path(0, 0, 500, 300, 30, rnd)
    assert p[-1] == (500, 300) and len(p) == 30, p[-1]
    assert max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(p, p[1:])) < 120, "jumpy path"
    for text in ["hello world", "Hello There 9", "ux rules", ""]:
        seq = keystrokes(text, random.Random(1), typo_rate=0.5)
        assert replay(seq) == text, (text, seq)
    assert "\b" in keystrokes("qwertyuiop", random.Random(2), typo_rate=0.9)
    global LOCK, STATE
    import tempfile
    STATE = Path(tempfile.mkdtemp()); LOCK = STATE / "lock.json"
    assert lock("acquire", now=1000) == "acquired"
    try:
        lock("acquire", now=1500); raise AssertionError("second agent got the lock")
    except SystemExit as e:
        assert "REFUSED" in str(e)
    assert lock("acquire", now=1000 + LOCK_TTL + 1) == "acquired", "stale lock not reclaimed"
    assert lock("release") == "released" and lock("status") == "free"
    print("selftest PASS: path, typos, lock")


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return
    if a[0] == "--selftest":
        return selftest()
    if a[0] == "lock":
        return print(lock(a[1]))
    if a[0] == "clip":
        import pyperclip
        return print(pyperclip.paste())
    if a[0] == "wait":
        return time.sleep(random.uniform(float(a[1]), float(a[2])))
    need_lock()
    rnd = random.Random()
    if a[0] == "take":
        return takeover.ask(a[1], "Chrome", int(a[2]) if len(a) > 2 and a[2].isdigit() else 15, "--again" in a)
    if a[0] == "give":
        return print(takeover.end(a[1] if len(a) > 1 else ""))
    if a[0] in ("move", "click", "scroll", "key", "type", "type-secret"):
        takeover.check()
    if a[0] == "open":
        import psutil
        free = psutil.virtual_memory().available / 2**30
        if free < 3:
            sys.exit(f"REFUSED: {free:.1f} GB free RAM, Chrome needs 3 GB (house rule).")
        subprocess.Popen(["cmd", "/c", "start", "", "chrome", f"--profile-directory={PROFILE}", "--new-window", a[1]])
        return print("opened")
    pg = gui()
    if a[0] == "shot":
        from PIL import ImageGrab
        scale = float(a[a.index("--scale") + 1]) if "--scale" in a else 0.6
        takeover.veil(True)
        img = ImageGrab.grab(all_screens=False)
        takeover.veil(False)
        img = img.resize((round(img.width * scale), round(img.height * scale)))
        img.save(a[1]); SCALE_FILE.write_text(str(scale))
        return print(f"{a[1]} {img.width}x{img.height} scale={scale}")
    if a[0] in ("move", "click"):
        x, y = to_screen(float(a[1]), float(a[2]))
        x, y = round(x + rnd.uniform(-2, 2)), round(y + rnd.uniform(-2, 2))
        human_move(pg, x, y, rnd)
        if a[0] == "click":
            for _ in range(2 if "--double" in a else 1):
                takeover.check()
                if math.dist(pg.position(), (x, y)) > 3:  # the owner bumped the mouse: never click beside the target
                    human_move(pg, x, y, rnd); takeover.check()
                takeover.under("chrome.exe")
                pg.mouseDown(); time.sleep(rnd.uniform(0.05, 0.13)); pg.mouseUp(); time.sleep(rnd.uniform(0.08, 0.16))
        return
    if a[0] == "scroll":
        n = int(a[1])
        for _ in range(abs(n)):
            takeover.check()
            pg.scroll(-120 if n > 0 else 120); time.sleep(rnd.uniform(0.12, 0.45))
        return
    if a[0] == "key":
        time.sleep(rnd.uniform(0.1, 0.3)); pg.hotkey(*a[1].split("+")); return
    if a[0] == "type":
        return type_seq(pg, keystrokes(a[1], rnd), rnd)
    if a[0] == "type-secret":
        value = json.loads(SECRETS.read_text(encoding="utf-8"))[a[1]]
        type_seq(pg, keystrokes(value, rnd, typo_rate=0.02), rnd)
        return print(f"typed {a[1]} ({len(value)} chars)")
    sys.exit(f"unknown command {a[0]}")


if __name__ == "__main__":
    main(sys.argv[1:])
