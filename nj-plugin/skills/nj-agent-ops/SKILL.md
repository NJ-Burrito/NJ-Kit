---
name: nj-agent-ops
description: 'NJ Governance v4 transport under nj-delegate (which owns roles and briefs): relay.py telemetry, single-writer path claims, KPI verify, file results, batch wakes. Use ONLY when the owner names agent-ops or script mode.'
---

# nj-agent-ops — the machines under NJ Governance v3

Layers on `nj-delegate`; it does not replace its routing rules. It owns the parts of v3 that
are `[GATE: relay.py]`: **telemetry validated at write time**, a **runtime ownership
registry**, and the **KPI audit**. It also carries file-based result relay, batch-only
feedback and the trigger-spawned interpreter. **Worker count always comes from `nj-delegate` §0.6**
(the number of disjoint write-sets) so there is one source of truth.

Governance version: `nj-governance-v4` (2026-10-16; `batch` writes it by default; v3 briefs still pass
`check_governance.py --brief`). A clause here is a gate only where it names the
script that refuses the violation.

## 1. Transport

- **Inherit the count rule** (`nj-delegate` §0.6): one worker per disjoint write-set on the
  critical path; only the user's own Eco / Max N is a fixed ceiling. Script mode never
  changes the count by itself.
- **Ownership is claimed, not assumed** `[GATE: relay.py claim]`. Before a batch runs, each
  worker's owned paths are claimed:
  `relay.py claim <project> <run-id> --agent A --paths p1 p2 …`. A claim overlapping a live
  one is refused, naming both agents and the path. This is what finally enforces single-writer
  — v2 stated it in the brief and no machine checked it.
- **Hierarchy, not flat (v4).** Lead (Opus) → Sonnet lead → Haiku helpers, depth ≤ 2. A Sonnet
  lead may spawn Haiku helpers only; **Haiku never spawns**; nobody messages a peer — a result
  file is the only thing one agent leaves for another, routed through the parent. Legal pairs
  are decided by `relay.py` (`delegation_legal`): lead→sonnet|haiku, sonnet→haiku, depth ≤ 2;
  everything else is a BREACH in `verify` and in `batch --spawns`.
- **Agent slots — at most 20 live agents, all roles counted** `[GATE: relay.py slots]`.
  `relay.py slots claim <project> --agent ID --role sonnet|haiku` before spawning (refused,
  exit 1, nothing written, when 20 are active); `slots release <project> --agent ID` when the
  agent has reported; `slots list <project>`. Ledger: `.agent-ops/slots.json`. A claim older than
  `--stale-min` (default 180) expires with a WARN, so a crashed agent cannot hold a slot forever.
  `sweep` lists any unreleased slot as a leftover.
- **Helpers required** `[GATE: relay.py verify]`. A brief may carry `ITEMS n` (or `ITEMS=n`);
  required helpers = 0 if n < 6 else min(4, ceil(n/6)) (6→1, 13→3, 24+→4). `verify` counts the
  Haiku spawns in the spawn log and fails below the requirement; no log with required > 0 fails.
- **Spawn log** (written by the SubagentStart hook, one JSON object per line, default
  `<project>/.agent-ops/spawns.jsonl`, override `verify --spawn-log PATH`):
  `{"ts": "<ISO-8601>", "parent": "<spawning agent's name; carry the task id, e.g. sonnet-lead:<task-id>>",
  "child_type": "<agent type, e.g. haiku-helper>", "model": "<child model, e.g. haiku>"}`; optional
  `depth` (int, default 2). Roles are read from the words haiku / sonnet / opus in `model`
  (else `child_type`) and in `parent`; a parent naming none (e.g. `main`) is the Lead. Spawns
  are attributed to a brief when `parent` contains the brief's TASK id or file stem; with a single
  `ITEMS` brief in scope, unattributed spawns count for it.
