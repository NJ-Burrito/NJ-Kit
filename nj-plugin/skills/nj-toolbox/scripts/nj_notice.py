#!/usr/bin/env python3
"""One line on every use of an NJ-Kit plugin skill: the installed version, and the newer one when there is one.

A Claude Code hook (stdin = the hook's JSON), built to cost nothing: it only reads one small file and prints. It never waits for the
network. When the saved answer is older than 6 hours it starts a separate process that asks GitHub, and the next use shows the result.
It sends nothing about you and stays silent on any error. Turn it off with NJ_KIT_NOTICE=off.

    nj_notice.py              # the hook: PreToolUse on Skill, and UserPromptExpansion for a typed /nj-kit:<skill>
    nj_notice.py --refresh    # the background part: ask GitHub once, save the answer
    nj_notice.py --selftest   # offline
"""
import json
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.github.com/repos/NJ-Burrito/NJ-Kit/releases?per_page=30"
NOTES = "https://github.com/NJ-Burrito/NJ-Kit/releases"
FRESH, RETRY = 6 * 3600, 1800


def cache_file():
    return os.path.join(os.environ.get("NJ_KIT_CACHE") or os.path.join(os.path.expanduser("~"), ".cache", "nj-kit"), "latest.json")


def number(text):
    """'v3.27.0' -> (3, 27, 0). Anything else -> None, so text from the network is never shown."""
    m = re.fullmatch(r"v?(\d{1,4})\.(\d{1,4})\.(\d{1,4})", str(text or "").strip())
    return tuple(map(int, m.groups())) if m else None


def newest(tags):
    """The highest vX.Y.Z; other releases (assets) do not count."""
    found = [n for n in map(number, tags) if n]
    return max(found) if found else None


def skill_of(event):
    """The skill this event is about, or None when it is not one of the plugin's ('nj-kit:<name>')."""
    m = re.fullmatch(r"/?nj-kit:([a-z0-9-]+)", str((event.get("tool_input") or {}).get("skill") or event.get("command_name") or ""))
    return m.group(1) if m else None


def load():
    try:
        with open(cache_file(), encoding="utf-8") as f:
            seen = json.load(f)
        return seen if isinstance(seen, dict) else {}
    except (OSError, ValueError):
        return {}


def save(seen):
    path = cache_file()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(f"{path}.{os.getpid()}", "w", encoding="utf-8") as f:
        json.dump(seen, f)
    os.replace(f"{path}.{os.getpid()}", path)


def due(seen, now):
    """Is it time to ask GitHub again? Marked before asking, so ten skills in a row start one request."""
    at = seen.get("at")
    return not isinstance(at, (int, float)) or not 0 <= now - at < (FRESH if seen.get("ok") else RETRY)


def refresh_in_background():
    import subprocess
    quiet = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL, "close_fds": True}
    if os.name == "nt":
        quiet["creationflags"] = 0x08000000 | 0x00000200  # no window, own process group
    else:
        quiet["start_new_session"] = True
    subprocess.Popen([sys.executable, os.path.abspath(__file__), "--refresh"], **quiet)


def refresh():
    import urllib.request
    req = urllib.request.Request(API, headers={"User-Agent": "nj-kit-notice"})
    with urllib.request.urlopen(req, timeout=10) as r:
        top = newest(x.get("tag_name") for x in json.load(r) if not x.get("prerelease") and not x.get("draft"))
    if top:
        save({**load(), "at": time.time(), "ok": True, "version": ".".join(map(str, top))})


def answer(event, have, seen):
    """What the hook prints. The note for Claude comes once per session, and only when an update is out."""
    skill, new, v = skill_of(event), number(seen.get("version")), ".".join(map(str, have))
    if not new or new <= have:
        return {"systemMessage": f"NJ-Kit {v} ({skill})" + (", up to date" if new else "")}, False
    n = ".".join(map(str, new))
    out = {"systemMessage": f"NJ-Kit {v} ({skill}). Update available: {n}. What changed: {NOTES}"}
    if seen.get("told") == [event.get("session_id"), n]:
        return out, False
    out["hookSpecificOutput"] = {"hookEventName": event.get("hook_event_name", "PreToolUse"), "additionalContext": (
        f"NJ-Kit {v} is installed, {n} is out. Finish the user's task first; then tell them in one line and offer to update. Only after a "
        "yes run `claude plugin marketplace update nj-kit`, then `claude plugin update nj-kit@nj-kit`, and ask them to type /reload-plugins.")}
    return out, n


def main():
    if os.environ.get("NJ_KIT_NOTICE", "").lower() in ("off", "0", "no"):
        return
    event = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
    with open(os.path.join(HERE, "VERSION"), encoding="utf-8") as f:
        have = number(f.read())
    if not skill_of(event) or not have:
        return
    seen, now = load(), time.time()
    out, told = answer(event, have, seen)
    print(json.dumps(out), flush=True)
    ask = due(seen, now)
    if ask:
        seen.update(at=now, ok=False)
    if told:
        seen["told"] = [event.get("session_id"), told]
    if ask or told:
        save(seen)
    if ask:
        refresh_in_background()


def selftest():
    assert number("v3.27.0") == (3, 27, 0) and number("3.27.0; rm") is None and number(None) is None
    assert newest(["assets-v1", "v3.9.0", "v3.27.0", None]) == (3, 27, 0) and newest(["assets-v1"]) is None
    use = {"session_id": "a", "tool_input": {"skill": "nj-kit:nj-chart"}}
    assert skill_of(use) == "nj-chart" == skill_of({"command_name": "/nj-kit:nj-chart"}) == skill_of({"command_name": "nj-kit:nj-chart"})
    assert skill_of({"tool_input": {"skill": "pdf"}}) is None and skill_of({"command_name": "nj-kit:x y"}) is None and skill_of({}) is None
    assert due({}, 9e9) and not due({"at": 100, "ok": True}, 100 + FRESH - 1) and due({"at": 100, "ok": True}, 100 + FRESH)
    assert not due({"at": 100, "ok": False}, 100 + RETRY - 1) and due({"at": 100, "ok": False}, 100 + RETRY) and due({"at": 500, "ok": True}, 100)
    out, told = answer(use, (3, 27, 0), {"version": "3.28.0"})
    assert "3.28.0" in out["systemMessage"] and "Only after a yes" in out["hookSpecificOutput"]["additionalContext"] and told == "3.28.0"
    again, told = answer(use, (3, 27, 0), {"version": "3.28.0", "told": ["a", "3.28.0"]})
    assert "3.28.0" in again["systemMessage"] and "hookSpecificOutput" not in again and told is False
    assert answer(use, (3, 27, 0), {"version": "3.27.0"})[0] == {"systemMessage": "NJ-Kit 3.27.0 (nj-chart), up to date"}
    assert answer(use, (3, 27, 0), {})[0] == {"systemMessage": "NJ-Kit 3.27.0 (nj-chart)"}
    print("PASS selftest")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        try:
            refresh() if "--refresh" in sys.argv else main()
        except Exception:  # best-effort: a notice must never stand between the user and a skill
            pass
