"""The Python side of nj-takeover: ask for the mouse and keyboard, check before every input, mark a press, give back.

  import takeover; takeover.ask("Type the draft into LinkedIn", "Chrome", 3); takeover.check(); takeover.end("Draft is ready")
"""
import ctypes
import subprocess
import sys
from ctypes import wintypes
from pathlib import Path

if sys.platform == "win32":  # elsewhere only the self-tests of its callers run
    U = ctypes.WinDLL("user32")
    U.FindWindowW.restype = wintypes.HWND
    U.SendMessageTimeoutW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM, wintypes.UINT,
                                      wintypes.UINT, ctypes.c_void_p]
SCRIPT = str(Path(__file__).with_name("takeover.ps1"))


def live():
    """The permission itself: the guard renames this window in the same moment the owner moves, clicks or types."""
    return U.FindWindowW(None, "nj-takeover live")


def check():
    if not live():
        print("STOPPED: the owner has the mouse and keyboard. Do not ask again until they say go on.")
        sys.exit(11)


def _run(*args):
    r = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", SCRIPT, *args],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout + r.stderr).strip()


def ask(what, app="", minutes=5, again=False):
    """Returns once the takeover is on; ends the program when it is not. Free when already live.
    again: only after the owner took the mouse back or declined, and then said go on in the chat."""
    if live():
        return
    code, said = _run("-What", what.replace('"', "'"), "-App", app.replace('"', "'"), "-Minutes", str(minutes), *(["-Again"] if again else []))
    if code:
        print("NOT TAKEN: " + said)
        sys.exit(code)
    check()


def _send(cmd, value=0):
    h = live()
    if h:
        U.SendMessageTimeoutW(h, U.RegisterWindowMessageW("nj-takeover"), cmd, value, 2, 500, None)


def mark(x, y, kind=1):
    """Shows a press that made no mouse event. 1 click, 2 double, 3 right. Screen pixels."""
    value = (int(y) & 0xFFFF) << 16 | int(x) & 0xFFFF
    _send(kind, value - (1 << 32) if value >> 31 else value)


def veil(on):
    """Hides the pointer and the card while a screenshot is taken."""
    _send(4 if on else 5)


def end(done=""):
    if live():
        return _run("-End", "-Done", done.replace('"', "'"))[1]


if __name__ == "__main__":
    print("live" if live() else "the owner has the mouse")
