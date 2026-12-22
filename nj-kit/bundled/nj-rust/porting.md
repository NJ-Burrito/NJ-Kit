# Porting details

## Contents
- What `record` compares
- Regex traps
- CLI verbs and MCP tools
- Only the slow part: `go`
- 0. Profile: find what is worth moving
- Recording inputs
- 2b. Batch a hot loop
- Stalled ports and float tolerance

## What `record` compares

- `record` compares what a function **returns or throws**; for TS/JS, Python, Ruby, Go, Java, Kotlin, PHP and C# functions it also
  keeps the arguments after the call and what it printed to standard output, and `diff` compares
  both (the port takes a changed argument as `&mut` and writes its output to `stdout: &mut String`).
  In PowerShell and Swift, `bridge` keeps an export in the original (and says why) when it returns
  nothing, prints or changes an argument in place; in every language when it reads the environment or
  module state, or takes a callback or a class instance: a port that did nothing would pass every case. Tell the user which exports stayed and why; do not try
  to bridge them with `--force` (it does not apply to them) or by editing the recording.

## Regex traps

- Regex lookaround or backreferences: `fancy-regex`, not `regex`. Either way, `\w`, `\b`, `\d`
  and case-insensitive matching treat non-ASCII text differently from the source language's
  engine: passing the recorded cases is not enough. `record` adds regex traps (Turkish i, Kelvin
  sign, joiners, non-ASCII digits and spaces) to functions in files that use regexes; ask the user
  for real text the patterns see, record it with `--inputs`, and set `unicode(false)` or spell out
  ASCII classes (`[A-Za-z0-9_]`) where the original's `\w` is ASCII-only (JS without `u`, Java).

## CLI verbs and MCP tools

Tools: the `rust-anything` CLI, or the same steps as MCP tools (`rust-anything mcp`): `go`,
`profile`, `analyze`, `bridge`, `refresh`, `record`, `build`, `diff`, `bench`, `shadow`, `gate`,
`enable`, `disable`, `report`, `rules`, `fuzz`, `map`, `log`, `package`, `selftest` (checks that `diff` and `gate` refuse planted wrong ports; not part of a port), for a whole app `app_record`, `app_replay`, `app_front_door`, `app_wire`, `app_lift`, `app_drift`, for the obligation registry `obligations`, `obligations_check` and
`obligations_fallbacks` (the first two only read; the third writes only with `write` or `inputs`;
none waives, attests or binds: those are the user's decisions and have no tool, see "Rules" in
[whole-app.md](whole-app.md)), and for a new app `new` and `spec_check`.

## Only the slow part: `go`

When the user wants one slow command faster rather than a migration, `go` runs steps 0 to 5 for
the top hot function in one call:

```sh
rust-anything go -- python3 app.py          # profile, bridge, record, write rust/<fn>-rs/TASK.md
# port src/port.rs as TASK.md says (build, diff, gate), then the same command again:
rust-anything go -- python3 app.py          # build, diff, gate, and enable when all pass
```

It picks the outermost exported function of a portable unit that takes arguments, batched where
`profile` advises it (`--function` picks another), and records generated cases plus the calls the
workload makes. You are the agent: port only that function, and do not pass `--agent` (that hands
the port to another agent process). `go` switches the unit on only when every case matches, gate
passes and `bench` shows it is not slower as its callers call it; a `slower` stage names the
batch class to call from the loop or the caller to port with it. Report its stage and next step
to the user. `rust-anything report <crate>` then writes
`report/REPORT.md` and `report/card.svg` with measured numbers for the pull request.

## 0. Profile: find what is worth moving

When the goal is speed, measure before choosing anything:

```sh
rust-anything profile <repo> -- node bench.mjs      # or: python3 bench.py, ruby bench.rb,
                                                #     java -cp out Main, go test -run X -bench . ./pkg
```

It runs a real workload under the runtime's own profiler and lists hot functions with their
callers and advice. Go profiles only through `go test`. C, Kotlin, PHP, C#, PowerShell and Swift
are not supported: `profile` refuses them and names the profiler to use instead (`perf` for C).

