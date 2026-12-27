---
name: nj-employee
description: "Works on the owner's other Windows PC like a remote employee: Claude stays signed in on the laptop only, the PC does the work over SSH and Tailscale, with real mouse, keyboard and screenshots. Triggers: do it on my PC, control my desktop. Arabic: اشتغل على الكمبيوتر، تحكم بجهازي."
metadata:
  category: "Code & machine"
  author: Nader Alzghoul
  created: 2026-12-19
---

# nj-employee

The laptop thinks, the PC works. Claude Code and its account exist on the laptop only. Files, builds,
renders and apps stay on the PC. The laptop sends commands, then looks at real output before the next step.

```
laptop: Claude Code -> guard hooks -> SSH (Tailscale) -> PC: files, builds, renders, installs
laptop: Claude Code -> "desk" MCP  -> SSH tunnel      -> PC: windows, mouse, keyboard, screenshots
```

## Hard rules

1. **No Claude on the PC, ever.** No sign-in, no token, no Claude Code. Claude Desktop's own SSH mode is
   banned: it installs Claude Code on the remote PC and saves the sign-in there. A leftover sign-in file on
   the PC is reported to the owner, never read or copied.
2. **Never delete over SSH.** An SSH session has no Recycle Bin: Windows deletes for good and still reports
   success. Delete only with `-Screen`, through the bin.
3. **Look before you say done.** Anything the owner can see (icon, window, render) is checked in a
   screenshot that you open. Windows' own answer is not proof.
4. **Own the right window before you type or click.** Confirm the focused window, take the target's position
   from its own row in the snapshot. **Ask first with the takeover card** (`nj-takeover`: `Request-Takeover`), and stop when the owner takes it back. A remote-desktop window on the PC
   passes a wrong click on to another machine.
5. **Answer popups at once.** A `-Screen` job prints `POPUP: ...` the moment a question appears on the PC (quit? save? uninstall?).
   Read it and deal with it before anything else: answer it when the request covers it, otherwise tell the owner.
   Never wait for a timeout to find out. After a click or a key press of your own, look again.
6. **Clean at the end of every task:** `clean.ps1`. Temporary output goes to `<root>\.agent\out`, nowhere else.
7. **Close only what you started.** Programs the owner has open are skipped and named, never closed.
8. **Nothing that can cut the line without an automatic undo.** VPN clients, network drivers, firewall and SSH
   settings: first register a task on the PC that puts things back after 5 minutes, then try.
   A second VPN client next to Tailscale cut SSH off the first time it was tried.
9. **Touch only a window you opened.** Get it from `Open-OwnWindow`, which refuses when it cannot tell. A running browser may put your
   page in the owner's window, and "the one that looks new" was once theirs: it got moved and maximised.
10. Ask first: purchases, publishing, and loss that cannot be undone.

## Tools (`scripts/`, run from PowerShell 7 with `&`)

