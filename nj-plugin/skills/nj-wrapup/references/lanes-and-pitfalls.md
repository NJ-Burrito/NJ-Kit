# Lane sizing and pitfalls

## 2. Size: who files (plain mode)

Let A = rows that need a Jira write (new Bugs + Tasks). The session files them itself; agents only when the work is truly parallel, each started with its `model` named and its own write path (`jira/filed-<lane>.json`).

| A | Who files | Notes |
|---|---|---|
| <= 15 | the session, or one Sonnet agent | |
| >= 16 | up to 4 Sonnet agents | split by root cause (`claims.json` from `gates.py`); each lane claims a root cause, never a note id |
| nj-rank | the session | |

No retry loops: a failed create is a `SKIPPED:` row.

## 6. Pitfalls
- Counts typed by hand were wrong in v1 (a blocker counted twice). Counts come from `trace.json` or they are not published.
- A dev's «تم» / Done is not fixed; the latest dated statement wins, and the dedupe cites both tickets.
- The design (BPMN) can turn "untestable" into not-fixed; that is a `verdict-vs-design` hold, not a silent change.
- A field-level or project-level quirk (Task screens, folder names, dedupe workarounds) belongs in the profile, not here.
