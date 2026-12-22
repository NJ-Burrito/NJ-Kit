---
name: nj-delegate
description: 'NJ Governance v4 delegation: an Opus Lead decides, Sonnet leads build in worktrees, Haiku helpers do bounded work, under brief and telemetry rules. Use ONLY when the owner names nj-delegate, NJ Governance or a named delegation mode.'
---

# nj-delegate — the Lead, the Sonnet leads and the Haiku helpers

The main session (the **Lead**, a.k.a. director) **decides**: it analyses, routes, briefs,
reviews, merges, delivers and reports. It does not build. Deterministic tools and existing
evidence come first; every build, fix or script goes to a worker (§0.1). The Lead answers
questions and reads evidence itself, never broad repository exploration.

Project-agnostic: every project-specific fact comes from that project's
`CLAUDE.md`, its `.claude/skills`, and its `handoff.md`.

## 0. NJ Governance v4 — the operating model (2026-10-16)

`GOVERNANCE_VERSION = nj-governance-v4`. Supersedes nj-governance-v3 (2026-09-22) and the
2026-10-14 trigger-only note. Binding input (owner, 2026-10-16):
`research/governance-v4-2026-10-16/decisions.md`; detail in `design.md` beside it.
**This section is the one canonical statement.** Every other skill, template, CLAUDE.md and
memory file points here and never restates it; model ids live only in `reference/runtime-map.md`.

**The rule that shapes every other rule: a clause is either enforced by a named machine, or
it is marked a habit, or it is marked `PENDING (B3)` (the machine is specified, not yet
built — hooks and agent definitions — and the clause runs as a habit until it is).** No clause claims an enforcement that does
not exist. `check_governance.py --tally` counts the labels; a hand-written count is the
ungraded claim §0.2 forbids. Every clause carries `[GATE: <script>]` (a machine refuses the
violation), `[HABIT]`, or `[PENDING (B3): <enforcer>]`; §0.21 is the gates table.

**Lifecycle:** DECIDE → DISPATCH → SLEEP → RECEIPT → DECIDE. Sonnet leads and helpers
execute; the Lead decides; machines judge. The Lead is a decision authority, not a progress monitor.
**Clauses 0.0 to 0.10:** read [reference/operating-model.md](reference/operating-model.md) before writing a brief, choosing a count or a tier, spawning any agent, or handling a `CHALLENGE`.

### 0.1 Roles: the Lead decides, Sonnet leads build, Haiku helpers assist [GATE: check_governance]

| Role | Model, effort (ids: runtime-map) | Runs as | May | Must not |
|---|---|---|---|---|
| **Lead** | Opus, medium | the main session | read receipts; `git diff --stat`, then only risk-high diffs (R-MANAGEMENT-004); run the project's gate commands; decide; brief; `git merge`; push only where the project's CLAUDE.md allows it; deliver; write **admin files only**; Jira review writes (comments, transitions); answer the owner; write the Interpreter line (§0.19) | write or edit deliverable, source or script files; run harvests, records or probes; read a credentials file; poll or sleep on workers |
| **Sonnet lead** | Sonnet, medium (high only for a diagnosis brief) | background (`run_in_background: true`), completion is the trigger; own git worktree where the project is a repo | author, fix, run gates, brief Haiku helpers, review every helper receipt, commit on its branch | push, merge, touch main, write outside `OWNED_PATHS`, message a sibling, put a credential in a helper brief, end its turn with a child or its own command running |
| **Haiku helper** | Haiku, low | ONE foreground batch per phase inside a Sonnet lead | mechanical bounded work: grep, read, extract, count, probe, Jira sync, image log; write its one report file | spawn (no `Agent` tool), `git push`/`git merge`, read secrets paths, write outside its report path, decide anything |

