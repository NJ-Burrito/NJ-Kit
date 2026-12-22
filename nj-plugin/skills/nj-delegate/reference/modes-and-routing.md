# Modes, tier routing and skill mapping (sections 2 to 4)

Contents:

- 2. The three modes
- 3. Routing a stage — the decision procedure
- (a) The ladder — take the first rung that answers the question
- (b) Classify by the reasoning type, not the task title
- (c) Two downgrades — both proved on 2026-09-15
- (d) Two upgrades
- (e) Effort — named in every brief
- (f) The budget line — tokens and context, not tool calls
- (g) Overrun — diagnose, never auto-terminate
- 4. Mapping a task to the skill the worker reads first

## 2. The three modes

| Mode | Sonnet leads | Models | When | Verification | Report |
|---|---|---|---|---|---|
| **Standard** (default) | **one per disjoint write-set on the critical path (§0.6)**; helpers by the ITEMS rule; ≤ 20 agents in all | route by §3 | normal work | risk-based gates for touched scope | receipt ≤ 25 lines + detail file (§11.1 r4) |
| **Eco** | **the user's own ceiling: one lead** | STANDARD, helpers ECONOMY for bulk | user asks for economy/one worker/budget, or usage pressure is high | cheapest sufficient checks; one build, one more only if needed | receipt ≤ 25 lines + detail file |
| **Max** | **the user's own ceiling: the N they name** (smallest stated count if Max is named without N), never above the 20-agent ceiling | route by §3 | the user explicitly names a count or asks for heavy research | full gates; independent review only when risk justifies it | receipt ≤ 25 lines + detail file per lead, Lead merges |

**Count is derived, not asserted (§0.6).** Leads equal the number of disjoint write-sets on the
critical path; the fixed ceilings are the 20-agent cap and the ones the user sets (Eco, Max N).
Capacity facts bound it from above: (1) **Lead context headroom** — every completion wakes the Lead
at full context, so the count must keep the session under the ~120k handoff line; (2) **machine
and rate capacity** — two concurrent recorders on this machine, and a shared 5-hour API window that
five open-ended loops exhausted in ~50 min (§5.9, §11.1 r2); (3) **the quality the stage needs** —
one writer per disjoint file set, never two on the same files. Write the chosen count and its
reason in the brief.

**Every worker has a named benefit:** context isolation, a cheaper tier, containment of noisy
output, a specialised capability, a shorter critical path, or independent verification the risk
justifies. A worker with no nameable benefit is not launched, whatever the mode.

Mode phrases: "standard mode" → Standard; "use only one worker" → Eco;
"use N workers" → Max capped at N; "heavy research, only this time" → Max for
that task, then back.

**Script mode (`nj-agent-ops`)** changes result transport and batching, not the count policy: it
inherits the rule above. Its interpreter is the Lead's own `Interpreter:` line (§0.19), not an
agent.

## 3. Routing a stage — the decision procedure

Run this **before writing any brief**. Tiers are capability levels, not
products: **DETERMINISTIC / FREE-LOCAL / ECONOMY / STANDARD / FRONTIER**. Route
to the least expensive tier with demonstrated reliability for the class of work.
**Gates are independent of the tier** — a cheaper tier never means a lighter
gate. Which runtime serves each tier: `reference/runtime-map.md`, read only when
a brief must name one. Skipping this procedure cost 15.8 % of the 2026-09-15
worker day (audit: `<project>/project-tests/artifacts/ops/model-routing-audit-2026-09-16.md`).

### (a) The ladder — take the first rung that answers the question

1. **DETERMINISTIC** — script, CLI, parser, test, static analysis, git. Always
   deterministic, never a model: counting, filtering, file discovery, exact
   comparison, duplicate detection, log preprocessing, failed-test extraction,
   diff/stat, schema checks, applying a checklist whose rule is exact.
2. **Existing artefact or evidence** — a gate line, an accepted prior report, a
   focused diff already on disk, a ledger row.
3. **FREE-LOCAL** — only for classes it has demonstrably handled reliably here;
   never a first trial on delivery-critical work. (Empty rung on this machine.)
4. **ECONOMY** → 5. **STANDARD** → 6. **FRONTIER**.

### (b) Classify by the reasoning type, not the task title

