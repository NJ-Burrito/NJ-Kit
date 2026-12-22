---
name: nj-takeover
description: "Asks the owner with a timed card before Claude takes the real mouse, keyboard or screen, shows a signed pointer with click effects, and stops the moment they move the mouse. Use before any real input. Arabic: استلام الفأرة، تحكم بشاشتي."
metadata:
  category: "Code & machine"
  author: Nader Alzghoul
  created: 2026-12-22
---

# nj-takeover

One program between an agent and the owner's real mouse. `nj-employee`, `nj-my-browser` and `nj-metabypass` already go
through it; any new script that sends real input must too.

## What the owner sees

1. **The card**, bottom right of the screen the pointer is on. It says what will happen, in which app and for how long,
   with **Approve** and **Decline** (or Esc). The line fills, or your signature writes itself, while the time runs: 7 seconds, 12 when they
   were typing. **No answer means no.** An owner who wants work to
   start while they are away writes `{"noAnswer":"yes"}` in `scripts/settings.json`; the card then says so. It never takes the keyboard focus, and it does not start in
   the middle of a word or a drag.
2. **The pointer**: an amber ring that is also the clock of the takeover, with the signature and AGENT beside it.
   Left click: a disc bursts out. Double click: two rings. Right click: four corners close in. Told apart by shape.
3. **The way out**: a push of the mouse, a click, a scroll or any key. Permission ends in that same moment, held keys and
   buttons are let go, and a card says the mouse is theirs. A small bump is forgiven.

An Arabic `-What` gives an Arabic card. Windows' "animation effects: off" gives still marks.

## Use

| From | Ask | Give back |
| --- | --- | --- |
| A `desk.ps1 -Screen -With hand.ps1` job | `Request-Takeover 'Export the poster' 'Paint' 5` | `Stop-Takeover 'The poster is on the desktop.'` |
| The `desk` MCP tools | a `-Screen -With hand.ps1` job (**without** `-AsUser`): `Request-Takeover '...' '...' 10 -Mcp` | the same with `Stop-Takeover` |
| Python | `takeover.ask(what, app, minutes)`, `takeover.check()` before every input | `takeover.end(done)` |
| A shell on this computer | `takeover.ps1 -What "..." -App "..." -Minutes 5` | `takeover.ps1 -End -Done "..."` |

One yes covers all jobs until the time is up, it is given back, two minutes pass without an action, or the owner takes over.
Exit codes: 0 yes, 10 declined, 11 taken back, 12 could not ask (locked screen), 13 `-End` or `-Mcp` did not work.

## Rules (hard)

1. **Say the real thing on the card**: the result, the app, an honest number of minutes. "Working on your PC" is not an answer.
2. **A decline or a take-back is final.** Stop, say in the chat what was done and what was not, and wait. `-Again` only after the
   owner said go on. The script refuses a new card for 10 minutes without it.
3. **The card gives the mouse, not the action.** Sending, buying, posting and deleting keep their own yes, whether they
   approved or did not answer.
4. **Never work around it**: no input from a script that skips the check, no larger limits, no hidden pointer.
5. **Prefer not to need it.** Commands, an app's own scripting and accessibility presses leave the mouse alone.
6. **Give it back as soon as the last input is done**, not when the answer is written.

## Limits

- The owner is hardware input, or RustDesk's (it marks its events). Another remote-view tool looks like an agent: add its mark
  in `IsOwner` first.
- The `desk` MCP server cannot ask by itself, so asking first is on you. When the owner takes over or the time ends, it is
  shut down: that cut is real. `-Mcp` starts it again at the next yes, and needs an elevated job.
- `scripts/signature.svg` is optional: strokes as `<path data-len="..." stroke-width="..." d="...">` in writing order. Without it the card shows a line that fills and the pointer says AGENT.
- A window with administrator rights in front hides input from a guard without them. The guard then stops the takeover by
  itself ("could not see the input"): ask from an elevated job (`-Screen` without `-AsUser`).
- State and history: `%LOCALAPPDATA%\nj-takeover\state.json` and `log.txt`.

## Gate

`selftest.ps1` (16 checks, about a minute, moves the real mouse over its own blank window, refuses when somebody is using the
computer). Run it after any change here. `-Pictures <folder>` saves the card and the click effects: look at them.