| Script | Does |
| --- | --- |
| `desk.ps1 job.ps1` | Runs a local script on the PC over SSH. Exit code and Arabic output come back whole; the job cleans up after itself |
| `desk.ps1 job.ps1 -Screen` | The same in the logged-in session, elevated. Add `-AsUser` for browsers, Explorer and apps installed for one user |
| `desk.ps1 ... -With hand.ps1` | Adds the mouse library: `Request-Takeover` first, then `[Hand]::Take`, `Click`, `Double`, `Right`, `Line`, `Shot`, `Fg`, then `Stop-Takeover`; and, without taking focus, `Real` (a program's true window), `Picture`, `Close` |
| `desk.ps1 ... -Vars @{a='x'}` / `-Get` / `-To` | Passes values in / brings one result back |
| `desk.ps1 ... -With hand.ps1` (windows) | `Open-OwnWindow`, `[Hand]::Windows()`, `Place`, `Wheel`, `ShotAll` (both screens) |
| `craft.py` | Client for the ArtCraft-suite apps (VectorCraft, EffectCraft, LoopCraft ...) started with `--control <port>`: every menu item is a command |
| `clean.ps1` | Recycles what finished jobs left on the PC. `-OlderThanHours 3` while other agents still work there. `-Local <folder>` also recycles laptop scratch. `-Install` adds a daily sweep on the PC |
| `fastget.ps1 <from> <to>` | One large file or folder to the laptop through a temporary tunnel, encrypted and hash-checked |
| `update-apps.ps1` | Updates installed programs: shows a plan first, leaves out what can break the PC or cut the line, skips what is open |
| `folder-icon.ps1` | Gives a folder its own icon |
| `desk.py` | Screen control when the `desk` MCP server is not loaded in this session |
| `setup-pc.ps1`, `screen-setup.ps1` | First-time setup |
| `selftest.ps1` | Proves the whole chain on the real PC. Run it after any change here |

## Which hand to use

1. **A command or an app's own script** (Blender Python, Godot, FFmpeg, Git, builds): always first. Cheapest and exact.
2. **An app's control channel** (`craft.py`): exact like a script, and the owner sees it happen in the open window.
3. **The `desk` MCP tools** for a few clicks in an app that has no scripting, after `Request-Takeover ... -Mcp`. About 1 to 3 seconds per action.
4. **A job with `hand.ps1`** for many fast strokes or reactions (drawing, games): the loop has to run on the PC.

Each SSH command opens a new connection, about 2 seconds through a relay. Put several steps in one job.
Screenshots are the expensive part of a conversation: take one per decision, and crop it.

## The loop

THINK, COMMAND, RUN ON THE PC, OBSERVE, DECIDE. Every step ends in evidence: exit code and log tail for code,
the opened picture for a render, a screenshot before and after a screen action, a comparison for a copy.
After three failures of the same step, stop and say what is blocking.

**Long renders.** Save every frame as its own file and skip the ones that exist, so a stop costs one frame. Killing the SSH side does not
stop the program on the PC: keep a stop script that knows your own process. Before starting, see who else is on the graphics card; two
scenes that together exceed its memory make both crawl (14 s a frame became 3 to 9 minutes). For shots that show one object, open a copy
of the scene with everything else removed, and prove two frames match the full scene. Estimate from the frames of the last ten minutes,
as a range, and say what the range depends on.

- Work only under `<root>` on the PC. Keep the system drive clear: installs and caches go to the work drive.
- Downloads: official release, checksum compared before unpacking.
- Long jobs run in the background as one job with a log; do other work, read the log when it ends.
- Installers: try elevated with `-Screen`; "not permitted from an administrator context" means use `-AsUser`.
- New Git repository on the PC: set `core.hooksPath` to the folder holding the commit check, because the
  laptop's own hook cannot see a repository on another machine.
- Before a session ends, write the project's `handoff.md`. A fresh session per task costs far less than one long one.

## Creative work the owner watches

- **Build in a visible window from the first step**, piece by piece, with short pauses. A perfect result made in the background reads as
  "you are not working". If a tool has no window, say so before starting and show its result in one that has.
- **Change the open design in place.** Never close it and draw it again for a correction.
- **Show early.** The first visible change comes within about a minute; read long manuals after that, not before.
- **Keep the pieces separate** (one layer or part per moving thing), so the same file feeds the next app: drawing, animation, 3D.
- **Check stills before a full render**: about 12 frames across the timeline in one sheet, opened and looked at.
- **Check which processor really works.** EffectCraft drops to the CPU without a message when video memory runs out and stays there until
  it is restarted: ask `render.backend` before, during and after. Layers at the output size, not larger, fixed it (6 GB card: 124 s to 56 s).
- **Sound:** measure where each hit starts and compare it with the picture. A deep note's later waves look like a late hit, so compare with
  the 50 ms before. Nobody can judge the sound by ear from here: say so.
- **Sculta** (3D in Rust, no window) takes sRGB colours and converts them itself. Its preview shows colours wrongly: render the file in Blender.

## Several agents on one PC

- They do work in parallel, but share one mouse, one keyboard, one graphics card and one front window per screen. Give each its own app and
  screen; only one uses the mouse; heavy GPU jobs take turns.
- Tell each what the others use (apps, ports, files). **Only the main session runs `clean.ps1`**, after everyone has finished.
- When the owner talks to you through a remote-view window on that PC, the same mouse and keyboard carry the chat. Wait for a pause, work, then
  give the focus back.
- A small job with an exact script is quicker done yourself than briefed to an agent.

## First-time setup

1. Laptop: `ssh-keygen -t ed25519 -f ~/.ssh/<name>`. In PowerShell 7 an empty passphrase is `-N ''`; `-N '""'` sets a
   passphrase of two quote marks.
2. PC: Tailscale installed and signed in. Copy `setup-pc.ps1` there and run it as administrator with the laptop's
   address, public key and a word from the GPU's name. It refuses on the wrong machine.
3. Laptop: compare the printed host key, add the host to `~/.ssh/config` with the printed **user** (the profile
   folder can have another name) and `ForwardAgent no`.
4. `~/.claude/nj-employee.json`: `{"host":"<alias>","root":"<work folder>","windowsMcp":"<windows-mcp.exe>","cloudflared":"<cloudflared.exe>"}`
5. PC tools: `uv tool install windows-mcp --python 3.14`. Then `screen-setup.ps1 -Project <folder>`, `clean.ps1 -Install`, `selftest.ps1`.

The PC must be on and signed in for screen work. No window has to stay open: SSH, the screen server and the
tunnel start by themselves.

## Lessons from real sessions

- **Finished is not working.** An installer's exit code 0 once left a game launcher that could not start. After an update or install,
  open what matters and look at its window. "19 of 19 opened" was once 19 hidden helper windows: use `[Hand]::Real`, then open the picture.
- **When the owner says something is broken or gone, start it.** Finding its files and registry entry proves nothing. Own the fault if
  your run touched it, back up its records, then repair.
- **Check a condition before sending the owner to do a step.** Sign-in pages, domains, passwords: confirm the step can succeed first.
- **Measure before you promise.** Take the real path (laptop to PC), before and after, with nothing else running, and report no gain as no gain.
- **The card warns before you take the mouse** and says for how long (`nj-takeover`). If a job needs only a picture or a
  save, do it without focus, so they can keep working.
- **List the Recycle Bin before emptying it,** and empty it only on the owner's word.
- **Close programs politely** (`[Hand]::Close`), or they greet the owner with "did not shut down properly".
- **A restart the owner cannot do has a way around.** Ask what is really needed: a new chat tab, a reload, a helper script.
- Report in a few plain lines: what is done, what is not, what the owner must do. Answer a question that arrives mid-task first.
- **Say what is visible, not what is planned.** "You'll see it now" must be followed by a picture that shows it.

## Known traps

- `SendKeys` goes to whatever window is in front. Compare `[Hand]::Fg()` with your window before every key.
- `winget` and Explorer behave differently elevated and not elevated; Explorer ignores refresh messages from elevated programs.
- Explorer keeps a folder's old icon until the folder's modified time changes.
- Drawing apps ignore `SetCursorPos` while a button is down; `hand.ps1` sends real input events.
- Windows' `tar` cannot take an Arabic file name; use .NET zip.
- Microsoft Remote Desktop locks the PC's screen when it disconnects and blinds screen control. Use another remote-view tool.
- A slow connection usually means Tailscale is relaying. `tailscale ping` says so. A port opened on the router
  does not help when the internet provider blocks incoming connections.