- **Leak scan** `[GATE: relay.py leakscan]`: `relay.py leakscan <paths…> [--secrets-file F]` scans
  receipts, briefs and reports (files, or directories walked) for `sk-or-…`, `Bearer <token>`,
  `password=…`, `token=…`, `JIRA_PASS=…` carrying a real value (placeholders such as `${…}`, `<…>`,
  `****` pass), and for every literal in the secrets file (JSON string leaves, or one per line /
  `KEY=value`). It prints `file:line pattern=<name>` only — never the value — and exits 1 on a hit.
  Run it over `.agent-ops/` before reporting done.
- **Workers never hand results back through conversation.** Each writes one JSON
  file to `<project>/.agent-ops/results/<run-id>/<agent-name>.json` on the schema
  in `templates/result.schema.json`. The director reads only the **digest** that
  `scripts/relay.py digest <run-id>` prints — one line per agent — never a
  worker's transcript or its `detail_path`.
- All nj-delegate per-worker rules still apply: build and token/context budgets
  in the brief (tool calls are a runaway cap only), the STATUS / FINDING /
  EVIDENCE / FILES-SYMBOLS / RISK / NEXT ACTION receipt of ≤ 25 lines plus the
  stage detail file for everything else (`worker-rules.md` R11), minimum-sufficient
  verification, `nj-safe-delete` for deletions, no images to the director unless
  visual adjudication is material.

## 2. Agent control — activate / deactivate / monitor

- **A worker never ends its turn while its own work is still running** (session
  review 2026-09-17: a director wake storm, ≈12 full-context wakes in 3 minutes,
  traced to agents ending their turn on a background monitor/recorder).
  The worker itself runs in the background and its completion is the trigger that
  wakes the Lead (owner, 2026-10-11); it waits on its own recorders inside ONE bounded
  shell until-loop — a script waits, not one model call per check.
- **Activate** a stage only when its inputs already exist on disk. Never spin up
  a worker to wait for another.
- **Deactivate** an agent whose result JSON says `status: ok` and whose one
  director check passes. **Keep and resume** (`SendMessage`) only an agent with
  faults left — a fresh agent re-reads everything cold, the more expensive path.
- **Monitor deterministically, decide at events.** Liveness and stall are a
  script's job (output mtime vs the brief's stall bound, process state, expected
  artefact, timeout — `nj-supervise` check A); the Lead is woken only by a
  `nj-delegate` §0.4 event, never to read "still running". At the wake it reads
  the digest line: status, usage if known, leftover count. An agent found over
  **1.5× its class budget** (nj-delegate §3(f)), over its runaway call cap, or
  past its stall bound is asked what it is looping on — the early signature,
  well before a rate limit. Asking is not killing: valuable work is never
  auto-terminated on an overrun.

## 3 and 4. Count, models, budgets and the interpreter

Read [references/counts-and-interpreter.md](references/counts-and-interpreter.md) before choosing the worker count or a model, writing a budget line, dispatching a batch, or spawning the interpreter.

## 5. Measurement and adjustment

After each batch the director writes ledger and batch rows. Read [references/measurement.md](references/measurement.md) before writing a row or changing tier routing.

Batch row fields: `task-class`, `governance-version`, `lead-runtime`, `lead-tier`, `lead-effort`, `worker-count`, `peak-concurrent`, `lead-wakeups`, `wake-reasons`, `invalid-status-wakeups`, `model-polls`, `lead-passes-while-active`, `parallelism-considered`, `parallelism-used`, `parallelism-reason`, `serial-deps`, `w2w-delegations`, `nested-spawns`, `model-passes`, `verification-result`, `review-findings`, `escalations`, `lead-defects`, `false-challenges`, `estimate-min`, `estimate-tokens`, `wake-ratio`, `cascade-attempts`, `cascade-escalations`, `duration-min`, `note`.

**`relay.py verify <project>`** audits the whole corpus: one line per invalid row (row number,
field, why), then the KPI block from `nj-delegate` §0.15, exiting non-zero on any invalid row
or breached trigger. **A task is not complete until its rows pass it.**

## 6. Errors: two questions, then skip and mark

(owner, 2026-09-14; cap revised 2026-09-16.) Retry loops were the single largest
token sink measured (nj-delegate §11.1).