| The stage requires | Tier |
|---|---|
| mechanical, exactly specified work, verifiable by rule | **DETERMINISTIC** |
| extraction, summarisation, discovery, bounded routine reasoning, low-risk test generation | **ECONOMY** |
| implementation to a spec, debugging, focused investigation, normal review/scoring | **STANDARD** |
| ambiguity, architecture, hard root cause, security, production- or data-sensitive change, complex orchestration, high-risk adjudication | **FRONTIER** (the Lead's own tier in v4; it comes back to the Lead as a receipt, never a worker) |

**FRONTIER is never chosen for importance alone** — not because the output goes
to the client, not because the prose is Arabic, not because code is edited. The
brief states the specific reasoning capability required, or it is not FRONTIER.

### (c) Two downgrades — both proved on 2026-09-15

1. **A review that is mostly scoring is STANDARD.** Six FRONTIER reviews that
   day returned pass/fail cells against a fixed checklist. STANDARD scores every
   cell; **FRONTIER then reads ONLY the failed or disputed cells** — a separate
   short run, never a re-read of the whole document.
2. **Authoring from a model or a spec is STANDARD, even in Arabic.** The day's
   single most expensive run (157 tool calls) was a FRONTIER authoring pass.

### (d) Two upgrades

1. **A stage that has failed twice for the same cause** — upgrade the *cause*,
   not the task: the stage returns to the Lead as a receipt for the root-cause call (FRONTIER is the Lead's tier, §0.8), then the fix goes back to
   STANDARD. An *environment* failure is never upgraded at all
   (`reference/high-rework.md`).
2. **A stage whose output goes to the client with no gate behind it.** If a gate
   can be written instead, write the gate and stay STANDARD — cheaper and
   reusable.

### (e) Effort — named in every brief

Effort is set by the **stage**, not the tier. A STANDARD stage can be high
effort; **a FRONTIER stage is never low** (if it were, it was not FRONTIER).

| effort | means | typical |
|---|---|---|
| `low` | read once, apply, stop; no exploration, no alternatives | listings, deliveries, renames, interpretation |
| `medium` *(default)* | verify at the cheapest checkpoint, one build, one look | applying a fix list, rebuilding, scoring |
| `high` | root-cause, reconcile sources, adjudicate, argue the alternative | rule derivation, unknown failures, client reconciliation |

Paste into the brief:

> **Effort: medium — verify each fix at the cheapest checkpoint (JSON/grep/gate
> line) before any build, one build, one look; do not explore beyond the files
> named above.**

(Or `low — read the named files once, apply, stop`, or `high — establish the
cause from evidence before changing anything; name the alternative you rejected
and why`.)

This field sets the *work* depth: exploration, alternatives, number of builds. It
is not the API `effort` parameter, which a worker cannot change from its brief —
a worker's model and API effort come from the `Agent` call's `model` and the agent
definition's frontmatter (`reference/runtime-map.md` § Claude Code mechanics). Do
not add "think harder / think less" prose. If a stage needs deeper reasoning, route
it to a stronger tier. The Lead's own API effort is set at session start (the
FRONTIER runtime's default is in `reference/runtime-map.md`; `xhigh`/`max` only
where a measured gain exists) and recorded in the batch row.

### (f) The budget line — tokens and context, not tool calls

Tool calls are **a runaway cap only**: measured 2026-09-16, a run under the call
cap was still 2–3× over budget on wide reads.

> `Tier: <tier> because <reasoning type>; effort: <level>; budget: uncached input ≤ <N>, output ≤ <M>, model calls ≤ <K>, files/context read ≤ <F>; tool_calls ≤ <T> (runaway cap only).`

Controlled: cached input, uncached input, output, reasoning tokens, model calls,
files/context read, retries. **When a counter is unavailable, a proxy may be
used and must be labelled** ("est. ≈ tool calls × class rate") — an estimate is
never reported as a measurement.

Class budgets, **derived** from the 2026-09-15 medians (per-run tokens there
were estimated from tool calls, not counter-measured):

| reasoning type | uncached input ≤ | files read ≤ | tool_calls (runaway) |
|---|---|---|---|
| FRONTIER (the Lead's own work; no worker budget in v4) | **150,000** | 25 | 75 |
| STANDARD | **65,000** | 15 | 75 |
| ECONOMY | **12,000** | 8 | 35 |

Output and model-call ceilings are set per brief: no measured baseline exists
yet, and an invented number is not a budget. A brief needing more says so and
says why.

### (g) Overrun — diagnose, never auto-terminate

The worker stops, states the cause; the director acts on the cause:

| cause | fix |
|---|---|
| context too wide | narrow to sections/symbols/diff hunks; name fewer files |
| duplicated reads | reuse the evidence already extracted |
| environment rework | `reference/high-rework.md`, not a tier change |
| **capability / implementation defect / test failure** | `relay.py route --failed … --cause …`: escalate haiku → sonnet once, `escalations=1`; a stage already on sonnet is reported to the Lead (§0.12) |

Any run over **1.5× its class budget** gets a one-line cause note in the
ledger's rework column, and the next brief of that class is tightened. Three
long runs in one class means the class was wrong: re-classify by (b). Never send
judgement to ECONOMY to save tokens; never send bulk to FRONTIER because it
touches code, is Arabic, or goes to the client. Split judgement from execution:
derive once at the stronger tier, apply mechanically at the cheaper one.

## 4. Mapping a task to the skill the worker reads first

The brief names the skill path; the worker reads it **before its first edit**.

| Task | Skill |
|---|---|
| Any deliverable in this repo | the project's `CLAUDE.md`, then its `.claude/skills/*` |
| SRS document, its chapters, tables, figure page | `acme-srs` (project) + `nj-workflow-diagram` |
| Verifying a document against the built system | `nj-doc-verifier` |
| The workflow figure itself | `nj-workflow-diagram` |
| PDF from HTML, fonts, copy-paste fidelity | `nj-pdf-typography` |
| Arabic/English wording, proofreading before delivery | `nj-proofread` |
| Browser automation, portal/back-office walks | the project's e2e skill (e.g. `proj-e2e`) |
| Manuals, screenshots, narrated video | the project's manuals skill (e.g. `proj-manuals`) |
| Deleting anything | `nj-safe-delete` (recycle bin, never rm) |
| Closing or resuming a session | `nj-handoff` + §8 here |
| A lesson learned mid-task | `nj-learn` |
| Installing or auditing a third-party skill / MCP | `nj-security-review` |
| A website before it ships | `nj-site-audit` |
| Setting up a new repo or machine | `nj-kit` |
| Challenging a plan before it is acted on | `nj-devil` |
