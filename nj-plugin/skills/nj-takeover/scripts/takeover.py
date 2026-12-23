"""The Python side of nj-takeover: ask for the mouse and keyboard, check before every input, mark a press, give back.

  import takeover; takeover.ask("Type the draft into LinkedIn", "Chrome", 3); takeover.check(); takeover.end("Draft is ready")
"""
import ctypes
import subprocess
import sys
import time
from ctypes import wintypes
from pathlib import Path

if sys.platform == "win32":  # elsewhere only the self-tests of its callers run
    U = ctypes.WinDLL("user32")
    U.FindWindowW.restype = wintypes.HWND
    U.WindowFromPoint.argtypes, U.WindowFromPoint.restype = [wintypes.POINT], wintypes.HWND
    U.GetAncestor.argtypes, U.GetAncestor.restype = [wintypes.HWND, wintypes.UINT], wintypes.HWND
    U.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.c_void_p]
    U.GetPropW.argtypes, U.GetPropW.restype = [wintypes.HWND, wintypes.LPCWSTR], wintypes.HANDLE
    U.SendMessageTimeoutW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM, wintypes.UINT,
                                      wintypes.UINT, ctypes.c_void_p]
SCRIPT = str(Path(__file__).with_name("takeover.ps1"))


def live():
    """The permission itself: the guard renames this window in the same moment the owner moves, clicks or types."""
    return U.FindWindowW(None, "nj-takeover live")


def check():
    """Before every input. Waits while the owner's hand is on the mouse; ends the program when they took it back."""
    waited = False
    while (h := live()) and U.GetPropW(h, "nj-hold"):
        waited = True
        time.sleep(.015)
    if not live():
        print("STOPPED: the owner has the mouse and keyboard. Do not ask again until they say go on.")
        sys.exit(11)
    return waited  # True: the pointer is where the owner left it, start the move again from there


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


def under(exe):
    """Ends the program unless the window under the pointer belongs to exe. Right before every press: a click lands on whatever is in front."""
    p = wintypes.POINT(); pid = wintypes.DWORD()
    U.GetCursorPos(ctypes.byref(p))
    U.GetWindowThreadProcessId(U.GetAncestor(U.WindowFromPoint(p), 2), ctypes.byref(pid))
    k = ctypes.WinDLL("kernel32"); k.OpenProcess.restype = wintypes.HANDLE
    k.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.c_void_p]; k.CloseHandle.argtypes = [wintypes.HANDLE]
    h = k.OpenProcess(0x1000, False, pid.value); name = ctypes.create_unicode_buffer(1000); size = wintypes.DWORD(1000)
    if h:
        k.QueryFullProcessImageNameW(h, 0, name, ctypes.byref(size)); k.CloseHandle(h)
    if Path(name.value).name.lower() != exe.lower():
        print(f"NOT CLICKED: under the pointer is {Path(name.value).name or 'an unknown program'}, not {exe}")
        sys.exit(14)


def typing():
    """Shows the keyboard form for text that is put in without key events."""
    _send(6)


def end(done=""):
    if live():
        return _run("-End", "-Done", done.replace('"', "'"))[1]


if __name__ == "__main__":
    print("live" if live() else "the owner has the mouse")