**Admin files** (the Lead's only writes): `handoff*.md`, decision and ledger logs, `CLAUDE.md`,
memory files, trackers. The Lead's diff-and-gate review before a merge is the merge gate, not
"self-verification": the Owner's run-once exception (§0.11) is unaffected.

### Rules that apply on every task (summary; the full clauses are in the two files below)

- A question, a decision or a read-only look that one context answers is answered by the Lead directly. Anything that builds, fixes, scripts, harvests, records or probes is a worker's job (§0.0).
- Every factual claim in a brief is graded `[V]`, `[A]` or `[U]`; a worker that finds a `[V]` claim false returns `CHALLENGE` and stops that line of work (§0.2).
- Depth 2 is the maximum, a helper never spawns, siblings never talk (§0.3), and at most 20 agents run at a time, all counted (§0.6).
- Agents communicate and report only by triggers, in a hierarchy: no polling, no peer messages, no progress chatter (§0.3a).
- Deterministic machine gates that establish correctness are not optional (§0.11). Classify the failure before any retry or escalation (§0.12).
- Whatever this session started, this session closes; nothing kills what it did not start (§0.16). Push only where the project's `CLAUDE.md` allows a remote push (§0.17).
- Credentials are never printed, echoed into a receipt, written to a scratch file, or placed in a brief (§0.18).

**Clauses 0.11 to 0.22:** read [reference/verification-telemetry-git.md](reference/verification-telemetry-git.md) before retrying or escalating, recording telemetry, merging or pushing, handling a credential, or closing a batch.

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

## 1. The Lead loop

**Who leads:** the Lead runs at FRONTIER and decides; it dispatches Sonnet leads (STANDARD)
who brief Haiku helpers (ECONOMY) as §0.6 says, and no worker runs at FRONTIER (§0.8, §0.20).
Routing is verifier-first (§0.8), then by reasoning type; scoring, applying a known rule and
authoring to a spec are STANDARD, and where a free verifier exists they are a cascade. Which
runtime serves which tier: `reference/runtime-map.md`.

1. **Analyse** — deliverable, language, audience, "done" (nj-method step 1).
2. **Choose the path before a worker:** deterministic script/CLI/test/static
   check; existing artefact or evidence; a Sonnet lead for anything that builds or
   fixes (§0.0); helpers inside it by the ITEMS rule (§0.6).
3. **Pick the mode** (§2) only if delegation is needed; the user's last explicit
   mode instruction stands until changed.
4. **Route** by §3, naming only the relevant skill(s) from §4.
5. **Brief** with `templates/worker-brief.md`: numbered rules, file ownership,
   gates, deliverable paths, build/token budgets. A vague brief creates rework.
6. **Verify minimum-sufficient evidence** — a gate line, focused diff, count.
   Never repeat the worker's exploration. Visuals stay with the worker unless
   visual correctness is itself material and cannot be reduced to a check.
7. **Report** once: asked, delivered, not done and why, decisions for the user.

Keep tool output focused: failed tests over full logs, diff hunks over files,
counts over listings.

**Modes, routing and skill mapping (sections 2 to 4):** read [reference/modes-and-routing.md](reference/modes-and-routing.md) when delegation is needed, before any brief is written.

**Sections 5 to 7 and 10 to 13 (context economy, parallel batches, runaway loops and rate limits, Lead token discipline):** read [reference/lead-discipline.md](reference/lead-discipline.md) before launching more than one worker, when a run stalls, overruns or is rate limited, and before changing a routing or budget rule.

## 8. The handoff

One `handoff.md` **per project, in that project's root**, never shared. Written
with `templates/handoff.md` (six fixed headings) before `/clear`, when context
degrades, or when a rate limit stops work.

On session start, if it exists: **read it first** and continue from
`## next step`. `## failed attempts` is copied into the next brief as a "do not
try" list — that is why the second session is better than the first, not memory.
A stale handoff is worse than none.

## 9. Documenting

- Every non-obvious lesson goes through `nj-learn` into the skill that owns the
  subject, the same turn it is learned.
- The mode, worker count and budget go in the handoff's `## current state`.
- When this skill changes, update `nj-kit` in the same turn (it is bundled there
  and exported to the Desktop copy and the zip).

## Files

- `reference/operating-model.md` — clauses 0.0 to 0.10.
- `reference/verification-telemetry-git.md` — clauses 0.11 to 0.22.
- `reference/modes-and-routing.md` — sections 2 to 4.
- `reference/lead-discipline.md` — sections 5 to 7 and 10 to 13.
- `templates/worker-brief.md` — the brief skeleton.
- `templates/handoff.md` — the six-heading handoff skeleton.
- `reference/runtime-map.md` — tier → runtime for this workspace (on-demand).
- `reference/measurements-2026-09.md` — the incident numbers behind §11 and §14
  (on-demand; read only when a rule is challenged).
- `reference/high-rework.md` — browser / recording / environment-sensitive
  stages (on-demand; read before briefing one).

## 14. Lessons of 2026-09-17 — director rules

Measured in one 22h session; the numbers and the cost ranking are in
`reference/measurements-2026-09.md` §14. These supersede looser prior wording:

- Read `date` before quoting any deadline.
- A verification window is the WHOLE time an element is on screen.
- Never relay a worker's generalisation without its count.
- No sweep without one positive sample first.
- When a new instruction contradicts the previous one on the same point, ask
  ONCE before rewriting code.
- Every worker launch gets a ledger row.
- **A worker never ends its turn while its own work is still running.**
  Wait inside one bounded shell call, no background monitors of your own; the
  worker itself runs in the background and its completion is the trigger (§6, 2026-10-11).
- Not recommended as a fix: more workers, a stronger model for execution, or
  looser gates.
