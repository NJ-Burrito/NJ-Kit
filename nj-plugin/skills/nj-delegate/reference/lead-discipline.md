# Context economy, batches, guards and Lead token discipline (sections 5 to 7 and 10 to 13)

Contents:

- 5. Context and token economy — every mode
- 6. Parallel-batch rules (any mode with more than one worker)
- 7. Guards
- 10. Batch the fixes, build once
- 11. Director token discipline — measured
- 11.1 The rules
- 11.2 One request to the user
- 11.3 Eco mode, in numbers
- 11.4 The check that catches this early
- 12. Proving an optimisation
- 13. Environment-sensitive work

## 5. Context and token economy — every mode

Numbered so a brief can cite them ("apply §5 rules 1–6").

1. **Minimum sufficient context.** Targeted search, symbols, exact line ranges,
   focused diff hunks, failed tests only, unique error signatures. `grep` first,
   then a ranged read. **No full-file read when a section suffices**, no whole
   file over 200 lines, no re-read, **no broad repository read by default**.
1b. **Evidence is extracted once and reused.** The first worker writes the
   extract, the second is given its path. A worker needing more context **asks**
   (`QUESTION n/2:`) instead of reading broadly.
2. **One command per tool call**, never a loop that spawns tools or browsers.
2b. **Batch of the same kind → one script.** More than ~3 reads, greps,
   renames, edits, moves, gate runs or API calls become one Python or PowerShell
   script, run once, printing only counts, failures and paths (write the script
   into your owned path). Twenty tool calls put twenty results in the transcript
   for ever; the script puts one line there.
3. **One typecheck, one build, one look, at most one more build.** A surviving
   small imperfection is a listed item in the report, not a third build.
4. **No sweeps across the set** when one item is in scope.
5. **Reuse the worker** (`SendMessage`) rather than spawning a new one; its
   transcript is the cheapest context there is.
6. **Reports on the §11.1 rule-4 template: a receipt of ≤ 25 lines, plus the stage
   detail file for everything else.** No raw logs, no full files in the receipt;
   the director reads the detail file only when a leftover forces it.
7. **One minimum-sufficient targeted check per result.** Avoid images unless
   visual correctness is the material claim.
8. **No model-mediated polling** (§0.5). The runtime or a script waits; asking
   "done?" costs a full-context turn.
9. **Budget phrases map to measured numbers** (RCA 2026-09-08, §11). A worker's
   cost is `API calls × its context`; the tier sets the rate (cache-read ratio per
   runtime is in `reference/runtime-map.md`: 0.05× on today's FRONTIER runtime,
   0.1× on STANDARD). Measured per worker-hour:

   | shape | measured | ≈ share of a 5-h window |
   |---|---|---|
   | one STANDARD worker, ~150k context, bounded | 4.6M input-equiv, ~\$9 | ~6 %/h |
   | one FRONTIER worker, ~150k context, bounded | 4.0M input-equiv, ~\$20 | ~13 %/h |
   | one FRONTIER worker in a rebuild loop, 250–290k context | 13–20M input-equiv, \$66–100 | **~45 %/h** |
   | five FRONTIER workers in parallel | — | **exhausts the window in ~50 min** |

   So "≤ 13 %/h" = **one STANDARD worker under rules 1–8**, or one FRONTIER
   worker with a hard context budget — *not* one unbounded FRONTIER worker: on
   2026-09-08 three of those cost \$245 between them.

   *Measured 2026-09-08 on a Fable-era Lead; re-baseline before quoting the dollar
   figures for today's FRONTIER runtime: against the FRONTIER+ runtime's list price
   it is 60 % cheaper per input token and 20 % cheaper per cache read
   (`reference/runtime-map.md`).*

## 6. Parallel-batch rules (any mode with more than one worker)

- **Disjoint files, single writer.** Every brief lists the files the worker
  owns and the files it must not touch. A worker needing a shared tool changed
  copies it first (`nj-supervise` clause 1).
- **Shared build output.** When two workers can rebuild the same artefact, say
  so in both briefs: last build wins; on a typecheck failure caused by the other
  worker's half-edit, wait 60 s, retry once, then report.
- **Reviewer → fixer.** One read-only reviewer at the tier §3 gives writes a
  page-referenced fault table **to a file**; the Lead decides, then briefs the
  fixer with that path (§0.3) — the reviewer never instructs the fixer. The
  reviewer edits nothing but its own report.
- **Research worker** writes only under its own folder and produces a rule set
  with sources plus mock-ups; it never edits the renderer.
