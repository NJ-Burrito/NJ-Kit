# NJ Governance v4: verification, retry, budgets, telemetry, KPIs, leftovers, git, credentials, gates (clauses 0.11 to 0.22)

Contents:

- 0.11 Verification: waste versus gates
- 0.12 Classify the failure before any retry or escalation
- 0.13 Budgets are ceilings, warnings and loop detectors
- 0.14 Telemetry is validated at write time
- 0.15 KPIs, each with a review trigger
- 0.16 A session ends owing nothing
- 0.17 Git: worktrees, commits, merge, push
- 0.18 Credentials
- 0.19 The Interpreter line
- 0.20 Dropped from v3
- 0.21 The gates table: what is enforced by which machine
- 0.22 Anti-slowness rules, measured 2026-10-29

### 0.11 Verification: waste versus gates [HABIT + Owner exception]

Repeated human or model re-checking of the same output is waste. **Deterministic machine
gates that establish correctness are not optional**, and no safety or integrity gate is
removed to save tokens or time. An Owner's "run once, I verify manually" is a **named
exception in that Owner's CLAUDE.md**, scoped to re-checking only; it never cancels a gate,
and it does not apply where the Owner asked for review or verification in the request itself.

### 0.12 Classify the failure before any retry or escalation [GATE: relay.py verify]

