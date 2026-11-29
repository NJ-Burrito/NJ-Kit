# CTEL-TM-OTM practice bank: key

One line per question: the key letter(s), then the reason; under it one why-not line per wrong option. Essays have rubric lines instead. Cover this file until you have answered.

Q-ctel-tm-otm-01: b -- the vendor develops and unit-tests a portion that the recipient integrates and tests at the later levels
why-not: a = that describes full outsourcing, where the recipient only accepts; here the recipient tests three levels
why-not: c = that reverses the roles: here the vendor develops and the recipient tests
why-not: d = the contract splits the levels between the parties; it does not duplicate every level

Q-ctel-tm-otm-02: d -- turnaround times fit the risk, and support hours rest on the time-zone overlap that both sides really have
why-not: a = one hour at any time asks for round-the-clock cover across time zones, which is unrealistic and costly
why-not: b = a week for a severity 1 fix and support only in the vendor’s hours leave the recipient without help when it needs it
why-not: c = a week for severity 1 and a monthly review give no turnaround that fits a working test cycle

Q-ctel-tm-otm-03: c -- with no unit-test evidence the recipient plans for the untested case and records the extra cost
why-not: a = unit testing is the vendor’s task, but the recipient still carries the risk of an untested component
why-not: b = a statement is no evidence; acceptance alone is too late a level to find unit-level defects
why-not: d = returning the component stops the project without need

Q-ctel-tm-otm-04: b -- iii is false: a developed but untested product cannot go straight to acceptance; the other four are true
why-not: a = includes iii and leaves out i
why-not: c = includes iii and leaves out ii
why-not: d = includes iii and leaves out iv

Q-ctel-tm-otm-05: d -- a workshop on test-related project risks ends with ranked risks, owners, mitigations, triggers and reporting
why-not: a = quality risks drive test selection and are a product-risk output, not the outputs of this workshop
why-not: b = issues have already occurred; a risk workshop looks at what may happen
why-not: c = contract penalties transfer some risks but do not complete the workshop or assign owners in the test team

Q-ctel-tm-otm-06: c -- these metrics show where system testing stands against plan, risk and defect flow
why-not: a = these belong to review and test analysis, before system test execution
why-not: b = these measure the product in operation after release, not the control of a test level
why-not: d = these control the development and unit level, not system test execution

Q-ctel-tm-otm-07: a,c -- execution progress and the defect trend control the level
why-not: b = not related to test progress
why-not: d = not related to test progress
why-not: e = not related to test progress

Q-ctel-tm-otm-08: a -- 1 = A; 2 = B; 3 = C; 4 = D
why-not: b = wrong pairs: 1-B (should be 1-A), 2-A (should be 2-B)
why-not: c = wrong pairs: 3-D (should be 3-C), 4-C (should be 4-D)
why-not: d = wrong pairs: 1-C (should be 1-A), 3-A (should be 3-C)

Q-ctel-tm-otm-09: b -- a high pass rate and low discovery with a fifth unexecuted calls for a check of selection and risk coverage
why-not: a = low discovery can mean weak or repetitive tests, so it does not prove better quality
why-not: c = exit criteria also need risk coverage and the unexecuted tests
why-not: d = the data show no sign of an environment problem, so a schedule change has no basis

Q-ctel-tm-otm-10: a,c -- a very high pass rate and a collapse in discovery with high-risk tests unexecuted need explanation
why-not: b = available environments support the plan
why-not: d = validation is good practice
why-not: e = automation of regression is normal

Q-ctel-tm-otm-11: c -- a control chart separates normal variation from signals, so the manager investigates causes
why-not: a = a control chart does not replace the risk analysis that selects tests
why-not: b = predicting remaining defects is a different technique, a defect prediction or growth model
why-not: d = staffing needs estimation, not process control

Q-ctel-tm-otm-12: a -- modules where defects affect money keep the full exit criteria
why-not: b = appropriate and documented
why-not: c = appropriate for several versions in the field
why-not: d = appropriate; the decision needs the residual risk

Q-ctel-tm-otm-13: a -- communication needs an agreed language, schedule and tools
why-not: b = a suitable strategy
why-not: c = a suitable strategy
why-not: d = a suitable strategy

Q-ctel-tm-otm-14: d -- the three metric families show where the process can improve and whether improvement works
why-not: a = test cases run per tester measure activity, not the three families, and do not justify a budget
why-not: b = individual ratios would reward counting, not improving the process
why-not: c = weekly progress control uses test progress measures, not these process-level families

Q-ctel-tm-otm-15: essay
rubric: Added effort for the function: cases 15 x 2 = 30; design 30 h; execution 30 x 0.5 x 2 = 30 h; defects 15 x 1.5 x 1.5 = 33.75 h (about 34 h); regression 12 x 0.5 x 2 = 12 h; total about 106 h (about 12 percent of 870)
rubric: Effect of the earlier date: lost capacity 2 weeks x 4 testers x 40 h = 320 h; combined effect shown against the plan
rubric: Options: cut scope by risk, add testers or automation (with ramp-up cost), move the date, or accept residual risk; each with quality impact in risk terms
rubric: A recommendation with assumptions and a request that every change goes through an impact analysis
rubric: Core for pass: both changes quantified with the model, at least three options in risk terms, a recommendation; the business-outcome mapping of this essay is not confirmed, so the marker looks for at least two distinct outcomes (decisions, change management)

Q-ctel-tm-otm-16: essay
rubric: Daily test design and execution status with cases by status, blocked cases and reasons, environment status; audience test team and development lead
rubric: Daily defect status and a weekly defect trend with opened, closed and a convergence target
rubric: Planned against actual hours by activity; a risk-to-test coverage matrix; resource availability
rubric: Audience, frequency, owner and data source stated for every report; detailed defect metrics to development and summaries to project management
rubric: Validation: variances evaluated against expectations and the data checked for incorrect result updates before sending
rubric: Core for pass: four or more reports with audience, frequency, owner and metrics, and a validation step; the business-outcome mapping is not confirmed, so the marker looks for at least two distinct outcomes (reporting, governance)

Q-ctel-tm-otm-17: essay
rubric: Deviations quantified: execution 150 against 198 (-48 cases, about -24 percent); defects 230 against 160 (+70, about +44 percent); downtime, blocked cases and aged defects named
rubric: Forecast at the current rate: about 19 cases per week (150 over 8 weeks), 150 left need about 8 more weeks, so the date is at risk [calc]
rubric: Causes considered: incoming quality, environment, fix turnaround; the cause outside testing is routed to the right owner
rubric: Measures: environment support window, fix-turnaround SLA, run high-risk cases first, reduce scope or add resources, re-baseline; impact in risk terms
rubric: Report: honest status (amber or red), options with consequences, decision needed from the sponsor
rubric: Core for pass: deviations quantified, forecast, causes, measures and an honest report; the business-outcome mapping is not confirmed, so the marker looks for at least two distinct outcomes (control, reporting)
