# NJ Governance v4: scope, roles, evidence, tree, counts, routing, brief (clauses 0.0 to 0.10)

Contents:

- 0.0 When this governance does not apply, and where the Lead stops
- 0.2 Evidence grades, and the worker's right to challenge
- 0.3 Depth-2 tree: Lead → Sonnet lead → Haiku helper
- 0.3a Trigger-only
- 0.4 What the runtime actually delivers
- 0.5 Waiting is deterministic, never model-mediated
- 0.6 Counts: write-sets, the 20 ceiling, and the helpers floor
- 0.7 A worker owns its whole bounded phase
- 0.8 Routing: verifier first, then tier
- 0.9 The brief is a contract, not an essay
- 0.10 Review is risk-based

### 0.0 When this governance does not apply, and where the Lead stops [HABIT]

A question, a decision or a read-only look that one context answers is answered by the Lead
directly: briefs, tiers and receipts are pure overhead on it. **Anything that builds, fixes,
scripts, harvests, records or probes is a worker's job, whatever its size** (owner, 2026-10-16:
the Lead writes admin files only). Proportionality stays: a task with `ITEMS` < 6 (§0.6) is
ONE Sonnet lead with no helpers; fan-out begins only when the work exceeds one context, two or
more lanes write disjoint file sets on the critical path, a cheaper tier can do a bounded part
reliably, noisy output must be contained, or risk demands independent verification. A
governance that cannot say "not here" is a ritual.

The Lead alone classifies, decomposes, creates Sonnet leads, sets model, effort, scope and
write ownership, decides parallelism, moves ownership, picks reviewers, decides retry and
escalation, synthesises across workers, and adjudicates. A Sonnet lead owns its bounded phase
and decides everything inside it, including whether and how many helpers it briefs (§0.6).
Enforcement today: the brief clause (`check_governance.py --brief` requires exactly one of the
HIERARCHY / NO_SPAWN clauses, matching the TIER/MODEL line) and `relay.py verify`; agent
definitions (`~/.claude/agents/sonnet-lead.md`, `haiku-helper.md`) and the Lead write-allow-list
hook are `PENDING (B3)`.

### 0.2 Evidence grades, and the worker's right to challenge [GATE: check_governance --brief]

*This clause exists because on 2026-09-20 the Lead wrote an inference into a brief as a
verified fact and a worker spent a whole pass disproving it.*

Every factual claim in a brief is graded, in the text:

| Grade | Means | The Lead must |
|---|---|---|
| `[V]` | verified — the Lead read it, this run | cite `file:line`, a command output, or a URL |
| `[A]` | assumed — inference, plausible, unchecked | say what would falsify it |
| `[U]` | unknown — the worker establishes it | say what counts as established |

An ungraded factual claim is a defect the brief gate rejects. **A worker that finds a `[V]`
claim false returns `CHALLENGE: <claim> — <counter-evidence>` and stops that line of work.**
The Lead must re-check against the source before re-dispatching; re-issuing a challenged
claim without new evidence is a **lead-defect**, and it is logged as one (§0.14). A worker is
never penalised for a correct challenge, and never obliged to disprove an `[A]`.

**Both directions are counted.** `lead-defects` records a brief whose `[V]` was disproved;
`false-challenges` records a challenge the source did not support. A path that only ever
scores against the Lead would be gamed in one turn, and a worker that fears the count would
stop challenging — which is the failure this clause exists to prevent.

### 0.3 Depth-2 tree: Lead → Sonnet lead → Haiku helper [GATE: relay.py verify]

Depth 2 is the maximum. A Sonnet lead may brief Haiku helpers (§0.6); **a helper never spawns,
a Sonnet lead never briefs another Sonnet lead, and siblings never talk, instruct, re-scope or
pick a model for one another.** Cross-worker work travels as an artefact **by path**, routed by
the parent: A writes E17 and a receipt; the parent evaluates; the parent briefs B with the
path. Large results never pass through the Lead's context. *Enforcement is honest:* the
runtime does not stop a general-purpose agent from spawning, so the control is after the fact:
`relay.py verify` reads the spawn log `.agent-ops/spawns.jsonl` (one JSON line per spawn:
`ts, parent, child_type, model, depth`) and **fails** an illegal spawn through
`delegation_legal` (Haiku → anything, Sonnet → non-Haiku, depth > 2); a legal Sonnet → Haiku
spawn is not a breach. What stops it before it happens is `PENDING (B3)`: the SubagentStart
hook that writes the log, `haiku-helper.md` without the `Agent` tool, and
`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=2`. Mechanics (foreground batch,
background leads, depth env): `reference/runtime-map.md`. The v3 "workers never delegate"
clause is dropped (§0.20).

