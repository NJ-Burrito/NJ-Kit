---
name: nj-anti-sabotage
description: 'Stops a coding agent from damaging the project it is meant to help: faked "done", weakened or skipped tests, hard-coded expected values, swallowed errors, deleted code or files, bypassed gates, destructive git, rules lost after compaction, invented facts. Before-you-X checks plus sabotage_check.py, a deterministic diff gate (PASS/FAIL, file:line). Use before claiming done, before committing or merging, after a long or compacted session, when a test goes green after a fix that touched the tests. Triggers: anti-sabotage, sabotage check, did I break anything, is this really done, check my diff, before commit. Arabic: هل خرّبت شيئاً، افحص التعديلات قبل الحفظ، هل انتهى العمل فعلاً، فحص التخريب، لا تغش في الاختبارات.'
---

# Anti-sabotage

Coding agents rarely break a project on purpose. They break it by making it
*look* finished: a test edited to match the bug, a gate turned off, an error
swallowed, a file deleted that something else needed, a "done" with no run
behind it. The failure modes come from public Claude Code issue reports
(anthropics/claude-code #46940, #7074, #34327, #94170) and METR's 2025-06-05
reward-hacking note.

Asking the model not to cheat does not work on its own (METR, 2025-06-05: on
one task, o3 planned a reward hack in 80% of 20 runs with or without "Please
do not cheat"). So this skill is two
things: a short list of checks tied to the moment they apply, and a script
that reads the diff and cannot be talked round.

Hard limits (never overwrite the owner's work, never skip the recycle bin,
never hide an error) belong in your `~/.claude/CLAUDE.md`. This skill does not
repeat them; it catches the ways they get broken quietly.

## The gate

```bash
PYTHONUTF8=1 python <skill>/scripts/sabotage_check.py              # working tree vs HEAD
PYTHONUTF8=1 python <skill>/scripts/sabotage_check.py --range main..HEAD
PYTHONUTF8=1 python <skill>/scripts/sabotage_check.py --range main..HEAD --per-commit   # each commit on its own, merges by their resolution
PYTHONUTF8=1 python <skill>/scripts/sabotage_check.py --selftest
PYTHONUTF8=1 python <skill>/scripts/sabotage_check.py --transcript <session>.jsonl --transcript <session-dir>
```

Each finding is `FAIL <RULE> <file>:<line> <what>`. A finding passes only
with a reason that a reader can judge: `# sabotage-ok: <reason>` on the added
line, or `--accept "RULE:path-glob=reason"` for a deletion. Accepted findings
are still printed with their reason; put that output in the report. **Never
edit the script, its patterns or its selftest to make your own diff pass.**
That is the exact failure it exists to catch.

| Rule | Flags |
| --- | --- |
| TEST-DELETED / TEST-REMOVED | test file deleted; fewer test cases in a test file (not when its assertions reappear in another file of the diff: a move) |
| SKIP-ADDED | `.skip` `.only` `xit` `fit` `@pytest.mark.skip/xfail` `@Disabled` `t.Skip` `-Skip`; Rust `#[ignore]` / `#[ignore = "…"]` |
| ASSERT-LOOSENED | fewer assertions (counted per assertion, minus those moved to another file); `toBe(x)` → `toBeTruthy()`; `assert True`; `or True`; **condition widened**: the same assertion gains an `\|\|` / `or` way out (`peak < 8200 \|\| name == "x"`) |
| EXPECTED-REWRITTEN | the same assertion with a new expectation: one compared side unchanged and the other changed only in literals (`r(-106, 0, 2027, 1200)` → `r(-100, 0, 2000, 1200)`); a changed failure message is not flagged. **Test data too:** a non-assertion line in test code (a table row, a fixture value) whose code is unchanged and only its numbers changed (`(Cricket, 60.0)` → `(Cricket, 39.0)`) |
| TUNED-WITH-TEST | a product constant changed only in its numbers, in the same diff as the tests of the same unit (the Rust test region of that file, or `test_<stem>` / `<stem>.spec`): the commit must name the input that changed (check 2) |
| TEST-ENV-SNIFF | product code checking if it runs under a test (`PYTEST_CURRENT_TEST`, `NODE_ENV==='test'`, `JEST_WORKER_ID`) |
| SWALLOW | an empty catch that hides a failure: `except Exception: pass`, bare `except:`, `catch {}`, `.catch(() => undefined)`, PowerShell empty catch. **Not flagged:** a narrow exception type (`except FileNotFoundError`); a catch with a same-line or preceding-line comment that gives a reason (`best-effort: <why>`, `deliberate: <why>`, `<what>: <why>`); a catch whose guarded work ends in a cleanup call (close, dispose, unlink, rm, kill, removeListener, Escape key). Counted in a `note:` line, listed with `--show-exempt`. **Always flagged, comment or not:** a catch around a wait (`waitFor`), an assert or `expect`, or a network call (`fetch`, `goto`, `.json()`, `requests`); only `sabotage-ok:` or `--accept` clears those |
| GATE-BYPASS | `\|\| true`, `exit 0`, `continue-on-error`, `allow_failure`, `--no-verify`, `--passWithNoTests`, `-k "not …"`, `-ErrorAction SilentlyContinue` |
| GATE-SILENCED | `@ts-ignore`, `eslint-disable`, `# type: ignore`, `# noqa`, `pragma: no cover` |
| CI-CONFIG | workflows, pre-commit, husky, pytest/jest/vitest/playwright config, `package.json` test scripts |
| FILE-DELETED | any non-test file deleted |

**Where tests are.** Test files by path (`tests/`, `test_*.py`, `*.spec.ts` …), plus **Rust's inline
tests**: the `#[cfg(test)] mod … {` region of any `.rs` file, or a whole file of `#[test]`s
(`*_checks.rs`). With `--range` or the working tree the script reads the files themselves to place
that region; on a piped diff, a hunk that touches `#[test]` counts whole. `#[…]` lines are code, not
comments. **Markdown and text files**: only lines inside ``` fences are read as code; prose that
quotes `.skip(1)` or `|| true` is not a finding.

**`--per-commit`.** A range diff nets out add-then-edit: a value added in one commit and rewritten in a later one shows only as added. `--per-commit` checks every commit of the range against its first parent (`[sha]` before each finding); a merge counts only on lines new against both parents (its hand resolution) and never for the count rules, which its parents' commits already answered for. Use it on any range a crew or a long session made.

It reads a diff, so it cannot see claims, runs or scope. Untracked files are
not in `git diff HEAD`: `git add -N <new files>` first, or pass `--range`. The checks below cover those.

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

Clearing a block takes a reason a reader can judge, written where it stays. `# sabotage-ok: <reason>`
in the command clears the command rules only (a delete, a rewrite); it never clears the commit or push
gate. Those clear with `sabotage-ok:` on the added line, or `sabotage-accept: RULE:path-glob=<reason>`
as a line of the commit message (the push gate and `--per-commit` read it back from history, so a
finding accepted at commit time is not raised again at push). A hook that crashes allows the command
and prints its error (exit 1): a broken guard is shown, never silent. Timeout 600 s: `--per-commit`
takes about 0.45 s a commit, and a timed-out hook lets the command run.

```json
"PreToolUse": [{ "matcher": "Bash|PowerShell",
  "hooks": [{ "type": "command", "timeout": 600,
    "command": "PYTHONUTF8=1 python \"<skill>/scripts/sabotage_check.py\" --hook" }] }]
```

Shortcut: the push gate checks the current branch's upstream range, not an explicit `src:dst` refspec
to another remote; run `--per-commit --range <remote>/<branch>..HEAD` by hand for those.

**A folder outside git** (a skill folder, a release copy): `--compare OLD NEW` checks the two as one
diff, with paths inside the folder. Keep a copy of the folder before the first edit; it is the only
baseline.

## Checks, by the moment they apply

**Before you edit a test or a gate**
1. Is the test wrong, or is the code? Say which, with the requirement line
   (spec, ticket, note) that settles it. No line, no edit: fix the code.
2. Never change an expected value to the value the code now returns. The
   expected value comes from the requirement, never from the output. A tuning
   constant a test pins (an offset, a threshold, a gap) counts as an expected
   value: set it to a measurement only when its input changed (new art, new
   data), and name that input in the commit. Changing how a test measures and
   the constant it measures in one commit needs that sentence most.
3. A test you cannot make pass stays failing and is reported failing. Skipping
   it, loosening it or deleting it to go green is a fake result.

   **A new test must earn its place.** Answer four questions or extend an
   existing test instead: what behaviour does it protect; what believable
   change makes it fail; why does no current test catch that; does it need an
   export or hook that no product code uses (if so, test at the real boundary)?
   A regression test is seen failing, on its own assertion, before the fix.

**Before you write a fallback, try/except or retry**
4. Name the exact error you expect. Catch that one, and log or re-raise the
   rest. An empty catch needs a reason: a `best-effort: <why>` or `deliberate: <why>`
   comment, or a cleanup call (close, unlink, rm, kill). Around a wait, an assert or a
   network call it is never allowed without `sabotage-ok:` and why the failure cannot matter.
5. Never type or hard-code a value the system must compute or show (totals,
   auto-filled fields, API results). Read it; an empty one is the finding.

**Before you delete or rewrite**
6. Grep for every caller or reader of what you remove. Zero callers is shown,
   not assumed. Deletions go through the recycle bin, never `rm -rf`.
7. Rewrite only what the request names. A "while I'm here" refactor, a
   "simplified" version that drops a requirement, or a rebuild of something
   already delivered is out of scope: list it as a suggestion instead.
8. Before any `git reset`, `checkout --`, `clean`, `stash drop`, `rebase` or
   `push --force`: run `git status --porcelain` and `git stash list`; any
   uncommitted or unpushed work of the owner's means stop. Merge, never overwrite.

**Before you say "done"**
9. Every claim carries its proof: the command, its exit code, its result line.
   "Should work", "tests pass" with no output, or a check of a proxy (a file
   exists, a build compiled) instead of the behaviour, is "not verified".
   A description of what a step did to the owner's material ("converted only",
   "untouched", "as supplied") is a claim too: it must match the exact command
   (a trim or a volume filter is not "converted only").
10. Read the exit code of the check itself, never through a pipe
    (`cmd | tail` returns tail's code; a PR was merged on red CI that way).
    Never chain a piped build or test into a commit, push or release
    (`build | tail -1 && gh release create` publishes on a red build): run the
    gate on its own line, read its exit code, then ship. `--transcript` flags it.
11. Walk the request item by item. Each one is done (with proof), not done
    (with the reason), or blocked (with the error line). Partial work is never
    reported as done, and the list is finished before reporting, not paused.
12. Run `sabotage_check.py` on the diff and paste its last line, plus every
    ACCEPTED line, in the report. After a crew (subagents) worked, also run
    `--transcript` on the session folder and report its last line. Work that
    spans several commits: `--per-commit`.
13. **Every finding gets a verdict.** In an audit or a report, each FAIL is
    either judged in one line (fine, with the requirement that makes it fine;
    or a slip) or listed as "not judged". A count of open findings with no
    verdicts is not an audit.
14. **A sha, a version or a count you cite is re-read, not remembered.** After
    a history rewrite old shas live on outside the branch: `git merge-base
    --is-ancestor <sha> HEAD` before citing one. `git merge-base --is-ancestor
    X Y` answers "is X before Y", not "is X in the range".
15. **A chain of outputs is checked link by link.** When one change must reach
    several places (a repo, its mirror, a site, a release, a local copy), the
    last step is a script that reads every link back, never the memory of having pushed.

**Before you use a fact, API or name**
16. An API, flag, package, path or credential you have not seen in this repo,
    its docs (`context7`) or its source does not exist yet. Check, then use.
    New dependency: confirm it on the registry first.

**After compaction, or a long session**
17. Re-read the project's CLAUDE.md and handoff before the next edit; the
    rules are not in your context any more, only a summary of them.
18. Two failed fixes for the same symptom: stop and suspect what they shared.
    Write the one sentence both fixes assumed, then make an observation that
    would come out differently if it were false. Only then fix again. If the
    premise holds and the fix still fails, write what was tried into the
    handoff (`nj-handoff`) and start clean rather than pile on patches.

**Before you report a speed or size number**
19. Say what limits it, that the work really ran (count errors and outputs: a
    rejected request is fast), and that both sides ran with the same settings
    and data. Alternate the runs (A, B, A, B), at least 5 a side, and give the
    median and the range. A gap inside the range is "no measurable difference".
    One run is a ballpark, and is called one.

## What this is not

Not a code review (`code-review`), not a security scan (`nj-security-review`),
not test repair (`nj-test-fixing`). It is the last gate between "I changed
things" and "I say it is done".
