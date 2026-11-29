# CTEL-ITP-ATP practice bank

One mock multiple-choice paper of 25 items, the size of the multiple-choice part of the exam [KB#671], followed by three scenario essays (Q-ctel-itp-atp-26 to Q-ctel-itp-atp-28), because two of three essays are the other part of the exam [KB#672]. The paper follows the exam structure: eleven mandatory slots (the objectives of entry KB#1935, two questions each for 3.3.8 and 3.3.9 [KB#1936], our reading by position) and fourteen items drawn one per set of selectable objectives. Levels: K2 16, K3 7, K4 2, as multiple choice may contain only K2 to K4 [KB#676]. K5 and K6 objectives are examined only in the essays, so the essays are the only items at those levels [KB#677]. The formats are mixed: single choice, select two, roman-numeral statements, matching and NOT-stems. Each item tests one objective. All items are original; they are not taken from any ISTQB paper, and the official Part 1 sample exam (link only, see the Exam preparation section of the page) remains the readiness test. A score on this bank is not a score on the exam. The key, the reasons and the essay rubrics are in practice/ctel-itp-atp.key.md.

### Q-ctel-itp-atp-01
type: matching
objective: ATP-4.4.1 · chapter: 4 · level: K2
stem: Match the metrics (1-4) with their categories (A-D).

1. Defect detection percentage
2. Cost of quality ratio
3. Test execution lead-time slippage
4. Requirements coverage

A. Predictability
B. Product quality
C. Effectiveness
D. Efficiency

- a) 1-C, 2-D, 3-A, 4-B
- b) 1-D, 2-C, 3-A, 4-B
- c) 1-D, 2-C, 3-B, 4-A
- d) 1-C, 2-D, 3-B, 4-A
basis: concept: §ATP-4.4.1

### Q-ctel-itp-atp-02
type: mcq
objective: ATP-6.3.4 · chapter: 6 · level: K2
stem: In an assessment report a stakeholder asks for a high TMMi level. A cost-benefit analysis then leads the team to aim for partial adoption of a lower level. Which way of choosing a solution does this describe?

- a) Built into the model used, since the team adopted the next practice that the chosen model lists
- b) Pre-conceived, since the stakeholder had already decided which level the team should reach
- c) Based on a real solution analysis, since costs and benefits were weighed before anything was chosen
- d) A tailored mix, since a stakeholder demand was combined with a cost-benefit analysis
basis: concept: §ATP-6.3.4

### Q-ctel-itp-atp-03
type: mcq
objective: ATP-3.3.8 · chapter: 3 · level: K3
stem: An assessor applies TPI Next informally. The key area Metrics meets the checkpoints of a high maturity level, while the key area Defect management does not meet even the first level. What does the cluster concept of the model say about this finding?

- a) Clusters average the two levels, so that both key areas are reported at the same level
- b) It is a one-sided improvement, which clusters of checkpoints exist to prevent: Defect management comes before more Metrics
- c) Clusters cap the Metrics level in the matrix at the first level until Defect management reaches it
- d) Clusters belong to TMMi only, so TPI Next has no rule about this combination
basis: concept: §ATP-3.3.1

### Q-ctel-itp-atp-04
type: mcq
objective: ATP-3.3.8 · chapter: 3 · level: K3
stem: In an informal TPI Next assessment of the key area Test strategy, the assessor asks the checkpoint questions of a maturity level. A strategy document exists. The strategy is not linked to product risks. The strategy is reviewed with stakeholders. What does the assessor do with these answers?

- a) Counts the met checkpoints and reports their percentage as the maturity level of the key area
- b) Records only the checkpoint that is not met, because the other two need no evidence
- c) Replaces the questions of this level by those of the next level and records no result
- d) Records which checkpoints are met, with the evidence seen, and plots the result in the maturity matrix
basis: concept: §ATP-3.3.8

### Q-ctel-itp-atp-05
type: mcq
objective: ATP-3.3.9 · chapter: 3 · level: K3
stem: Evidence for an informal TMMi assessment: the test policy and strategy are written; every project has a test plan; monitoring is weekly with tracked actions; design and execution follow documented techniques; test environments are shared informally with no booking. What is the verdict for level 2?

- a) Reached, as four of the five areas are achieved
- b) Not reached, as Test Policy and Strategy is rated at level 3
- c) Not reached, as the Test Environment goals are not achieved
- d) Reached, with the environment rated one level lower
basis: concept: §ATP-3.3.9

