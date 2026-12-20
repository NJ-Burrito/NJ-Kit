#!/usr/bin/env python3
"""one.py - run many commands in ONE shell process, with every guard hook, and print only what matters.

  python one.py <<'CMDS'            one command per line
  git status --short
  grep -rn TODO src | head
  CMDS

Multi-line commands: put a line `---` between commands. State carries over (cd, variables), like one terminal.
  --shell bash|pwsh   (default bash)      --stop      stop at the first failure
  --timeout 110       seconds, whole batch   --lines 40  lines shown per command (a failure shows twice that)
  --selftest

Before anything runs, the whole batch goes through the PreToolUse hooks in the user's and the project's
Claude Code settings that cover the Bash (or PowerShell) tool, exactly as if it had been typed there.
One refusal, or a hook that cannot answer, and nothing runs (exit 2).
Exit 0 = every command succeeded; 1 = one failed; 124 = timeout.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

MARK = "\x1eONE"


def split(text):
    """Commands of a batch: blocks between `---` lines, or else one per non-empty line."""
    lines = text.replace("\r\n", "\n").split("\n")
    if any(l.strip() == "---" for l in lines):
        blocks = re.split(r"(?m)^[ \t]*---[ \t]*$", "\n".join(lines))
        return [b.strip("\n") for b in blocks if b.strip()]
    return [l for l in lines if l.strip() and not l.lstrip().startswith("#")]


def hooks(tool, cwd):
    """Every PreToolUse command hook that covers `tool`, from user, project and local settings."""
    out = []
    files = [Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "settings.json"]
    for d in [Path(cwd), *Path(cwd).parents]:
        if d != Path.home() and (d / ".claude").is_dir():
            files += [d / ".claude" / "settings.json", d / ".claude" / "settings.local.json"]
            break
    for f in files:
        if not f.is_file():
            continue
        for group in json.loads(f.read_text(encoding="utf-8-sig")).get("hooks", {}).get("PreToolUse", []):
            m = group.get("matcher") or "*"
            if m == "*" or re.fullmatch(m, tool):
                out += [h for h in group.get("hooks", []) if h.get("type") == "command"]
    return out


def bash():
    if os.name != "nt":
        return shutil.which("bash") or "sh"
    # System32\bash.exe is WSL: another machine as far as paths go
    tries = [os.environ.get("CLAUDE_CODE_GIT_BASH_PATH"), r"C:\Program Files\Git\bin\bash.exe"]
    git = shutil.which("git")
    if git:
        tries.append(str(Path(git).parent.parent / "bin" / "bash.exe"))
    found = next((t for t in tries if t and Path(t).is_file()), None)
    return found or sys.exit("one.py: Git Bash not found; set CLAUDE_CODE_GIT_BASH_PATH")


def refused(script, tool, cwd, hook_list):
    """The first guard's reason to refuse, or None. A guard that crashes or hangs refuses."""
    call = json.dumps({"hook_event_name": "PreToolUse", "tool_name": tool, "cwd": str(cwd),
                       "tool_input": {"command": script}})
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(cwd)}
    for h in hook_list:
        try:
            r = subprocess.run([bash(), "-c", h["command"]], input=call, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", cwd=cwd, env=env, timeout=h.get("timeout", 60))
        except subprocess.TimeoutExpired:
            return "a guard hook timed out: " + h["command"][:120]
        if r.returncode == 2:
            return (r.stderr or r.stdout).strip() or "refused by a guard hook"
        if r.returncode:
            return f"a guard hook failed (exit {r.returncode}): {(r.stderr or r.stdout).strip()[-300:]}"
        try:
            d = json.loads(r.stdout)
        except ValueError:
            continue
        o = d.get("hookSpecificOutput") or {}
        if o.get("permissionDecision") in ("deny", "ask") or d.get("decision") == "block" or d.get("continue") is False:
            return o.get("permissionDecisionReason") or d.get("reason") or d.get("stopReason") or "refused by a guard hook"
    return None


def squeeze(text, limit, log):
    """Repeated lines folded, the middle cut; the full text stays in `log`."""
    rows = []
    for l in text.rstrip().splitlines():
        l = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", l).split("\r")[-1].rstrip()
        if rows and rows[-1][0] == l:
            rows[-1][1] += 1
        else:
            rows.append([l, 1])
    lines = [(l if len(l) <= 400 else l[:400] + f" …(+{len(l) - 400} chars)") + (f"  (x{n})" if n > 1 else "") for l, n in rows]
    if len(lines) > limit or any(len(l) > 400 for l, _ in rows):
        if len(lines) > limit:
            head = limit * 2 // 3
            lines = lines[:head] + [f"… {len(lines) - limit} lines cut"] + lines[-(limit - head):]
        lines.append(f"full output: {log}")
    return "\n".join(lines)


def run(cmds, shell, cwd, timeout, stop, limit):
    home = Path(tempfile.gettempdir()) / "nj-one-terminal"
    home.mkdir(exist_ok=True)
    for old in home.iterdir():  # our own logs, kept one day
        if time.time() - old.stat().st_mtime > 86400:
            shutil.rmtree(old, ignore_errors=True)
    d = Path(tempfile.mkdtemp(dir=home))
    ext, parts = (".ps1" if shell == "pwsh" else ".sh"), []
    for i, c in enumerate(cmds):
        f, log = (d / f"{i}{ext}").as_posix(), (d / f"{i}.log").as_posix()
        Path(f).write_text(c + "\n", encoding="utf-8", newline="\n")
        if shell == "pwsh":
            parts.append(f"$global:LASTEXITCODE=0; $Error.Clear(); $t=Get-Date; try {{ . '{f}' *> '{log}'; $ok=-not $Error.Count }} catch {{ $_ | Out-String | Add-Content '{log}'; $ok=$false }}\n"
                         f"$rc=if($LASTEXITCODE){{$LASTEXITCODE}}elseif($ok){{0}}else{{1}}; \"{MARK} {i} $rc $([int]((Get-Date)-$t).TotalMilliseconds)\""
                         + ("\nif($rc){exit}" if stop else ""))
        else:
            parts.append(f"_t=$(date +%s%N); . '{f}' > '{log}' 2>&1 < /dev/null; _r=$?; echo \"{MARK} {i} $_r $(( ($(date +%s%N)-_t)/1000000 ))\""
                         + ("; [ $_r = 0 ] || exit" if stop else ""))
    main = d / f"main{ext}"
    main.write_text("\n".join(parts) + "\n", encoding="utf-8", newline="\n")
    argv = ["pwsh", "-NoProfile", "-NonInteractive", "-File", str(main)] if shell == "pwsh" else [bash(), str(main)]
    marks = d / "marks"
    with marks.open("wb") as out:  # a file, not a pipe: an orphaned child cannot hold us open
        p = subprocess.Popen(argv, cwd=cwd, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        try:
            p.wait(timeout)
            late = False
        except subprocess.TimeoutExpired:
            late = True
            if os.name == "nt":
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
            else:
                p.kill()
            p.wait()
    text = marks.read_text(encoding="utf-8", errors="replace")
    done = {int(a): (int(b), int(c)) for a, b, c in re.findall(MARK + r" (\d+) (-?\d+) (\d+)", text)}
    bad = 0
    for i, c in enumerate(cmds):
        log = d / f"{i}.log"
        body = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
        title = c.splitlines()[0][:110]
        if i in done:
            rc, ms = done[i]
            bad += rc != 0
            print(f"[{i + 1}] {'ok' if rc == 0 else f'FAIL exit {rc}'} {ms / 1000:.1f}s  {title}")
            body = squeeze(body, limit if rc == 0 else limit * 2, log)
        else:
            bad += 1
            print(f"[{i + 1}] {('TIMED OUT' if late else 'ENDED THE SHELL') if log.exists() else 'NOT RUN'}  {title}")
            body = squeeze(body, limit * 2, log)
        if body:
            print(body)
    print(f"{len(cmds) - bad}/{len(cmds)} ok")
    return 124 if late else int(bad > 0)


def selftest():
    import contextlib, io
    here = tempfile.mkdtemp()
    def go(cmds, **k):
        o = io.StringIO()
        with contextlib.redirect_stdout(o):
            rc = run(cmds, "bash", here, k.get("timeout", 30), k.get("stop", False), k.get("limit", 40))
        return rc, o.getvalue()
    assert split("a\n\n# note\nb\n") == ["a", "b"] and split("a\nb\n---\nc") == ["a\nb", "c"]
    rc, o = go(["X=5", "mkdir -p sub && cd sub", 'echo "$X $(basename "$PWD")"'])
    assert rc == 0 and "5 sub" in o, "state must carry over\n" + o
    rc, o = go(["false", "echo after"])
    assert rc == 1 and "FAIL exit 1" in o and "after" in o and "1/2 ok" in o, o
    rc, o = go(["false", "echo after"], stop=True)
    assert rc == 1 and "NOT RUN  echo after" in o, o
    rc, o = go(["exit 3", "echo after"])
    assert rc == 1 and "ENDED THE SHELL" in o and "0/2 ok" in o, o
    rc, o = go(["seq 1 500"], limit=10)
    assert "490 lines cut" in o and "full output:" in o and "\n500\n" in o, o
    rc, o = go(["for i in 1 2 3; do echo same; done"])
    assert "same  (x3)" in o, o
    if shutil.which("pwsh"):
        b = io.StringIO()
        with contextlib.redirect_stdout(b):
            rc = run(["$x = 7", '"v $x"', "Get-Item nope-nope"], "pwsh", here, 60, False, 40)
        assert rc == 1 and "v 7" in b.getvalue() and "[3] FAIL" in b.getvalue() and "2/3 ok" in b.getvalue(), b.getvalue()
    t = time.time(); rc, o = go(["echo begun; sleep 20"], timeout=2)
    assert rc == 124 and "TIMED OUT" in o and "begun" in o and time.time() - t < 12, o
    deny = {"type": "command", "command": "cat >/dev/null; echo no >&2; exit 2"}
    ask = {"type": "command", "command": """cat >/dev/null; echo '{"hookSpecificOutput":{"permissionDecision":"deny","permissionDecisionReason":"json no"}}'"""}
    sees = {"type": "command", "command": "grep -q 'second line' || exit 2"}
    ok = {"type": "command", "command": "cat >/dev/null"}
    assert refused("x", "Bash", here, [ok]) is None and refused("x", "Bash", here, [ok, deny]) == "no"
    assert refused("x", "Bash", here, [ask]) == "json no"
    assert "failed" in refused("x", "Bash", here, [{"type": "command", "command": "exit 1"}]), "a broken guard must refuse"
    assert refused("first\nsecond line", "Bash", here, [sees]) is None, "the guard must see the whole batch"
    os.makedirs(here + "/.claude", exist_ok=True)
    Path(here, ".claude/settings.json").write_text(json.dumps({"hooks": {"PreToolUse": [
        {"matcher": "Bash|Read", "hooks": [deny]}, {"matcher": "Write", "hooks": [ask]}]}}))
    found = hooks("Bash", here)
    assert deny in found and ask not in found, found
    print("selftest PASS")


def main():
    for s in (sys.stdout, sys.stdin):
        s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--shell", choices=["bash", "pwsh"], default="bash")
    ap.add_argument("--timeout", type=int, default=110)
    ap.add_argument("--lines", type=int, default=40)
    ap.add_argument("--stop", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    cmds, cwd = split(sys.stdin.read()), os.getcwd()
    if not cmds:
        sys.exit("one.py: no commands on stdin")
    tool = "PowerShell" if a.shell == "pwsh" else "Bash"
    why = refused("\n".join(cmds), tool, cwd, hooks(tool, cwd))
    if why:
        print("REFUSED, nothing ran: " + why)
        return 2
    return run(cmds, a.shell, cwd, a.timeout, a.stop, a.lines)


if __name__ == "__main__":
    sys.exit(main())
