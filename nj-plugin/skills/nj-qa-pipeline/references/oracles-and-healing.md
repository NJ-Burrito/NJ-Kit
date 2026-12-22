# Test oracles and self-healing (canonical)

**Oracle rules (R1-R8).**
- R1 An unasserted result is not a pass: an `observed` step reports `OBSERVED`, never `PASSED`.
- R2 Every expectation names its source (BPMN task id, catalog row, SRS section or Jira key).
- R3 An expectation is never edited in the same change that makes its test pass, without a person (reviewer label / linked business answer).
- R4 A pin is a question, not an answer: it carries date, question and expiry; expired pins go back to draft.
- R5 Derived is compared: when the test follows the live order, also compare with the reference and report any difference as a finding.
- R6 Skips are visible: the verdict line prints skipped; a skipped baseline check fails the baseline.
- R7 Prove the test can fail: one run against a known-wrong answer must turn each baseline check red.
- R8 The author is not the approver: whoever writes or fixes a test may not approve its expected values.

**Heal rules (H1-H7).**
- H1 A heal is a proposal, never a silent edit. H2 Targets: locators and waits only.
- H3 Locator order: role/label/test-id, then text, then structural; every proposal carries role, accessible name and visible text of the matched element.
- H4 Classify first (locator / flake / real bug / env); only locator failures are healed; timeouts, network and data go to the flake path.
- H5 Same-element proof: exactly 1 match whose role and accessible name (Arabic text compared exactly) equal the recorded original.
- H6 At most 1 heal attempt per step per run. H7 The filing project keeps `retries: 0`: no heal at run time; proposals come only from a failed run's trace/error, applied through review.

**Guards (G1-G9).**
- G1 Never heal an assertion, expected value, oracle value or the `observed` flag. G2 Never heal expected Arabic text, business outcomes or status values.
- G3 Never heal negative tests. G4 Human review for login, payment/fee, submission/Send, digital signature (the signature is `noHeal` and never filed as a Bug).
- G5 After a heal a reviewer compares the element with the trace screenshot; the original assertion passes unchanged.
- G6 Reject beats fake pass. G7 A step healed twice in a row is fixed in source and the heal closed. G8 Review sample: 100 % of critical-flow heals, at least 25 % (min 5) of the rest per week, 100 % for a service for 2 weeks after a false heal. G9 The heal log is the countermeasure for silent false repair.

**Metrics** (from the heal log, per run and per service; `heal.report` prints them; no published benchmark, our own baseline first):
| metric | definition |
|---|---|
| heal_attempts | locator-class proposals written |
| heals_accepted | proposals a human applied |
| false_heals_caught | applied heals later judged wrong (key quality number) |
| heal_rate | heal_attempts / steps executed, per service (high = fix the source, G7) |
| failure_split | per failed test: locator / flake / real-bug / env |
| time_to_repair | minutes from failure to merged fix |
| reject_rate | HEAL-REJECTED / attempts |

**Observe-only window: 2026-10-18 -> 2026-11-15 (4 weeks).** In both suites a reporter hook (`heal-reporter.ts` in project-tests `tests/PROJ/_shared/`; `reporter/heal.ts` in Automation Tests) writes a `proposed` record to `heal-log.jsonl` (project-tests `artifacts/`, Automation Tests `reports/`) on a locator-class failure and the test STILL FAILS. Reporters cannot change a result. No apply mode exists in code; `HEAL_MODE=observe` (default) or `off`. `noHeal` (rejected record, never proposed): login, Send, fee/payment, «التوقيع الرقمي», negative tests, assertion steps, tag `@noHeal` or annotation `noHeal`. Weekly: a human reviews proposals against the trace, applies accepted ones in source and appends `accepted`/`false-heal`. On 2026-11-15 read `heal.report`; whether any auto-apply is justified (non-critical, non-filing only) is the owner's decision. Until then the 46 unasserted scenarios (R1) are closed before any green is trusted.
