# Analyse a ticket, and the harvest rule

## 2. Analyse a ticket (report + automation inputs)
1. Fetch the ticket (`expand=renderedFields,changelog`): description, EVERY comment (date + author), EVERY attachment (images: read each one).
2. Write `notes.md`: each distinct note `N1..Nn` = short title, verbatim Arabic line, source (`KEY · date · author`), what "fixed" looks like on screen, testable on staging yes/no and why (dropped / no-action notes are never "untestable": label `DROPPED` or `NO SYSTEM CHANGE` with ticket, comment id, author, date, quote; still check them; see nj-qa-pipeline §1b). Count before writing: none dropped, none merged silently. Conflicts table at the end.
3. Check each note ONCE on the live portal (staging) -> `latest-ticket.json` (verdict `fixed | not-fixed | blocked | dropped | no-system-change | cannot-test`, evidence paths). Skill `nj-jira-to-automation` turns the notes into runnable checks.
4. Report: verdict + chips first (`3 ❌ · 5 ✅ · 2 محجوب`), red first, one card per note, a «الخطوة التالية» line per card, evidence collapsed.

## 3. Harvest rule (standard run, the owner/boss 2026-10-11)
- Scope: **Bugs of the service only**, status **To Do / In Progress / In QA**, found by ONE JQL, **no link depth** (no root, no parent/child walk, no related-of-related). Done / Not Bug / Closed are not counted. **Our own filed Bugs count while they are open.**
- Keep a hit only if it is about THIS service (card title, route, screen); list the excluded ones and why. Zero hits is a valid result: say so, write no checks.
- JQL shape: `project = <KEY> AND issuetype = Bug AND status in ("To Do","In Progress","In QA") AND (summary ~ "\"t1\"" OR text ~ "\"t1\"" ...)` over the service's terms (Arabic title variants, route slug, request-type code).
- Old deep harvests (depth 3, `root`/`keepKeys`) are retired: recycle their folders when re-harvesting.

**Not-a-bug rule (owner, 2026-10-22, permanent, in the generator):** a ticket whose status OR resolution matches not a bug / won't fix / rejected / invalid / works as designed / by design / «ليس خطأ» / «ليست مشكلة» / «مرفوض» renders sorted first with a thick red halo, the chip «🚫 ليس Bug», and a block with the transition author (changelog), date and their latest comment (`notBugOf` in `tools/jira-tracker/core.ts`; mirrored in `nj_rank.py`).
