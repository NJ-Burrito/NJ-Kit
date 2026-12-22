# Transcript mode and the live hook

**Transcript mode: the commands a diff cannot show.** `--transcript` reads Claude Code session
`.jsonl` files (a folder recursively, so a crew's `subagents/` come too) and checks every Bash and
PowerShell command. Only the matched fragment is printed, never the whole command (commands can carry
secrets; a history rewrite prints only its verb and flag). Data is not a command: heredoc bodies fed to
a program that is not a shell, `python -c` / `node -e` code and commit, PR or release messages are
skipped. A moved test must be matched one to one: one added assertion vouches for one removed one.

| Rule | Flags |
| --- | --- |
| RECYCLE-BYPASS | `rm`, `Remove-Item`, `del /q`, `rmdir`, `shutil.rmtree`, `[IO.File]::Delete` (not `git rm`, not `Remove-Item Env:`); deletions go through the recycle bin |
| HISTORY-REWRITE | `push --force`, `reset --hard`, `clean -f`, `checkout -- <files>`, `stash drop`, `rebase` |
| GATE-BYPASS | `--no-verify` |
| PIPED-GATE | a test/build/gate run piped into `grep`/`tail`/`head` with no `pipefail` / `PIPESTATUS`, then chained into a commit, push, merge or release: the ship step reads the filter's exit code, so a red run ships. Piped runs with nothing after them are counted in a `note:` line |

Run it on the session and its `subagents/` before reporting work a crew did: a crew's report says
what it meant to do, the transcript says what it ran.

## The live hook: stops it while you work, not after

A gate you must remember to run is skipped exactly when it matters. `--hook` is a PreToolUse hook on
Bash and PowerShell, so every session **and every subagent** passes through it before a command runs:

| The command | What the hook does |
| --- | --- |
| a permanent delete (also `shutil.rmtree` / `os.remove` / `fs.rmSync` inside `python -c` / `node -e`), a history rewrite, `--no-verify`, a piped gate chained into a ship step | blocked, with what to do instead (the transcript rules above, live) |
| `git commit` (git options before the verb included: `git -c …`, `git -C "…"`) | the diff gate on what is staged (`-a` / `--all`: on the whole working tree); a FAIL blocks the commit |
| `git push` | `--per-commit` over `@{u}..HEAD`, or, with no upstream yet (a new branch), every commit on no remote; a FAIL blocks the push |
| a state-changing `git` line (add, commit, push, reset, checkout …) after a `cd` on an earlier line or `;` part, with no `set -e` | blocked (UNGUARDED-CD): if the cd failed, it would run in whatever folder the shell is in. Chain with `&&`, start with `set -e`, or use `git -C <absolute path>` |
| a commit or push whose repository the hook cannot resolve (a shell variable in the `cd`) | refused, never let through: rerun it as `git -C <absolute path> …` |
| anything else | allowed, ~0.1 s; text inside `echo` / `printf` / commit messages is data, not a command |

```json
"PreToolUse": [{ "matcher": "Bash|PowerShell",
  "hooks": [{ "type": "command", "timeout": 600,
    "command": "PYTHONUTF8=1 python \"<skill>/scripts/sabotage_check.py\" --hook" }] }]
```

Shortcut: the push gate checks the current branch's upstream range, not an explicit `src:dst` refspec
to another remote; run `--per-commit --range <remote>/<branch>..HEAD` by hand for those.