### Q-ctel-itp-atp-06
type: mcq
objective: ATP-3.3.9 · chapter: 3 · level: K3
stem: Evidence for an informal TMMi assessment: policy and strategy achieved; planning achieved; test monitoring and control only partly achieved (status is reported, but corrective actions are not tracked); design and execution achieved; environment achieved. Which statement is correct?

- a) Level 2 is reached, with a note on monitoring
- b) Level 2 is not reached, as partly achieved is not achieved
- c) Level 3 is assessed now, with monitoring as a detail
- d) Level 2 for achieved areas and level 1 for monitoring
basis: concept: §ATP-3.3.9

### Q-ctel-itp-atp-07
type: mcq
objective: ATP-4.2.5 · chapter: 4 · level: K3
stem: A fishbone analysis of “regression takes nine days against a three-day target” tallies the days lost per cluster: environment waits 2.0, full-suite runs 2.5, test data rebuild 1.0, unclear scope 0.5. Applying the Pareto idea, you solve the two largest clusters first. How many days does the regression then take?

- a) 5.5 days
- b) 7.0 days
- c) 7.5 days
- d) 4.5 days
basis: concept: §ATP-4.2.5

### Q-ctel-itp-atp-08
type: mcq
objective: ATP-4.2.7 · chapter: 4 · level: K4
stem: Last release's defects per module have a mean of 10 and a standard deviation of 3. The billing module has 22 defects. Using the statistical-outlier approach with a three-sigma limit, what is the right decision for the causal analysis sample?

- a) Include its defects: 2 standard deviations above the mean
- b) Exclude its defects: 4 standard deviations above the mean
- c) Include its defects: 4 standard deviations above the mean
- d) Exclude its defects: 2 standard deviations above the mean
basis: concept: §ATP-4.2.7

### Q-ctel-itp-atp-09
type: mcq
objective: ATP-4.3.2 · chapter: 4 · level: K3
stem: Goal: reduce the defects that escape to production from the checkout module. Which question-metric pair follows the Goal-Question-Metric approach?

- a) Question: how many defects does testing find? Metric: defects found per tester per day, by test level
- b) Question: how fast are defects fixed? Metric: mean days from report to fix, by severity
- c) Question: how many tests pass? Metric: pass rate of the last three regression runs, by module
- d) Question: how many defects escape, and from where? Metric: customer-found defects in three months, by stage
basis: concept: §ATP-4.3.2

### Q-ctel-itp-atp-10
type: mcq
objective: ATP-4.3.3 · chapter: 4 · level: K3
stem: A test improvement goal is predictable test execution. The slippage metric is defined as (actual lead time minus estimated lead time) divided by estimated lead time. The estimate was 25 days and the actual lead time was 30 days. What is the slippage?

- a) 17%
- b) 83%
- c) 20%
- d) 5%
basis: concept: §ATP-4.3.3

### Q-ctel-itp-atp-11
type: mcq
objective: ATP-6.2.2 · chapter: 6 · level: K4
stem: A balanced scorecard shows the targets: raise customer satisfaction, make releases predictable, cut the cost of production failures. Which set of testing goals is derived from these targets and is measurable?

- a) Fewer customer-found defects, bounded slippage, higher detection percentage
- b) More automated tests, faster cycles, a bigger pipeline share
- c) Higher requirements coverage, fewer open defects, shorter design phase
- d) More tests per tester, less idle environment, fewer deferred tests
basis: concept: §ATP-6.2.2

### Q-ctel-itp-atp-12
type: not-stem
objective: ATP-2.1.1 · chapter: 2 · level: K2
stem: Which of the following is NOT a typical reason for test improvement named in the syllabus?

- a) Reaching the highest possible maturity in every area, whatever the business needs
- b) Reducing time to market without lowering the effectiveness of testing in the process
- c) Reducing the cost of failure that reaches customers by improving the testing that is done
- d) Showing compliance with an applicable standard that the customer or a regulator requires
basis: concept: §ATP-2.1.1

### Q-ctel-itp-atp-13
type: roman
objective: ATP-2.3.1 · chapter: 2 · level: K2
stem: Which statements about the views of quality are correct?

i. Safety-critical products stress the product and manufacturing views.
ii. Games stress the user view.
iii. A new product launched against a market window needs the value view.
iv. There is one right definition of quality for every project.
v. The transcendent view is about conformance to a managed process.