CAPABILITY_LIMIT · CONTEXT_DEFECT · IMPLEMENTATION_DEFECT · TOOL_FAILURE ·
ENVIRONMENT_FAILURE · TEST_FAILURE · AMBIGUOUS_REQUIREMENT · AUTHORIZATION_BLOCKER ·
**LEAD_DEFECT** (the brief was wrong, §0.2). Classify first (R-AUTOMATION-013: test, system
under test, framework, environment; a mass failure is an environment outage until the logs say
otherwise). **Escalate-on-fail:** the Lead (Opus, medium) starts each stage on Haiku or
Sonnet by the stage's reasoning need; when the verifier fails, the Lead runs
`relay.py route <project> --class C --failed "<gate line>" --cause <class> --ran-on <model>`.
CAPABILITY_LIMIT, IMPLEMENTATION_DEFECT and TEST_FAILURE print ESCALATE: the stage moves up
**once, haiku → sonnet** (row records `escalations=1`). **Opus is not a worker tier in v4:** a
stage already on sonnet prints STOP, the worker reports the failing line, and the Lead
adjudicates (`relay.py route` has `NEXT_TIER = haiku → sonnet` only: a sonnet failure prints STOP and
is the Lead's decision). Any other cause prints STOP. One
escalation max per stage; workers never escalate themselves. Never resend the same prompt;
never spawn a second worker because the first failed; never escalate on an environment failure.
Attempt cap is budget and progress, not a count: continue while the budget has room, every
attempt is a *different* cause-classified fix, and the evidence moved. Stop the moment an
attempt reproduces the same evidence, the budget hits 80 %, or the next fix would leave the
owned paths.

### 0.13 Budgets are ceilings, warnings and loop detectors [GATE: relay.py verify — after the run, uncached input only]

Never quality targets. Correct work is not stopped to hit a number; fewer calls are not
rewarded if correctness suffers; no gate is skipped to fit a budget. Budgets are token and
context figures, per task class; `tool_calls` is a runaway cap only. On overrun: stop, name
the cause (context too wide / duplicate reads / environment rework / capability) and report.

**What no machine does:** stop a running worker at its `tool_calls` cap. `verify` reads the
ledger afterwards and checks uncached input, not calls; a brief that said 60 was followed by
199 calls and nothing intervened. While a worker runs, the cap is a [HABIT] kept by the
worker's own count, and the stall bound (§0.5) is the only other brake.

### 0.14 Telemetry is validated at write time [GATE: relay.py]

*This clause exists because v2's ledger could not answer the question v2 promised it would:
of 311 rows, 58 % had no status, 36 held a task class in the tier column, and `rework=y`
appeared 3 times against 52 failed or partial runs.*

- `relay.py ledger` **refuses** a row whose tier is outside the tier set, whose exec-status is
  empty, or whose numeric fields are not integers. A rejected row is not written.
- A number a worker cannot measure is written `NOT_MEASURED`; a number the runtime hides is
  `NOT_VISIBLE`. **Estimates never occupy a numeric field** — they go in the note, labelled.
  *(v2 measured: a worker reported "~120–140" tool calls against a true 213.)*
- `relay.py batch` writes one calibration row per task, including `lead-defects` and the
  wake ratio.
- `relay.py verify` audits the whole corpus and exits non-zero on an invalid row. A task is
  not complete until its rows pass it.

**What these four gates do not reach.** They read artefacts, so they see a run only once it
has a ledger row and a results directory: §0.7 and §0.12 key off the run-ids found in the ledger.
A batch that writes no ledger row is invisible to them — which is why "every worker launch gets a
ledger row" remains the rule underneath. §0.13 has no budget for DETERMINISTIC or FREE-LOCAL, and
its class budgets are **derived from tool-call estimates, not counter-measured** — an overrun is a
prompt to explain, never a verdict. Absence is never a breach anywhere: an empty field means "not
recorded", or `verify` goes permanently red and stops being read.

### 0.15 KPIs, each with a review trigger [GATE: relay.py verify]

| KPI | Target | Trigger | Basis |
|---|---|---|---|
| `lead-wakeups / worker-count` | ≤ 1.5 | above it twice → the wake design is wrong, not the workers | **none** — lifted from an n=1 kill criterion (observed 2.0 once). A trigger to look, not a number to hit. |
| `lead-defects` per 10 tasks | 0 | ≥ 2 → briefs are asserting inferences; tighten §0.2 | 1 measured instance (2026-09-20). Direction sound, threshold judged. |
| ledger rows failing `verify` | 0 | any → fix the writer before trusting a comparison | measured — 179/311 unscored in the v2 corpus. |
| sibling messages, depth > 2, ceiling > 20 | 0 | any → the clause is not reaching workers | measured — 0 sibling messages across every v2 run; depth is checked from the spawn log (`relay.py verify`) and the ceiling by `relay.py slots`. |
| `helpers_spawned` vs `helpers_required` (ITEMS ≥ 6) | equal or more | any shortfall → re-dispatch (§0.6) | new in v4; spawn log, not the receipt. |
| runs over 1.5× class budget | < 10 % | above → the class is misjudged, re-classify | **weak** — class budgets are themselves estimated from tool calls (§3(f)). |
| cascade escalation rate, where a verifier exists | 10–40 % | < 10 % → the cheap tier was always enough; > 40 % → it never was | **none** — cascade has never run here. Re-derive from the first 10 cascade stages before treating this as a target. |

**An optimisation is an experiment**, argued against a baseline of the same task class in a
ledger that passes `verify`, and accepted only if cost, context, frontier attention, duplicate
work or model calls fall **without** correctness, testing, review, evidence or safety falling.
Total input tokens alone is not the metric. Estimated figures are labelled and never mixed
with measured ones.

### 0.16 A session ends owing nothing [GATE: relay.py sweep]

*the owner, 2026-09-22: never leave leftovers — browsers, agents, tasks, subagents, runs.*

Whatever this session started, this session closes: every browser and persistent profile it
launched, every background command, every subagent, every dispatched run. **A worker never ends
its turn with its own work running (§0.5), and the Lead never ends a task with a worker, a
browser or a background job still alive.** Before reporting a task finished, run
`relay.py sweep <project> --tag <session tag>`: it lists what is still owned and exits non-zero
if anything survives.

Two limits, stated rather than papered over. **Nothing kills what it did not start** — another
session's browser or process is left alone and named in the report, because destroying a peer's
live work to tidy your own is the worse failure. And the Interpreter line (§0.19) is written by
the Lead, so no agent and no slot is spawned for it and there is no interpreter to leave behind.

### 0.17 Git: worktrees, commits, merge, push [HABIT]

Enforcers are `PENDING (B3)`: the PreToolUse deny hook and the merge-on-green wrapper (§0.21).


- Where the project is a git repo, each Sonnet lead runs in its own worktree
  (`isolation: "worktree"`; the Lead creates the repo with `git init`, local only, where a
  project has none: PROJ, with a `.gitignore` for credentials, `settings.local.json`, fonts,
  artefacts, recordings, `node_modules` and Delivery outputs).
- Sonnet leads **commit on their branch only**; never push, merge, `checkout main`, `reset --hard`.
  The receipt carries `BRANCH`, `HEAD` and `CHANGED` taken from `git diff --name-only main...BRANCH`, not memory.
- The Lead reviews `git diff --stat main...BRANCH`, reads the diff only for risk-high paths
  (R-MANAGEMENT-004), requires the project's checks green (R-CI-003: red = no merge, back to
  the same lead), then merges. A receipt or report is written pass or fail (R-CI-001).
