---
name: nj-one-terminal
description: "Runs many shell commands in one terminal and one call instead of one process per command, and prints a short result for each, so a task costs fewer turns and tokens. Every guard hook still checks the whole batch before anything runs. Use for: three or more commands whose results do not change the next command, repo surveys, status checks, several tests or gates at once. Triggers: batch these commands, save tokens on commands, one terminal. Arabic: نفّذ الأوامر في طرفية واحدة، وفّر التوكنز، اجمع الأوامر."
metadata:
  category: "Code & machine"
  author: Nader Alzghoul
  created: 2026-12-20
---

# nj-one-terminal

Each shell call costs a model turn, a new shell process and one run of every guard hook. When the next
command does not depend on reading the last result, send them together:

```bash
python <skill>/scripts/one.py <<'CMDS'
git status --short
git log -5 --oneline
grep -rn "TODO" src | head -20
npm test
CMDS
```

```text
[1] ok 0.8s  git status --short
[2] ok 0.2s  git log -5 --oneline
...
[4] FAIL exit 1 12.4s  npm test
3/4 ok
```

| Need | How |
| --- | --- |
| A command of several lines | put a line `---` between commands |
| PowerShell | `--shell pwsh` |
| Later commands need the earlier ones to succeed | `--stop` |
| Longer than 110 s | `--timeout N`, and give the tool call a longer timeout too |
| More or fewer lines per command | `--lines N` (default 40; a failure shows twice that) |

State carries over like one terminal: a `cd` or a variable in command 1 holds in command 5. Repeated lines
are folded, long output is cut in the middle, and the full text stays in a log file whose path is printed
(kept one day). The exit code is 0 only when every command succeeded, so it can gate a next step.

## The guards stay

The runner collects the PreToolUse hooks that cover the Bash (or PowerShell) tool from the user's settings, the
project's settings and the enabled plugins, and shows them the whole batch as if it had been typed there. One
refusal, a crash or a timeout in a guard, and **nothing** runs. A command that fits a `deny` or `ask` permission
rule refuses the batch too. There is no option to skip any of this, and none may be added.

**Not read:** settings managed by an organisation, and hooks inside a skill's or an agent's own frontmatter. If your
guards live there, do not use this skill. Never put a command in a batch because it would be refused on its own.

## When not to

- The next command depends on what the last one printed: one at a time.
- Reading or searching files: the Read, Grep and Glob tools are cheaper still.
- Interactive programs and long-lived servers.
- A measurement of speed: run it alone.

## Measured

Eight small commands in a repo, the guard hooks on, Windows 11, one run each (a ballpark): 7.6 s as eight
calls, 3.5 s as one batch. The larger saving is the seven model turns that do not happen. The idea of one
shell for many commands is from `fastsh` (QwinkleTee, MIT); no code was taken, and fastsh itself is not used
because its commands would pass outside the guard hooks.

## Gate

`python scripts/one.py --selftest`: state carries over, failures counted, `--stop`, a command that ends the
shell, cut and folded output, timeout, guards refusing by exit code and by JSON, a broken guard refusing, plugin guards, permission rules.
