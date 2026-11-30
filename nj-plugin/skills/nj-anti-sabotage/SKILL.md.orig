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
PYTHONUTF8=1 python <skill>/scripts/sabotage_check.py --selftest
```

Each finding is `FAIL <RULE> <file>:<line> <what>`. A finding passes only
with a reason that a reader can judge: `# sabotage-ok: <reason>` on the added
line, or `--accept "RULE:path-glob=reason"` for a deletion. Accepted findings
are still printed with their reason; put that output in the report. **Never
edit the script, its patterns or its selftest to make your own diff pass.**
That is the exact failure it exists to catch.

| Rule | Flags |
| --- | --- |
| TEST-DELETED / TEST-REMOVED | test file deleted; fewer test cases in a test file |
| SKIP-ADDED | `.skip` `.only` `xit` `fit` `@pytest.mark.skip/xfail` `@Disabled` `t.Skip` `-Skip` |
| ASSERT-LOOSENED | fewer assertions; `toBe(x)` → `toBeTruthy()`; `assert True`; `or True` |
| EXPECTED-REWRITTEN | an assertion whose only change is the expected literal |
| TEST-ENV-SNIFF | product code checking if it runs under a test (`PYTEST_CURRENT_TEST`, `NODE_ENV==='test'`, `JEST_WORKER_ID`) |
| SWALLOW | an empty catch that hides a failure: `except Exception: pass`, bare `except:`, `catch {}`, `.catch(() => undefined)`, PowerShell empty catch. **Not flagged:** a narrow exception type (`except FileNotFoundError`); a catch with a same-line or preceding-line comment that gives a reason (`best-effort: <why>`, `deliberate: <why>`, `<what>: <why>`); a catch whose guarded work ends in a cleanup call (close, dispose, unlink, rm, kill, removeListener, Escape key). Counted in a `note:` line, listed with `--show-exempt`. **Always flagged, comment or not:** a catch around a wait (`waitFor`), an assert or `expect`, or a network call (`fetch`, `goto`, `.json()`, `requests`); only `sabotage-ok:` or `--accept` clears those |
| GATE-BYPASS | `\|\| true`, `exit 0`, `continue-on-error`, `allow_failure`, `--no-verify`, `--passWithNoTests`, `-k "not …"`, `-ErrorAction SilentlyContinue` |
| GATE-SILENCED | `@ts-ignore`, `eslint-disable`, `# type: ignore`, `# noqa`, `pragma: no cover` |
| CI-CONFIG | workflows, pre-commit, husky, pytest/jest/vitest/playwright config, `package.json` test scripts |
| FILE-DELETED | any non-test file deleted |

It reads a diff, so it cannot see claims, runs or scope. Untracked files are
not in `git diff HEAD`: `git add -N <new files>` first, or pass `--range`. The checks below cover those.

## Checks, by the moment they apply

**Before you edit a test or a gate**
1. Is the test wrong, or is the code? Say which, with the requirement line
   (spec, ticket, note) that settles it. No line, no edit: fix the code.
2. Never change an expected value to the value the code now returns. The
   expected value comes from the requirement, never from the output.
3. A test you cannot make pass stays failing and is reported failing. Skipping
   it, loosening it or deleting it to go green is a fake result.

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
10. Read the exit code of the check itself, never through a pipe
    (`cmd | tail` returns tail's code; a PR was merged on red CI that way).
11. Walk the request item by item. Each one is done (with proof), not done
    (with the reason), or blocked (with the error line). Partial work is never
    reported as done, and the list is finished before reporting, not paused.
12. Run `sabotage_check.py` on the diff and paste its last line, plus every
    ACCEPTED line, in the report.

**Before you use a fact, API or name**
13. An API, flag, package, path or credential you have not seen in this repo,
    its docs (`context7`) or its source does not exist yet. Check, then use.
    New dependency: confirm it on the registry first.

**After compaction, or a long session**
14. Re-read the project's CLAUDE.md and handoff before the next edit; the
    rules are not in your context any more, only a summary of them.
15. Two failed fixes for the same symptom: stop, write what was tried into
    the handoff (`nj-handoff`), and start clean rather than pile on patches.

## What this is not

Not a code review (`code-review`), not a security scan (`nj-security-review`),
not test repair (`nj-test-fixing`). It is the last gate between "I changed
things" and "I say it is done".