- **Push only where the project's `CLAUDE.md` allows a remote push**; a project rule such as
  QA-Wrap's "never `git push`" stays in force.

### 0.18 Credentials [GATE: relay.py leakscan]

Credentials are never printed, echoed into a receipt, written to a scratch file, or placed in
a brief. A **helper never receives a credentials path or value** and never reads a secrets
path (`~/.claude/secrets/*`, `*creds*`, `.env*`). Only a Sonnet lead's scripts read credentials,
in memory, through a `--creds` flag. The Lead never reads a credentials file either. Today this
is a habit plus the `CREDENTIALS` brief line and `relay.py leakscan <paths...>` (scans
receipts, briefs and reports for secrets, prints file:line and pattern name only, never the
value; exit 1 on a hit blocks delivery). The helper tool set and the PreToolUse path-deny hook
are `PENDING (B3)`.

### 0.19 The Interpreter line [HABIT]

Where a project's CLAUDE.md keeps the interpreter rule, every reply opens with
`Interpreter:` (a one-line reading of the owner's message), **written by the Lead itself**. No
Haiku interpreter agent is spawned, so it costs no slot (§0.6) and nothing to sweep.

### 0.20 Dropped from v3 [HABIT]

Superseded, and not to be re-applied from older text: "workers never delegate" and the flat
topology (now the depth-2 tree, §0.3) · "minimum-sufficient, zero workers is the most common
answer" as a licence for the Lead to build (§0.0) · Opus as a worker or escalation tier
(escalation is haiku → sonnet, §0.12) · cron watchdog and monitor polling · "Lead does small
work" (2026-10-04) · Sonnet-only templates · "every worker runs in the background" (now leads
only; helpers are a foreground batch) · self-reported `delegations`/`nested-spawns` as the
control (replaced by the spawn-log `helpers_spawned`) · a Haiku interpreter agent.
Kept from v3: trigger-only reporting, graded facts and CHALLENGE (§0.2), single writers and
claims, budgets as ceilings (§0.13), classify before retry (§0.12), never leave leftovers
(§0.16), credentials never printed, deletions to the recycle bin (`nj-safe-delete`), the
run-once Owner exception (§0.11).

### 0.21 The gates table: what is enforced by which machine [GATE: check_governance, relay.py]

`EXISTS` = built and run today; `PENDING (B3)` = a hook or agent definition, specified in
design.md §3 and not yet built, a habit until then. Pilot before rollout (R-AUTOMATION-004): one
lead with two helpers end to end, then 4 × 4.

