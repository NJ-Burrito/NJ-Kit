---
name: nj-rust
description: 'Port code or a whole app to Rust one unit at a time, each checked against the original''s recorded behaviour, or write a new Rust CLI. Use for: rewrite in Rust, migrate to Rust, speed this up with Rust.'
---

# Migration to Rust with rust-anything

> **nj-rust in NJ-Kit:** the command is still called `rust-anything`. Install it from its [GitHub release](https://github.com/erkamyaman/rust-anything/releases) (check `SHA256SUMS`) or with `cargo install rust-anything`. This overrides the install line below: don't run `rust-anything setup` unless the user asks, because it copies this skill again under its old name. Start with `analyze`, which only reads. "Port it" is a decision the numbers make: if the time goes on a network, a browser or a model, say so and don't port.
>
> House-rule guards:
> - `record`, `go` and `app record` run the original's real code. Never on staging flows that file requests; work on a copy.
> - `go --agent` may only name a Claude model.
> - New crates and deletions follow the global rules (recycle bin, no force-push).

rust-anything gives you ground truth; you write the Rust. Port one unit at a time, even when the
goal is the whole app, and call a unit's port done only when `gate` passes. A whole app is done
only when `rust-anything obligations <repo> --check` also lists nothing and `app lift` has passed.

**Whole app to a pure Rust app** (the user wants the app rewritten in Rust, with the original kept
only as reference): read [whole-app.md](whole-app.md) first and follow it. It grills the user on
the decisions, researches the dependencies, records the whole app, puts a Rust front door in front
of the original, runs the steps below for every unit, then lifts the app to a standalone Rust
binary (or, for a library, one pure Rust crate). CLIs, HTTP servers and libraries.

**A new app in Rust** (nothing to port: the user wants a new command-line tool): read
[new-app.md](new-app.md) and follow it. The user's approved cases stand in for the original:
`rust-anything new` starts the app with a spec, the user approves its cases, and `spec check`
decides when it is done.

The language is detected; `--lang` overrides it. The steps are the same for every language; the
bridge and the traps differ, and the original's callers keep their API. **Before writing a port,
read the file for the unit's language** in [languages/](languages/): how its constructs map to
Rust, and the traps that made recorded cases differ.
[typescript.md](languages/typescript.md) (TS and JS), [python.md](languages/python.md),
[go.md](languages/go.md), [ruby.md](languages/ruby.md), [java.md](languages/java.md),
[kotlin.md](languages/kotlin.md), [c.md](languages/c.md), [php.md](languages/php.md),
[csharp.md](languages/csharp.md), [powershell.md](languages/powershell.md),
[swift.md](languages/swift.md).

**One slow command, not a migration (`go`), or a speed goal (step 0, `profile`):** read [porting.md](porting.md) first (it also lists every verb).

If the MCP tools are not available, use the CLI; if `rust-anything` is not installed, ask the user
to install it (`cargo install rust-anything`) and run
`rust-anything setup`, then restart the agent. When a step fails because a runtime, the agent
setup or the MCP server is missing or out of date, run `rust-anything doctor`: it checks each one
and prints the command that fixes it.

## 1. Plan, then stop

```sh
rust-anything analyze <repo> -o plan.md        # people
rust-anything analyze <repo> --json            # you: schema rust-anything/analyze@1
```

- Present the `start_here` units (best first ports) and the order by package and wave.
- Call out `keep` units (UI, editor code: they stay in the source language), `blocked` units and
  their reason, and dependencies with fit `none` or `unknown`. Do not hand-roll a missing crate
  silently: flag it.
- Before bridging any unit, ask the user its **end state**, which `bridge --end-state` records:
  - `replace`: the Rust replaces the original, which is deleted after cut-over.
  - `bindings`: callers keep importing the unit through the bindings for good, so the binding
    surface is public API.
  - `scaffold`: the bindings are temporary and are deleted at cut-over.
- Before asking for that approval, read "What `record` compares" in [porting.md](porting.md). Tell the user which exports stayed in the original and why; do not try to bridge them with `--force` or by editing the recording.

- **Wait for the user's approval of the plan, the first unit and its end state.**

## 2. Port one unit

```sh
rust-anything bridge <repo> <unit-id> --end-state <replace|bindings|scaffold>   # crate in <repo>/rust/<name>; never overwrites
rust-anything record <crate>                   # the original's behavior on edge-case inputs -> cases.jsonl
```

- Read "Recording inputs" in [porting.md](porting.md) before `record` when the original has tests, the generated inputs miss paths, or it has no tests.

**A port keeps behavior, bugs included.** Port a known bug as it is, and fix it in its own change
once the port's `gate` passes, with each case the fix changes listed in `known-diffs.jsonl` and its
reason, but only after the user says yes (step 3): never to turn a red `diff` or `gate` green. A change that ports and fixes at once cannot be told apart from a regression.

Write the port in `src/port.rs` only; `src/lib.rs` and the wrappers are generated. After changing
a signature in `port.rs`, run `rust-anything refresh <crate>`.

Before writing code, run `rust-anything rules <repo>` and follow every rule it lists: behavior the
user already corrected in an earlier unit. Each time the user corrects how the port behaves, add
it right away with `rust-anything rules <repo> --add "<the rule, in one sentence>"`, so the next
unit and the next agent keep it.

- Read each risk the plan lists for the unit, at its `file:line`, before writing code.
- Errors: return `Err("TypeName: message")`; the bindings raise that type in the caller's
  language (the language file says how names resolve and what `diff` compares). A unit recorded
  with `record --messages` is held to the original's message as well as its type. Inside
  `port.rs`, a small error enum is clearer; turn it into that string only in the exported
  function.
- Ordered maps and object keys: `indexmap` where order reaches output.
- Before porting code that uses regular expressions, read the regex traps in [porting.md](porting.md).

- No `unsafe`. If truly needed: minimal, isolated, with a `// SAFETY:` comment.
- Add Rust unit tests in `port.rs` for the cases you reason about. `cargo test` passing with no
  tests proves nothing: the recorded cases are the proof.
- To silence a lint, use `#[expect(lint, reason = "...")]`, not `#[allow]`, so it is flagged once
  it no longer applies.

## 2b. Batch a hot loop

For a function called over many items, read step 2b in [porting.md](porting.md).

## 3. Prove it

```sh
rust-anything build <crate>
rust-anything diff <crate>                     # must be N/N
rust-anything bench <crate>                    # original vs Rust, bridge included, with a verdict
```

`diff` groups the mismatches into distinct differences (fix the largest group first) and names
where each first differs (`at`: the channel, the JSON path, the character). To hand a failing diff
to someone else, `diff --redact` shows only shapes and hashes, no arguments or outputs.

A mismatch is a behavior difference: fix the port, never the recording. An intended difference
(the bug fix that follows a passing `gate`, or a value Rust cannot hold, such as a lone surrogate)
needs the user's yes first, then one line per case in `<crate>/known-diffs.jsonl`:
`{"fn", "args", "actual", "reason"}`, with `fn`, `args` and `actual` copied from `diff --json`. That case then passes only with exactly that result,
and `gate` fails once it no longer differs, so remove the line then. For a Python port that keeps
`int` as `i64`, `{"fn", "when": "int-beyond-i64", "reason"}` covers every mismatch of that function
whose original result is an int beyond `i64`, so `gate`'s held-out draws do not keep failing on it.
If `gate` says the recording is stale, the original changed: record again before porting further. After pulling upstream
changes, run `rust-anything map` (the `map` tool): every port marked changed needs `record`, then
`diff`, and the new mismatches are what changed upstream.

When `diff` says the port is stalled, or floats are not bit-identical, read [porting.md](porting.md).

Follow `bench`'s verdict: ship, keep the slower functions in the source language, or port a
bigger unit (batch or include the callers). Do not ship a port that makes callers slower without
saying so.

## 4. Ship it safely

```sh
rust-anything shadow <crate>                   # drop-in with the original's API
```

Load the shadow where the app loaded the original. `RUST_ANYTHING_MODE=shadow` (default) returns the
original's results and reports Rust mismatches; `new` switches to Rust; `old` turns Rust off.
The public API does not change. PHP, C#, PowerShell and Swift have no shadow module: `shadow`
refuses them and names what to do instead once `diff` passes (require or compile the generated
wrapper in place of the original; for PowerShell, `enable`).

For TS/JS, Python and PowerShell, `rust-anything enable <crate>` switches a gated unit on in place instead: one
marked block in the original files rebinds its functions to Rust for every caller.
`rust-anything disable <crate>` removes it byte for byte; `RUST_ANYTHING_UNIT_<NAME>=original`
runs the original for one run. Ask the user before enabling: it edits their source files.

## 5. Done means gate passes

```sh
rust-anything gate <crate>
```

fmt, clippy with warnings as errors, cargo tests, `unsafe` only with SAFETY comments, nothing
`unimplemented!`, every place the original fails on purpose (`throw`, `raise`, an `error` result)
reached by a recorded failing case (add one with `record --inputs` when gate names it), no
`unwrap`, `expect` or `panic!` in a function whose original returns an error (return `Err`; for a
state the original also treats as impossible, a `// INFALLIBLE: <why>` comment), the port at most
3x the original's lines plus 50 for imports and signatures (over that, use the crates `analyze` lists and fold repeated code; if
matching the original needs more, such as a parser no crate reproduces, tell the user instead of
dropping behavior: only they can allow the unit more, with a `[[size]]` decision), the
module builds, every export present, every recorded case matches. A Rust panic never matches a
recorded error: return `Err` where the original throws. Gate also fails a port that writes
recorded results into its code, has fewer tests or assertions than at its last passing gate, or
runs on an edited `cases.jsonl`: compute every result, and never weaken a test or the recording.

**Never loosen a verdict to turn it green.** These flags make a pass weaker, and only the user
decides to use them, after reading what they cover: `--accept-known-diffs`,
`--accept-smaller-recording`, `--accept-dropped` and `record --allow-dropped`, `--float-tolerance`
(above `1e-6` also `--allow-large-tolerance`), `--ignore-key-order`, `record --no-messages`, and
`enable --force`. Do not
write a `[[size]]` decision, add lines to `known-diffs.jsonl`, delete `recorded-from.json` or a recorded case, or lower
`go --min-cases` to get a pass. Each loosening is printed on the first line of the verdict; quote
it in your report. A pass whose `comparison` line lists a tolerance, accepted differences or
dropped inputs is a weaker pass: say so.

Then report to the user, and **wait for their go-ahead before the next unit**:

- what changed (files, functions, bridge, batches),
- gate output, diff counts and bench numbers,
- behavior differences or risks left (e.g. error messages differ, a napi `String` refuses lone
  surrogates), and what is left in the plan.