- A small function called once per item is **not** worth porting alone: one call into Rust costs
  more than its work, and JITs (V8, the JVM, Go) run it in nanoseconds. Port it together with its
  callers, or batch it (step 2b). The advice line says which, with the exact command.
- Code that is already compiled (numba `@njit`, Cython, `@jax.jit`) runs as machine code: a Rust
  port gains little speed. `profile` lists it under "Already compiled" and says so in the advice of
  every hot function that calls it; tell the user before porting it for speed.
- If the user only wants a migration, skip to step 1.

## Recording inputs

- If the original has tests, record their calls too: `record <crate> --from-tests -- npx jest`
  (TS/JS, any runner) or `-- pytest` (Python). Every call the suite makes to the unit's exported
  functions becomes a case; the source is restored afterwards.
- Add real-world inputs with `--inputs inputs.jsonl` (`{"fn": name, "args": [...]}` per line; a file of your own, not the recording) when
  the generated ones cannot reach the interesting paths (structured arguments, domain strings).
  A string argument there that holds JSON or base64 JSON gets cases with its inner values changed
  (dates in other shapes, numbers, strings), and `fuzz` varies them further.
- If the original has no tests, `record` is the characterization suite: keep `cases.jsonl`.

## 2b. Batch a hot loop

For a function called over many items (search, scoring, formatting a list):

```sh
rust-anything bridge <repo> <unit> --batch fn:param    # or: rust-anything refresh <crate> --batch fn:param
```

This generates a class that takes the `param` values once and keeps them in Rust:
`new FnBatch(items)` (TS, Python, Java), `Mod::FnBatch.new(items)` (Ruby), `NewFnBatch(items)`
(Go). Per query, `run(<other args>)` returns every result as one array, and `rank(<other args>,
min)` returns the item indexes, best first. It runs on all cores, and errors are the original's.
Close the batch when done in Go and Java (finalizers are only a fallback).

- Make the caller build the batch once, not per query. Map returned indexes back to items with a
  plain loop; in JS, `Array.from(order, fn)` costs 20x more.
- To prepare items once (lowercase, masks, position tables), define `pub struct FnIndex` in
  `port.rs` with `new(items)` and `run(<other args>) -> Result<Vec<R>, String>`. It must give the
  same result as the function, item by item: test it against the function over every item.
- When ranking can skip work, give the index its own `rank(<other args>, min) -> Result<Vec<u32>,
  String>` (narrowing to the last query's matches as the user types, table lookups). It must
  match ranking the function's results: score high to low, ties in item order.
- A batch multiplies the port's per-item speed by the cores. Against compiled originals (Go,
  Java) the port itself must be fast: handle ASCII without Unicode tables, build each result in one
  pre-sized `String`, avoid intermediate copies. Keep `diff` passing.
- Items and other arguments: numbers, booleans and strings (Ruby: any value); results: numbers,
  booleans or strings. Not for C, PHP, C#, PowerShell or Swift: `bridge --batch` refuses them.
- Batch crates allocate with mimalloc, which is built from C. Pass `--allocator rusty_alloc` to
  `bridge` if the target has no C compiler.

## Stalled ports and float tolerance

When `diff` says the port is stalled (its `trend.stalled`: three changes to `port.rs` in a row
gained no matching case), stop editing. Show the user the remaining mismatches and ask: they may
know the rule you are missing, or decide to keep those functions in the original for now. Each
failed `gate` check carries a `fix`: run that first.

Numeric code (physics, statistics, graphics) rarely gives bit-identical floats once ported:
operation order, fused multiply-add and the math library differ. When the user accepts that,
record with `--float-tolerance 1e-9` (their number): floats then match within that share of the
larger value (absolute below 1), and `diff` and `gate` use it. Integers, strings and the same
value written differently (`3` and `3.0`) still must match exactly. Never widen a tolerance to make
a mismatch go away: a difference beyond it is a bug in the port.
