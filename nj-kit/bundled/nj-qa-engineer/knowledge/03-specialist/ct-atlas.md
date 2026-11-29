# Certified Tester Agile Test Leadership at Scale (CT-ATLaS) — v2.0

> **Status:** current as far as the issuer's page shows: it offers the syllabus v2.0 for download [KB#832]. The syllabus v2.0 was approved by the ISTQB General Assembly on 29 September 2023 and launched on 4 October 2023; its v1.0 predecessor (MVP) had to be retired by Member Boards by 4 October 2024 [KB#831] [KB#832]. The product name is "Certified Tester Agile Test Leadership at Scale (CT-ATLaS)"; the ISTQB page text also calls it "the Advanced Level Agile Test Leadership at Scale certification" [KB#830]. This book files it under Specialist, as Nader's list placed it; the exact level label of the issuer is not confirmed.
> **Level:** Specialist (filed here); the issuer's page text says Advanced   ·   **Last checked:** 2026-10-16
>
> **By the end you can**
> - recall the exam facts: 40 questions, 71 points, pass mark 47 points, 120 minutes [KB#834] [KB#835] [KB#836] [KB#838]
> - explain quality assistance and give examples of the four skills it needs (K2)
> - apply value stream mapping, and analyze a value stream for waste with basic metrics (K3, K4)
> - apply a Plan-Do-Check-Act cycle and a causal loop diagram to a quality problem (K3)
> - explain DevOps practices and an organizational test strategy, and implement assessment techniques (K2, K3)
> - analyze how agile test leadership fits an organization that uses an agile scaling framework (K4)
> - define test and flow metrics, structure challenging test activities, and decide which team type performs which test activity (K2, K4)

## 1. At a glance

| Item | Value | Source |
|---|---|---|
| Official name / code / version | Certified Tester Agile Test Leadership at Scale (CT-ATLaS), syllabus v2.0 | [KB#830] [KB#832] |
| Release dates | v1.0 released 2022/05/13; v2.0 dated 2023/09/29 ("Added chapter 4 and 5; minor updates to chapter 1, 2 and 3") | [KB#831] |
| Prerequisite | Foundation Level v4.0, or an older Foundation certificate plus the Foundation Level Agile Tester certificate; practical experience set by the Member Board. The syllabus strongly recommends three years in an agile team or organization, familiarity with one agile scaling framework and an accredited course | [KB#833] |
| Exam | 40 questions · 71 points · pass mark 47 points · 120 minutes, plus 25% extra time for non-native-language candidates | [KB#834] [KB#835] [KB#836] [KB#838] |
| Questions by cognitive level | K1 = 0, K2 = 20, K3 = 9, K4 = 11 (total 40) | [KB#1929] |
| Pass rule | 47 / 71 = 66.2% of the points [calc]; the ISTQB Exam Structures and Rules ask for at least 65% to pass [KB#535] | [calc] |
| Training time in the syllabus | the five chapters add up to 60 + 120 + 150 + 165 + 195 = 690 minutes = 11.5 hours [calc]; the course length in days is not confirmed | [KB#844] [KB#846] [KB#848] [KB#850] [KB#852] |
| Business outcomes | not confirmed (the verified entry for them was withdrawn) | not confirmed |
| Learning objectives | 18, with a verified entry each (counted from section 3 [calc]): K2 = 10, K3 = 4, K4 = 4 [calc] | [calc] |
| Official sample exam | "Sample Exam Questions v2.0" and "Sample Exam Answers v2.0" are listed on the ISTQB page | [KB#856] |

Two things to carry into every study session: the exam is long (120 minutes for 40 questions) [KB#834] [KB#838] and it contains no K1 question at all [KB#1929]. Nearly every question asks you to apply or analyze a situation, so recall of lists is not enough.

Not confirmed: the content of the ATLaS Body of Knowledge, exam fees, and which objectives share one official question group.

## 2. Who it is for, and how to study this page

CT-ATLaS targets people in organizations that pursue agility at scale or business agility and already understand agile and agile testing: test managers, heads of testing, test analysts, quality engineers and coaches, members of agile teams, leaders of several teams, project managers, release train engineers and scrum masters [KB#830]. It is about leading quality across many teams instead of testing inside one: replacing a testing silo with quality assistance, improving the whole flow of value, running improvement experiments, writing an organizational test strategy and deciding which team does which test work. For a fresh QA engineer it is a stretch certificate, but its tools (value stream mapping, PDCA, causal loop diagrams) work in any team retrospective.

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape.
2. Work through the Core concepts section chapter by chapter. Each objective has its own heading with its id, so a bank item can point straight to it. The explanation after the first line of each objective is our reading of the syllabus, not its wording.
3. Do the Worked example, Try it and Now alone blocks with a pencil, and check the last two against the answer key in section 9 only afterwards.
4. Sit the practice bank (practice/ct-atlas.md) against the clock, log each error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book.

## 3. Syllabus map

The syllabus prints its objective ids as ATLaS-n.n.n; this book writes the prefix as ATL (ATL-n.n.n) because its checking tools accept at most four capital letters before the hyphen. The syllabus uses K1 to K4; the exam table lists no K1 question [KB#1929]. Hands-on objectives of the syllabus are not part of the multiple-choice exam and are not covered here.

| Ch. | Title | Minutes | Share of 690 [calc] | Exam questions | K split of the exam questions |
|---|---|---|---|---|---|
| 1 | Quality Assistance | 60 [KB#844] | 8.7% [calc] | 4 [KB#1924] | K2 = 4, K3 = 0, K4 = 0 [KB#1924] |
| 2 | Improve Quality and Flow in a Value-Driven Organization | 120 [KB#846] | 17.4% [calc] | 6 [KB#1925] | K2 = 2, K3 = 2, K4 = 2 [KB#1925] |
| 3 | Continuous Improvement of Quality and Testing | 150 [KB#848] | 21.7% [calc] | 7 [KB#1926] | K2 = 3, K3 = 4, K4 = 0 [KB#1926] |
| 4 | Organizational Test Strategy in a Value-Driven Organization | 165 [KB#850] | 23.9% [calc] | 11 [KB#1927] | K2 = 5, K3 = 3, K4 = 3 [KB#1927] |
| 5 | Test Processes in a Value-Driven Organization | 195 [KB#852] | 28.3% [calc] | 12 [KB#1928] | K2 = 6, K3 = 0, K4 = 6 [KB#1928] |

Shares are rounded to one decimal and add up to 100.0% [calc]. The chapter question counts add up to 40 and the K totals to K2 = 20, K3 = 9, K4 = 11 [calc], which equals the official totals row [KB#1929]. Chapters 4 and 5 hold 52.2% of the training minutes and 23 of the 40 questions [calc], and 9 of the 11 K4 questions sit there [calc].

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| ATL-1.1.1 | K2 | Explain quality assistance as an approach to quality and test management | [KB#1514] |
| ATL-1.2.1 | K2 | Give examples of the change leadership, quality coaching, facilitation, and training skills required for quality assistance | [KB#1515] |
| ATL-2.1.1 | K2 | Explain value stream as a concept | [KB#1516] |
| ATL-2.1.2 | K3 | Apply value stream mapping as an agile test leader to understand and visualize work flows | [KB#1517] |
| ATL-2.2.1 | K4 | Analyze a value stream to identify waste and other quality and testing issues using basic metrics | [KB#1518] |
| ATL-3.1.1 | K3 | Apply a Plan-Do-Check-Act cycle to address a quality problem | [KB#1519] |
| ATL-3.1.2 | K2 | Explain how to embed Plan-Do-Check-Act in the organization | [KB#1520] |
| ATL-3.2.1 | K2 | Explain how systems thinking and root cause analysis support a quality assistance approach | [KB#1521] |
| ATL-3.2.2 | K3 | Apply causal loop diagram to identify root causes | [KB#1522] |
| ATL-4.1.1 | K2 | Explain practices supporting DevOps and why to include them in the organizational test strategy | [KB#1523] |
| ATL-4.1.2 | K2 | Exemplify how an organizational test strategy is created and implemented in a value-driven organization | [KB#1524] |
| ATL-4.1.3 | K3 | Implement assessment techniques to validate that testing aligns with business and technical needs | [KB#1525] |
| ATL-4.2.1 | K4 | Analyze how agile test leadership fits in an organization using an agile scaling framework | [KB#1526] |
| ATL-5.1.1 | K2 | Exemplify challenges specific to testing in the context of agile at scale product development | [KB#1527] |
| ATL-5.1.2 | K2 | Exemplify agile at scale practices that help coordinate test efforts across agile and non-agile teams | [KB#1528] |
| ATL-5.1.3 | K2 | Define a set of test and flow related metrics to establish transparency for stakeholders | [KB#1529] |
| ATL-5.1.4 | K4 | Structure challenging test activities and test processes to fit business agility using a quality assistance approach | [KB#1530] |
| ATL-5.1.5 | K4 | Analyze which test activities should be performed by stream-aligned teams and which should be performed by specialized service teams | [KB#1531] |

## 4. Core concepts, explained

Each objective has its own heading with its id and level, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording; it follows the syllabus chapter that the objective belongs to. Each syllabus chapter opens with its length, its exam share and an often-confused table: the exam swaps these pairs on purpose. The applied and analytical objectives (the two highest cognitive levels) carry a Worked example, a Try it and a Now alone block, in that order; the answers are in the Answer key of the Exam preparation section.

**Chapter 1: Quality Assistance (60 minutes) [KB#844]; exam: 4 questions, K2 = 4, K3 = 0, K4 = 0 [KB#1924]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Quality assistance / traditional test management | Assistance optimizes for flow and value, prevents, and enables others to own quality; traditional management controls and keeps testing in a silo. |
| Quality assistance / abolishing test management | Test management is still needed as a discipline; it changes shape. |
| Quality coaching / training | Coaching is a collaborative dialogue that promotes reflection; training builds skills with a chosen method. |
| Facilitation / quality coaching | Facilitation helps a group reach an outcome with its own knowledge; coaching works on quality with a team or one person. |
| Skills in scope / mentoring and consulting | The four skills are change leadership, quality coaching, facilitation and training; mentoring and consulting are out of scope. |

### ATL-1.1.1 Explain quality assistance as an approach to quality and test management (K2) {#ATL-1.1.1}
Syllabus objective [KB#1514].

Quality assistance is an approach to quality management that supports a value-driven organization. Compared with the traditional approach it optimizes for flow and value delivery, focuses on prevention, automation and observability, encourages built-in quality continuously (shift left and shift right), enables others to take responsibility for quality and test activities (self-empowered teams), embeds testing throughout the organization instead of keeping testing silos, and uses agile test leaders and agile test team leaders who serve rather than control [KB#858]. Test management as a discipline is still needed, so the approach changes it; it does not remove it.

### ATL-1.2.1 Give examples of the change leadership, quality coaching, facilitation, and training skills required for quality assistance (K2) {#ATL-1.2.1}
Syllabus objective [KB#1515].

Change leadership aligns quality assistance with the organization's change programs, especially those for business agility, and includes the human side of change. Quality coaching is a collaborative dialogue that promotes reflection in a team or with a single person. Facilitation encourages people to use their knowledge and skills to reach a desired outcome and builds shared responsibility for quality. Training builds skills, and to scale it the leader engages the departments that support career development. Example: after a release failure, the test leader facilitates a blameless review (facilitation), coaches one team on test-first work (quality coaching), runs a short workshop on risk-based testing (training) and presents the plan to the change program (change leadership).

**Chapter 2: Improve Quality and Flow in a Value-Driven Organization (120 minutes) [KB#846]; exam: 6 questions, K2 = 2, K3 = 2, K4 = 2 [KB#1925]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Operational / development value stream | Operational takes a product from order to delivery; development takes it from concept to market launch [KB#860]. |
| Current state map / future state map | The current map shows how work flows today; the future map is the desired state reached by improvement. |
| Lead time / processing time / wait time | Lead time is the whole elapsed time; processing time is the time work is actually done; wait time is the delay between steps. |
| Flow efficiency / percent complete and accurate | Flow efficiency compares working time to lead time; percent complete and accurate rates how many items arrive without rework. |
| Percent complete and accurate / phase containment efficiency | The first rates the input a step receives; the second shows how many defects are caught in the phase that introduced them. |
| Waiting / inventory | Waiting is idle time of people or items; inventory is a pile of unfinished work. |

### ATL-2.1.1 Explain value stream as a concept (K2) {#ATL-2.1.1}
Syllabus objective [KB#1516].

A value stream comes from lean management: a group of working steps together with the people and systems that run them, and the information and materials they use. In a value-driven organization, quality and testing roles optimize the whole stream, not only the test step. Two typical types exist: operational value streams take a product from order to delivery, and development value streams take a product from concept to market launch [KB#860]. Two lean ideas run through the chapter: flow (how smoothly work moves) and waste (activity that adds no value).

### ATL-2.1.2 Apply value stream mapping as an agile test leader to understand and visualize work flows (K3) {#ATL-2.1.2}
Syllabus objective [KB#1517].

Value stream mapping (VSM) visualizes and analyzes the steps of a value stream and gives a shared understanding of how, how much and how fast it delivers value. You map the current state with the people who do the work, and a current state map can evolve into a desired future state map. The syllabus does not print a numbered recipe, so the sequence below is our working order: choose one stream and its start and end; walk it and list the steps; record processing time and wait time per step; draw the map; check it with the people doing the work; mark where flow stops; then draw the future state.

*Worked example.* A stream "bug report to fixed release" is mapped with the team. Start: report accepted. End: fix in production. Steps with processing time (PT) and wait before the step, in minutes:
- Triage: PT 20, wait 0
- Fix: PT 120, wait 480
- Code review: PT 30, wait 240
- Regression test: PT 90, wait 960
- Release: PT 15, wait 480
- Totals: PT 275, wait 2160, lead time 2435. The longest wait is 960 minutes before the regression test, so the map points at test capacity or environment, not at the fix.

*Try it.* Stream "new test environment request": Request: PT 10, wait 0. Approval: PT 15, wait 1440. Provisioning: PT 60, wait 480. First step done for you: total PT = 10 + 15 + 60 = 85. Finish: total wait, lead time, the longest wait and the step it comes before.

*Now alone.* Stream "release candidate to production": Build: PT 20, wait 0. Smoke test: PT 30, wait 60. Security scan: PT 45, wait 720. Approval: PT 10, wait 1200. Deploy: PT 25, wait 240. Give the total PT, total wait, lead time, the biggest wait and one question you would ask the people before you improve anything.

### ATL-2.2.1 Analyze a value stream to identify waste and other quality and testing issues using basic metrics (K4) {#ATL-2.2.1}
Syllabus objective [KB#1518].

The syllabus names these basic metrics: lead time (LT), wait time (also called delay time), processing time (PT), flow efficiency (also called process cycle efficiency or activity ratio), percent complete and accurate (%C&A) and phase containment efficiency (PCE) [KB#860]. They can be shown on a value stream map. Data collection is hard, so observe the work and talk with the people who do it. The formulas are the standard lean ones, which we applied here; check your course material for the exact notation: LT = PT + wait; flow efficiency = PT / LT; rolled percent complete and accurate = the product of the %C&A of the steps; PCE = defects found in the phase they were introduced / (those + defects that escaped to later phases).

Waste is non-value-adding activity. Lean names transport, inventory, motion, waiting, overproduction, over-processing, correction and non-utilized talent. Metrics point to where to look: a very low flow efficiency hints at waiting, a low share of complete and accurate hand-offs at correction. Testing examples: handing test cases between teams (transport), a backlog of untested stories (inventory), idle time for an environment (waiting), testing a feature nobody asked for (overproduction), repeating one check at three levels (over-processing), retesting after rework (correction), skilled testers only executing scripts (non-utilized talent).

*Worked example.* A user story passes six steps (illustrative data, minutes):
- Refine story: PT 60, wait 0
- Develop: PT 480, wait 1440
- Code review: PT 30, wait 720
- Create test environment: PT 90, wait 2880
- System test: PT 240, wait 1440
- Deploy: PT 30, wait 2160
- Totals: PT 930, wait 8640, LT = 930 + 8640 = 9570. Flow efficiency = 930 / 9570 = 9.7%: the story is worked on less than a tenth of the time.
- The biggest wait (2880) is before "Create test environment": the first improvement is "provision environments on demand", not "test faster". Waste type: waiting.
- %C&A of three hand-offs 85%, 90% and 80% roll up to 0.85 x 0.90 x 0.80 = 61.2%, so four in ten stories need rework or clarification (correction).
- PCE: 18 defects found in the phase they were introduced and 6 escaped: 18 / (18 + 6) = 75%.

*Try it.* A story has PT 150 and total wait 1350 minutes; its steps are Develop (PT 90, wait 600), Test (PT 60, wait 750). First step done for you: LT = 150 + 1350 = 1500. Finish: flow efficiency, the step with the larger wait, and the waste type that fits an idle queue before test.

*Now alone.* Four steps (minutes): Specify (PT 40, wait 0), Build (PT 300, wait 600), Test (PT 120, wait 1800), Deploy (PT 20, wait 300). Two hand-offs have %C&A of 90% and 70%. In Test, 12 defects were found in the phase that introduced them and 8 escaped. Compute flow efficiency, rolled percent complete and accurate and PCE, name the waste type behind the largest wait, and say what you would observe first.

**Chapter 3: Continuous Improvement of Quality and Testing (150 minutes) [KB#848]; exam: 7 questions, K2 = 3, K3 = 4, K4 = 0 [KB#1926]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| PDCA step Check / PDCA step Act | Check compares the result with the hypothesis; Act standardizes the change or adjusts it. |
| Do on a small scale / roll-out | Do is a small experiment; roll-out belongs to Act. |
| Five Whys / causal loop diagram | Five Whys follows one chain of causes; a causal loop diagram shows feedback among several variables. |
| Reinforcing / balancing loop | A reinforcing loop amplifies a change; a balancing loop pushes back toward a goal. |
| Plus / minus sign on a link | Plus: both variables move in the same direction; minus: they move in opposite directions. |
| Local fix / system fix | One team fixing a cross-team problem may cause new problems for the other teams. |

### ATL-3.1.1 Apply a Plan-Do-Check-Act cycle to address a quality problem (K3) {#ATL-3.1.1}
Syllabus objective [KB#1519].

Plan-Do-Check-Act (PDCA) was created by W. Edwards Deming and sees improvement efforts as experiments [KB#862]. The cycle usually starts with a gap analysis, for example a current state map and a proposed future state map. Plan: state the problem, a hypothesis and a measurable target. Do: try the change on a small scale. Check: compare the data with the hypothesis. Act: standardize what worked or adjust and start the next cycle. Variants (Plan-Do-Study-Act) and other models are not covered by the syllabus.

*Worked example.* Problem: the nightly suite fails with flaky tests, 30 failures a week, and three teams lose release windows.
- Plan: hypothesis "isolated test data per team will cut flaky failures to 10 a week or fewer within two sprints".
- Do: one team isolates its test data.
- Check: failures fell from 30 to 14 a week, the target of 10 was not met; the remaining failures are time-dependent tests.
- Act: keep the isolation (it helped) and start a second cycle that fixes time-dependent tests. After cycle two: 8 failures a week, target met, so standardize both changes in the definition of done.

*Try it.* Problem: code review waits 3 days on average. Plan so far: hypothesis "a daily 15-minute review slot will cut the wait to 1 day within a sprint". Finish: write the Do step, the Check measure and a decision rule for Act if the wait falls only to 2 days.

*Now alone.* Problem: performance defects are found only in the last week before a release, 9 per release. Write all four PDCA steps with a hypothesis, a pilot, a measure and the Act decision for both outcomes (target met, target not met).

### ATL-3.1.2 Explain how to embed Plan-Do-Check-Act in the organization (K2) {#ATL-3.1.2}
Syllabus objective [KB#1520].

PDCA works for local experiments and for broader initiatives, but only local improvement does not scale: knowledge and methods must be shared so that the organization learns. Settings that support PDCA, taken from agile scaling frameworks, are multi-team retrospectives and organizational and product level improvement boards [KB#862]. Challenges: people must feel safe to reveal errors (psychological safety), and must be open to put improvements from shared ideas in place. Promoting that behavior, and addressing root causes if it does not happen, is part of the test leader's management responsibility.

### ATL-3.2.1 Explain how systems thinking and root cause analysis support a quality assistance approach (K2) {#ATL-3.2.1}
Syllabus objective [KB#1521].

Some agile scaling frameworks list systems thinking as a key principle. When several teams build one solution, some QA and test activities span teams and responsibility is shared; a single team that fixes a problem alone may create new ones for the others. In a development value stream, bottlenecks are a root cause of waste; typical ones are environment creation, code deployment, system testing and software architecture. A flexible set of root cause techniques is needed, otherwise there is a risk of concluding too early that there is one single root cause. Five Whys is the basic lean technique; a causal loop diagram helps when the feedback structure must be found [KB#862].

### ATL-3.2.2 Apply causal loop diagram to identify root causes (K3) {#ATL-3.2.2}
Syllabus objective [KB#1522].

A causal loop diagram (CLD) has four basic elements: variables, causal links between them, a plus or minus sign on each link, and loop markers [KB#862]. It reveals non-obvious causes and effects and how they connect. Build it with a group that has different views of the problem, and repeat these steps as the discussion evolves: define variables; define causal relationships; describe the effect of one variable on another; add other factors such as delays and goals; identify reinforcing and balancing loops; identify possible interventions. A reading rule (standard in systems thinking): a loop with an even number of minus signs is reinforcing, with an odd number it is balancing.

*Worked example.* Variables: release pressure, regression testing done, escaped defects, hotfix work.
- Links: release pressure to regression testing done (minus: more pressure, less regression); regression testing done to escaped defects (minus); escaped defects to hotfix work (plus); hotfix work to release pressure (plus: hotfixes use capacity, so the plan slips).
- The loop has two minus signs, an even number, so it is reinforcing: more pressure ends in still more pressure.
- Intervention: protect time for regression automation or cut batch size, which weakens the link "pressure reduces regression".

*Try it.* Variables: automation effort, automated regression coverage, escaped defects, firefighting time. Links: automation effort to coverage (plus); coverage to escaped defects (minus); escaped defects to firefighting time (plus). First step done for you: the fourth link is firefighting time to automation effort and has a minus sign (firefighting leaves less time for automation). Finish: count the minus signs, say reinforcing or balancing, and name one intervention.

*Now alone.* Variables: queue of stories waiting for test, tester workload, overtime hours, testing throughput. Links: queue to workload (plus); workload to overtime (plus); overtime to throughput (plus); throughput to queue (minus). Give the loop type with your count, and one factor (delay or goal) you would add.

**Chapter 4: Organizational Test Strategy in a Value-Driven Organization (165 minutes) [KB#850]; exam: 11 questions, K2 = 5, K3 = 3, K4 = 3 [KB#1927]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Organizational / product / operational level | Organizational: strategy, capabilities, business cases and budget; product: above one team, such as CoP and multi-team retrospectives; operational: coaching teams and services. |
| Organization-level assessment / self-assessment | Organization-wide assessments risk disempowering teams; facilitated or self-managed self-assessments suit a value-driven organization. |
| Outcomes / outputs / maturity | Business value; delivery and performance; people and processes. |
| Strategy as a living artefact / shelf-ware | A living strategy is lightweight, user-friendly and validated by team experiments. |
| New / continued responsibilities / anti-patterns | New: VSM and systems thinking; continued: coaching, training, CoPs; anti-pattern: command and control. |
| Tailoring down / tailoring up | Two ways to adapt the strategy to a team: remove from a full set, or add to a minimum set. |

### ATL-4.1.1 Explain practices supporting DevOps and why to include them in the organizational test strategy (K2) {#ATL-4.1.1}
Syllabus objective [KB#1523].

Value-driven organizations use DevOps to deliver value faster through all steps of their value streams, so the organizational test strategy needs practices that support it and accelerate flow. The generic DevOps loop has six stages: operate, monitor, explore, code, integrate and release. DevOps brings shift right, so the strategy covers building relationships across the organization, monitoring and testing in production; environments are designed for resilience, which makes testing in production possible. Practices that build quality in: feature toggles, automated management of test and production environments, testing in production and canary releases (operating); hypothesis-driven development for a minimum viable product (exploring); self-service environment management, blue/green deployment and chaos engineering (releasing). If DevOps maturity is low, the strategy sets improvement goals.

### ATL-4.1.2 Exemplify how an organizational test strategy is created and implemented in a value-driven organization (K2) {#ATL-4.1.2}
Syllabus objective [KB#1524].

Test strategies exist at organizational, product and operational levels; this certification covers the organizational level. Existing elements can be reused, such as consultative, regression-averse and model-based approaches. The strategy can borrow from the definition of done of agile teams: it may set the minimum elements every team must include. It should be lightweight, user-friendly and a living artefact, developed and adapted by interested stakeholders in a community of practice (CoP), and tailored down or up. To keep it from becoming shelf-ware, leaders encourage teams to run experiments that validate its practices. Leading the change uses change leadership; one model for change at the individual level is ADKAR. Example: a one-page strategy with a minimum definition of done, feature toggles and canary releases, reviewed every quarter in the testing CoP.

### ATL-4.1.3 Implement assessment techniques to validate that testing aligns with business and technical needs (K3) {#ATL-4.1.3}
Syllabus objective [KB#1525].

The purpose is to assess whether the strategy helps the organization deliver on its business and technical strategies. Assess testing in the context of product development as a whole, not only as testing; DevOps and organizational agility assessments already cover quality. The leader may propose a maturity model for DevOps, team agility or organizational agility. Assessments at the organizational level risk disempowering the teams, so facilitated or fully self-managed self-assessments are better; the choice depends on scope, maturity and culture, especially psychological safety. Holistic models measure three areas: outcomes (business value), outputs (delivery and performance) and maturity (people and processes). A facilitated self-assessment has three typical steps: planning, conducting and concluding.

*Worked example.* Three teams of one value stream run a facilitated self-assessment with a DevOps maturity model.
- Plan: purpose "find the biggest gap between testing and the release strategy"; scope three teams; choose the model; agree that results stay with the teams; book a neutral facilitator.
- Conduct: each team rates its practices in a two-hour workshop, in three areas. Outcomes: they have no measure of business value. Outputs: deployment frequency weekly, lead time for changes eleven days. Maturity: no safe space to report failed releases.
- Conclude: each team picks the top two actions, the three teams share them in a multi-team retrospective, and the re-assessment is set in six months.

*Try it.* Two product teams will self-assess against an agility maturity model. Plan so far: purpose and scope are set. Finish: name the other two things to settle in Plan, the activity of Conduct, and the Conclude output.

*Now alone.* A director asks you for one organization-wide questionnaire that ranks 20 teams. Give two risks, the alternative you propose, the three areas the results should cover and how you protect psychological safety.

### ATL-4.2.1 Analyze how agile test leadership fits in an organization using an agile scaling framework (K4) {#ATL-4.2.1}
Syllabus objective [KB#1526].

Using the four skills, the agile test leader helps the organization fit quality and testing in. The syllabus text cites an agile scaling framework (SAFe) for budget allocation and team types; the analysis is the same for others. At the organizational level the leader aligns the strategy with the business strategy, evaluates current capabilities, questions ineffective practices, builds business cases for initiatives that need coordinated effort and funding, and analyzes trade-offs in budget allocation. At the product level (more than one team, less than the organization) the leader leads the testing CoP, helps teams find waste with VSM, guides the definitions of ready and done, teaches systems thinking against local optimization, facilitates multi-team retrospectives, leads a specialized service group and balances decentralized with centralized testing. At the operational level the leader coaches teams of teams (techniques, tools, metrics, estimation, risk-based testing, pairing, peer reviews, test-first, design for testability) or delivers services (test automation framework refactoring, integration into CI/CD, infrastructure, end-to-end and non-functional testing).

In the transition from traditional test management the leader adopts new responsibilities (VSM, systems thinking, involving all disciplines along the stream, speaking up about dysfunction, influencing strategic decisions such as skills, budget and consolidation), continues others (coaching, training, CoPs, test process improvements, guidance, representing testing, being an escalation point), and avoids anti-patterns such as command and control.

*Worked example.* An organization has 14 teams in three products and a central test department. Activities of the test leader this month, with the level that fits:
- Writes a business case for an on-demand test environment platform: organizational level (funding, business case).
- Runs a VSM workshop with the three teams of the payment product: product level.
- Pairs with a team on test-first work: operational level (coaching).
- Insists that every release needs her sign-off: an anti-pattern (command and control); replace it with a shared risk board and a definition of done.
- Conclusion: she spends too little time at the product level; the analysis recommends a monthly multi-team retrospective and a testing CoP.

*Try it.* Four activities: (a) set the minimum definition of done elements for all teams, (b) coach one team in pairing, (c) analyze trade-offs in the quality budget, (d) lead the testing CoP. First step done for you: (c) is organizational level. Finish: place (a), (b), (d).

*Now alone.* A former test manager now leads quality for 10 teams. She still approves every test plan, runs a weekly status meeting where teams report, and has started a VSM program. Classify each of the three as new responsibility, continued responsibility or anti-pattern, and recommend one change.

**Chapter 5: Test Processes in a Value-Driven Organization (195 minutes) [KB#852]; exam: 12 questions, K2 = 6, K3 = 0, K4 = 6 [KB#1928]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Leading / lagging indicator | Leading indicators give early feedback and predict; lagging indicators measure actual results [KB#866]. |
| Classic test metrics / flow metrics | Classic metrics show coverage, quality and testing effectiveness; flow metrics show how value moves. |
| Delivery metrics / value stream analysis metrics | Four delivery metrics (deployment frequency, lead time for changes, change failure rate, time to restore a service) differ from the flow and quality metrics of the value stream chapter [KB#866] [KB#860]. |
| Stream-aligned / platform team | Stream-aligned: feature testing and hypothesis testing; platform: shared tools, infrastructure and components as a service. |
| Complicated-subsystem / enabling team | Complicated-subsystem: special testing for complex parts; enabling: temporary, specialized help and experiments for other teams. |
| Functional / technical integration testing | Functional integration follows requirements (system, system integration, acceptance); technical integration follows architecture and interfaces. |

### ATL-5.1.1 Exemplify challenges specific to testing in the context of agile at scale product development (K2) {#ATL-5.1.1}
Syllabus objective [KB#1527].

Typical challenges: agile teams cannot test the full solution alone and ambiguous cross-team responsibility lets testing be neglected; coordinating test efforts across agile and non-agile teams, inside and outside the organization; changing the mindset so that testers join early product development when hypotheses and user needs are explored; establishing transparency across self-organized teams when only classic metrics exist; slicing test activities to fit iterations without pushing them forward; deciding whether a type of testing sits in one team or several and when to switch.

### ATL-5.1.2 Exemplify agile at scale practices that help coordinate test efforts across agile and non-agile teams (K2) {#ATL-5.1.2}
Syllabus objective [KB#1528].

If QA and testing are treated as separate activities it is harder to share understanding and responsibility, to minimize dependencies and to prioritize. Practices named by the syllabus: one backlog and cross-team refinement, big room planning (for example PI planning), Scrum of Scrums, a demo of integrated and tested product increments [KB#866], retrospective or inspect and adapt, impediment and risk boards, debt handling and technical enablers. Example: teams share a risk board in big room planning, so the third-party vendor's late delivery shows up before the demo.

### ATL-5.1.3 Define a set of test and flow related metrics to establish transparency for stakeholders (K2) {#ATL-5.1.3}
Syllabus objective [KB#1529].

All teams of the value stream should measure and share one agreed set. Classic testing metrics cover coverage, product quality and testing effectiveness but not the flow of value. The set should cover three aspects: outcomes in terms of business value, outputs in terms of delivery and performance, and maturity in terms of people and processes. The four key delivery metrics are deployment frequency, lead time for changes, change failure rate and time to restore a service [KB#866]. Think of leading indicators (early feedback) and lagging indicators (actual results) [KB#866]. If the organization is not ready to define business value, start with delivery and performance metrics; maturity is often overlooked because it is hard to measure. Whichever metrics are chosen, test leaders should focus on the same ones.

### ATL-5.1.4 Structure challenging test activities and test processes to fit business agility using a quality assistance approach (K4) {#ATL-5.1.4}
Syllabus objective [KB#1530].

Converting test levels into test activities, as the Agile Tester syllabus suggests, is typically not enough at scale; quality assistance helps because it spreads testing and technology knowledge between teams. Except for component testing, test activities are hard to fit into an iteration because infrastructure takes time and effort. Cluster them by purpose: functional integration (system, system integration and acceptance testing), technical integration (architecture and interface based; microservices make troubleshooting across teams harder) and non-functional characteristics (performance efficiency, reliability, security, accessibility). Some activities may run outside iterations but the teams keep ownership, and deferring tests to a separate level weakens the definition of done; test automation helps. Unsynchronized deployments create a wasteful number of extra configurations, so teams work to the same rhythm and reduce dependencies. Manage cross-team planning risk on a shared risk board with big room planning and reviews. With non-agile units, set working agreements; with vendors, join the tender process and, for existing ones, consider a strategic initiative.

*Worked example.* Four teams build one banking app. Performance and security tests sit in a "test phase" before release; teams deploy on different weeks; a mainframe vendor delivers quarterly.
- Cluster: functional integration is run by an integration team each iteration; technical integration by contract tests on the interfaces; non-functional by a platform team that offers a load-test service.
- Ownership: each team keeps a performance budget in its definition of done; the platform team helps but does not own the result.
- Rhythm: all teams deploy at the end of the same iteration; the dependency on the vendor is reduced by contract tests with a stub.
- Risk and agreements: a shared risk board; a working agreement with the mainframe unit on delivery dates; the vendor's request for proposal gets quality and test requirements.
- Rejected: moving all non-functional tests to a separate hardening phase, because it weakens the definition of done.

*Try it.* Teams A and B share a payment API. Security testing is planned for the week after release. First step done for you: purpose cluster = non-functional characteristics. Finish: say whether it may run outside the iteration, who keeps ownership, and one change to the plan.

*Now alone.* Five teams deploy on five different weeks and a supplier team (not agile) feeds a data file monthly. Cross-team scenarios are tested by nobody. Propose a structure with the cluster for the cross-team scenarios, the rhythm, the risk practice and one working agreement.

### ATL-5.1.5 Analyze which test activities should be performed by stream-aligned teams and which should be performed by specialized service teams (K4) {#ATL-5.1.5}
Syllabus objective [KB#1531].

Teams can be classified as stream-aligned, complicated-subsystem, enabling or platform [KB#866]. Stream-aligned teams perform traditional feature test activities, hypothesis testing, and activities from corporate-level technology changes or organizational risks. Platform teams provide services that reduce the stream-aligned team's tasks, shared test tools and infrastructure, and shared test components. Complicated-subsystem teams help with special types of testing or sub-systems too complicated for the others. Enabling teams do temporary, specialized activities in a consultative way and research or experiment with new methods and tools for other teams. To analyze a structure consider: non-functional testing (a platform or enabling team can help), independence (not necessarily via organizational boundaries), technical complexity (platform, complicated-subsystem and enabling teams grow in relevance) and collaboration with non-agile units (treat them as enabling teams, provide self-service through platform teams and make interdependencies visible).

*Worked example.* Needs and assignments:
- Acceptance tests of a new checkout feature: stream-aligned team.
- A shared device farm and a test data service for twelve teams: platform team.
- Testing a real-time fraud-scoring engine that only two people understand: complicated-subsystem team, in collaboration.
- Teams want to try mutation testing for three months: enabling team, temporary.
- Accessibility checks for all teams: a platform or enabling team helps (non-functional), while each stream-aligned team keeps ownership.

*Try it.* Four needs: (a) hypothesis test of a new onboarding flow, (b) a shared pipeline template with test stages, (c) a six-week experiment with contract testing for two teams, (d) testing a signal-processing component. First step done for you: (a) is a stream-aligned activity. Finish: classify (b), (c), (d).

*Now alone.* A legacy unit that works in annual releases must deliver data to six agile teams. Choose how to treat it as a team type, what to make visible, and name two test activities and the team type that performs each.

## 5. How it is done in practice — step by step

A procedure for a first improvement cycle across teams, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Observe the stream | one type of work item and the people who do the work | start and end of the stream, a step list, processing time and wait time per step for ten items [KB#860] | every step has a time and every number came from a person or a log |
| 2. Map the current state | the observed data | a current state map with waits, rework loops and hand-offs marked | the team agrees the map is true |
| 3. Compute the metrics | the map | lead time, flow efficiency, rolled percent complete and accurate, and phase containment efficiency where data exists | each number has its formula written next to it |
| 4. Pick one bottleneck and state a hypothesis | the metrics and the waste types | a PDCA Plan with a measurable target [KB#862] | the target is a number and a date |
| 5. Find causes | the problem statement | a Five Whys chain and, for loops across teams, a causal loop diagram built with a mixed group [KB#862] | at least one intervention is named that weakens a link |
| 6. Run the experiment and share it | the plan | a pilot in one team, the Check data, the Act decision, and a note in the CoP and a multi-team retrospective item [KB#862] | the Check compares result and hypothesis, and another team can repeat the change |
| 7. Update the strategy and the metric set | the learning | a living organizational test strategy and an agreed metric set (outcomes, outputs, maturity) [KB#866] | the strategy is on one page and every team reports the same metrics |
| 8. Decide who tests what | the team types and the test activities | an assignment by team type and working agreements with non-agile units [KB#852] | every cross-team scenario has an owner |
| 9. Self-assess | a maturity model | a facilitated self-assessment with actions [KB#1525] | each team owns its top actions |

Tools that fit: a whiteboard or a diagramming tool for the map, a spreadsheet for the metrics, the team tracker for the experiment card and the improvement board.

## 6. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A bank has fourteen agile teams on one mobile app, a central test department of twelve people that owns system testing, and a mainframe team that delivers quarterly.

**Problem.** Features wait two sprints for the central team, mainframe releases break the app and nobody owns cross-team scenarios.

*Worked example.* The story through the nine steps of section 5 (all data illustrative):
1. **Observe.** For ten stories, per-step times are collected with the teams. Done when: every step has a time.
2. **Map.** Three teams draw the current state in a workshop. The longest wait is for a shared test environment.
3. **Metrics.** Flow efficiency is 7%; rolled percent complete and accurate of the hand-offs is 72%.
4. **Hypothesis.** "On-demand environments cut the wait from 11 days to 2 within two quarters." Target and date are set.
5. **Causes.** Five Whys ends at the manual request form; a causal loop diagram of release pressure, skipped regression, escaped defects and hotfixes shows a reinforcing loop. Intervention: protect time for regression automation.
6. **Experiment and share.** Each of the three teams gets on-demand environments; after two iterations the wait is 4 days, so the hypothesis is partly met and the plan is adjusted. The result goes to the testing CoP and a multi-team retrospective.
7. **Strategy and metrics.** A one-page strategy adds a minimum definition of done, feature toggles and canary releases; the metric set holds the four delivery metrics and a maturity question.
8. **Who tests what.** A platform team provides shared test tools and environments; an enabling team helps the mainframe group; stream-aligned teams own functional and hypothesis tests; a shared risk board and a Scrum of Scrums coordinate cross-team scenarios.
9. **Self-assess.** Each team runs a facilitated self-assessment and picks two actions.

**Outcome (hypothetical).** Flow efficiency rises from seven to nineteen percent, the wait for environments falls from eleven days to two, and cross-team escaped defects fall by a third in two quarters.

**Lesson.** Leadership at scale means improving the system the teams work in, with data and experiments, instead of controlling their test cases.

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Acting as gatekeeper | Habit from traditional test management | Serve and enable; coach teams to own quality [KB#858] | Teams wait for your sign-off |
| Optimizing one team's local metric | No system view | Teach systems thinking; map the value stream | One team's cycle time improves, overall lead time does not |
| Stopping at the first cause | Time pressure | Five Whys, CLD with a mixed group [KB#862] | The same problem returns next quarter |
| Strategy as shelf-ware | Written by a few, not used | Keep it a living artefact, validate by experiments | Nobody can name three items in it |
| Organization-wide audits | Management wants one score | Prefer facilitated self-assessments | Teams game the questionnaire |
| Only classic test metrics | They are familiar | Add flow and delivery metrics, leading and lagging [KB#866] | Coverage is high, lead time long |
| Deferring tests to a separate level | Hard to fit in iterations | Keep ownership in the teams, automate, cluster by purpose | A "testing sprint" appears in the plan |
| Ignoring non-agile partners | They are "someone else's" | Working agreements, enabling-team model, visible dependencies | Integration surprises at release time |

## 8. Mentor notes for a fresh QA engineer

**Learn first:** the flow metrics (lead time, wait time, processing time, flow efficiency) and PDCA; they are small enough to use in one retrospective. Make sure your agile fundamentals (Foundation v4.0 or Agile Tester) are solid, because the prerequisite names them [KB#833].

**Practise this week:** pick one work item type in your team, record the timestamps of its steps for ten items and compute flow efficiency. Present one finding at a retrospective, framed as a PDCA hypothesis.

**A mistake juniors make:** proposing a tool as the answer to a flow problem. Measure where the waiting is first; the cause is often an environment, a hand-off or a batch size.

**How to show this at work:** bring a one-page current state map and a hypothesis, not a complaint. Offer quality assistance: volunteer to coach a developer pair on exploratory testing.

## 9. Exam preparation

Format: 40 questions, 71 points, pass at 47 points, 120 minutes, 25% extra time for non-native-language candidates [KB#834] [KB#835] [KB#836] [KB#838]. That is 3 minutes a question on average [calc]. The ISTQB timing guideline gives K2 questions one to two minutes, K3 three and K4 four [KB#536], so 20 x 1 + 9 x 3 + 11 x 4 = 91 minutes at the low end and 20 x 2 + 9 x 3 + 11 x 4 = 111 minutes at the high end [calc]. No K1 question is asked; the questions are K2 20, K3 9 and K4 11 [KB#1929]. The suggested points per question differ by level in ISTQB's table; the per-question point values are not confirmed here, so this bank counts every item as one.

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours = 3 x the chapter's training hours, to the nearest half hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Quality assistance | 3 [calc] | the four skills with an example each |
| 2 Value streams | 6 [calc] | draw a map, compute the metrics, name the wastes |
| 3 Continuous improvement | 7.5 [calc] | one PDCA cycle and one causal loop diagram by hand |
| 4 Strategy | 8 [calc] | DevOps practices, assessment steps, the three levels |
| 5 Test processes | 10 [calc] | metric set, clusters, team types |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the new-material hours add up to 34.5 [calc]; recall cells of 15 minutes come out of each week and are closed-book. From week three each week redoes the prompts of the week before and of the week three earlier.

| Week | New material | Recall cell (closed-book) | Check |
|---|---|---|---|
| 1 | chapter 1 (3 h [calc]) | none | none |
| 2 | chapter 2 (6 h [calc]) | chapter 1 prompts | none |
| 3 | chapter 3 (7.5 h [calc]) | chapter 2 prompts | one PDCA drill |
| 4 | chapter 4, part A: 4.1.1 to 4.1.3 (4 h [calc]) | chapter 3 prompts and chapter 1 prompts | the 4.1.3 Try it |
| 5 | chapter 4, part B: 4.2.1 (4 h [calc]) | chapter 4 part A prompts and chapter 2 prompts | the 4.2.1 Now alone |
| 6 | chapter 5, part A: 5.1.1 to 5.1.3 (5 h [calc]) | chapter 4 prompts and chapter 3 prompts | none |
| 7 | chapter 5, part B: 5.1.4 and 5.1.5 (5 h [calc]) | chapter 5 part A prompts and chapter 4 prompts | all Now alone blocks |
| 8 | none | the objectives in your error log | the practice bank as a timed mock, then the official sample exam |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-atlas-__ | ATL-_.___ | | |

**Ready when:** the bank scores at least 32 of 40 [calc] (80%, higher than the real pass rule because the bank counts every item as one point), on two sittings a week apart, no objective has two open rows in the error log, and a sitting fits in 120 minutes. Then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** "BEST describes", "MOST likely", "NOT". Questions at the top cognitive level give a situation and ask you to analyze it: read every option before you decide. Easy swaps are in the often-confused tables of the Core concepts section: operational against development value streams, the delivery metrics against the value stream metrics, leading against lagging indicators and the four team types.

Practice: the original practice bank is one mock of forty items, with the same chapter and K-level split as the exam table [KB#1924] [KB#1925] [KB#1926] [KB#1927] [KB#1928] [KB#1929], in practice/ct-atlas.md; its key and the reason for each wrong option are apart in practice/ct-atlas.key.md. The official sample exam (link only, we do not copy it): Sample Exam Questions v2.0 (https://istqb.org/?sdm_process_download=1&download_id=3535) and Answers v2.0 (https://istqb.org/?sdm_process_download=1&download_id=3538) [KB#856].

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A story has 200 minutes of processing time and 1800 minutes of waiting. What is its flow efficiency? a) 8%   b) 10%   c) 11%   d) 90%

*Try it.* Taster 2. In a causal loop diagram a loop has three minus signs. What type is it? a) Reinforcing   b) Balancing   c) Neither   d) It depends on the plus signs

*Try it.* Taster 3. Which team type does temporary, specialized test work and experiments with new methods on behalf of other teams? a) Stream-aligned   b) Platform   c) Complicated-subsystem   d) Enabling

*Try it.* Taster 4. A PDCA pilot has fallen short of its target. Which step decides whether to adjust and run a new cycle? a) Plan   b) Do   c) Check   d) Act

*Try it.* Taster 5. Which of these is a leading indicator? a) Change failure rate last quarter   b) The share of stories with agreed acceptance criteria before the sprint   c) Escaped defects last release   d) Time to restore a service last month

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. Flow efficiency = 200 / (200 + 1800) = 10%.
- 2: b. An odd number of minus signs gives a balancing loop.
- 3: d. Enabling teams work in a consultative, temporary way and experiment on behalf of others.
- 4: d. Check compares the data with the hypothesis; Act decides to standardize or adjust.
- 5: b. It gives early feedback and predicts; the others report actual results.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- ATL-2.1.2: Try it: total wait = 0 + 1440 + 480 = 1920; lead time = 85 + 1920 = 2005; the longest wait is 1440 before Approval. Now alone: total PT = 130; total wait = 2220; lead time = 2350; biggest wait 1200 before Approval; a good question is what the approval checks and why it queues.
- ATL-2.2.1: Try it: flow efficiency = 150 / 1500 = 10%; the larger wait is before Test (750); the idle queue is waiting. Now alone: PT = 480, wait = 2700, LT = 3180, flow efficiency = 15.1%; rolled percent complete and accurate = 0.9 x 0.7 = 63%; PCE = 12 / (12 + 8) = 60%; the largest wait (1800) is before Test, waste of type waiting; observe the test queue and the environment first.
- ATL-3.1.1: Try it: Do: run the daily slot in one team for a sprint; Check: average wait before and after; Act: a fall to 2 days is progress but misses the target, so keep the slot and run a second cycle on the cause (for example reviewer capacity). Now alone: Plan: hypothesis "a performance test in every sprint cuts late performance defects to 3 per release"; Do: one team for two sprints; Check: defects found per release; Act: standardize if 3 or fewer, otherwise adjust the test scope and repeat.
- ATL-3.2.2: Try it: the loop has two minus signs (coverage to defects, firefighting to automation), so it is reinforcing; intervention: protect a fixed share of each sprint for automation. Now alone: one minus sign, odd, so balancing; a delay: overtime takes weeks to raise throughput; a goal: a target queue length.
- ATL-4.1.3: Try it: Plan also needs the facilitator and the rule that results stay with the teams; Conduct: a workshop where teams rate practices; Conclude: agreed actions per team. Now alone: risks: the teams feel disempowered and disengaged, and they game the answers; alternative: facilitated or self-managed self-assessments; areas: outcomes, outputs, maturity; safety: results stay with each team and no ranking is published.
- ATL-4.2.1: Try it: (a) organizational; (b) operational; (d) product. Now alone: approving every test plan is an anti-pattern (command and control); the status meeting where teams report is a drift from coaching, so replace it with a shared board; the VSM program is a new responsibility; recommend ending the approvals.
- ATL-5.1.4: Try it: it may run outside the iteration; the teams keep ownership; change: schedule the security tests inside the iteration and automate the scan in the pipeline. Now alone: cluster: functional integration for the cross-team scenarios, run each iteration; rhythm: all five teams deploy in the same week; risk: a shared risk board; agreement: a fixed delivery date and format for the monthly data file.
- ATL-5.1.5: Try it: (b) platform; (c) enabling; (d) complicated-subsystem. Now alone: treat it as an enabling team that provides knowledge and a platform team that offers self-service data; make the dependencies visible; for example test data requests are platform work, and the migration to the annual release process is enabling work.

## 10. Sources
1. ISTQB — Certified Tester Agile Test Leadership at Scale (CT-ATLaS) certification page — https://istqb.org/certifications/certified-tester-agile-test-leadership-at-scale-ct-atlas/ — retrieved 2026-10-15 — supports [KB#830] [KB#832] [KB#833] [KB#834] [KB#835] [KB#836] [KB#838] [KB#856].
2. ISTQB — CT-ATLaS Syllabus v2.0 (PDF, 49 pages) — https://istqb.org/?sdm_process_download=1&download_id=3532 — retrieved 2026-10-15 — supports [KB#831] [KB#833] [KB#858] [KB#860] [KB#862] [KB#866] and the 18 objective entries [KB#1514] to [KB#1531] of section 3.
3. ISTQB — CT-ATLaS Release Note v2.0 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3545 — retrieved 2026-10-15 — supports [KB#831] [KB#832].
4. ISTQB — Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1924] [KB#1925] [KB#1926] [KB#1927] [KB#1928] [KB#1929].
5. ISTQB — CT-ATLaS Sample Exam set A, Questions v2.0 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3535 — retrieved 2026-10-16 — listed on the official page [KB#856].

**How to read the citations.** An exam fact (name, version, date, exam numbers, chapter minutes, learning objectives with K-levels) is stated in the cited KB entry, which was checked against the ISTQB text. Where a [KB#n] follows an explanation, the entry covers that topic; the explanation is our reading of the same syllabus chapter, which the earlier author read in full, and details the entries do not carry (for example the list of eight wastes, the DevOps practices and the team-type duties) are paraphrases not individually verified. Numbers marked "illustrative", "hypothetical" or [calc] and all study-plan suggestions are the author's, not ISTQB's. The Body of Knowledge was not read.

## Recall sheet
Closed-book prompts per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Quality Assistance** [KB#844]

- a) [obj: ATL-1.1.1] [KB#1514] Name four differences between quality assistance and traditional test management.
- b) [obj: ATL-1.1.1] [KB#1514] Is test management still needed under quality assistance?
- c) [obj: ATL-1.2.1] [KB#1515] Name the four skills of quality assistance.
- d) [obj: ATL-1.2.1] [KB#1515] Which skill is a collaborative dialogue that promotes reflection?
- e) [obj: ATL-1.2.1] [KB#1515] Which two other skills are out of scope?

**Chapter 2: Improve Quality and Flow in a Value-Driven Organization** [KB#846]

- a) [obj: ATL-2.1.1] [KB#1516] What are the two types of value stream?
- b) [obj: ATL-2.1.2] [KB#1517] What does a current state map become when improved?
- c) [obj: ATL-2.2.1] [KB#1518] Name the six metrics of value stream analysis.
- d) [obj: ATL-2.2.1] [KB#1518] Write the formula of flow efficiency.
- e) [obj: ATL-2.2.1] [KB#1518] Name the eight wastes.
- f) [obj: ATL-2.2.1] [KB#1518] How do you compute rolled percent complete and accurate?

**Chapter 3: Continuous Improvement of Quality and Testing** [KB#848]

- a) [obj: ATL-3.1.1] [KB#1519] Who created PDCA, and what does it treat improvements as?
- b) [obj: ATL-3.1.1] [KB#1519] What often starts a PDCA cycle?
- c) [obj: ATL-3.1.2] [KB#1520] Name two settings that support PDCA across teams.
- d) [obj: ATL-3.2.1] [KB#1521] Name two typical bottlenecks in a development value stream.
- e) [obj: ATL-3.2.2] [KB#1522] Name the four elements of a causal loop diagram.
- f) [obj: ATL-3.2.2] [KB#1522] When is a loop reinforcing?

**Chapter 4: Organizational Test Strategy in a Value-Driven Organization** [KB#850]

- a) [obj: ATL-4.1.1] [KB#1523] Name the six stages of the generic DevOps loop.
- b) [obj: ATL-4.1.1] [KB#1523] Name three practices that build quality into DevOps.
- c) [obj: ATL-4.1.2] [KB#1524] Why must a strategy be a living artefact?
- d) [obj: ATL-4.1.2] [KB#1524] Which model leads change at the individual level?
- e) [obj: ATL-4.1.3] [KB#1525] Name the three steps of a facilitated self-assessment.
- f) [obj: ATL-4.1.3] [KB#1525] Which three areas do holistic maturity models measure?
- g) [obj: ATL-4.2.1] [KB#1526] Name three product-level activities of the agile test leader.
- h) [obj: ATL-4.2.1] [KB#1526] Name one anti-pattern.

**Chapter 5: Test Processes in a Value-Driven Organization** [KB#852]

- a) [obj: ATL-5.1.1] [KB#1527] Name three testing challenges at scale.
- b) [obj: ATL-5.1.2] [KB#1528] Name four coordination practices.
- c) [obj: ATL-5.1.3] [KB#1529] Name the four delivery metrics.
- d) [obj: ATL-5.1.3] [KB#1529] What is the difference between leading and lagging indicators?
- e) [obj: ATL-5.1.4] [KB#1530] Name the three purpose clusters of test activities.
- f) [obj: ATL-5.1.4] [KB#1530] Why is deferring tests to a separate level harmful?
- g) [obj: ATL-5.1.5] [KB#1531] Name the four team types.
- h) [obj: ATL-5.1.5] [KB#1531] Which team type provides shared test tools as a service?

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#844]

a) optimizes for flow and value; prevention, automation, observability; built-in quality (shift left and right); enables others to own quality; testing embedded, not siloed; leaders who serve, not control; b) yes, it is still needed as a discipline; c) change leadership, quality coaching, facilitation, training; d) quality coaching; e) mentoring and consulting

**Chapter 2** [KB#846]

a) operational (order to delivery) and development (concept to market launch); b) a future state map; c) lead time, wait time, processing time, flow efficiency, percent complete and accurate, phase containment efficiency; d) processing time divided by lead time; e) transport, inventory, motion, waiting, overproduction, over-processing, correction, non-utilized talent; f) multiply the percent complete and accurate values of the steps

**Chapter 3** [KB#848]

a) W. Edwards Deming; experiments; b) a gap analysis, for example a current state map against a future state map; c) multi-team retrospectives; organizational and product improvement boards; d) environment creation; code deployment; system testing; software architecture; e) variables, causal links, plus or minus signs, loop markers; f) when it has an even number of minus signs

**Chapter 4** [KB#850]

a) operate, monitor, explore, code, integrate, release; b) feature toggles; canary releases; testing in production; blue/green deployment; chaos engineering; c) to avoid shelf-ware and stay validated by team experiments; d) ADKAR; e) planning, conducting, concluding; f) outcomes, outputs, maturity; g) lead the testing CoP; help find waste with VSM; guide definitions of ready and done; facilitate multi-team retrospectives; h) command and control

**Chapter 5** [KB#852]

a) agile teams cannot test the full solution alone; coordinating with non-agile teams; transparency across self-organized teams; slicing test activities into iterations; b) one backlog and cross-team refinement; big room planning; Scrum of Scrums; demo of integrated increments; impediment and risk boards; c) deployment frequency, lead time for changes, change failure rate, time to restore a service; d) leading indicators give early feedback; lagging indicators measure actual results; e) functional integration, technical integration, non-functional characteristics; f) it weakens the definition of done; g) stream-aligned, platform, complicated-subsystem, enabling; h) the platform team
