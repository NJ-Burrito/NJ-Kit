---
name: nj-qa-pipeline
description: 'Runs a full plain-mode QA round: Jira notes, staging check, acceptance report, automation, route walks, Bugs, re-check, Docker share. Use for full QA round, check every service; NJ-QA crew is nj-qa. خط الجودة الكامل، وكيل لكل خدمة'
---

# nj-qa-pipeline: Jira to Docker, end to end

Combines `nj-jira` (read/file/re-check/track), `nj-jira-to-automation` (notes -> checks) and `nj-automation-suite` (the folder, reports, Docker). Work runs in plain mode (§1): this file adds only the QA-specific orchestration.

## The line (each stage leaves a file the next reads; the owner's accept gates in bold)
| # | Stage | Skill | Checkpoint | Gate |
|---|---|---|---|---|
| 1 | harvest open Bugs per service | nj-jira §3 | `<RUN>/<KEY>.md` | only To Do / In Progress / In QA, this service only |
| 2 | notes N1..Nn | nj-jira §2 | `notes.md` | count; latest dated wins |
| 3 | staging check, each note once | nj-jira-to-automation | `latest-ticket.json` + evidence | every note has a verdict |
| 4 | acceptance report (PDF) | nj-automation-suite | run-report PDF | `gates.ts` pass; **the owner accepts the report** |
| 5 | automation: one test per note | nj-jira-to-automation | `jira-checks.ts`, `*.jira.spec.ts` | tsc 0, `--list`, one non-filing run |
| 6 | full route walks | this file §3 | `filed-requests.csv`, `<card>-routes-K.md` | every route run once; no «لم يُشغَّل» left |
| 7 | file Bugs for new defects | nj-jira §4 | `filed.md`, tracker | dedupe done, read-back verified |
| 8 | QA re-check of our Bugs | nj-jira §5 | `svc/<card>.json` | comment + Done / Re Opened |
| 9 | tracker | nj-jira §6 | `reports/jira-tracker/*` | `npm run jira:track` ran |
| 10 | Docker + share + 7z | nj-automation-suite | tar, sha256, 7z | `--list` inside the image; no fonts, no credentials in the archive |

Stage 4 is the one hard stop: automation is built from the notes the owner accepted, not before. Stages 6-9 may overlap per service.

Lessons of each run, with the rule each one produced: `references/lessons-2026-10-12.md` (read it before a run; new lessons are appended there).

UAT notes email from the client (ملاحظات جلسة قبول المستخدم): follow `nj-jira/references/uat-notes-standard.md` (2026-10-22 standard); do not restate it here.

## 1b. Verdict rules (2026-10-12, lesson 2)
- A note's verdict is `fixed | not-fixed | blocked | dropped | no-system-change | cannot-test` (`cannot-test` = real technical inability, reason required).
- **Dropped / no-action notes are never "untestable" (the owner 2026-10-18).** A Jira note dropped in discussion or marked no-action keeps its place as a planned check. Label it, everywhere (tracker, page, report, Jira), with exactly one of: `DROPPED` (dropped in discussion) or `NO SYSTEM CHANGE` (internal/technical follow-up). The why goes in the evidence: ticket, comment id, author, date, verbatim quote. Still check the note on the system: requested behaviour not reflected -> Bug with evidence, and the Bug/report HEADER states «مكان النقاش وما قيل» (where the note was discussed and what was said). `DROPPED`: absent = "confirmed not implemented, current behaviour stays" (not a Bug); present unexpectedly = the finding. `NO SYSTEM CHANGE`: check the area the dev comment names, or source confirmation only if it names none (say so). `cannot test` is kept only for a real technical inability, always with its reason.
- Valid blocked reasons only: the step needs a filed request or a back-office desk not yet reached; a named test-data value or account is missing (name it); the environment is down (quote the error line).
- «No ready check», «cannot test: no suite spec» and «time left» are never reasons. Write the check and run it, or check by hand.
- Payment («الفوترة») reachable only from the office network: record the environment block with the exact error, not a verdict.

