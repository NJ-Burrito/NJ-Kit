# Running the audit in an agent

## When a separate agent runs it

The session runs the audit itself, or gives it to one Sonnet agent (`model: "sonnet"`) when a
fresh reader is worth it: reconciling evidence, deciding wrong versus unverified.

- **Read-only.** The worker never edits the document it audits. Fixing what it
  finds is a separate stage with a separate brief, after the client has seen
  the report.
- **The report is a file**, written by the worker to
  `artifacts/verification/<doc>-<date>.md`, and it is the checkpoint — a
  revision re-runs the write, not the audit.
- **Tool-call ceiling in the brief**, and no browser unless the profile needs
  the live UI (manual and training profiles do; SRS usually does not).
- **The worker returns ≤150 words** on the fixed template:

```
FILES / GATES / ARTEFACTS / LEFTOVERS / DETAIL
FILES    — the report path
GATES    — extraction fidelity clean|corrupt; doc_scan candidates + missing tiers;
           findings by section (3/4/5/6 counts)
ARTEFACTS— the report, any diff.json
LEFTOVERS— sources that were missing, findings left unverified
DETAIL   — the report file; the director does not re-derive its numbers
```
