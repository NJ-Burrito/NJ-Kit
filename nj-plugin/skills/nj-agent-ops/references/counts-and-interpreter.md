# Choosing count and models, and the interpreter (sections 3 and 4)

## 3. Choosing count and models

1. Name the stages (from the request, or the interpreter's brief, §4).
2. Ask first whether any agent is needed; then take the smallest count with a
   measurable benefit, within the active cap.
3. Run `nj-delegate` §3 per stage and paste its budget line verbatim:
   `Tier: <tier> because <reasoning type>; effort: <level>; budget: uncached input ≤ <N>, output ≤ <M>, model calls ≤ <K>, files/context read ≤ <F>; tool_calls ≤ <T> (runaway cap only).`
   Derived class budgets: FRONTIER ≤ 150k uncached input, STANDARD ≤ 65k,
   ECONOMY ≤ 12k. The tier → runtime map is
   `../nj-delegate/reference/runtime-map.md`, not part of the brief's policy.
4. **FRONTIER is the Lead's call (owner, 2026-09-17).** The Lead may dispatch a
   FRONTIER worker whenever the stage needs one; no fixed cap. The
   routing test is unchanged: writing to a written spec is not FRONTIER, nor is a
   review (scoring is STANDARD; FRONTIER reads only the disputed cells as its own
   short run), nor is authoring, Arabic included.
5. Measured (`<project>/artifacts/ops/model-routing-audit-2026-09-16.md`;
   the owner: *lowest-cost tier that is good enough + effort*): on 2026-09-15,
   **14 of 22 FRONTIER runs — 61 % of FRONTIER spend, 28 % of the whole day —
   were scoring, verification, authoring or apply-a-known-rule stages a lower
   tier would have done**, at the same rework and partial rates. Those per-run
   tokens are estimated from tool calls, not counter-measured, and are labelled
   so wherever quoted.
6. **Budget check after every batch:** any run over 1.5× its class budget gets a
   one-line *cause* note in the ledger (context too wide / duplicate reads /
   environment rework / capability); the next same-class brief is tightened.
   Three long runs in one class means the class was wrong. A tier is raised only
   when capability was the cause.
7. Launch every independent stage **in one message, before waiting on any**;
   the Lead is then SUPERVISORY-IDLE. Every worker, builders and editors
   included, is dispatched with `run_in_background: true` — `Agent` calls in that one
   message, one wake per batch; completion is the trigger, nobody polls (owner,
   2026-10-11, supersedes 2026-09-29; `../nj-delegate/reference/runtime-map.md` § Waiting
   and § Claude Code mechanics). Then run `relay.py digest <run-id>` once and inspect only the
   smallest extra gate/diff evidence risk requires.

## 4. The interpreter — called on a trigger

One ECONOMY interpreter per session, spawned the first time a message from
The owner is long, mixes Arabic and English, or changes a brief already running,
then kept alive via `SendMessage` — never respawned per message, never polled,
never run on agent notifications, wake-ups, hook output or the Lead's own
turns. It sits between the owner and the Lead: it turns that message into a brief.
Measured cost when it ran on every message: ≈45k tokens/message (2026-09-16).

- **Low effort by design:** read the message once, write the brief, stop. No
  advice, no execution.
- Jobs: (a) translate and summarise the raw message into
  `templates/interpreter-brief.md` (DELIVERABLE / LANGUAGE(S) / AUDIENCE /
  DONE-WHEN / CONSTRAINTS / UNCERTAINTIES-TO-CONFIRM / EXPLICIT-DO-NOTS,
  ≤ 120 words); (b) compress a worker digest when asked.
- It writes only `<project>/.agent-ops/briefs/<run-id>.md`.
- **Any other standing per-stage helper call** is held to the same test: keep it
  only where evidence shows a quality, cost or reliability gain; otherwise make
  it conditional on a named trigger, and record the decision in the ledger note.

Fallback: if `SendMessage` fails, spawn one fresh interpreter and continue — one
respawn, not a retry loop.