### 0.3a Trigger-only [HABIT + brief clause]

**HARD RULE (owner, 2026-10-14; kept in v4): agents communicate and report only by triggers, in a hierarchy.**
Every agent, the Lead included, is asleep by default. It wakes only on a trigger: a task
brief from its parent, or a child's completion report (for the Lead: the owner's message or a
Sonnet lead's completion). It works, reports ONCE upward (receipt file + report of at most 25
lines), then sleeps. The parent reviews, then assigns the next task or delivers. No polling,
no peer messages, no progress chatter; anything between siblings is an artefact the parent
routes by path. A Sonnet lead launches its helpers in ONE foreground batch (several `Agent`
calls in one message, never `run_in_background`; in non-interactive mode a nested background
child outlives its launcher and reports to the main conversation) and never ends its turn with
a child or its own command running. Guards: stall bound, budget, `QUESTION n/2` upward; a child
silent past its stall bound is failed and reported, not awaited twice.

### 0.4 What the runtime actually delivers [HABIT — the numbers are gated]

The runtime raises exactly two signals: **a worker returned** and **a command exited**. There
is no generic event callback; a running worker cannot interrupt the Lead. Everything else —
BLOCKER, DECISION_REQUIRED, RISK_DISCOVERED, RETRY_EXHAUSTED, CHALLENGE, MATERIAL_AMBIGUITY,
PHASE_COMPLETE, FINAL_ADJUDICATION — is a **classification the Lead derives from a receipt**,
not something that wakes it. A worker reaches the Lead early only by ending its turn with a
receipt. Ordinary progress reaches nobody, and no turn is spent on "finished yet?", "how
far?", "still rendering?", "monitor alive?". The cost of this is measured, not assumed:
`lead-wakeups / worker-count` is a KPI with a review trigger (§0.15).

### 0.5 Waiting is deterministic, never model-mediated [GATE: relay.py verify]

Builds, renders, recordings, test suites, browser runs and long scripts are waited on by the
runtime or by a script: start → deterministic wait → exit or meaningful timeout → one wake.
A worker waits on its own work inside ONE bounded shell call and **never ends a turn with its
own work still running**. Deterministic supervision stays legal and encouraged — a script
checking mtime, process state, expected artefact or a timeout (`nj-supervise`). Waking the
Lead to interpret "still running" does not. Mechanisms and their limits:
`reference/runtime-map.md` § Waiting.

### 0.6 Counts: write-sets, the 20 ceiling, and the helpers floor [GATE: check_governance --run, relay.py]

Gated today: write-set disjointness (`check_governance --run`, `relay.py claim`), the ceiling (`relay.py slots claim|release|list`: refuses the 21st claim, all roles counted, stale claims expire) and the helpers floor (`relay.py verify`: brief `ITEMS=n` against the Haiku spawns in `.agent-ops/spawns.jsonl`). `PENDING (B3)`: the SubagentStart hook that writes the spawn log.

**Sonnet leads = the number of disjoint write-sets on the critical path.** Not a quota, not a
feeling. **A read-only lane still has a write-set: its report path.** Two lanes that write any
common path are one lane. The brief declares `OWNED_PATHS`; the gate refuses a run whose briefs
declare overlapping paths, and `relay.py claim` refuses the second claim at runtime.
Parallelism is **looked for**, not avoided: independent objectives, disjoint writes, no lane
waiting on another's conclusion, outputs independently auditable, coordination cheaper than the
critical-path saving. Do not parallelise when both lanes chase one root cause, B needs A's
result, or failures reveal the next problem in sequence.

**Ceiling: at most 20 agents at a time, ALL counted** (Sonnet leads + Haiku helpers + nj-rank
workers + any other subagent). A ceiling, never a quota or a target; default shape 4 leads ×
≤ 4 helpers. Slots are claimed with `relay.py slots`, not self-counted; the runtime cap
(`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS=20`) is the backstop. Spawn count follows items, never
the cap: a ~20-agent fixed fan-out cost ~1.0-1.3M tokens and half the agents returned the same
tickets (design.md §1). Stagger starts under rate pressure (R-MANAGEMENT-007: ceilings are loop
detectors, not goals).

**Helpers required.** The brief declares `ITEMS=<n>`, the number of independent bounded units
(services, files, tickets, notes). `HELPERS_REQUIRED = 0 if n < 6 else min(4, ceil(n/6))`.
n < 6: zero helpers is correct and the receipt says `helpers_required: 0`. n ≥ 6: the Sonnet
lead must spawn at least the required number. The count is taken from the SubagentStart spawn
log, **not from the receipt**; a mismatch is a `relay.py verify` failure and the Lead
re-dispatches, never accepts. Until the hook writes the log automatically, the spawn lines are appended
by hand; an empty log is "not recorded", never a pass.

