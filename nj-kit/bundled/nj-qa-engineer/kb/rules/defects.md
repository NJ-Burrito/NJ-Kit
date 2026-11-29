# Rule pack: defects

### R-DEFECTS-001 · Make every report reproducible
**Rule:** Put in each defect report a unique identifier, title, author and date, test object and environment, context, a failure description that lets someone reproduce it, expected and actual results, and references.
**When:** Writing any defect report from a failed test.
**Because:** #994
**Strength:** binding
**Decay:** evergreen
**Tags:** defect-report, reproducibility, ctfl

### R-DEFECTS-002 · Fill severity and priority as separate fields
**Rule:** Record severity (impact on stakeholders) and priority to fix as two separate fields and do not mark everything critical and urgent.
**When:** Logging or triaging a defect.
**Because:** #995, #994
**Strength:** binding
**Decay:** evergreen
**Tags:** severity, priority, triage, defect-report

### R-DEFECTS-003 · Report defects constructively
**Rule:** Write defect reports and results as facts about the work product, because a result can be heard as criticism of its author and confirmation bias can make people reject findings.
**When:** Communicating a failure or a negative test result to a developer or stakeholder.
**Because:** #1002
**Strength:** advisory
**Decay:** evergreen
**Tags:** communication, bias, soft-skills, ctfl

### R-DEFECTS-004 · Confirm the fix, then run regression
**Rule:** Before closing a defect re-run the test that failed or the steps that reproduced it (confirmation) and run a regression set for adverse effects in the same and other components.
**When:** A developer marks a defect as fixed.
**Because:** #990
**Strength:** binding
**Decay:** evergreen
**Tags:** confirmation-testing, regression-testing, defect-lifecycle, ctfl

### R-DEFECTS-005 · Keep the defect workflow short
**Rule:** Keep the defect workflow to a few states with different responsible roles in consecutive states, and limit report fields to what defect management or process improvement will actually use.
**When:** Setting up or changing a defect workflow in Jira or Azure DevOps.
**Because:** #1016, #1017, #1018
**Strength:** advisory
**Decay:** evergreen
**Tags:** defect-workflow, jira, azure-devops, ctal-tm

### R-DEFECTS-006 · Record where a defect was introduced and found
**Rule:** Record the phase in which a defect was introduced, detected and removed so cost-of-quality and phase-containment analysis can show where detection must improve.
**When:** Closing a defect, or preparing a retrospective or test summary report.
**Because:** #1019, #1020
**Strength:** advisory
**Decay:** evergreen
**Tags:** defect-analysis, ddp, process-improvement, ctal-tm

### R-DEFECTS-007 · Let the tool attach the evidence
**Rule:** Create the bug from the failing test step so steps, comments and diagnostics are attached automatically (Azure Test Runner Create bug), and attach files through the Jira API with the file form field and the X-Atlassian-Token: no-check header.
**When:** A manual or automated test fails and a bug must be filed with evidence.
**Because:** #414, #453
**Strength:** advisory
**Decay:** volatile, recheck 2027-01-15
**Tags:** evidence, azure-devops, jira, defect-report

### R-DEFECTS-008 · Protect vulnerability reports
**Rule:** Archive security test results and test data in secure locations and report them only to management and other authorised stakeholders.
**When:** A security test finds a vulnerability or produces sensitive test data.
**Because:** #1055
**Strength:** binding
**Decay:** evergreen
**Tags:** security-testing, reporting, confidentiality, ct-ste
