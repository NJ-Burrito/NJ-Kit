# Measurement and adjustment (section 5)

After each batch the director appends one row per run to
`<project>/.agent-ops/ledger.md` via `relay.py ledger`. **The row is the
measurement schema** — every field nullable, nothing invented:

| field | note |
|---|---|
| `runtime` | the provider/model runtime id actually used (not the tier) |
| `tier` | DETERMINISTIC / FREE-LOCAL / ECONOMY / STANDARD / FRONTIER |
| `effort` | low / medium / high actually used (`ledger --effort`); `relay.py route` groups by it, blank = high |
| `task-class`, `role` | what the stage was, and director/worker/interpreter |
| `cached-in`, `uncached-in`, `output`, `reasoning` | token counters |
| `model-calls`, `tool-calls`, `workers`, `retries` | counts |
| `duration` | minutes |
| `exec-status`, `verify-status`, `final-status` | **three separate fields** |
| `defects`, `escalations` | found, and tier escalations used |
| `cost`, `basis` | `basis` is `actual` or `estimated` — **never mixed** |
| `lead-defects` | briefs whose `[V]` claim a worker disproved (`nj-delegate` §0.2) |

**Validation happens at write time, not at analysis time** `[GATE: relay.py]`. `ledger`
refuses — and does not write — a row whose `tier` is outside the tier set, whose
`exec-status` is empty or not one of ok/partial/failed, whose numeric fields are not
integers, or whose `--cost` arrives without `--basis`. The rejection names the field.

**Two honest blanks, and no third option.** `NOT_MEASURED` means the worker could not measure
it; `NOT_VISIBLE` means the runtime hides it. Both are legal in non-numeric fields only. **An
estimate may never occupy a numeric field** — it goes in the note, labelled. A v2 worker
reported *~120–140* tool calls against a true 213; that row is worse than a blank, because a
blank is honest and a guess is evidence.

**Batch row — calibration telemetry (v2).** One row per task, appended to
`<project>/.agent-ops/batches.md` by `relay.py batch <project> <run-id> …`. The
run-id is the TASK_ID; any flag not passed is written `NOT_VISIBLE` — never
guessed.

| group | fields |
|---|---|
| identity | `task-class`, `governance-version` (default `nj-governance-v4`) |
| Lead | `lead-runtime`, `lead-tier`, `lead-effort` |
| workers | `worker-count`, `peak-concurrent` — per worker (`runtime`, `tier`, `role`, tokens, retries, duration) is the ledger row above; `effort`, `ownership_scope`, `start_time`, `end_time`, `delegations` ride in the result JSON |
| wakes | `lead-wakeups`, `wake-reasons` (§0.4 names), `invalid-status-wakeups`, `model-polls`, `lead-passes-while-active` |
| parallelism | `parallelism-considered` y/n, `parallelism-used` y/n, `parallelism-reason`, `serial-deps` |
| topology | `w2w-delegations` (expected 0), `nested-spawns` (illegal nested spawns, expected 0; `batch --spawns "sonnet>haiku@2,…"` computes it and a legal Sonnet→Haiku helper is not counted) |
| v3 additions | `lead-defects`, `wake-ratio` (= lead-wakeups / worker-count, 2 dp, `NOT_VISIBLE` if either input is missing), `cascade-attempts`, `cascade-escalations`, `false-challenges` (a challenge the source did not support — counted so the challenge path cannot be gamed in one direction), `estimate-min` and `estimate-tokens` (the prediction made **before** the task ran, scored against the actual by `relay.py verify`; absent means no forecast was recorded, never zero) |
| quality | `model-passes`, `verification-result`, `review-findings`, `escalations`, `duration-min`, `note` |

What this runtime shows today: the `Agent` result gives `subagent_tokens`,
`tool_uses` and `duration_ms` per worker (a total — cached / uncached / output /
reasoning split is `NOT_VISIBLE`); the Lead's own token counters are
`NOT_VISIBLE` from inside the session; wake counts and topology are counted by
the Lead from its own turns and the workers' `delegations` field.

- **Optimisations are proved, not asserted** (nj-delegate §12): baseline of the
  same task class in this ledger; accept only if cost, context, frontier
  attention, duplicate work or model calls fall **without** correctness,
  testing, review, evidence or safety falling. Total input tokens alone is not
  the metric.
- An agent that needed rework **twice for the same cause** → write the lesson
  through `nj-learn` into the skill that owns the subject, and update the brief
  template.
- Revise tier routing from the ledger: promote a class that keeps failing for
  *capability*, demote one that never needed the tier. Rework rate for
  environment-sensitive workflows is read on its own, never mixed with reasoning
  failures.
- `relay.py stale` finds result files older than 7 days — sweep them via
  `nj-safe-delete` so a run-id's digest never mixes stale and current results.