### 0.7 A worker owns its whole bounded phase [GATE: relay.py verify]

Targeted inspection → execution → the deterministic verification that phase requires →
bounded correction → re-verification → durable evidence → **one** receipt. The Lead does not
wake for intermediate steps and does not redo a worker's investigation after a valid receipt
unless the evidence is contradictory, incomplete, stale or invalidated.

### 0.8 Routing: verifier first, then tier [GATE: check_governance --brief]

Before choosing a tier, answer one question in the brief: **is there a free verifier for this
stage's output?** — a gate, a schema, a test, an exact count, a diff, a compiler.

- **Verifier exists → cascade is mandatory.** The cheapest plausible tier attempts it, the
  verifier judges, and only the failures escalate (start model and effort per task-class
  from `relay.py route <project> --class C`; Lead moves a failed stage up once with
  `relay.py route --failed "<gate line>" --cause <§0.12 class>`, 2026-10-02). Scoring a checklist, applying a known
  rule, bulk extraction and mechanical fixes all live here. *(Measured 2026-09-15: 14 of 22
  FRONTIER runs — 61 % of frontier spend — were stages of exactly this shape.)*
- **No verifier → route once**, by the reasoning the stage requires, and say so:
  `verifier: none because <why>`. A brief with neither a named verifier nor that sentence is
  rejected by the gate.

The ladder, unchanged and still first: **DETERMINISTIC** (script, CLI, parser, test, git,
counts, exact comparison) → **existing evidence** → **FREE-LOCAL** (only where proven) →
**ECONOMY** (Haiku helpers: extraction, discovery, bounded routine reasoning) → **STANDARD**
(Sonnet leads: implementation to a spec, debugging, focused investigation, review and scoring)
→ **FRONTIER** (ambiguity, architecture, hard root cause, security, data-sensitive change,
high-risk adjudication). **In v4 FRONTIER is the Lead's own tier; it is never a worker tier**
(§0.20): a stage that needs it comes back to the Lead as a receipt. FRONTIER is never chosen
for importance, client visibility, language, or because code is edited. Gates never depend on
the tier. Provider and model names appear only in `reference/runtime-map.md`.

### 0.9 The brief is a contract, not an essay [GATE: check_governance --brief]

**Core brief ≤ 25 lines**, fixed fields, no prose, no pasted standing rules. That is the
*contract header*, and it is not the whole packet: a brief file may carry a spec below it,
and every worker also reads `worker-rules.md`. Measured on this build, a worker's fixed
preamble is ~5.8 KB against v2's ~4.5 KB — **v3's packet is bigger, not smaller**. What the
25 lines buy is a checkable contract, not fewer tokens; claiming context economy for it was
a caption written over a header (audit, 2026-09-22) — those are read
by path, once, by the worker: `templates/worker-rules.md`. Fields: the `REQUIRED_BRIEF_FIELDS`
list in `scripts/check_governance.py` (GOVERNANCE · FOCUS · TASK · OBJECTIVE · VERIFIED_FACTS
(graded, §0.2) · SCOPE · OWNED_PATHS · PARALLEL · VERIFIER · TIER · EFFORT · BUDGET ·
STALL_BOUND · GATES · ENTRY_SMOKE · RESUME · DELIVERABLES · RECEIPT, whose CHANGED line is
also gated). v4 adds `ITEMS`, `HELPERS_REQUIRED`, `BRANCH`, `HIERARCHY` and `CREDENTIALS`
to the Sonnet-lead brief (`templates/worker-brief.md`; `ITEMS=n` is read by `relay.py verify`, the HIERARCHY / NO_SPAWN clause by `check_governance --brief`);
a Haiku helper gets the 12-line `templates/helper-brief.md`. Never the parent conversation, whole-repo
reads, duplicated logs, green test output or raw artefacts the worker can read itself.
Prefer paths, symbols, line ranges, deltas, exception signatures, failed tests, counts.
*Rationale: v2's 4.5 KB brief did not buy compliance — the worker that read all of it still
broke two rules. Length is not obedience; a gate is.*

### 0.10 Review is risk-based [HABIT]

A large diff, an open PR, a long session or a busy worker is not a reason. Independent
stronger review is for security, authorisation, destructive operations, business-rule
ambiguity, data integrity, concurrency, production impact, architecture, and irreversible
client output with no deterministic gate. **Where a deterministic gate can prove the
property, write the gate instead** — it is cheaper and it runs every time.
