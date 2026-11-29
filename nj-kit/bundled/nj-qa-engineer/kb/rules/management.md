# Rule pack: management

### R-MANAGEMENT-001 · Make risk analysis iterative
**Rule:** Treat risk analysis as a cycle of identification, assessment, mitigation and monitoring, and adjust the risk register when new quality risks appear during the project.
**When:** Test planning and at every test progress report.
**Because:** #1006, #1007
**Strength:** binding
**Decay:** evergreen
**Tags:** risk-based-testing, risk-register, ctal-tm

### R-MANAGEMENT-002 · Rate risk by likelihood and impact
**Rule:** Express each quality risk as a risk level built from likelihood of occurrence and impact upon occurrence, qualitatively or quantitatively.
**When:** Running a risk workshop or prioritising test effort.
**Because:** #991, #1009
**Strength:** binding
**Decay:** evergreen
**Tags:** risk-based-testing, risk-level, prioritisation

### R-MANAGEMENT-003 · Separate project risk from product risk
**Rule:** Keep project risks (schedule, budget, scope) in a separate list from product risks (quality of the product) and give each its own owner and response.
**When:** Building a risk register for a test plan.
**Because:** #992
**Strength:** advisory
**Decay:** evergreen
**Tags:** risk, project-risk, product-risk, ctfl

### R-MANAGEMENT-004 · Let quality risk decide levels and techniques
**Rule:** Use the assessed quality risks to choose test levels, test types and test techniques, and tailor the project test strategy to the project instead of copying a standard one.
**When:** Writing or reviewing a test strategy or a release test plan.
**Because:** #1038, #1025
**Strength:** advisory
**Decay:** evergreen
**Tags:** test-strategy, risk-based-testing, tailoring

### R-MANAGEMENT-005 · Document estimate assumptions and uncertainty
**Rule:** Document the assumptions behind every test estimate, state its uncertainty (for three-point estimation E = (a + 4m + b) / 6 with SD = (b - a) / 6) and update the estimate when information changes.
**When:** Giving or revising a test effort estimate.
**Because:** #1011, #1012, #1013, #988
**Strength:** binding
**Decay:** evergreen
**Tags:** estimation, three-point, assumptions, planning

### R-MANAGEMENT-006 · Define metrics at planning from the objectives
**Rule:** Define test metrics during test planning, trace each one to a test objective or risk priority, and use Goal-Question-Metric to structure them.
**When:** Choosing what to measure for a project or a sprint.
**Because:** #1014, #1032
**Strength:** binding
**Decay:** evergreen
**Tags:** metrics, gqm, test-monitoring, planning

### R-MANAGEMENT-007 · Use metrics as feedback, not targets
**Rule:** Use team metrics as feedback mechanisms and do not turn them into performance targets, because targets distort behaviour.
**When:** A manager asks for a number to be hit, or a metric starts being gamed.
**Because:** #1030
**Strength:** advisory
**Decay:** evergreen
**Tags:** metrics, agile, goodhart, ctal-at

### R-MANAGEMENT-008 · Report more than the pass rate
**Rule:** Tailor each test report to its audience and include progress, product quality, defect, risk and coverage measures, not only the pass rate.
**When:** Preparing a test progress or summary report.
**Because:** #1015, #993
**Strength:** advisory
**Decay:** evergreen
**Tags:** reporting, metrics, stakeholders, ctal-tm

### R-MANAGEMENT-009 · Define entry and exit criteria per level
**Rule:** Define entry and exit criteria for each test level, and in Agile use a Definition of Ready for stories and a Definition of Done for releasable items.
**When:** Planning a test level, a sprint or a release.
**Because:** #984, #985, #986
**Strength:** binding
**Decay:** evergreen
**Tags:** entry-criteria, exit-criteria, definition-of-done, agile

### R-MANAGEMENT-010 · Pilot and prove a tool before buying it
**Rule:** Run a pilot against the selection criteria, a proof of concept with the vendor, and a cost-benefit analysis before acquiring or building a test tool.
**When:** A team wants to adopt a new test management or automation tool.
**Because:** #1022, #1023, #1024
**Strength:** binding
**Decay:** evergreen
**Tags:** tool-selection, pilot, roi, ctal-tm

### R-MANAGEMENT-011 · Fix hygiene factors before adding incentives
**Rule:** Remove the hygiene factors that demotivate when missing before adding rewards, because motivators drive growth while missing hygiene factors cause dissatisfaction.
**When:** Planning to motivate or retain a test team.
**Because:** #1021
**Strength:** advisory
**Decay:** evergreen
**Tags:** team, motivation, herzberg, ctal-tm

### R-MANAGEMENT-012 · Weigh independence of testing
**Rule:** Choose the degree of tester independence by weighing its benefit (different failures found, assumptions challenged) against its drawbacks (isolation, lost developer responsibility, bottleneck).
**When:** Organising who tests what.
**Because:** #1000, #1001
**Strength:** advisory
**Decay:** evergreen
**Tags:** independence, team-organisation, ctfl