## 1. Orchestration rules (owner, 2026-10-11; plain mode since 2026-10-30)
- **The session does the work itself.** Subagents are used only for truly parallel work, with `model` passed explicitly: `haiku` for mechanical work, `sonnet` for work that needs judgement.
- No model polling: the runtime delivers the completion; a script waits (`Monitor` with an until-loop, never a sleep loop).
- Stopped subagents leave partial records: read them before re-dispatching (no double filing).
- **Parallel services:** at most one agent per service (disjoint write-set = the service folder + its record file). When a service has many filing routes and they run in parallel as route shares, share K of N owns the filing tests whose 0-based sorted index i has `i % N == K`; K=0 alone runs the per-note Jira spec with `PROJ_RESUME_TICKET`, fixes TEST-class checks and writes `lib-defect-<n>.md`. Skip a route already done today (`filed-requests.csv`, the service's `-run.md`).
- Lib, reporter and tools are owned by ONE agent at a time; service agents write `lib-defect-<n>.md` instead.
- **The session decides instead of asking the owner** for anything inside his standing rules (which route, which account, how to dedupe, retry-or-skip). Ask (AskUserQuestion, options) only for what is his: destructive or outward-facing acts not already authorised, or a fork where a wrong guess costs more than asking. Contradictions between his statements go to him as a table (point, each statement with date and verbatim line, reference).

## 2. Staging-load limits (many agents, one staging)
- **Sign-in lock:** `mkdir reports/.signin-lock` (retry every 10 s; remove only if older than 4 min; never remove a fresh one; `rmdir` right after the sign-in lands). Hold it only for the sign-in. Plus the suite's own 5 s queue while reCAPTCHA is on.
- **No clock holds (lesson 3):** never hold a worker until a clock time (an 11:40 hold idled three workers). Serialise sign-ins with the lock and 3-minute spacing only.
- **Concurrency:** start 3 agents x 3 services (services run one after another inside an agent); 9 agents for single-service Jira work; 15 for route shares. Cut it down at the first wave of refusals.
- **503 / 502 / timeout on >= 3 consecutive steps:** record `STAGING`, stop that route, move on. If staging is down altogether, PAUSE the batch with a wait-until-200 loop (below), then resume; do not retry-loop the failing step.
- Wait-until-200 loop (the runtime waits, the model does not): in `Monitor`, `until [ "$(curl -s -o /dev/null -w '%{http_code}' <portal url>)" = 200 ]; do sleep 60; done; echo UP`. One wake when it prints UP.
- Real requests are a cost: at most ONE new request per service per round unless the route share says otherwise; print the real count before a filing run.
- Never press «التوقيع الرقمي»; at that desk press «معاينة المخرج», screenshot, stop. No reject/cancel/return unless it is an explicit reject test.

## 3. Full route walks
Per route, once, no retry: `npm run stage -- "<service>" "<test>" all --yes` (send -> payment -> every desk -> final approval). Data-blocked route = BLOCKED-BY-DATA with the exact message, try the other working account ONCE. Then the per-note Jira spec with `PROJ_RESUME_TICKET=<ticket>`. Triage every ❌ into TEST / PORTAL-KNOWN / PORTAL-NEW / LIB / STAGING; PORTAL-NEW -> Bug (dedupe, re-search right before create).

Read [references/findings-outputs-watch.md](references/findings-outputs-watch.md) before the first draft from a filing run (3b: capture, scan, review, recheck), before inspecting a signing desk output (3c), and after any Flowable export (3d). Only drafts approved on the review page are filed.

## 3c. Output inspection at the signing desk (2026-10-12, lessons 8–9)
- **Signing (single statement; other skills cite this section, never restate it): The signing step itself is never a defect or blocker; a reproducible signing failure (5xx with an error body, e.g. SIGN_HERE not found in PDF) is a process-blocker Bug, routed to the operations owner (owner, 2026-10-15).** Do not stop at the step itself; a failure Bug carries serial type, timestamp, endpoint, HTTP status and the one-line error body (masked), plus screenshots (main + SSO popup), console errors and exact time.

## 3e. Wrong on purpose (2026-12-20)
For every rule on a screen under test, predict the correction, enter one believable mistake, and judge what the system says:
`references/wrong-on-purpose.md`. Accepted, silent or unclear = a finding. Where the tester got stuck is a finding too.

## 4. Closing the batch
1. `npm run jira:track`; `npm run sweep-chrome` (0 orphans of yours; peers' are named, not killed).
2. Rebuild report PDFs + `reports/index.html`; ADHD pass over each output.
3. Docker image + share + 7z (nj-automation-suite): no fonts, no credentials, no Jira attachments.
4. Update the service READMEs (verdict line first), write the handoff, report once: table of services (stages ✅/❌/⛔, new Bug keys, QA actions) with the report paths.
5. **Report and email (lessons 17–18):** the report step reads the current rule file, not a copy in the builder; grep the output for retired rules (e.g. «QA only») and decide on any hit before handing it over. Email text is pasted into Outlook: plain text, no markdown bold or tables; Arabic, signed with the sender's name; a 3-line summary, one line per service, «ما يلزم» last.

## 5. Test oracles and self-healing (the owner 2026-10-18; canonical here, other skills point to it)
Sources, cite as `[id]`/`[KB#id]` like the files do: `QA-handover/self-healing-tests.md` (H/G rules, metrics), the QA knowledge base's `research/proj-e2e-baseline/oracle-integrity.md` (R rules; the base now ships as a queryable graph). Read-only inputs.
Read [references/oracles-and-healing.md](references/oracles-and-healing.md) before writing or changing an assertion or expected value, before proposing or applying a heal of a locator or wait, and when reading heal metrics.

**The one sentence.** Never change an expected value to match what the system does. If actual differs from expected the result is a **defect** (expected is right), a **question** (nobody knows which is right) or an **expectation fix with a cited source** (the rule changed); the last one needs a person.

**Verdicts.** `PASSED` (asserted, green) | `FAILED` | `OBSERVED` (recorded, not asserted) | `SKIPPED` (with reason) | `HEALED` (a human-applied heal, green, separate from passed) | `HEAL-REJECTED` (same-element proof failed or noHeal step; the scenario fails or skips with the reason).

## ADHD output (all stages)
`references/adhd-standard.md`: the single checklist every report, PDF, HTML page, terminal line and AGENT/AI note follows.

## References
- `references/adhd-standard.md`: the output standard
- Briefs of that day (templates for the worker prompts): `project-tests/.agent-ops/briefs/jt-*-2026-10-11.md`

## Screenshots: viewport only (owner, 2026-10-18, global)

## Jira stage label (owner, 2026-10-19)
Every Bug/Task carries the fixed label `phase2-uat`; rule in `nj-jira/SKILL.md` § Jira stage label.

Evidence method (the owner 2026-10-18): follow `nj-jira/references/bug-template.md` § Evidence rules (viewport + red ring + minimal mask, no .txt/.json, named shots); Suite helper `shotOf(page, target, path)` (`tests/PROJ/_shared/shot.ts` in project-tests, `lib/shot.ts` in Automation Tests) does the scroll + in-viewport assert. Tools `nj-jira/scripts/evidence-shot.ts`, `ring-pdf.py`.

## Ticket wording (owner, 2026-10-20)
Bug = five short blocks only (المشكلة / الخطوات / المتوقع / الفعلي / الدليل, each <= 3 lines), no `*Verdict:*` / `*Source:*` line, no [JIRA]/[ASSUMED] label (those stay in QA reports). Task = the owner's own work only, 2-3 labelled blocks, one line per Bug key, "Relates" links, no agent counts, no report attachments by default (canonical PROJ-5169; `nj-jira/SKILL.md` § Task wording). Layout only, no added review step.