- a) i, ii and iii
- b) i, iv and v
- c) ii, iii and v
- d) i, ii and iv
basis: concept: §ATP-2.3.1

### Q-ctel-itp-atp-14
type: mcq
objective: ATP-2.4.2 · chapter: 2 · level: K2
stem: Which statement correctly relates the Deming cycle to the IDEAL framework?

- a) IDEAL is the Deming cycle with plan, do, check and act
- b) Both have the same four phases, which IDEAL renames
- c) IDEAL instantiates the Deming idea with five phases for improvement
- d) The Deming cycle instantiates IDEAL for single improvements
basis: concept: §ATP-2.4.2

### Q-ctel-itp-atp-15
type: mcq
objective: ATP-2.5.1 · chapter: 2 · level: K2
stem: Which description of a hybrid approach to improvement is correct?

- a) Model assessment in every project, analysis only after a failure
- b) One model everywhere, all measures replaced by its rating
- c) Practices from several models in turn, measures at the end
- d) Projects at higher maturity set and measure goals for the others
basis: concept: §ATP-2.5.1

### Q-ctel-itp-atp-16
type: multi(select 2)
objective: ATP-2.5.3 · chapter: 2 · level: K2
stem: Which TWO of the following are typical ways to improve people skills in test improvement?

- a) Mentoring and coaching of test personnel
- b) Introducing a defect-tracking tool for the whole team
- c) Linking skill levels to career paths and progression
- d) Switching from a continuous to a staged model
- e) Raising the coverage threshold in the exit criteria
basis: concept: §ATP-2.5.3

### Q-ctel-itp-atp-17
type: mcq
objective: ATP-2.5.5 · chapter: 2 · level: K2
stem: A team ends each sprint with a retrospective in which process changes, including changes to testing, are agreed. Which way of approaching improvement is this?

- a) Using a test approach that has an improvement cycle built in, such as the project retrospective in Scrum
- b) Adopting a standard as a benchmark against which the in-house processes and improvements are measured
- c) Focusing on a resource such as the test environment or test data, which other teams may control
- d) Running a model-based assessment against a maturity model and recording the level reached
basis: concept: §ATP-2.5.5

### Q-ctel-itp-atp-18
type: mcq
objective: ATP-3.1.2 · chapter: 3 · level: K2
stem: A department wants to improve only its defect management, at its own pace, and leave other areas alone. Which representation supports this best, and why?

- a) Staged, because it gives a systematic one-step-at-a-time path for the areas that the department chooses
- b) Staged, because a maturity level rating can be achieved for one single area of the process on its own
- c) Continuous, because single areas can be improved at different rates and all-or-nothing is avoided
- d) Continuous, because it prescribes the stages that the whole organization must pass through in a fixed order
basis: concept: §ATP-3.1.2

### Q-ctel-itp-atp-19
type: mcq
objective: ATP-3.3.3 · chapter: 3 · level: K2
stem: Which statement about the TMMi model is correct?

- a) Staged; five levels; based on CMMI; independent of test method
- b) Continuous; key areas, checkpoints, maturity matrix; built on TMap
- c) Staged; five levels; based on ISO/IEC 15504; follows the TMap phases
- d) Continuous; capability levels per area; tied to the TMap life cycle
basis: concept: §ATP-3.3.3

### Q-ctel-itp-atp-20
type: not-stem
objective: ATP-3.3.4 · chapter: 3 · level: K2
stem: Which of the following is NOT a process area of TMMi level 2, Managed, according to the syllabus?

- a) Test Training Program
- b) Test Planning
- c) Test Design and Execution
- d) Test Environment
basis: concept: §ATP-3.3.4

### Q-ctel-itp-atp-21
type: mcq
objective: ATP-3.4.3 · chapter: 3 · level: K2
stem: What is the basic premise of the Critical Testing Process (CTP) assessment model?

- a) Testing is a lifecycle activity that begins with requirements and continues until the retirement of the system
- b) Certain testing processes are critical and, if performed well, support successful test teams
- c) Improvements must follow a fixed order of maturity levels, one level at a time for the whole organization
- d) Maturity is rated per key area with checkpoints, and the findings are summarised in a maturity matrix
basis: concept: §ATP-3.4.3

### Q-ctel-itp-atp-22
type: mcq
objective: ATP-5.1.1 · chapter: 5 · level: K2
stem: In which situation is a content model such as CTP or STEP best applied?