- Launch independent workers **in one message, before waiting on any**;
  sequential only on a real dependency. Then SUPERVISORY-IDLE (§0.4).
- **Sonnet leads run in the background; helpers run in one foreground batch** (owner,
  2026-10-16 v4; background-for-leads from 2026-10-11, which superseded the 2026-09-29
  foreground rule). The Lead dispatches each Sonnet lead with `run_in_background: true`; it never
  blocks on one and stays free for the owner's messages. **The trigger method:** a lead reports ONCE,
  and its completion is the trigger (receipt file + report of at most 25 lines, then the
  runtime's task-notification wakes the Lead). The Lead does not poll, sleep or ask
  "finished yet?", and an interrupt from the owner cannot kill a background worker. A lead
  never ends its turn while anything of its own — a helper included — is still running, so the trigger means
  "done". Mid-run changes go as `AMEND:` messages (`SendMessage` to the agent id).
  Independent leads are launched in one message, one wake per batch. Every brief
  carries the `FOCUS` line. Each Sonnet lead takes `isolation: "worktree"` where the project is a repo (§0.17).
  Mechanics (workflows, resume, hooks, concurrency limit, depth env): `reference/runtime-map.md`
  § Claude Code mechanics.

## 7. Guards

- **Runaway loops.** A shell loop that kept opening browsers survived an agent
  stop once and had to be killed at the root. One harvest per command; provide
  and run a stop script (`tools/ops/stop-*.ps1 -Kill`) on every "pause"/"stop".
- **Rate limit (HTTP 429, "session limit")** kills every running worker at once
  and a new one fails the same way. Record state in `handoff.md`
  §files-in-flight and §next-step, tell the user the reset time, and resume the
  **same** agents by `SendMessage` after the reset — their transcripts survive.
  Do not respawn cold.
- **An owner message can kill a worker's running tool call** ("[Request interrupted
  by user for tool use]"); the worker never returns and nothing notifies the Lead
  (seen twice, 2026-09-27). On any progress question, check each live worker's
  transcript tail once (`/tasks`, `/workflows`). If it has not moved within its
  stall bound and the last line is that interrupt, resume the same run from cache
  (`resumeFromRunId` for a workflow, `SendMessage` for an agent); the worker
  continues from its RESUME log. Answer the owner from the journal and file
  timestamps; do not forward the question to a worker. Background dispatch for
  every Sonnet lead (§6, 2026-10-11) avoids this: an owner message does not reach it.
- **Before trusting a receipt**, compare its CHANGED list with `git status`
  (one command). A receipt with no file changes for a writing stage is a failed run.
- **"Pause"** = stop the workers, run the stop script, report the exact state.
- **A worker's "done" is a claim.** The Lead reads one gate line or opens the
  artefact — once, at the wake; it does not redo the investigation (§0.7).
- **Never fabricate** what the user asked to look real (dates, versions,
  approvals); use the real lineage and say so.
- **Retry only by cause, budget not count.** Classify first with the §0.12
  classes (LEAD_DEFECT included) and fix that cause. Never
  resend the same prompt, never escalate the tier except through
  `relay.py route --failed` (one step, once), never spawn a second worker just because the first
  failed. Full stop/question/skip mechanics: `nj-agent-ops` §6 (two questions
  per batch, then `SKIPPED`).

## 10. Batch the fixes, build once

Apply the whole fix list, verify at the cheapest checkpoint, then one build —
full statement and the measured cost with §11.1 rule 1 below.

## 11. Director token discipline — measured

On **2026-09-08** the project burned **6.6×** what it burned on 09-07 with the
same method: eleven workers ran instead of one, and worker spend went from 13 %
of the day to 88 %. **Director token discipline is worker-brief discipline.** The
rules are here; the measurement behind each one is in
`reference/measurements-2026-09.md` (same numbering), read only when a rule is
challenged.

### 11.1 The rules

0. **Once a phase is dispatched, the Lead manages; it does not execute it**
   (owner, 2026-09-16 20:15). No probes, edits, gates or monitor refreshes from
   the Lead inside a worker's phase; every such step goes into the brief.
   Inside a dispatched phase the Lead does not even do bounded deterministic work: in v4 it
   writes admin files only (§0.1) — a project may not loosen that. **Workers report
   once, at the end** — no progress messages; they stop early only for a
   `QUESTION`.
1. **Every brief carries a build budget and a token/context budget** (tool calls
   are a runaway cap only — §3(f)). Write it: *"apply the whole list, then build —
   two builds maximum; uncached input ≤ 65k, files read ≤ 15; tool_calls ≤ 80 as a
   runaway cap. If you are about to exceed a budget, stop, state the cause and what
   is left — do not abandon the work."* (measured: r1 — worth 55 % of that day's cost)
