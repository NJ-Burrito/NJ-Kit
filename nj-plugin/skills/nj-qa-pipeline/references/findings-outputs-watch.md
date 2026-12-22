# Capture, review, recheck, output inspection and model-change watch

## 3b. Capture, findings, review, recheck (owner, 2026-10-12)
Every draft passes these stages between a filing run and Jira (suite: `tools/findings`, `tools/review`, `tools/recheck`, `lib/findings`):
1. **Capture text:** each screenshot writes masked page text `<name>.txt` beside the PNG (`lib/evidence.ts` `snap()`), saved locally for the scan only and never put on a ticket as evidence (uploader allowlist, the owner 2026-10-19: png/jpg/jpeg/mp4/webm/gif/md/pdf only). The scan reads the text, not the picture.
2. **Findings scan:** `npm run findings -- <folder> [--service X] [--build B] [--out file]` writes `findings.jsonl` (rules: raw-iso-date, wrong-year, empty-dash, raw-boolean, untranslated-ui, raw-enum). No model call. `npm run selftest:findings` must show 9 of 12 known drafts caught and 0 false positives. A clean scan is not a pass: the 3 misses need a UI or role check.
3. **Review page:** `npm run review:build -- "<result.json glob>"` writes `reports/review/<date>.html`; approve, reject or edit each draft; export `decisions.json`.
4. **File approved only:** `npm run review:read -- decisions.json --approved-keys` lists the keys to file. Pending and rejected drafts are never filed.
5. **Recheck per build:** `npm run recheck -- [--service X] [--build B]` writes `reports/recheck/<date>-<build>.md` (unchanged / fixed / broken / new / unreachable). Env-down is `unreachable`, never `fixed`.

Build and run id (`lib/build.ts`) sit on evidence, `run-meta.json` and `filed-requests.csv` (columns `build`, `run_id`), so every row names its build.

- Inspect the output: «عرض المخرج» in the back-office request view (approved requests), and «معاينة المخرج» at the open signing desk. Screenshot it, check names, dates, numbers and Arabic wording, and file only what the output shows.
- Check the known not-a-bug list (your project profile (not shipped)) before every draft.

## 3d. Model-change watch (Phase 4, 2026-10-12)
After every Flowable export (`export.py`, `flowable_facts.py`, `diff.py`, then `watch.py`, in `project-tests/reference/flowable`), `CHANGES-since-last.md` lists each service whose BPMN changed, its suite folder and the command `npm run recheck -- --service "<card>"`. Recheck those services on staging before the next batch. A model with no suite folder is listed; the service has to be added first. Nothing is filed from the change list alone: a `broken` or `new` row goes through §3b review, and the §4a Bug-or-design check runs first. Live check (owner, 2026-11-19): the Flowable is also inspected live on staging and QA through the back-office page «متابعة الطلبات» (sidebar): its tracking button shows the process diagram of an in-progress request and the list shows each request's current task and assignee. Read only, never reassign or tick rows. It complements the export; differences between export, staging and QA are recorded. How: your project profile (not shipped).