- a) Company policy is to attain a specific maturity level, and benchmarking against other projects is wanted
- b) Evidence is needed about specific problems, and measures exist or can be taken within the budget given
- c) A well-defined starting point with a predefined path of improvement is desired by the department
- d) A process must be established, and improvements should follow business need rather than a set order
basis: concept: §ATP-5.1.1

### Q-ctel-itp-atp-23
type: mcq
objective: ATP-4.2.4 · chapter: 4 · level: K2
stem: Which comparison of causal analysis methods is correct?

- a) A fishbone gives trend data from every defect but needs discipline; anomaly classification is a brainstorm on one problem
- b) Inspection-based analysis covers all defects of the project, while anomaly classification looks at a few selected ones
- c) A fishbone uses the findings of inspections only, while anomaly classification uses the defects found in production only
- d) Anomaly classification gives data on every defect for trends but needs discipline; a fishbone is a brainstorm on one problem
basis: concept: §ATP-4.2.4

### Q-ctel-itp-atp-24
type: mcq
objective: ATP-4.3.1 · chapter: 4 · level: K2
stem: Which description of the levels of the Goal-Question-Metric approach is correct?

- a) Goals quantitative, questions conceptual, metrics operational
- b) Goals operational, questions quantitative, metrics conceptual
- c) Goals conceptual, questions operational, metrics quantitative
- d) Goals conceptual, questions quantitative, metrics operational
basis: concept: §ATP-4.3.1

### Q-ctel-itp-atp-25
type: mcq
objective: ATP-6.3.1 · chapter: 6 · level: K2
stem: A test improvement team appraises and characterizes current practice, then develops recommendations and documents the results of the phase. In which phase of the IDEAL framework is it?

- a) Diagnosing
- b) Establishing
- c) Initiating
- d) Learning
basis: concept: §ATP-6.3.1

### Q-ctel-itp-atp-26
type: essay
objective: ATP-6.3.5 · chapter: 6 · level: K5
stem: Scenario (illustrative, not a real company). Harbor Retail ships a web shop every two weeks. In the last three releases, customers reported 24, 31 and 28 defects within three months, while testing found 150, 140 and 160. Regression takes eight days against a four-day target. A fishbone workshop tallied the days lost: unclear scope after late changes 1.5, environment waits 1.5, full-suite runs on every hotfix 0.5, hand-built test data 0.5. The head of engineering wants "a new automation tool" and has asked you, as the assessor, for improvement recommendations she can approve next week.

Tasks. (a) Using the data, judge the claim that a new tool is the right answer. (b) Recommend at least three improvement actions on the basis of the analysis, in the form the syllabus asks for a recommendation (identifier, impact on the objectives, cost and benefit, timescale, risk, dependencies and assumptions), and put them in a priority order. (c) Say which action you defer or reject and why. (d) State what you will measure to know that the actions worked.

basis: concept: §ATP-6.3.5

### Q-ctel-itp-atp-27
type: essay
objective: ATP-6.3.3 · chapter: 6 · level: K6
stem: Scenario (illustrative, not a real company). You assessed the test process of Pinewood Insurance with eight one-to-one interviews and a document review. Findings: static reviews are strong and defects are classified by severity; the shared test environment is unreliable and has no booking; defects carry no cause field; two interviewees said "I do my best" when asked about test scope that management had halved; one tester feared being blamed for a missed defect. The sponsor, the director of operations, has fifteen minutes next Monday and thinks in cost and risk. The scope was the claims squad and the objective was "no severity-1 escapes for two releases".

Tasks. (a) Create the summary of conclusions and findings as the assessment report's management summary. (b) Describe how you will present it to this sponsor, including how you word the blame-sensitive finding and the codependent signals. (c) List the three questions you expect and your answers.

basis: concept: §ATP-6.3.3

### Q-ctel-itp-atp-28
type: essay
objective: ATP-5.1.2 · chapter: 5 · level: K5
stem: Scenario (illustrative, not a real company). Brightside Telecom has three product squads and about sixty engineers. Testing is partly scripted and partly exploratory, there is no written test process, and defect data exists for the last twelve months. A key customer has asked, informally, whether Brightside "has a test maturity level". Management wants fewer production incidents within six months and has little budget for a long programme. The sponsor is open to evidence but distrusts external templates.

Tasks. (a) Recommend a test process improvement approach and an improvement scope (project or organization) for this scenario. (b) Justify the choice against the other two families of approach using the facts of the scenario. (c) State the trigger that would make you change the recommendation and what you would do then.

basis: concept: §ATP-5.1.2
