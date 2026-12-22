# Diff rules: what the gate flags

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