2. **Parallel only on genuinely disjoint, bounded lanes** (§0.6). Concurrency
   multiplies the *rate* against a **shared** five-hour window; parallelism is for
   bounded disjoint stages, never for open-ended loops. (measured: r2)
3. **STANDARD is the default; FRONTIER must be argued for** by §3, not by feel.
3. **STANDARD is the default; FRONTIER is the Lead's own and must be argued for** by §3, not by feel.
   The Lead derives the rule; a Sonnet lead (STANDARD) applies it to
4. **Reports: a receipt of ≤ 25 lines, plus the stage detail file for everything
   else** (owner, 2026-09-29; the old 150-word cap was dropped 2026-09-16 because it
   truncated findings). The receipt has six headings and the CHANGED list:

   ```
   STATUS:        ok | partial | failed, one clause
   FINDING:       what is true now, in the fewest lines that carry it
   EVIDENCE:      gate lines verbatim, counts, the one number that proves it
   FILES-SYMBOLS: paths (and symbols / line ranges) touched or relied on
   RISK:          what could still be wrong, and for whom
   NEXT ACTION:   the single next executable step, or "none"
   CHANGED:       every path written, from git status or a listing
   ```

   **No raw logs and no full files** in the receipt; findings tables, logs and
   reasoning go to the detail file named in the brief's RESUME line, and **the
   director reads it only when a leftover forces it**. (measured: r4)
5. **Keep images out of the director context unless visual adjudication is
   material.** The worker looks at the PNG and reports the one number or fault —
   "figure is 1,988×1,405, fits A4 landscape, no clipped box". (measured: r5)
6. **One wake-up per batch.** Launch parallel workers in **one message**, have
   each write its result to a file, act when all are done. Write a **complete
   brief**: `SendMessage` is right for *faults*, wrong for drip-feeding a brief.
   (measured: r6)
7. **No model switching mid-session.** Pick the Lead's runtime at the top
   (`reference/runtime-map.md`) and leave it; each model has its own cache.
   (measured: r7)
8. **At ~120k context, or immediately after any compaction, write `handoff.md`
   and `/clear`.** `/clear` costs nothing; `/compact` reads what it summarises.
   Close the session, do not park it past the cache TTL. (measured: r8)
9. **Do not invoke heavy skills from the director.** A skill body loaded there
   sits in context for the rest of the session. Name it **in the brief** (§4).
   Never from the director: `nj-workflow-diagram`, `artifact-design`,
   `frontend-design`, `acme-srs`, `nj-pdf-typography`, `workflow-authoring`, the
   project manuals skill, `nj-safe-delete`. The director may invoke only
   `nj-delegate`, `nj-handoff` and `nj-learn`. (measured: r9)

### 11.2 One request to the user

> **Please batch instructions into one list.** Every message wakes the director at
> full context, and each change to a live brief restarts a render cycle. One
> message listing the changes costs one wake and one rebuild instead of ten and
> ten. Interrupting is always fine when something is going wrong; it is the
> *drip* that is expensive. (measured: §11.2)

### 11.3 Eco mode, in numbers

One STANDARD worker; uncached input ≤ 65k; ≤ 2 builds; a receipt plus detail
file; no images to the director; one wake at the end — about **10×** cheaper
than the same stage as an unbounded FRONTIER loop, almost entirely from the
budgets, not the tier. (measured: §11.3)

### 11.4 The check that catches this early

Watch one number: **worker share of the day** (healthy days 13–36 %, the bad day
88 %). If a worker has passed 1.5× its class budget (§3(f)) or its runaway call
cap, or has run over an hour, stop it and ask what it is looping on.
(measured: §11.4)

## 12. Proving an optimisation

A change to routing or budgeting is an **experiment**, argued against a
**baseline of the same task class** — comparable runs already in the ledger,
never a feeling or a different class. Accept it only if it reduces cost,
context, frontier attention, duplicate work or model calls **without materially
reducing** correctness, testing, review, evidence or safety; those five are
never traded away. **Total input tokens alone is not the metric.** Report the
class, the baseline runs, the quantities that moved, and the verification result
that did not. Estimated figures are labelled estimated.

## 13. Environment-sensitive work

Browser, recording and environment-driven stages fail for environmental reasons
and are **never auto-upgraded** (2026-09-16: twelve recording attempts lost to
four silently failing helpers). Procedure on demand:
`reference/high-rework.md`.
