---
name: nj-takeover
description: "Required before Claude controls the owner's real mouse, keyboard, windows or screen (click, type, drag, move or focus a window, SendKeys, pyautogui): a timed card asks first and a push of the mouse stops it. Not for Playwright test browsers. Arabic: استلام الفأرة، تحكم بشاشتي."
metadata:
  category: "Code & machine"
  author: Nader Alzghoul
  created: 2026-12-22
---

# nj-takeover

One program between an agent and the owner's real mouse. `nj-employee`, `nj-my-browser` and `nj-metabypass` already go
through it; any new script that sends real input must too.

**When it applies:** any real click, key, drag or scroll, and moving, resizing or focusing a window the owner has open, from any tool:
SendKeys, `SetCursorPos`, pyautogui, AutoHotkey, a desktop MCP tool. **When it does not:** commands, a Playwright browser with
its own input, reading a page through accessibility, or simply opening a file, folder or link for the owner.

## What the owner sees

1. **The card**, bottom right of the screen the pointer is on. It says what will happen, in which app and for how long,
   with **Approve** and **Decline** (or Esc). The line fills, or your signature writes itself, while the time runs: 10 seconds. **No answer means no.** An owner who wants work to
   start while they are away writes `{"noAnswer":"yes"}` in `scripts/settings.json`; the card then says so. It never takes the keyboard focus, and it does not start in
   the middle of a word or a drag.
2. **The cursor and the frame**, all folded from the NJ mark: paper `#EFEAE0`, teal `#3D7F7A`, fold `#28534F`.
   Windows' own cursors change for the time of the takeover: a normal-size arrow with the logo beside it, and a drawing for
   every other state (link, text, busy, sizes, move, no entry, cross, help, pen). The small sign turns into a text bar while the agent types and
   into a frame while it looks at the screen; which key is never shown. A thin frame runs round the screen in use, and the
   paper line on it is the clock. Left click: one folded paper. Double click: two. Right click: a sheet with its corner turned.
3. **The way out**: a push of the mouse, a click, a scroll or any key. Permission ends in that same moment, the old cursors come back, held keys and
   buttons are let go, and a card says the mouse is theirs. A bump is forgiven: it takes a clear push (350 px in 0.4 s, or 900 px in 3 s).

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
6. **Nothing moves before the card has been answered or has run out**, tests included. The permission opens only after the cursor
   and the frame are on the screen.
7. **Give it back as soon as the last input is done**, not when the answer is written.

## Drawing rules

- The logo is `Seg` in `takeover.cs`, copied from the NJ site. Never redraw or simplify it.
- Keep it light. Nothing follows the mouse in a window of its own: it is always a frame late. No animation of the frame. Heavy work
  is done while the card waits. Everything appears and leaves in one step. The self-test fails above 8 % of one core.
- Two hands on one mouse: while the owner's hand moves it, "nj-hold" is on the permission window and every hand waits, then starts
  again from where the pointer is and checks its target before a click. A new hand must do the same (`takeover.check()`, `Check()`).
- Right before every press, look at the window under the pointer: `[Hand]::Only($h)` or `takeover.under("chrome.exe")`. Not the window the card
  named: no click, stop and say so. Never take "it should be in front" for an answer.
- Move smoothly: ease in and out, one step per screen refresh. Big jumps look like a slow computer.
- A program with its own cursor (Paint, a game) keeps it; the frame and the card still show the takeover.
- If the helper is killed, a small watcher puts the old cursors back.

## Limits

- The owner is hardware input, or RustDesk's (it marks its events). Another remote-view tool looks like an agent: add its mark
  in `IsOwner` first.
- The `desk` MCP server cannot ask by itself, so asking first is on you. When the owner takes over or the time ends, it is
  shut down: that cut is real. `-Mcp` starts it again at the next yes, and needs an elevated job.
- `scripts/signature.svg` is optional: strokes as `<path data-len="..." stroke-width="..." d="...">` in writing order. Without it the card shows a line that fills.
- The logo beside the cursor is NJ-Kit's. Put your own five shapes in `Seg` in `takeover.cs`.
- A window with administrator rights in front hides input from a guard without them. The guard then stops the takeover by
  itself ("could not see the input"): ask from an elevated job (`-Screen` without `-AsUser`).
- State and history: `%LOCALAPPDATA%\nj-takeover\state.json` and `log.txt`.

## Not tested yet

The build of 3.23.0 compiles and passes the static checks. An earlier build passed all 21 checks of the self-test; the last changes (lighter card,
one-step show and hide, smooth movement, click guard, instant cursor return) have not been through a full run. Run `selftest.ps1` on your computer first.

## Gate

`selftest.ps1` (21 checks, about a minute, moves the real mouse over its own blank window). It asks with the real card first and
stops when the owner moves the mouse. Run it after any change here. `-Pictures <folder>` saves the card and the click effects: look at them.
