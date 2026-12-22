# Execute, review and checkpoint detail

**An agent loop ends on a validator, not on a promise** (2026-11-23). The model
is probabilistic; the loop around it is code. "Don't stop until it's done" in a
prompt is a wish. When work is countable (5 files, 144 notes, 12 services),
write the expected set down before starting, and before the loop or run is
allowed to exit, a deterministic check compares what was done with that set
(files changed, rows written, tickets filed). A shortfall sends it back into the
loop with the missing items named ("3 of 5 done, still missing: d.ts, e.ts");
it never ends as "done". Same for subagents and workflows: the caller checks the
count, not the summary.

**Fewer round-trips, same safety** (2026-12-10). Most "half the tokens" claims
from shell-acceleration tools come from batching, and batching needs no new
tool. Every call costs a model turn, a process start and the guard hooks.
- **Chain related read-only commands in one shell call.** Use `a && b && c`, or
  `echo ---` between parts whose failures don't matter. Run a gate (test, build,
  check) on its own line and read its exit code; never pipe it into a ship step.
- **Send independent calls together** in one message (Read, Grep, Glob, shell).
- **Prefer the dedicated tools** (Read, Grep, Glob) to shelling out for `cat`, `grep` or `find`.
- **Read only what's needed:** grep first, then a targeted read with offset and limit.
- **Three or more commands that do not depend on each other's output:** one batch through `nj-one-terminal`
  (`one.py`), which shows the guard hooks the whole batch first and prints a short result per command.
- **Never route commands around the guard hooks** to save time. An MCP shell
  (fastsh and the like) whose commands skip the PreToolUse sabotage gate is
  refused, whatever it saves.
- **Start long-lived servers in the background** with their output redirected to a
  file, so an orphaned pipe cannot stall the call.

**Consult the advisor before declaring done on non-trivial work** (2026-11-28):
`advisorModel: "claude-fable-5-2"` in user settings gives the session Claude Code's built-in
`advisor` tool (same subscription, no new service). Call it once before
committing to an approach and once before "done" on multi-step work, after the
result is saved to a file. Skip it on one-liners; `/advisor off` when usage runs
high. It reviews the session's reasoning; it is not a second check of a
machine's output.

**Verification the client would otherwise do is a gate in the pipeline, not a
courtesy** (session review 2026-09-17: a day that shipped unverified output came
back as 96 redeliveries against 16 deliveries, all faults a machine gate could
have caught in seconds). "Run once, no self-verification" turns off a *person*
re-checking a machine's output by hand; it does not turn off the machine gates —
a leak assertion, a delivered-copy check, a build's own refusal on bad input —
that are part of the single run.

- Documents: source → `.md` → styled HTML → PDF. Fixing wording re-runs the
  render, not the research.
- Video: script → storyboard → composition → render. The render is the expensive
  step and must never be where edits are made. A commercial adds the crew
  folders before the script (`nj-multimedia`: `creative/`, `marketing/`,
  `proposal/`, `boards/`, then `audio/` and `build/`).
- Voiceover: script file → audio. Keep the script; regenerate audio freely.
- QA: page objects separate from specs, so a selector fix is one file.
- Anything long: write it down before building on it.