**Attempt cap = budget and progress, not a count (2026-09-16 19:40).** A worker
keeps going while (1) its budget has room (stop at 80 % and say so), (2) every
attempt is a *different*, cause-classified fix, and (3) the evidence moved — a
new gate line, a different refusal, a later failing step. The old fixed counts
(one fix, ≤ 2–3 rehearse cycles, two recordings per locale) are no longer
ceilings; they are the point at which the worker must show what changed. Quality
gates are never relaxed to fit a budget.

0. **Classify the cause first** — CAPABILITY_LIMIT · CONTEXT_DEFECT ·
   IMPLEMENTATION_DEFECT · TOOL_FAILURE · ENVIRONMENT_FAILURE · TEST_FAILURE ·
   AMBIGUOUS_REQUIREMENT · AUTHORIZATION_BLOCKER · **LEAD_DEFECT** (`nj-delegate` §0.12)
   — and fix that. A LEAD_DEFECT is not the worker's to fix: it returns
   `CHALLENGE: <claim> — <counter-evidence>` (§0.2), stops that line of work, and the Lead
   re-checks the source before re-dispatching. A correct challenge is a success; it costs the
   worker none of its two questions. Never resend the same prompt, never escalate the tier by hand: the Lead
   runs `relay.py route <project> --class C --failed "<gate line>" --cause <class>`, which
   prints ESCALATE (haiku → sonnet only, once, CAPABILITY_LIMIT / IMPLEMENTATION_DEFECT /
   TEST_FAILURE only; row `escalations=1`) or STOP — there is no Opus worker target (v4); a failed
   Sonnet stage is the Lead's decision. `relay.py route <project> --class C` alone
   prints the learned start model + effort per task-class from ledger.md. Never spawn another worker
   because the first failed.
1. Fix at the cheapest checkpoint. When an attempt repeats the previous evidence
   or the budget is at 80 %, or the next fix would touch files it does not own,
   **stop**.
2. Write the problem into the result JSON (`status: partial`, a leftover line
   starting `QUESTION 1/2:` with the exact error line, what was tried, and the
   two options the worker sees) and end the turn.
3. The director answers once via `SendMessage`; the worker applies it with one
   more attempt. Still failing → `QUESTION 2/2:` the same way.
4. After the second answer fails, the worker **skips and marks**: leftover line
   `SKIPPED: <item> — <error line>`; the gates file keeps the red line verbatim;
   it moves to the next item. No third question, no third retry.
5. Two questions per worker per batch, not per item. A worker out of questions
   skips and marks on the first failed fix.

`worker-rules.md` R6 carries this; the brief does not repeat it. A worker that
retries past it is stopped and its run is written to the ledger as `rework y`.

## Files

- `scripts/relay.py` — `init`, `digest`, `ledger`, `batch`, `claim`, `slots`, `leakscan`, `verify`, `estimate`, `sweep`, `route`, `stale`; the
  only channel a worker result, ledger row, batch row or path claim goes through. `ledger`
  and `batch` validate and refuse; `claim` enforces single-writer; `verify` audits the corpus
  and the KPIs.
- `../nj-delegate/scripts/check_governance.py` — `--brief` (contract, evidence grades,
  verifier; v4 briefs: exactly one of the hierarchy clause — Sonnet lead — or the no-spawn
  clause — Haiku helper — and not the retired no-delegation clause), `--run` (no overlapping
  owned paths), `--selftest` (negative controls).
- `../tests/test_v3.py` — the v3 suite behind the ledger / batch / claim / verify gates.
- `tests/test_v4.py` — the v4 suite: slots, legal spawns, route, helpers-required, leakscan, brief
  clauses (`PYTHONUTF8=1 python nj-agent-ops/tests/test_v4.py`).
- `templates/interpreter-brief.md` — the interpreter's system brief.
- `templates/result.schema.json` — worker-result JSON schema, including the
  nullable `usage` measurement block.
- `../nj-delegate/templates/worker-brief.md` — the brief skeleton; add the run-id
  and result-file path to its "Deliverables" heading.