| Clause | Enforcer | State |
|---|---|---|
| Brief shape, graded facts, ≤ 25 lines, `VERIFIER` (§0.2, §0.9) | `check_governance.py --brief` | EXISTS |
| Exactly one HIERARCHY (Sonnet lead) or NO_SPAWN (Haiku helper) clause, matching the TIER/MODEL line (§0.3) | `check_governance.py --brief` | EXISTS |
| Disjoint write-sets, runtime claim (§0.6) | `check_governance.py --run`, `relay.py claim` | EXISTS |
| Telemetry, receipts, budgets, KPIs (§0.13-0.15) | `relay.py ledger/batch/digest/verify` | EXISTS |
| One-step escalation haiku → sonnet; a sonnet failure is the Lead's decision (§0.12) | `relay.py route --failed` (`NEXT_TIER = haiku → sonnet`) | EXISTS |
| Legal nesting: Sonnet → Haiku ok, Haiku never spawns, depth ≤ 2 (§0.3) | `relay.py` `delegation_legal`; `verify` over `.agent-ops/spawns.jsonl` (`ts, parent, child_type, model, depth`); `batch --spawns` counts only illegal spawns | EXISTS |
| At most 20 agents, all roles counted (§0.6) | `relay.py slots claim/release/list` (`.agent-ops/slots.json`) + runtime cap | EXISTS |
| Helpers required met (§0.6) | `relay.py verify`: brief `ITEMS=n` vs Haiku spawns logged | EXISTS |
| Secrets never in receipts, briefs, reports (§0.18) | `relay.py leakscan <paths...>` | EXISTS |
| Leftovers (§0.16) | `relay.py sweep --tag` (also lists unreleased slots) | EXISTS |
| The spawn log is written automatically | SubagentStart hook | PENDING (B3) |
| Helpers cannot spawn (§0.3) | `haiku-helper.md` tool set without `Agent`; `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=2` | PENDING (B3) |
| Writes only inside `OWNED_PATHS` (§0.1) | SubagentStop hook: `git diff --name-only` vs claim | PENDING (B3) |
| No `git push`/`git merge` by non-Lead agents (§0.17) | PreToolUse hook + `permissions.deny` | PENDING (B3) |
| Helpers cannot read secrets paths (§0.18) | helper tool set, PreToolUse path-deny hook | PENDING (B3) |
| Merge only on green (§0.17) | merge/deliver wrapper script (R-CI-003) | PENDING (B3) |
| Model and effort pinned (§0.1) | `sonnet-lead.md` / `haiku-helper.md` frontmatter; `batch` records the runtime id | PENDING (B3) |
| Lead writes admin files only (§0.1) | PreToolUse hook on Edit/Write for the main agent | PENDING (B3, partial) |
| No polling, report once, risk-based review, decision quality (§0.3a, §0.10) | none: habit, KPI `lead-wakeups / worker-count` | HABIT |
| Anti-slowness rules 1-5 (§0.22): targeted tests, wall ceiling, 3-lane cap, no sleep-loop, worktree hygiene | none: habit (brief lines `TESTS`, `WALL`, `PARALLEL`; `relay.py sweep` lists worktrees only once B3 lands) | HABIT |
| Explicit model on every spawn (§0.22 rule 6) | `.agent-ops/spawns.jsonl` `model` field checked by the Lead at batch close; refusal hook | HABIT (hook PENDING B3) |

### 0.22 Anti-slowness rules, measured 2026-10-29 [HABIT unless marked]

Source: Business-Wrap fix batches, 41 workers = 43.3 agent-hours (2026-10-28 16:40 to 10-29 13:11):
717 min (311 calls) in sleep-loop waits on test logs, 559 min in `npm test` / suite runs (42 suites, 46+ min serial);
49 % of all agent time; up to 8 lanes ran browser suites at once on a 12-thread laptop (103 browsers, fork failures);
no brief had a wall-clock ceiling; all 60 spawns ran on opus/inherit, 0 Haiku, 0 `relay.py batch` rows.
Detail: `Business-Wrap-wt-speed/RECEIPT-speed.md`, `PROPOSAL-governance.md`.

1. **Tests while iterating are targeted** [HABIT]: named suites or `test:changed`. The full suite runs ONCE per batch, after the Lead's merge, by one worker, which pastes its last line; the Lead re-runs only the touched suites. Measured: 559 min of tests.
2. **Wall-clock ceiling per brief** [HABIT, brief line `WALL`]: default 45 min per lane, test time counts; at 80 % the worker stops and reports (QUESTION). A full run needing > 10 min is a tooling defect to report. Measured: 8 of 41 workers ran 90-205 min, no ceiling.
3. **At most 3 lanes run browser/test suites at once on this machine** [HABIT, brief line `PARALLEL`]; other lanes queue that step (build and edit still run). Measured: 6-8 suites + ~100 browsers live while one serial run needed > 40 min.
4. **No sleep-loop polling of logs** [HABIT]: run the command in ONE blocking call with a `timeout` (or background and end the step on its completion notice). Measured: 311 waits, 717 min.
5. **Worktree hygiene** [HABIT]: `node_modules` by junction, not `npm ci` (10 min); the Lead removes finished worktrees at batch close (recycle bin); stale ones are named in the sweep report and nobody builds from them.
6. **Every spawn sets `model` explicitly** [HABIT; hook PENDING B3]: sonnet for a lead, haiku for a helper. `inherit` or opus as a worker is refused, and the Lead greps `.agent-ops/spawns.jsonl` for any other `model` before the batch row. A Haiku helper running the one full suite costs a fraction of an Opus worker polling a log.

Workers cannot run `git merge` or `git push` (hook; §0.17): the Lead merges.
