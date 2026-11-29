# Certified Tester Expert Level Assessing Test Processes (CTEL-ITP-ATP) — syllabus 2011

> **Status:** the ISTQB page offers the syllabus download as "CTEL-ITP Syllabus v1.0 2011", and the Part 1 sample exam is "Compatible with Syllabus version 1.0" [KB#689]. The syllabus document itself is marked Version 2011 and dated 1st November 2011 [KB#657]. Whether the certification is still current is **not confirmed**: no retirement or replacement notice is a verified entry, and the exam rules only say that the ISTQB will publish dates if a new version replaces an old one [KB#690]. This is Part 1 of the two parts of CTEL-ITP; Part 2 is CTEL-ITP-ITPI [KB#652] [KB#653]. The product exists under exactly the name used here [KB#651].
> **Level:** Expert   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 25 multiple-choice questions in 45 minutes, two of three essays in 90 minutes, pass at 88 of 135 points [KB#671] [KB#672] [KB#673] [KB#674]
> - give typical reasons for test improvement and formulate them for stakeholders and link them to business goals (K2 and K6)
> - compare views of quality, the Deming cycle with IDEAL, and model-based, analytical and hybrid approaches (K2)
> - carry out an informal assessment with TPI Next or TMMi, and recommend and assess with either model (K3 for the informal assessments; K5 for recommending and assessing)
> - apply causal analysis, select the defects to analyse, and recommend actions (K3, K4 and K5)
> - apply GQM, define metrics and recommend metrics and indicators (K3 and K5)
> - recommend an improvement approach for a scenario and its scope (K5)
> - analyse business goals, create an improvement strategy, plan and run assessment interviews, create and present findings, and recommend actions (K4, K5 and K6)

Objective ids on this page are written `ATP-` plus the syllabus number, so that `ATP-3.3.8` is the syllabus's "LO 3.3.8" [KB#1333]; the prefix is ours, the numbers and levels are the syllabus's.

## 1. At a glance

| Item | Value | Source |
|---|---|---|
| Official name / code / version | Certified Tester Expert Level Assessing Test Processes (CTEL-ITP-ATP); syllabus "Improving the Testing Process (Implementing Improvement and Change)", Version 2011, dated 1st November 2011; the ISTQB page labels the download "v1.0 2011" | [KB#651] [KB#657] [KB#659] |
| Prerequisite to sit it | the Foundation Level (CTFL) certificate, the Advanced Level Test Manager (CTAL-TM) certificate and a pass in the Expert Level exam; at least 5 years of practical testing experience and at least 2 years of industry experience in the specific Expert Level topic | [KB#655] [KB#656] |
| Exam, multiple-choice part | 25 questions · 35 points · 45 minutes | [KB#671] |
| Exam, essay part | 2 of 3 essay questions · 100 points (50 per essay) · 90 minutes | [KB#672] |
| Exam, total and pass mark | 135 minutes and 135 points; 88 points to pass; the rules also say "65% or above overall" | [KB#673] [KB#674] |
| Extra time | 25% for non-native speakers (the exam-duration table shows 34) | [KB#675] |
| Training time | chapters two to five of the syllabus add up to 285 + 570 + 555 + 105 = 1,515 minutes [calc]; the whole of the process chapter (900 minutes) is shared with Part 2 and the syllabus does not split it, so a Part 1 total is **not confirmed** | [KB#661] [KB#662] |
| Business outcomes | ten, listed on the ISTQB page; how they map to the codes of the exam document is **not confirmed** | [KB#683] [KB#682] |
| Certificate validity | 7 years; extension by re-taking the exam or by earning at least 200 Certification Extension Credits in at least two activity categories | [KB#654] [KB#688] |

How the points work: 88 of 135 is 65.2% [calc]. A strong essay pair (100 points) can carry a weak multiple-choice paper, but a weak essay cannot be hidden by a perfect paper of 35 points [calc]. Check the arithmetic yourself: 88 / 135 = 0.652 [calc].

## 2. Who it is for, and how to study this page

This certification is for an experienced test professional who is asked the question no test manager enjoys: "Why is our testing slow, expensive or leaking defects, and what should we change first?" It teaches you to assess a test process: pick a method, collect evidence, interview people and turn the findings into recommendations that a sponsor can approve [KB#651]. The job-ready version: you can walk into a team, find out why releases keep slipping, and come back with ranked, costed, measurable recommendations instead of opinions.

It matters because most improvement programmes fail on diagnosis, not on effort. Teams buy a tool, adopt a template or chase a maturity level without finding the root cause. The syllabus is blunt that testing goals "must always be aligned to business goals" and that "it is not always optimal for an organization or project to achieve the maximum levels of test maturity" (syllabus section on what can be improved).

How the exam shapes the study: the exam rules allow only K2, K3 and K4 objectives in the multiple-choice part, and K5 and K6 only in the essays [KB#676] [KB#677]. So the multiple-choice half tests explaining and applying, and the essay half (100 of 135 points [KB#672] [KB#673]) tests judging and creating.

How to study this page:
1. Read At a glance and the Syllabus map once to see the shape.
2. Work through the Core concepts chapter by chapter. Every objective has its own heading with its id, so a bank item can point straight to it.
3. Do each Try it and Now alone block on paper before you open the Answer key in the Exam preparation section.
4. Sit the multiple-choice mock in `practice/ctel-itp-atp.md` against the clock, then write the three scenario essays by hand and mark yourself against the rubric in `practice/ctel-itp-atp.key.md`. The calendar in the Exam preparation section says when.
5. Finish with the Recall sheet at the end of this page, closed-book.

## 3. Syllabus map

Minutes are the allocated training time per chapter; the exam document gives no per-chapter question counts, so the share of the exam per chapter is **not confirmed**. The syllabus itself prints a different time for the first chapter in one example (section 1.6 shows 180 minutes while the chapter heading says 285), so use the chapter figure [KB#660].

| Ch. | Title | Minutes | What Part 1 uses | Source |
|---|---|---|---|---|
| 2 | The Context of Improvement | 285 | all of it | [KB#661] |
| 3 | Model-based Improvement | 570 | all of it | [KB#661] |
| 4 | Analytical-based Improvement | 555 | all of it | [KB#661] |
| 5 | Selecting the Approach for Test Process Improvement | 105 | all of it | [KB#662] |
| 6 | Process for Improvement | 900 for the whole chapter, shared with Part 2 | the Initiating and Diagnosing objectives | [KB#662] [KB#670] |

The later chapters (organization and skills, managing change, critical success factors, life cycle models) belong to Part 2 [KB#899] [KB#900]. Every learning objective of Part 1, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| ATP-2.1.1 | K2 | Give examples of the typical reasons for test improvement | [KB#1306] |
| ATP-2.1.2 | K2 | Contrast test improvement with other improvement goals and initiatives | [KB#1307] |
| ATP-2.1.3 | K6 | Formulate to all stakeholders the reasons for proposed test process improvements, show how they are linked to business goals and explain them in the context of other process improvements | [KB#1308] |
| ATP-2.2.1 | K2 | Understand the different aspects of testing, and related aspects, that can be improved | [KB#1309] |
| ATP-2.3.1 | K2 | Compare the different views of quality | [KB#1310] |
| ATP-2.3.2 | K2 | Map the different views of quality to testing | [KB#1311] |
| ATP-2.4.1 | K2 | Understand the steps in the Deming Cycle | [KB#1312] |
| ATP-2.4.2 | K2 | Compare two generic methods (Deming Cycle and IDEAL framework) for improving processes | [KB#1313] |
| ATP-2.4.3 | K2 | Give examples for each of the Fundamental Concepts of Excellence with regard to test process improvement | [KB#1314] |
| ATP-2.5.1 | K2 | Compare the characteristics of a model-based approach with analytical and hybrid approaches | [KB#1315] |
| ATP-2.5.2 | K2 | Understand that a hybrid approach may be necessary | [KB#1316] |
| ATP-2.5.3 | K2 | Understand the need for improved people skills and explain improvements in staffing, training, consulting and coaching of test personnel | [KB#1317] |
| ATP-2.5.4 | K2 | Understand how the introduction of test tools can improve different parts of the test process | [KB#1318] |
| ATP-2.5.5 | K2 | Understand how improvements may be approached in other ways, for example, by the use of periodic reviews during the software life cycle, by the use of test approaches that include improvement cycles (e.g., project retrospectives in SCRUM), by the adoption of standards, and by focusing on resources such as test environments and test data | [KB#1319] |
| ATP-3.1.1 | K2 | Understand the attributes of a test process improvement model with essential generic attributes | [KB#1320] |
| ATP-3.1.2 | K2 | Compare the continuous and staged approaches including their strengths and weaknesses | [KB#1321] |
| ATP-3.1.3 | K2 | Summarize the assumptions made in using models in general | [KB#1322] |
| ATP-3.1.4 | K2 | Compare the specific advantages of using a model-based approach with their disadvantages | [KB#1323] |
| ATP-3.2.1 | K2 | Understand the aspects of the CMMI model with testing-specific relevance | [KB#1324] |
| ATP-3.2.2 | K2 | Compare the suitability of CMMI and ISO/IEC 15504-5 for test process improvement to models developed specifically for test process improvement | [KB#1325] |
| ATP-3.3.1 | K2 | Summarize the background and structure of the TPI Next test process improvement model | [KB#1326] |
| ATP-3.3.2 | K2 | Summarize the key areas of the TPI Next test process improvement model | [KB#1327] |
| ATP-3.3.3 | K2 | Summarize the background and structure of the TMMi test process improvement models | [KB#1328] |
| ATP-3.3.4 | K2 | Summarize the TMMi level 2 process areas and goals | [KB#1329] |
| ATP-3.3.5 | K2 | Summarize the TMMi level 3 process areas and goals | [KB#1330] |
| ATP-3.3.6 | K2 | Summarize the relationship between TMMi and CMMI | [KB#1331] |
| ATP-3.3.7 | K5 | Recommend which is appropriate in a given scenario, either the TPI Next or the TMMi model | [KB#1332] |
| ATP-3.3.8 | K3 | Carry out an informal assessment using the TPI Next test process improvement model | [KB#1333] |
| ATP-3.3.9 | K3 | Carry out an informal assessment using the TMMi test process improvement model | [KB#1334] |
| ATP-3.3.10 | K5 | Assess a test organization using either the TPI Next or TMMi model | [KB#1335] |
| ATP-3.4.1 | K2 | Summarize the background and structure of the STEP content-based model | [KB#1336] |
| ATP-3.4.2 | K2 | Summarize the activities, work products and roles of the STEP model | [KB#1337] |
| ATP-3.4.3 | K2 | Summarize the CTP content-based model | [KB#1338] |
| ATP-3.4.4 | K2 | Summarize the critical test processes within the CTP content-based model | [KB#1339] |
| ATP-3.4.5 | K2 | Summarize the role of metrics within the CTP content-based model | [KB#1340] |
| ATP-3.4.6 | K2 | Compare the use of metrics in a content-based and an analytic approach (Chapter 4) | [KB#1341] |
| ATP-4.2.1 | K2 | Understand causal analysis using cause/effect diagrams | [KB#1342] |
| ATP-4.2.2 | K2 | Understand causal analysis during an inspection process | [KB#1343] |
| ATP-4.2.3 | K2 | Understand the use of standard anomaly classification for causal analysis | [KB#1344] |
| ATP-4.2.4 | K2 | Compare the causal analysis methods | [KB#1345] |
| ATP-4.2.5 | K3 | Apply a causal analysis method on a given problem description | [KB#1346] |
| ATP-4.2.6 | K5 | Recommend and select test process improvement actions based on the results of a causal analysis | [KB#1347] |
| ATP-4.2.7 | K4 | Select defects for causal analysis using a structured approach | [KB#1348] |
| ATP-4.3.1 | K2 | Describe the Goal-Question-Metric (GQM) approach | [KB#1349] |
| ATP-4.3.2 | K3 | Apply the Goal-Question-Metric (GQM) approach to derive appropriate metrics from a testing improvement goal | [KB#1350] |
| ATP-4.3.3 | K3 | Define metrics for a testing improvement goal | [KB#1351] |
| ATP-4.3.4 | K2 | Understand the steps and challenges of the data collection phase | [KB#1352] |
| ATP-4.3.5 | K2 | Understand the steps and challenges of the interpretation phase | [KB#1353] |
| ATP-4.4.1 | K2 | Provide examples of the various categories of metrics and how they can be used in a test improvement context | [KB#1354] |
| ATP-4.4.2 | K5 | Recommend appropriate metrics and indicators for tracking improvement trends in a particular improvement situation | [KB#1355] |
| ATP-5.1.1 | K2 | Summarize reasons for best applying a test process improvement approach | [KB#1356] |
| ATP-5.1.2 | K5 | Recommend a test process improvement approach in a specific scenario and for a given improvement scope | [KB#1357] |
| ATP-6.2.1 | K2 | Summarize the activities of the Initiating phase of the IDEAL improvement framework | [KB#1360] |
| ATP-6.2.2 | K4 | Analyze business goals (e.g. using corporate dashboards or balanced scorecards) in order to derive appropriate testing goals | [KB#1361] |
| ATP-6.2.3 | K6 | Create an improvement strategy (including the scope of the test process improvement) for a given scenario | [KB#1362] |
| ATP-6.3.1 | K2 | Summarize the activities of the Diagnosing phase of the IDEAL improvement framework | [KB#1363] |
| ATP-6.3.2 | K6 | Plan and perform assessment interviews using a particular process or content model in which an awareness of interview style and inter-personal skills are demonstrated | [KB#1364] |
| ATP-6.3.3 | K6 | Create and present a summary of the conclusions (based on an analysis of the findings) and findings from an assessment | [KB#1365] |
| ATP-6.3.4 | K2 | Summarize the approach to solution analysis | [KB#1366] |
| ATP-6.3.5 | K5 | Recommend test process improvement actions on the basis of assessment results and the analysis performed | [KB#1367] |

K-levels at Expert level: K5 means "evaluate" and K6 means "create" [KB#665]. The exam rules allow only K2, K3 and K4 objectives in multiple-choice questions [KB#676], and K5 and K6 only in the essay component [KB#677]. The essay component lists the K5 and K6 objectives it covers: 2.1.3 (K6), 3.3.7 (K5), 3.3.10 (K5), 4.2.6 (K5), 4.4.2 (K5), 5.1.2 (K5), 6.2.3 (K6), 6.3.2 (K6), 6.3.3 (K6) and 6.3.5 (K5) [KB#681]. The objectives 6.3.3 and 6.3.5 are recommended as high priority [KB#682]. Each essay covers at least two business outcomes, every essay is scenario-based, and no extra credit is given for a third essay [KB#679].

The multiple-choice table lists nine mandatory objectives: 4.4.1, 6.3.4, 3.3.8, 3.3.9, 4.2.5, 4.2.7, 4.3.2, 4.3.3 and 6.2.2 [KB#1935]. Read in order against the row "Number of Questions per LO" [KB#1936], that gives two questions each for 3.3.8 and 3.3.9 and one for each of the others, which is our reading by position [KB#1935]. The mandatory slots are eleven questions and the other fourteen come from twelve sets of selectable objectives [KB#680], so every chapter can be examined and none can be skipped.
## 4. Core concepts, explained

Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording; where the syllabus text read for this page does not carry a point, the page says so. Each chapter opens with its length and an often-confused table. The applied and higher objectives (K3 to K6) carry a Worked example, a Try it and a Now alone block, in that order; their answers are in the Answer key of the Exam preparation section. All scenarios are illustrative, not real companies.

**Chapter 2: The Context of Improvement (285 minutes) [KB#661]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Deming cycle / IDEAL | Deming is the generic loop of plan, do, check, act; IDEAL is its instantiation for process improvement, with the phases initiating, diagnosing, establishing, acting, learning. |
| Software process improvement / test improvement | The first improves the whole software process; the second improves the effectiveness or efficiency of testing inside it, and may reach infrastructure, organization and skills. |
| Product / manufacturing / user / value / transcendent view | What is delivered; conformance to a managed process; fitness for the user's tasks; cost against benefit; trust and reputation. |
| Model-based / analytical / hybrid approach | Compare with a model of good practice; analyse your own measured problems; reuse what a mature project of your own organization already proved. |

### ATP-2.1.1 Give examples of the typical reasons for test improvement (K2) {#ATP-2.1.1}
Syllabus objective [KB#1306].

Typical drivers named by the syllabus: shorten time to market without losing effectiveness; do more static testing early so defects are cheaper to resolve; raise quality when the extra time and cost are a fair price; give better predictability and reporting; meet a client's required supplier capability level; cut the cost of testing; shorten overall project throughput by integrating testing into development; reduce the cost of failure; and show compliance with applicable standards. A good answer names the driver and the business goal behind it, never "because the model says so".

### ATP-2.1.2 Contrast test improvement with other improvement goals and initiatives (K2) {#ATP-2.1.2}
Syllabus objective [KB#1307].

Test improvement never happens alone; it sits inside business and IT initiatives. On the business side the syllabus names Total Quality Management, an ISO quality-management standard, an excellence framework such as EFQM, and Six Sigma. On the IT side it names CMMI, ISO/IEC 15504, ITIL and the Team and Personal Software Process [KB#1325]. The contrast to learn: those initiatives aim at the organization or the whole software process, while test improvement aims at testing, yet its goals must be aligned with theirs.

### ATP-2.1.3 Formulate to all stakeholders the reasons for proposed test improvements (K6) {#ATP-2.1.3}
Syllabus objective [KB#1308].

Formulating is more than listing reasons. For each stakeholder group you state the reason in their language, show the link to a business goal, and place the proposal among the other improvement programmes running at the same time. Sponsors typically think in the value view of quality, so lead with cost, risk and time; developers care about faster feedback; testers care about clearer scope.

*Worked example.* Illustrative scenario: regression takes nine days against a three-day target and two severity-one defects escaped in two releases.
- Sponsor (value view): "Each release waits six extra days; two escapes cost one release credit each. Cutting regression to three days frees about two releases a year." Business goal: faster delivery at the same risk.
- Developers: "Feedback on a fix arrives after nine days; we aim for three." Link: the company's continuous-delivery initiative.
- Testers: "Less full-suite repetition and a booked environment." Link: the quality programme already running.
- Every message names the measure (days to regression) and the date it will be reviewed.

*Try it.* A customer demands that all suppliers reach "a recognized test maturity level" within a year, while your team has no written test strategy. Write the opening sentence for the head of delivery (value view), then the sentence that links it to a business goal. Finish by naming one other programme your proposal must be explained against.

*Now alone.* An agile product team has a flaky integration build that wastes about two hours a day for twelve developers. Write three short messages (sponsor, developers, testers), each with its reason, its business goal and its measure, and say which view of quality each message serves.

### ATP-2.2.1 Understand the different aspects of testing that can be improved (K2) {#ATP-2.2.1}
Syllabus objective [KB#1309].

Software process improvement is the continuous improvement of product quality and of process effectiveness and efficiency. Test improvement is the continuous improvement of the effectiveness or efficiency of the testing process within the overall software process, and so it can go beyond the process itself: infrastructure, organization and testers' skills. It can also show that requirements management or other development practices must change, and it can be driven by overall software process improvement. Remember the sentence that testing goals must always be aligned to business goals.

### ATP-2.3.1 Compare the different views of quality (K2) {#ATP-2.3.1}
Syllabus objective [KB#1310].

Five views, from Garvin and Trienekens and van Veenendaal: product, manufacturing, user, value and transcendent. There is no single right definition; a single project often uses several without saying so. Context decides: safety-critical products stress the product and manufacturing views, games stress the user view, and an innovative product launched against a market window needs the value view, because a better product that is late misses the window.

### ATP-2.3.2 Map the different views of quality to testing (K2) {#ATP-2.3.2}
Syllabus objective [KB#1311].

Mapping means choosing, for each improvement goal, the view it serves, because the view decides the metric. Defect metrics such as detection percentage and post-release defect rate speak to the manufacturing view. Cost and efficiency metrics speak to the value view. Requirements and code coverage speak to the product view. Maturity metrics address the manufacturing, product and value views but are not direct measures of the user's view; for that you add satisfaction, usability or stakeholder surveys.

### ATP-2.4.1 Understand the steps in the Deming Cycle (K2) {#ATP-2.4.1}
Syllabus objective [KB#1312].

Plan: set measurable targets for quality, cost and service level, break them into control points and analyse current practice and skills. Do: carry out the plan, including investment in training and coaching. Check: track the control points with metrics and observe deviations between expected and actual. Act: use the information to find and prioritise opportunities, then set new objectives. The first two steps rely on a sense of what is important; the last two lean on statistics and systems analysis.

### ATP-2.4.2 Compare the Deming Cycle and the IDEAL framework (K2) {#ATP-2.4.2}
Syllabus objective [KB#1313].

IDEAL instantiates the Deming idea for process improvement. Initiating: find the reason for improvement, set context and sponsorship, build the improvement infrastructure. Diagnosing: appraise current practice and develop recommendations. Establishing: set strategy and priorities, form a Test Process Group, plan actions. Acting: define processes and measures, pilot, install. Learning: document lessons and revise the approach. Part 1 of the certification works in the first two phases; Part 2 takes over from establishing.

### ATP-2.4.3 Give examples for each of the Fundamental Concepts of Excellence (K2) {#ATP-2.4.3}
Syllabus objective [KB#1314].

The eight concepts, with one test-improvement example each: results orientation (balance what sponsors, users and staff need, not only the release date); customer focus (judge testing by what customers feel in production); leadership and constancy of purpose (a sponsor who keeps the objective for the whole programme); management by processes and facts (scope decisions from leakage data, not from the loudest voice); people development and involvement (testers help define the changes); continuous learning, innovation and improvement (retrospectives feed the next cycle); partnership development (shared test environments agreed with the owning teams); corporate social responsibility (virtualised environments that cut energy use).

### ATP-2.5.1 Compare the characteristics of a model-based approach with analytical and hybrid approaches (K2) {#ATP-2.5.1}
Syllabus objective [KB#1315].

Model-based approaches use a reference of good practice: process models (TPI Next, TMMi) prescribe the path step by step, content models (STEP, CTP) do not prescribe an order. Analytical approaches start from measures and metrics of your own process and the problems they show; GQM is the typical example. A hybrid approach uses projects that already reached a higher maturity, by a model, by analysis or by both, to set and measure goals for other projects.

### ATP-2.5.2 Understand that a hybrid approach may be necessary (K2) {#ATP-2.5.2}
Syllabus objective [KB#1316].

A hybrid approach is common sense: practices that work inside your own organization can be transferred to similar projects without depending entirely on a standard model. Mixed use is normal too, for example causal analysis inside a TMMi programme or metrics inside a STEP programme (see the approach-selection chapter below).

### ATP-2.5.3 Understand the need for improved people skills (K2) {#ATP-2.5.3}
Syllabus objective [KB#1317].

Improvement can come from skills: training, awareness sessions, mentoring, coaching, peer networks, knowledge repositories. Skills to improve are test knowledge, software-engineering knowledge, domain knowledge and soft skills, for testers, test managers, developers, managers and users alike. Skill levels can be tied to career paths such as the SFIA framework. Improvement teams aim to raise awareness of benefits and limits of testing, raise competence, clarify roles, link competence to reward and recognition, and motivate staff.

### ATP-2.5.4 Understand how the introduction of test tools can improve different parts of the test process (K2) {#ATP-2.5.4}
Syllabus objective [KB#1318].

Tools can raise efficiency, effectiveness and quality: test management tools align how cases and defects are documented, code coverage tools support component-level exit criteria. Introducing a tool is not trivial; success depends on the tool addressing the improvement needed and on a successful introduction. The improver also uses tools that are not test tools, such as statistics and process-modelling tools, to collect, analyse and report data.

### ATP-2.5.5 Understand how improvements may be approached in other ways (K2) {#ATP-2.5.5}
Syllabus objective [KB#1319].

Other entry points: retrospectives and lessons-learned reviews (test closure is a natural place); project retrospectives at the end of each sprint in Scrum; a review after each exploratory session; phase-end reviews in sequential life cycles; standards and regulation (FDA rules, the Sarbanes-Oxley Act) used for compliance, benchmarking, ideas, interoperability or as a change framework; and resources, namely the test environment (booking, configuration, capacity, retirement) and test data (backup, security), often owned by other teams, so the improver must engage them or escalate.

**Chapter 3: Model-based Improvement (570 minutes) [KB#661]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Staged / continuous representation | Staged moves the whole organization through maturity levels one at a time and gives one rating; continuous lets single areas improve at different rates. |
| Process model / content model | A process model prescribes the order of improvement (TPI Next, TMMi); a content model describes good practice and a way to assess it, in the order the business needs (STEP, CTP). |
| TPI Next / TMMi | Continuous with key areas and checkpoints, tied to TMap practices; staged with five maturity levels, test-method independent and based on CMMI. |
| CMMI, ISO/IEC 15504 / TPI Next, TMMi | The first two cover testing in general terms; the second pair were built for testing [KB#1325]. |

### ATP-3.1.1 Understand the attributes of a test process improvement model (K2) {#ATP-3.1.1}
Syllabus objective [KB#1320].

Attributes by which models are characterised: easy to use; publicly available; consultant support; not a marketing vehicle of a company; accepted by professional bodies; provision for improvement; many small evolutionary steps; a sound, published basis; detail on how to assess and improve; quantifiable improvements; tailorable; how far the model prescribes activities and their order; staged or continuous; level of testing detail; richness of solutions; formal accreditation of assessors; certification of organizations. Use the list when you must justify a model choice.

### ATP-3.1.2 Compare the continuous and staged approaches (K2) {#ATP-3.1.2}
Syllabus objective [KB#1321].

Staged: simple to explain and quote in a contract ("supplier must reach a given level"), a systematic one-step-at-a-time path, but little flexibility: an organization can be strong in many areas and still miss the level, which invites an "all or nothing" or "once and done" attitude. Continuous: choose a trouble spot or the areas closest to the business goals, improve areas at different rates, and avoid the all-or-nothing trap; the price is no single rating. Choose staged when an outside party wants one rating, continuous when one problem dominates.

### ATP-3.1.3 Summarize the assumptions made in using models (K2) {#ATP-3.1.3}
Syllabus objective [KB#1322].

Models describe what their authors call best practice, which is better read as good practice shown to help; the improver judges what best means here. A model assumes a standard project or organization, yet every project differs, so a model is never a purely mechanical checklist. It needs interpretation for life cycle, technology, architecture, risk level and test approach. Typical problems: the author lacked knowledge, the model oversimplifies cause and effect, it is applied in the wrong context, it becomes the goal instead of the instrument, users believe following it equals understanding, or they lack skill with it.

### ATP-3.1.4 Compare the advantages and disadvantages of a model-based approach (K2) {#ATP-3.1.4}
Syllabus objective [KB#1323].

Our reading of the syllabus: advantages are an external reference of good practice, a defined starting point and path, benchmarking between projects and a maturity rating others recognise; disadvantages are the assumptions above, the risk that the next practice in the model is not the root cause, and the cost of assessment. The approach-selection chapter lists when model-based approaches fit best.

### ATP-3.2.1 Understand the aspects of the CMMI model with testing-specific relevance (K2) {#ATP-3.2.1}
Syllabus objective [KB#1324].

CMMI has a staged representation with five maturity levels and a continuous one that lets the organization focus on its own primary needs; the staged form has the largest uptake and keeps commonality with CMM. Testing appears explicitly in Validation and Verification (static and dynamic), and in Technical Solution and Product Integration. Supporting areas: Project Planning, Project Monitoring and Control, Risk Management, Configuration Management, Measurement and Analysis, Causal Analysis and Resolution.

### ATP-3.2.2 Compare CMMI and ISO/IEC 15504-5 with models developed for test process improvement (K2) {#ATP-3.2.2}
Syllabus objective [KB#1325].

ISO/IEC 15504-5 defines process categories (engineering, management, organization, customer-supplier, support); verification and validation sit in the support category, and capability is rated per process with a continuous approach [KB#1325]. Both it and CMMI deal with testing only in general terms, which is why test-specific models (TPI Next, TMMi, STEP, CTP) exist and give more detail on the test process.

### ATP-3.3.1 Summarize the background and structure of the TPI Next model (K2) {#ATP-3.3.1}
Syllabus objective [KB#1326].

TPI Next (the successor of TPI) is a process model with sixteen key areas, each a specific aspect of testing. Each key area has maturity levels defined by checkpoints; clusters of checkpoints across key areas form small improvement steps and prevent one-sided improvement (high metrics maturity before defect management is in place). It uses a continuous representation that still prescribes an order inside key areas. A maturity matrix summarises findings; whole-process levels are initial, controlled, efficient and optimizing. It is independent of any software process improvement model, though mappings to CMMI and to the ISO process-assessment standard exist.

### ATP-3.3.2 Summarize the key areas of the TPI Next model (K2) {#ATP-3.3.2}
Syllabus objective [KB#1327].

The syllabus names examples of the sixteen key areas: test strategy, metrics, test tools and test environment, plus defect management and reporting. It does not list all sixteen in the text read for this page, so the full list is **not confirmed** here; read it in the TPI Next book before you rely on it. What you must be able to say is how a key area is analysed: by maturity levels with checkpoints, summarised in the matrix.

### ATP-3.3.3 Summarize the background and structure of the TMMi model (K2) {#ATP-3.3.3}
Syllabus objective [KB#1328].

TMMi is staged and passes an organization from an ad-hoc status through five maturity levels: Initial, Managed, Defined, Management and Measurement, Optimization. Each level has process areas to focus on, and achieving a level lays the foundation for the next. Its structure is largely based on CMMI, which many organizations already know; it separates required practices (goals) from recommended ones (specific practices, typical work products). It is independent of any test method.

### ATP-3.3.4 Summarize the TMMi level 2 process areas and goals (K2) {#ATP-3.3.4}
Syllabus objective [KB#1329].

Level 2, Managed, has five process areas: Test Policy and Strategy; Test Planning; Test Monitoring and Control; Test Design and Execution; Test Environment. The syllabus text read for this page lists these areas and not their goals, so the goal wording is **not confirmed** here.

### ATP-3.3.5 Summarize the TMMi level 3 process areas and goals (K2) {#ATP-3.3.5}
Syllabus objective [KB#1330].

The syllabus text read for this page does not list the level 3 areas, so they are **not confirmed** against it. From the TMMi Foundation's public model (not verified here) they are Test Organization, Test Training Program, Test Lifecycle and Integration, Non-functional Testing and Peer Reviews. Check the Foundation text before an exam that asks for them.

### ATP-3.3.6 Summarize the relationship between TMMi and CMMI (K2) {#ATP-3.3.6}
Syllabus objective [KB#1331].

The TMMi structure is largely based on CMMI and is highly correlated to it, so people who know CMMI recognise the layout of maturity levels, process areas, goals and practices; the relationship between CMMI and testing is made more explicit in TMMi. TMMi is test-method independent and has a detailed focus on a limited number of process areas per level, while TPI Next uses TMap practices as its terms of reference.

### ATP-3.3.7 Recommend TPI Next or TMMi in a given scenario (K5) {#ATP-3.3.7}
Syllabus objective [KB#1332].

Recommending means criteria, a decision, the reasoning and what you would not do. Criteria that separate the two models: does an outside party require a staged rating; is there a need to improve single trouble spots; is a CMMI-based structure helpful; is TMap already the test method; how much management commitment is available.

*Worked example.* Illustrative scenario: a payments company's biggest customer demands "TMMi level 3" from all suppliers by next year; the team has strong automation but no written strategy.
- Criteria: external staged rating required; no test strategy; CMMI-literate management.
- Decision: TMMi, staged, starting at level 2 (Test Policy and Strategy fixes the missing strategy), then level 3.
- Reasoning: the customer's wording is a staged rating requirement; TPI Next would still serve as a diagnostic but does not give the label.
- Not recommended: using automation maturity as a shortcut; it will not count until the level 2 areas are in place.

*Try it.* A 25-person team wants to fix its worst problems (defect management and environment booking) and has used TMap for years; nobody asks for a rating. Name your criteria, make the recommendation and state one thing you would not do.

*Now alone.* A bank's audit department wants "evidence of test maturity" in one number for the board, while the teams are agile and mostly happy with their testing. Recommend a model, state criteria and the trigger that would change your mind.

### ATP-3.3.8 Carry out an informal assessment using the TPI Next model (K3) {#ATP-3.3.8}
Syllabus objective [KB#1333].

An informal TPI Next assessment takes chosen key areas, asks the checkpoint questions of each maturity level, records which are met with the evidence seen, and plots the result in the maturity matrix. Remember the cluster rule: clusters reduce the risk of "one-sided" improvement, so it is not recommended to achieve a high maturity level in one key area (for example metrics) before certain levels are achieved in the related key areas (for example defect management and reporting).

*Worked example.* Illustrative data for three key areas.
- Test strategy: checkpoint "a written strategy exists"; evidence: a strategy document, no link to product risks; result: first level met, second level not met.
- Defect management: checkpoint "defects are classified by severity"; evidence: severity field exists, no cause field; result: first level met.
- Test environment: checkpoint "environment booked through a defined process"; evidence: shared wiki, no booking; result: not met.
- Matrix: strategy controlled-in-part, defect management controlled-in-part, environment initial. Cluster note: do not start metrics improvement before the defect management checkpoints are met.

*Try it.* Key area "Reporting". Checkpoint: "test status is reported to the project at agreed intervals". Evidence: a weekly e-mail with pass and fail counts, no risk statement, no distribution list. Finish: result per checkpoint (met, partly, not met), what evidence you would ask for next, and where the area sits in the matrix.

*Now alone.* Key areas "Metrics" and "Defect management". Evidence: defects are logged in a tracker with severity and priority; no root-cause field; the team computes a detection percentage once a year by hand. Produce the checkpoint table, the matrix entry for each area and one cluster-based warning.

### ATP-3.3.9 Carry out an informal assessment using the TMMi model (K3) {#ATP-3.3.9}
Syllabus objective [KB#1334].

For TMMi you check whether the goals of each process area of a level are achieved, level by level; a level is reached only when all its process areas are satisfied, and the levels below it too (the staged rule).

*Worked example.* Illustrative data, level 2 areas.
- Test Policy and Strategy: policy exists, strategy missing; goal not achieved.
- Test Planning: plans per project with estimates; goal achieved.
- Test Monitoring and Control: weekly status, no corrective-action tracking; goal partly achieved.
- Test Design and Execution: techniques used inconsistently; goal partly achieved.
- Test Environment: shared, no booking; goal not achieved.
- Verdict: level 2 not reached (one of five goals achieved); the first improvement targets are policy and strategy and environment.

*Try it.* Evidence for a team: the policy and the strategy are written and reviewed; plans exist for every project; monitoring is weekly with tracked actions; test design uses two named techniques; one shared environment with a booking calendar. Finish: goal per process area and the verdict for level 2.

*Now alone.* Evidence: policy written; strategy outdated; planning done for large projects only; monitoring by the test lead's memory; design and execution good; environment booked but unstable. Give goal per area, the verdict, and the order in which you would improve.

### ATP-3.3.10 Assess a test organization using either the TPI Next or TMMi model (K5) {#ATP-3.3.10}
Syllabus objective [KB#1335].

Assessing at this level is evaluating: you choose the model, plan the interviews and document review, collect evidence per area, judge it against the model's levels, and justify the rating with the evidence and the context (life cycle, technology, risk level), because a model is never a purely mechanical checklist.

*Worked example.* Illustrative: assess a 60-person product organization with TPI Next.
- Plan: key areas strategy, metrics, defect management, environment, tools; documents first, then six interviews (testers, test manager, developer, project manager, business owner, environment manager).
- Evidence: strategy document without risk link; no metrics beyond pass counts; defects classified by severity only; shared environment without booking; one tool for test management.
- Judgement: strategy partly met, metrics not met, defect management partly met, environment not met, tools met at the lowest level; context note: the agile teams use exploratory sessions the model barely mentions, so rate the outcome, not the template.
- Output: a matrix, five findings with evidence, and the three clusters to improve first.

*Try it.* Same organization, TMMi instead. List the five process areas you check first, the document you ask for per area, and one interview question per area.

*Now alone.* A regulated medical-software team (scripted tests, annual audit) asks for an assessment. Choose TPI Next or TMMi with two criteria, and write the assessment scope, the interview list and the way you will state limits of the rating.

### ATP-3.4.1 Summarize the background and structure of the STEP content-based model (K2) {#ATP-3.4.1}
Syllabus objective [KB#1336].

STEP, the Systematic Test and Evaluation Process, does not require improvements in a specific order, and its assessment model can be blended with TPI Next. Its idea is that testing is a lifecycle activity that begins while the requirements are formulated and continues until the system is retired. The syllabus defers the details (basic premises, examples of quantitative metrics, examples of qualitative factors) to the Advanced Level syllabus.

### ATP-3.4.2 Summarize the activities, work products and roles of the STEP model (K2) {#ATP-3.4.2}
Syllabus objective [KB#1337].

The syllabus text read for this page does not list the STEP activities, work products or roles; it points to the Advanced Level syllabus. Their list is therefore **not confirmed** here. What you can state from this syllabus: STEP is lifecycle-wide, it is content-based, and it can be combined with metrics or with an assessment model.

### ATP-3.4.3 Summarize the CTP content-based model (K2) {#ATP-3.4.3}
Syllabus objective [KB#1338].

The Critical Testing Process assessment model rests on one premise: certain testing processes are critical, and if they are performed well they support successful test teams. An assessment shows which critical processes are strong and which are weak and gives prioritised recommendations based on organizational needs. The model offers a generic improvement plan for each critical process, and the assessment team is expected to tailor those plans heavily.

### ATP-3.4.4 Summarize the critical test processes within CTP (K2) {#ATP-3.4.4}
Syllabus objective [KB#1339].

CTP names twelve critical testing processes. The syllabus text read for this page does not name them, so the list is **not confirmed** here; take it from the CTP source before you rely on it. What the syllabus does say is how they are used: each is assessed as strong or weak, and the generic plan for each weak one is tailored.

### ATP-3.4.5 Summarize the role of metrics within CTP (K2) {#ATP-3.4.5}
Syllabus objective [KB#1340].

A number of quantitative and qualitative metrics are commonly examined during a CTP assessment. They help to judge which critical processes are strong or weak, and they feed the prioritised recommendations. The syllabus does not name the metrics in the text read here.

### ATP-3.4.6 Compare the use of metrics in a content-based and an analytic approach (K2) {#ATP-3.4.6}
Syllabus objective [KB#1341].

In a content-based approach such as CTP, metrics are examined inside an assessment of a fixed set of critical processes, to rate them. In an analytic approach the metrics come first: they define the problem and the objectives, and they measure whether the improvement worked. The two combine well: analytical approaches may be used with a content-based approach to verify results, as with CTP, and models such as TMMi treat analysis as a separate area.

**Chapter 4: Analytical-based Improvement (555 minutes) [KB#661]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Causal analysis by fishbone / in an inspection / by anomaly classification | The fishbone is a work-group brainstorm on one effect; the inspection variant is a facilitated meeting on selected defects; classification is a standard scheme recorded for every defect. |
| Defect detection percentage / post-release defect rate | The first is defects found by testing divided by all known defects; the second is customer-found defects per thousand lines of code in a period after release. |
| Goal / question / metric | The goal is conceptual, a question is operational, a metric is quantitative; goals give rise to questions and questions to metrics. |
| Metric / indicator, effectiveness / efficiency | Effectiveness asks whether the important defects are found; efficiency asks at what cost and how early. |
| Cost of quality ratio / relative test effort | The first divides static testing effort by dynamic testing effort; the second divides test effort by total pre-release project effort. |

### ATP-4.2.1 Understand causal analysis using cause/effect diagrams (K2) {#ATP-4.2.1}
Syllabus objective [KB#1342].

Cause-effect (Ishikawa fishbone) diagrams identify and discuss root causes under headings. Steps: write the effect on the right; draw the ribs and label them, the diagram being owned by the work group, not by management; remind the group of the brainstorming rules (no criticism, freewheeling, quantity, record everything, no evaluation yet); brainstorm causes onto the ribs and use checklists to find underlying causes; let the ideas incubate; analyse for clusters and apply the Pareto idea (most of the gain from a fifth of the effort) to choose clusters to solve. The diagram can also be used backwards, from effects to causes.

### ATP-4.2.2 Understand causal analysis during an inspection process (K2) {#ATP-4.2.2}
Syllabus objective [KB#1343].

The causal analysis meeting is a facilitated discussion of about two hours with a fixed format: a defect analysis part (ninety minutes) on specific defects and their causes, and a generic analysis part (thirty minutes) on trends, commonalities and what recently went well or wrong. The inspection leader or a project retrospective selects the defects. Each defect is recorded with its own description (not the symptom), a cause category (communication, oversight, education, transcription error, process), a cause description, the process step where it was created (not always where it was found) and specific, achievable actions to remove the cause.

### ATP-4.2.3 Understand the use of standard anomaly classification for causal analysis (K2) {#ATP-4.2.3}
Syllabus objective [KB#1344].

A standard such as the IEEE anomaly-classification standard gives a common classification, showing when faults were introduced, when they were detected, the cost of rectifying them, the cost of failures and the difference between raised and found stage (defect leakage). A common scheme lets you analyse statistics across the organization, but only if training, tools and support teach everyone when to use the classes and how to read them. Defects from all life-cycle phases, including maintenance and operation, are recorded.

### ATP-4.2.4 Compare the causal analysis methods (K2) {#ATP-4.2.4}
Syllabus objective [KB#1345].

Fishbone: cheap, group-based, good for one named problem, depends on the quality of the brainstorm. Inspection-based: time-boxed, uses selected defects and defect categories, good when inspections already run. Anomaly classification: data from every defect and every phase, good for trends and cost, needs discipline in recording. Checklists of common causes can feed any of them. The syllabus warns that without causal analysis, improvements may miss the root cause and the same problems recur.

### ATP-4.2.5 Apply a causal analysis method to a given problem description (K3) {#ATP-4.2.5}
Syllabus objective [KB#1346].

Pick the method that fits the description, then follow its steps exactly: for a fishbone, effect on the right, labelled ribs, brainstormed causes, checklist-driven deeper causes, then cluster and Pareto.

*Worked example.* Illustrative: effect "regression cycle takes 9 days against a 3-day target".
- Ribs and causes: People (only two people know the legacy module); Process (full regression for every hotfix); Environment (one shared environment, bookings clash); Tools and data (test data rebuilt by hand, about one day); Requirements (no impact analysis, scope unclear).
- Days lost: data rebuild 1.0, environment waits 2.0, full-suite runs 2.5, rework from unclear scope 0.5; total 6.0 days over target.
- Pareto: environment waits and full-suite runs are 4.5 of the 6 days, so they are the clusters to solve first.

*Try it.* Effect: "release notes are wrong in one release in three". Ribs so far: People (two authors), Process (notes written after code freeze). Finish: add at least one cause under Tools, Requirements and Environment, and say which cluster you would test first and why.

*Now alone.* Effect: "our nightly build fails twice a week". Draw the fishbone with at least four ribs, give two causes per rib, then use these tallies of lost build-hours per week (flaky test 6, disk full 3, dependency download 4, merge conflict 1) to apply the Pareto step.

### ATP-4.2.6 Recommend and select improvement actions based on a causal analysis (K5) {#ATP-4.2.6}
Syllabus objective [KB#1347].

Recommending is more than copying causes into actions: each action targets a cluster, is specific and achievable, has an owner and a measure, and you say what you would defer or reject and why. Actions that target a symptom (buy a tool) lose to actions that remove a cause.

*Worked example.* Continuing the nine-day regression fishbone.
- Action 1 (environment waits, 2.0 days): introduce environment booking and a daily smoke check; measure: waiting days per cycle; owner: environment manager.
- Action 2 (full-suite runs, 2.5 days): select regression tests by change impact; measure: suite hours per hotfix; owner: test lead.
- Deferred: cross-training on the legacy module (real cause, small effect on the target this quarter).
- Rejected: a new automation tool; the analysis pointed at process and environment, not at tooling.

*Try it.* Causes found for "release notes wrong": notes are written after code freeze (largest), authors see no change list, two authors are never reviewed. Finish: choose actions for the two largest clusters, give measure and owner for each, and name one action you reject with a reason.

*Now alone.* The build-failure analysis above (flaky test, dependency download, disk full, merge conflict). Recommend the actions you would take in the first month, rank them, and state what you defer.

### ATP-4.2.7 Select defects for causal analysis using a structured approach (K4) {#ATP-4.2.7}
Syllabus objective [KB#1348].

Selection can combine four approaches: Pareto analysis (about a fifth of the defects can stand for all), statistical outliers (for example beyond three sigma on a metric), project retrospectives, and defect severity categories. Analysing means decomposing the pool, ranking and justifying the choice with evidence.

*Worked example.* Illustrative: 200 defects from the last release; 40 are severity 1 or 2.
- Pareto: the top 40 by severity are a fifth of the pool and carry 70% of the user impact.
- Outlier: the "payments" module has 31 defects against a mean of 8 and a standard deviation of 5; 31 is 4.6 sigma above the mean, so all of its defects join the sample.
- Retrospective: the team names three defects that cost the most rework; two are already in the sample, the third is added.
- Sample: 40 plus the payments defects plus one added defect, without double counting.

*Try it.* A pool of 150 defects; 30 are severity 1 or 2; the "reports" module has 20 defects against a mean of 6 with a standard deviation of 4. Finish: apply the Pareto, outlier (sigma distance) and severity rules and state the size of the sample before double counting.

*Now alone.* A pool of 80 defects; 16 are severity 1 or 2; the mean per module is 10 with a standard deviation of 3 and one module has 21. The retrospective names two defects, one of them already in the severity group. Decide the sample and justify each addition.

### ATP-4.3.1 Describe the Goal-Question-Metric (GQM) approach (K2) {#ATP-4.3.1}
Syllabus objective [KB#1349].

GQM sets specific goals, derives questions whose answers show whether a goal is met, and derives metrics that answer the questions. It gives a measuring mechanism for feedback and evaluation, applies to products, processes and resources, and is interpreted against the organizational context: a metric that suits one organization may not suit another. The three levels are conceptual (goals), operational (questions) and quantitative (metrics, objective or subjective). Goals may give rise to several questions, questions to several metrics.

### ATP-4.3.2 Apply GQM to derive metrics from a testing improvement goal (K3) {#ATP-4.3.2}
Syllabus objective [KB#1350].

Start from one goal, write the questions that would tell you if you reached it, and only then name the metrics; a metric without a question is noise.

*Worked example.* Illustrative.
- Goal: reduce defects that escape to production from the payment module within two releases.
- Q1: how many defects escape today and from which stage? M1 defects found by customers in three months after release; M2 leakage by stage introduced and found.
- Q2: how effective is our testing at finding important defects? M3 defect detection percentage.
- Q3: are we testing the right things? M4 requirements covered and passed; M5 share of escaped defects in areas rated high risk.
- Q4: how do testers and support staff feel about quality? M6 a 1 to 5 rating (the syllabus accepts feelings as a valid measure).

*Try it.* Goal: "shorten the time from a fix to a verified fix". Q1 given: how long does a fix wait for retest? Finish: write two more questions and one metric for each question, and mark each metric objective or subjective.

*Now alone.* Goal: "make release notes trustworthy". Derive at least three questions and four metrics, and say which question would you drop if you could measure only two metrics.

### ATP-4.3.3 Define metrics for a testing improvement goal (K3) {#ATP-4.3.3}
Syllabus objective [KB#1351].

A defined metric has a name, a formula, the data source, the period and a rule for splitting by severity and priority. Agree the definitions before collecting.

*Worked example.* Goal: predictable test execution.
- Metric: test execution lead-time slippage = (actual lead time minus estimated lead time) / estimated lead time.
- Data: milestone dates from the release plan; period: each release; split: by test phase.
- Example: estimated 20 days, actual 26 days, so slippage is +30%.
- Companion: effort slip, the same ratio for effort; example 500 hours estimated, 575 hours actual, so +15%.

*Try it.* Goal: "find important defects earlier". Metric to define: early defect detection. Formula given: defects found in unit and integration testing divided by defects found in all dynamic testing. Finish: data source, period and an example with 60 early defects of 150 in total.

*Now alone.* Goal: "lower the cost of failure". Define two metrics (name, formula, source, period, severity split), with a worked example of each using numbers you choose.

### ATP-4.3.4 Understand the steps and challenges of the data collection phase (K2) {#ATP-4.3.4}
Syllabus objective [KB#1352].

The syllabus text read for this page names the phases of GQM but gives no step list for data collection, so a step list is **not confirmed** here. Our practical reading, to be checked against your course material: agree definitions first, collect consistently from one source, record the date range, split defect data by severity and priority, and protect data privacy. Typical challenges: different teams define "defect" and "escape" differently, and some data (such as residual defects) exists only after a delay.

### ATP-4.3.5 Understand the steps and challenges of the interpretation phase (K2) {#ATP-4.3.5}
Syllabus objective [KB#1353].

The syllabus says measurement is interpreted on the basis of characterisation and understanding of the organizational context, environment and goals. In practice that means compare against the goal and the question, not against another company's number, and keep the context of the data with the figure. A full step list is **not confirmed** in the text read here.

### ATP-4.4.1 Provide examples of the categories of metrics and how they can be used (K2) {#ATP-4.4.1}
Syllabus objective [KB#1354].

Categories and examples. Effectiveness: defect detection percentage, post-release defect rate. Efficiency and cost: organizational cost of quality, cost of quality ratio, early defect detection, relative test effort, test efficiency, automation level, test productivity. Lead time: test execution lead time. Predictability: lead-time slippage, effort slip, test case slip. Product quality: attributes such as reliability (mean time between failures, mean time to repair), requirements coverage and code coverage. Maturity: the level reached in a model. Always split defect-related figures by severity and priority.

| Category | Metric | Definition |
|---|---|---|
| Effectiveness | Defect detection percentage | defects found by testing divided by all known defects |
| Effectiveness | Post-release defect rate | customer-found defects per thousand lines of code in a period after release |
| Efficiency | Cost of quality ratio | static testing effort divided by dynamic testing effort |
| Efficiency | Automation level | automated executed divided by all executed |
| Predictability | Lead-time slippage | (actual minus estimated) divided by estimated |
| Product quality | Requirements coverage | requirements tested (and passed) divided by requirements defined |

*Worked example.* Invented data for the table above.
- Detection percentage: 180 found in test, 20 found by users, so 180 / 200 = 90%.
- Post-release defect rate: 12 defects in 60 thousand lines, so 0.2 per thousand lines.
- Cost of quality ratio: 40 hours of static against 360 hours of dynamic testing, so 0.11.
- Automation level: 420 of 700 executed tests, so 60%.
- Lead-time slippage: 20 days estimated, 26 actual, so +30%.
- Requirements coverage: 92 tested and 85 passed, of 100 defined.

Detection percentage can be computed only after a period (for example three or six months) in which residual defects show up.

### ATP-4.4.2 Recommend metrics and indicators for tracking improvement trends (K5) {#ATP-4.4.2}
Syllabus objective [KB#1355].

Recommending metrics means matching them to the goal and the view of quality, limiting the set, saying how often to read them and what would change your recommendation.

*Worked example.* Illustrative goal: fewer production escapes with predictable execution.
- Recommend: detection percentage per release (effectiveness, manufacturing view), lead-time slippage per phase (predictability), cost of quality ratio (efficiency, value view).
- Trend rules: read each at release end; an improvement trend is two releases in the right direction; detection percentage needs a three-month wait.
- Not recommended: raw test-case counts (no link to the goal) and a maturity level as an indicator of this goal.
- Caveat: none of these measures the user's view of quality, so add a satisfaction question.

*Try it.* Goal: "shorten time to market without lowering quality". Pick three metrics from the categories above, one per category, state the view of quality each serves, and name one metric you reject.

*Now alone.* Goal: "convince the board that review effort pays". Recommend two indicators and the trend you expect for each over four releases; state the data needed and when it becomes available.

**Chapter 5: Selecting the Approach for Test Process Improvement (105 minutes) [KB#662]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Process model / content model / analytic approach | Process models fit when a process exists and a rating or path is wanted; content models fit when a process must be established and the order follows business need; analytic approaches fit a specific, measurable problem. |
| Guideline / rule | The lists in the syllabus support the decision; they are not mandatory requirements or unbreakable rules. |

### ATP-5.1.1 Summarize reasons for best applying a test process improvement approach (K2) {#ATP-5.1.1}
Syllabus objective [KB#1356].

Process models (TMMi, TPI Next) are best applied when a test process already exists, comparison or benchmarking between similar projects is needed, compatibility with software process improvement models is required, policy is to reach a specific maturity level, a defined start and path are wanted, a measure of maturity is needed (for example for marketing), or models are respected in the organization. Content models (CTP, STEP) fit when a process must be established, costs and risks of the present process must be assessed, improvements should follow business need, tailoring is required, or rapid discontinuous change is wanted. Analytic approaches fit when specific problems are targeted, measures exist or can be taken, evidence or agreement about the reasons for change is needed, the root cause lies outside the test owner's control, a small pilot is budgeted, local evidence is trusted over external models, or many stakeholders join the analysis. Mixed approaches are allowed: causal analysis inside a TMMi programme, metrics inside a STEP programme.

### ATP-5.1.2 Recommend an improvement approach in a specific scenario and for a given scope (K5) {#ATP-5.1.2}
Syllabus objective [KB#1357].

The choice also depends on the critical success factors of the improvement programme. State the scenario facts, match them to the lists, decide, and name the trigger that would change the decision.

*Worked example.* Illustrative: a 40-person team, no formal test process, management wants fewer production defects within six months, no external maturity requirement.
- Recommendation: an analytic approach (GQM with causal analysis on the last twelve months of escaped defects) plus content-model ideas for the missing process pieces.
- Reasons: specific problem, metrics available, short horizon, no rating needed.
- Rejected: TMMi now; the label is not needed, the staged path is long and the benefit would arrive after the deadline.
- Trigger to revisit: a customer demanding a maturity level.

*Try it.* A supplier to a defence customer must show "level 3" in a year; a test process exists but is undocumented. Name the facts that matter, choose between the three families, and state the trigger.

*Now alone.* A start-up of fifteen people has frequent regressions, no process, wants "just enough process", and a sponsor who wants proof of the problem before funding. Recommend an approach and a scope (project or organization) with reasons and the rejected alternatives.

**Chapter 6: Process for Improvement, the Initiating and Diagnosing phases (900 minutes for the whole chapter, shared with Part 2) [KB#662] [KB#670]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Vision / specific objective / alignment | The vision states the benefit the sponsor wants; specific objectives are qualitative, quantitative or maturity levels; alignment ties them to business goals through dashboards or scorecards. |
| Project-centric / organization-centric scope | The first is quick but may miss organizational problems; the second lasts longer and costs more. |
| Assessment plan / assessment report | The plan schedules preparation, interviews and feedback; the report holds the management summary, scope, results and recommendations. |
| Pre-conceived solution / solution analysis | The first skips analysis ("let's automate everything"); the second weighs costs and risks of acting and of not acting. |
| Recommendation / improvement requirement | A requirement says what must exist (tool support for defect tracking); the recommendation or solution says how (a named tool and training). |

### ATP-6.2.1 Summarize the activities of the Initiating phase of IDEAL (K2) {#ATP-6.2.1}
Syllabus objective [KB#1360].

Initiating is called perhaps the most important step, because a poorly initialised programme can spoil the chance of future ones. IDEAL activities: identify the stimulus, set the context and establish sponsorship, build the improvement infrastructure. In practice: establish the actual need (stimuli from management or customer, users, developers, testers, maintenance), define objectives against quality, cost, time and business value, set the scope, select a strategy, and take people and culture into account (level of knowledge, organizational culture, people culture, level of acceptance).

### ATP-6.2.2 Analyze business goals to derive appropriate testing goals (K4) {#ATP-6.2.2}
Syllabus objective [KB#1361].

Analyse means decompose the business goal and trace each part to a testing goal. Corporate dashboards and balanced scorecards list targets in groups: financial (aligned with the value view), product quality (product, manufacturing and user views), customer (user view), internal (manufacturing view), innovation and improvement (value view), people, and social or political targets (touching the transcendent view). Each testing goal must be measurable and name the business target it serves.

*Worked example.* Illustrative scorecard targets and the testing goals derived.
- Financial: "cut cost of failure" gives testing goal "fewer severity-1 escapes, measured by detection percentage" (value view).
- Customer: "raise satisfaction" gives "reduce customer-found defects per release" (user view).
- Internal: "predictable releases" gives "lead-time slippage within 10%" (manufacturing view).
- People: "lower attrition in the test team" gives "no unplanned overtime in release weeks"; a check: it is a people target, not a quality target, so confirm that sponsors want it in this programme.

*Try it.* Scorecard targets: faster time to market (innovation), fewer complaints (customer), lower testing cost (financial). Finish: one measurable testing goal per target and the view of quality it serves; flag the pair that may conflict.

*Now alone.* Business goal: "win a safety-critical contract". Derive three testing goals from at least two scorecard groups, with measure and view of quality, and say which goal has no direct metric in the syllabus.

### ATP-6.2.3 Create an improvement strategy, including the scope, for a given scenario (K6) {#ATP-6.2.3}
Syllabus objective [KB#1362].

A strategy has an approach (chapter on selecting approaches), objectives, scope and a risk view. Scope has four parts: general process scope (other processes involved), test process scope (which parts of testing), test levels, and project scope (project or organization). Beware sub-optimization: a metrics programme nobody reports from is wasted effort.

*Worked example.* Illustrative: Northwind Pay, two severity-one escapes in two releases.
- Objective: no severity-1 escapes for two releases, and lead-time slippage within +10%.
- Approach: analytic (data exists, specific problem), no maturity label required.
- Scope: general process, change and release management only as dependencies; test process, regression and system test; levels, system and regression; project scope, the payments squad first, organization later.
- Risks: environment owners outside the test team; sponsor time.
- Review point: after two releases.

*Try it.* A company with six squads has a slow acceptance phase. The head of delivery wants "everything fixed this year". Begin the strategy: write the objective with a measure, then limit the scope and say what you exclude and why.

*Now alone.* A regulated medical-device team must prove "process control" to an auditor in nine months and has weak defect classification. Create the strategy: approach, objectives with measures, the four scope decisions, risks and the first review point.

### ATP-6.3.1 Summarize the activities of the Diagnosing phase of IDEAL (K2) {#ATP-6.3.1}
Syllabus objective [KB#1363].

IDEAL activities: appraise and characterise current practice, then develop recommendations and document the phase results. The end result is typically a test assessment report. Considerations: plan the assessment, prepare, perform interviews, give feedback, analyse the results, perform solution analysis, recommend improvement actions. In an analytical approach the causal analysis and metrics techniques apply; with a model, an assessment is planned and run.

### ATP-6.3.2 Plan and perform assessment interviews with awareness of style and interpersonal skills (K6) {#ATP-6.3.2}
Syllabus objective [KB#1364].

Planning: the assessment plan lists preparation (preliminary analysis, interview checklists, testware gathered), the roles to interview (tester, test manager, developer, project manager, business owner, business analyst, specialists such as environment, defect, release and automation), the areas per interview, the date and form of initial feedback, and what the interviewee is told about next steps. Cover important subjects in more than one interview to cross-check. Study documents first. The room should be comfortable, free from disturbance and private. Interviews are mostly one-to-one, confidentiality is discussed first and nobody is interviewed in front of their superior. Interview process: open, ask, listen, summarise, check, close; ask open-ended questions; never read a questionnaire word for word. Interpersonal awareness: transactional analysis (effective inner people: natural child, adult, nurturing parent; ineffective: critical parent, rebellious child, compliant child) and codependent signals such as "I do my best" or "never mind".

*Worked example.* Illustrative: interviewing a tester about the shortened schedule.
- Open: "I am here to understand how testing really works; nothing you say is attributed to you."
- Ask (open): "Walk me through the last release's regression."
- Listen and summarise: "So the environment was not ready until the second day, and you cut the exploratory sessions."
- Signal: "I just do my best" after the schedule cut is a codependent indicator; check it: "What would you drop if you could?" instead of accepting it.
- Cross-check: ask the test manager the same subject in a separate interview.
- Close: next steps, feedback date, confidentiality repeated.

*Try it.* You must interview a developer who sits next to their manager's office and answers "all fine, never mind" to every question. Finish: where and how you hold the interview, your first two open questions, and what you do with "never mind".

*Now alone.* Plan the assessment of a team of twelve (roles to interview and why, areas per interview, the cross-checks, the feedback date) and script the opening and closing of one interview, naming one interpersonal pitfall you will watch for.

### ATP-6.3.3 Create and present a summary of the conclusions and findings of an assessment (K6) {#ATP-6.3.3}
Syllabus objective [KB#1365].

The assessment report must relate results to the stated improvement objectives and be delivered soon after the assessment, possibly first as a preliminary version. Minimum content: a management summary referring to the vision statement, a statement of scope and objectives, the results of the analysis (positive aspects, aspects that need improving, open issues) and a list of recommendations. Presenting: be selective with a few key ideas, be specific about your context, be realistic about timescales, speak the managers' language (value view), anticipate questions, and use diagrams and evidence from metrics properly. Initial feedback after the interviews confirms findings and avoids blame. When interview notes show codependent signals (for example "I just do my best" after a scope cut), the summary reports them as a pattern in how the organisation runs testing, never as a finding about a person.

*Worked example.* Illustrative management summary for Northwind Pay.
- Vision and scope recalled in one sentence each.
- Positive: unit-test discipline is strong; defects are classified by severity.
- Needs improving: environment availability and change-risk targeting (supported by the Pareto from the causal analysis).
- Open issues: no data on cause categories before last year.
- Top recommendations: R-03 and R-05 (see the recommendation table in the practice section); quick win R-03.
- Presentation: three slides, value language, one chart of days lost by cause.

*Try it.* Findings: strong static reviews; weak environment control; no cause field in the tracker; one interviewee afraid of blame. Finish: the management summary in six lines, including how you word the blame-sensitive finding.

*Now alone.* You present to a sponsor who has fifteen minutes and a preference for numbers. Create the summary slide (scope, three findings with evidence, two recommendations, next step) from findings of your own choice, and list the three questions you anticipate.

### ATP-6.3.4 Summarize the approach to solution analysis (K2) {#ATP-6.3.4}
Syllabus objective [KB#1366].

Solutions can be chosen in five ways: pre-conceived ("let's automate everything"; no analysis and may miss the root cause); built into the model used (external evidence, but the next practice may not fit); demanded by a customer or stakeholder (clear focus, may not improve anything); based on a real solution analysis (both positive and negative consequences discussed, costs time and money); or a tailored mix (for example a stakeholder asks for a high TMMi level and a cost-benefit analysis leads to partial adoption of a lower one). Solution analysis includes prioritising problems and root causes, costs and benefits including the risks of not acting, costs and risks of acting, constraints, conflicts between solutions, feedback loops, gap analysis, cost-benefit and return on investment, and "reversed fishbone" brainstorming of solutions against the root-cause diagram.

### ATP-6.3.5 Recommend improvement actions on the basis of assessment results and analysis (K5) {#ATP-6.3.5}
Syllabus objective [KB#1367].

Analysis of results: in analytic mode, systems thinking (reinforcing loops can be vicious or virtuous) and tipping points (a small focused change that breaks a vicious circle); in model mode, compare current maturity with the objectives; use company, industry or project benchmarks where they exist. Every recommendation carries a unique identifier, impact on the objectives (minimal, partial, full, or a percentage), cost and benefit estimate, timescale (short, medium or long term), risks of implementation, and dependencies and assumptions; large ones are broken into small steps with tangible results.

*Worked example.* Illustrative recommendations.
- R-03: introduce environment booking and a daily smoke check; impact full for "regression within 3 days"; cost about 6 person-days, saves about 2 days per cycle; short term (4 weeks); risk medium (teams must adopt the booking rule); depends on nothing.
- R-05: select regression tests from change impact; impact partial; cost about 10 person-days, saves about 2.5 days per cycle; medium term (3 months); risk: needs trusted impact data; depends on R-03.
- R-09: replace the company-wide tool; impact minimal; deferred because cost is high and the analysis did not point to tooling.

*Try it.* Findings: releases wait for a shared environment; test data is rebuilt by hand each cycle (one day). Finish: write two recommendations in the table format (identifier, impact, cost and benefit, timescale, risk, dependencies) and mark the quick win.

*Now alone.* Findings: late changes bypass regression; defects carry no cause field; the sponsor wants a result within a quarter. Recommend four actions in the table format, state the order, the dependencies between them, and one action you would not recommend yet.

## 5. How it is done in practice — step by step

A working assessor follows this sequence. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Write the mandate | the sponsor's request and the business goals | a one-page mandate: vision, three to five measurable objectives, scope (project or organization, which test levels) | the sponsor has approved it in writing |
| 2. Collect baseline numbers | the defect tracker and the project records | a baseline sheet: detection percentage per release, post-release defect rate, lead-time slippage, effort slip and cost of quality ratio, split by severity | every metric has a definition, a date range and a source |
| 3. Choose the approach | the mandate, the baseline and the selection lists | a one-page approach memo: model-based (a process or a content model), analytical or hybrid, why not the other two, and the trigger that would change the choice | the memo names the rejected families and one trigger |
| 4. Plan the assessment | the memo and the scope | an assessment plan: roles to interview, areas per interview, cross-checks, feedback date, interview material | every objective of the mandate maps to at least one interview |
| 5. Read documents, then interview | the plan, the testware, the interviewees | interview notes in a form the interviewee accepts, and a list of document findings | every planned interview is held and each note is dated |
| 6. Analyse and give initial feedback | notes, baseline, benchmarks | findings (positive, to improve, open), confirmed in a short feedback session without blame | each finding has evidence and the interviewees confirmed the facts |
| 7. Analyse solutions | the findings and the root-cause analysis | a solution analysis: costs and risks of acting and of not acting, constraints, conflicts, return on investment | no solution is on the list without a root cause behind it |
| 8. Write the report | the findings and the solution analysis | an assessment report: management summary, scope and objectives, results, recommendations with identifier, impact, cost and benefit, timescale, risk, dependencies | the sponsor can find the answer to "how much and by when" for every recommendation |
| 9. Present | the report and the audience | a short presentation in the sponsor's language (value view), with prepared answers to likely queries | the sponsor has decided to approve, change or reject each recommendation |

Tools that fit: the defect tracker's query and export for the baseline; a spreadsheet for metrics and Pareto charts; a mind-map or whiteboard tool for fishbones; the assessment templates of the chosen model.

## 6. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** "Northwind Pay", a payments product company, ships every month. Two releases in a row had a severity-one defect in production. The head of engineering asks for an assessment of the test process within six weeks.

**Problem.** The team believes "we need more automation". Nobody has numbers. Three of the last four releases overran test execution lead time.

*Worked example.* The story run through the nine steps of section 5 (all data is illustrative):
1. **Mandate.** Objective: no severity-1 escapes for two releases and test execution lead-time slippage within +10%; scope: the payments squad, regression and system test; sponsor: head of engineering. Done when: the sponsor's e-mail approval is filed.
2. **Baseline.** Detection percentage of the last three releases: 82%, 79% and 88%; lead-time slippage averaged +35%; cost of quality ratio 0.08. Done when: the sheet states the date range and definitions.
3. **Approach.** Analytical: the problem is specific, data exists, no maturity label is required. Rejected: model-based (not TMMi, as no rating is needed, and not a content model, as no process is missing) and hybrid (no mature project to reuse). Trigger: a customer asks for a maturity level.
4. **Plan.** Eight one-to-one interviews: testers, test manager, developers, project manager, business owner, environment manager; same subject (scope cuts) in two interviews. Feedback date set.
5. **Interview.** Two interviewees say "I do my best" about test scope that management had cut: recorded as a codependent indicator, not as a finding about the person.
6. **Analyse and feed back.** Fishbone and Pareto on the two escapes and a sample: 60% of escapes in code paths changed late without regression focus; the environment was unavailable for three days in each cycle. Initial feedback confirmed both facts.
7. **Solution analysis.** Pre-conceived solution "automate" rejected: it addresses neither cause. Candidates: environment booking and smoke check; change-impact regression selection; static review of late changes. Cost-benefit and the risk of not acting written for each.
8. **Report.** Recommendations R-03 (booking and smoke check), R-05 (change-impact selection, depends on R-03), R-07 (review of late changes). Automation not recommended in wave one.
9. **Present.** Three slides in value language: days lost by cause, three recommendations, the first review after two releases.

*Worked example.* Measurable outcome (illustrative): after two releases the detection percentage rose to 93% and 94%, slippage fell to +8%, and no severity-1 defect escaped. The cost of quality ratio rose to 0.22 because review effort increased.

**Lesson.** The instinctive solution, "automate", would have been a pre-conceived solution. The data pointed at environment availability and change-risk targeting. The value of the assessment was the ranking, not the discovery that testing "needs improvement".

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Pre-conceived solution ("automate everything") | A stakeholder arrives with the answer | Run the solution analysis; compare costs and risks of acting and of not acting | The first meeting ends with a tool name and no objective |
| Maturity level as the goal | A customer or manager quotes a rating | Tie each objective to a business goal; adopt a level only when someone requires it | Objectives read "reach level X" with no benefit |
| Improvement limited to one area causes sub-optimization | Narrow scope looks cheaper | Check dependencies before fixing the scope (a metrics programme nobody reports from) | Metrics are collected and nobody reads them |
| Measuring without definitions | Teams define "defect" and "escape" differently | Agree definitions and severity splits before collecting | Two people produce different detection percentages for the same release |
| Interviewing in front of the boss | Time pressure, group meetings | One-to-one, confidentiality stated first | Answers sound rehearsed or uniformly positive |
| Treating the model as a checklist | Models look authoritative | Interpret with life cycle, technology, risk level and test approach | The recommendations ignore the project context |
| Report without owners and numbers | Writing recommendations is easier than costing them | Every recommendation carries identifier, impact, cost and benefit, timescale, risk and dependencies | The sponsor asks "how much and by when?" and nobody knows |
| Cherry-picked data | Pressure to prove a point | Use benchmarks, state the date range and definitions, include what already works | The report contains only negative findings |

## 8. Mentor notes for a fresh QA engineer

**Learn first:** compute the detection percentage and the defect leakage of the last release you worked on, even by hand. It teaches you what your tracker cannot tell you.

**Practise this week:** draw a fishbone for one recurring annoyance (a flaky suite, a late environment). Ask three colleagues to add causes, then run the Pareto step with real counts.

**A mistake juniors make:** quoting a metric without a definition. "We have good coverage" means nothing until you say of what, measured how, on which date.

**How to show this at work:** bring one GQM-shaped paragraph into your next retrospective: one goal, two questions, three metrics. It makes you the person who turns complaints into measurements.

**Career fit:** the certification assumes the Foundation and Advanced Test Manager certificates plus years of testing experience, so treat it as a target for a senior test lead rather than something to rush [KB#655] [KB#656].

## 9. Exam preparation

Format: multiple choice 25 questions, 35 points, 45 minutes; two of three essays, 100 points, 90 minutes; 88 points to pass [KB#671] [KB#672] [KB#674]. The time split is nominal: each essay is about 45 minutes [KB#679].

**Study plan** (our suggestion, not an ISTQB figure). Hours are the training minutes divided by 25 and rounded [calc]. For the process chapter only the Part 1 objectives count; their training time is the sum of the guideline per level (K2 15, K4 75, K5 90, K6 90 minutes [KB#911]) over the eight objectives, which is 480 minutes [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 2 Context | 11 [calc] | views of quality, Deming against IDEAL, formulating reasons (ATP-2.1.3) |
| 3 Models | 23 [calc] | two informal assessments on paper, one recommendation and one assessment per model |
| 4 Analytical | 22 [calc] | five metric calculations, two GQM trees, two fishbones |
| 5 Approach | 4 [calc] | four scenario recommendations |
| 6 Initiating and diagnosing | 19 [calc] | one full strategy, one interview plan, one assessment report |

**Spaced calendar, ten weeks** (our suggestion). About 11 hours a week [calc]. Recall cells of 15 minutes are taken from the week's hours: from week three redo the closed-book Recall prompts of an earlier week (one and three weeks back).

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 11 [calc] | chapter 2 | none yet | the Try it blocks of chapter 2 |
| 2 | 12 [calc] | chapter 3, models and representations | chapter 2 prompts | none |
| 3 | 11 [calc] | chapter 3, the two informal assessments and the recommendation | week 1 and week 2 prompts | the Try it blocks of chapter 3 |
| 4 | 11 [calc] | chapter 4, causal analysis | chapter 3 prompts, then chapter 2 | the Try it blocks of causal analysis |
| 5 | 11 [calc] | chapter 4, GQM and metrics | chapter 4 causal analysis, then chapter 3 | the Try it blocks of GQM and metrics |
| 6 | 12 [calc] | chapter 5 and the initiating objectives | chapters 3 and 4, mixed | the Now alone blocks so far |
| 7 | 11 [calc] | the diagnosing objectives | chapters 2 to 5, mixed | the Now alone blocks of chapter 6 |
| 8 | 6 [calc] | none | the prompts of your weakest three chapters | the multiple-choice mock, then review every error |
| 9 | 6 [calc] | none | the objectives in your error log | essays 1 and 2, marked against the rubric |
| 10 | 5 [calc] | none | the error log only | essay 3, the official sample exam, then review |

**Error log** (copy it, one row per wrong answer or lost rubric point):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ctel-itp-atp-__ | ATP-_._._ | | |

**Ready when:** a fresh mock scores at least 20 of 25 [calc] (80%; this bank is easier than the real exam), twice, a week apart; each essay meets at least 80% of its rubric lines [needs: peer] (fallback: mark yourself line by line and re-read the key a day later); and no objective has two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** "Recommend", "assess", "create" and "formulate" signal K5 and K6: a list of facts scores poorly; you need criteria, a decision and a justification. "Analyze" (K4) wants decomposition with evidence. Essays are scenario-based; state your assumptions. In the multiple-choice half, look for the one answer that fits the stated scenario, not the one that is generally true.

Practice: the original bank is in `practice/ctel-itp-atp.md`: 25 multiple-choice items sized as the multiple-choice part of the exam [KB#671], plus three scenario essays; its key, the reason for every wrong option and the essay rubrics are apart in `practice/ctel-itp-atp.key.md`. The official sample exam (link only, not copied): Part 1 Sample Exam A questions (https://istqb.org/?sdm_process_download=1&download_id=3670) and answers (https://istqb.org/?sdm_process_download=1&download_id=3671), released 17 February 2022 [KB#684] [KB#685].

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A team found 270 defects in testing and customers reported 30 more in the first six months. What is the defect detection percentage? a) 83%   b) 90%   c) 88%   d) 10%

*Try it.* Taster 2. A client demands "TMMi level 4" from all suppliers. Which representation does that wording rely on? a) staged   b) continuous   c) hybrid   d) content-based

*Try it.* Taster 3. When a tester is told the schedule is halved, the answer is "never mind, I'll test what I can". Which interpersonal pattern is this? a) critical parent   b) codependent behaviour   c) perceiving emotions   d) rebellious child

*Try it.* Taster 4. Estimated test execution lead time was 20 days; the actual was 23. What is the lead-time slippage? a) 3%   b) 13%   c) 15%   d) 23%

*Try it.* Taster 5. A team has a specific recurring problem (flaky builds), reliable data for twelve months and a manager who wants agreement on the reasons for change before funding anything. Which family fits best? a) process model   b) content model   c) analytic approach   d) a maturity rating

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. 270 / 300 = 90% [calc]; the manufacturing view of quality.
- 2: a. A single required level is a staged rating; the weakness is "all or nothing".
- 3: b. A codependent response; record it as an indicator and look at the schedule decision.
- 4: c. (23 - 20) / 20 = 15% [calc].
- 5: c. A specific problem, available measures and a need for agreement point to an analytic approach.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- ATP-2.1.3: Try it: "Without a recognised maturity level we may lose a key customer's contract" (value view); link: the business goal of keeping that customer; other programme: the quality or process-improvement programme already running. Now alone: sponsor, about 24 developer-hours lost a day (2 x 12) [calc], value view; developers, faster build feedback, manufacturing view; testers, a trustworthy regression signal, product view; each with its measure (build failures per week).
- ATP-3.3.7: Try it: criteria no rating required, specific trouble spots, TMap in use: recommend TPI Next; do not start a staged programme for a rating nobody asked for. Now alone: TMMi, because the board wants one number; criteria: one staged rating, auditor language; trigger: agile teams reject the level-by-level path, then use an analytic approach.
- ATP-3.3.8: Try it: report at agreed intervals is met; risk statement is not met; distribution list is not met; matrix: lowest controlled level reached only in part; ask for the status reports and the distribution. Now alone: severity and priority logged is met at the first level; cause field missing is not met at the next level; detection percentage once a year by hand is not met at the first level of metrics; cluster warning: do not rate metrics higher than defect management.
- ATP-3.3.9: Try it: policy and strategy achieved; planning achieved; monitoring achieved; design and execution partly (no execution evidence); environment achieved; level 2 not yet reached. Now alone: policy and strategy partly (outdated); planning partly; monitoring not achieved; design and execution achieved; environment partly; order: monitoring, then strategy and planning, then environment stability.
- ATP-3.3.10: Try it: policy and strategy (the written strategy; how is it tied to risk), planning (plans; how are estimates made), monitoring and control (status reports; what happens when the plan slips), design and execution (test specifications; how are conditions chosen), environment (booking records; who owns configuration). Now alone: TMMi, because an auditor wants a defined rating and scripted tests fit the staged path; scope: test levels and projects in the audit; interviews: test lead, tester, developer, quality manager, auditor liaison; limits: the rating is a snapshot and says little about exploratory work.
- ATP-4.2.5: Try it: Tools (no automatic change list), Requirements (no change list kept), Environment (templates differ per environment); test the Process cluster (notes written after code freeze) first because it is the largest. Now alone: ribs Tests, Infrastructure, Dependencies, Process; tallies total 14; flaky test and dependency download are 10 of 14, 71% [calc].
- ATP-4.2.6: Try it: write notes from the change list (measure: note errors per release; owner: release manager) and generate the change list (measure: share of notes items traced; owner: tech lead); reject: hire a proofreader. Now alone: first quarantine and fix the flaky tests (failures per week), then cache dependencies (download failures), then add a disk alert; defer the merge-conflict work.
- ATP-4.2.7: Try it: Pareto gives the 30 severity 1 and 2 defects; the reports module is (20 - 6) / 4 = 3.5 sigma above the mean [calc], so add its 20 defects; sample 50 before removing duplicates. Now alone: the 16 severity defects; the module with 21 is (21 - 10) / 3 = 3.7 sigma [calc], add its 21; add the one retrospective defect that is not already in; sample at most 38 before removing duplicates.
- ATP-4.3.2: Try it: Q2 how often do fixes fail retest (metric: reopen rate, objective); Q3 how do testers feel about waiting (metric: 1 to 5 rating, subjective); Q1 metric: median waiting days (objective). Now alone: Q1 how many note errors reach users (errors per release); Q2 how much of each note is checked (share verified against the change list); Q3 do support staff trust the notes (1 to 5 rating); keep the first and the third if you may measure only two.
- ATP-4.3.3: Try it: data source: the tracker's phase field; period: each release; example: 60 / 150 = 40% [calc]. Now alone: cost of failure per release = hours spent on production defects x hourly cost (source: support tracker and timesheets; period: quarter; split by severity), for example 120 x 80 = 9,600 [calc]; post-release defect rate = customer defects per thousand lines in six months (source: tracker and code size), for example 18 / 90 = 0.2 [calc].
- ATP-4.4.2: Try it: lead-time slippage (predictability, manufacturing view), detection percentage (effectiveness, manufacturing view), early defect detection (efficiency, value view); reject test-case counts. Now alone: cost of quality ratio expected to rise release by release, and detection percentage to rise; data: effort logs now, defect data after three to six months.
- ATP-5.1.2: Try it: facts: an external level is required and a process exists; choose a process model (TMMi); trigger: the customer drops the requirement, then an analytic approach. Now alone: an analytic, project-centric approach (GQM and causal analysis) because the sponsor needs evidence; reject TMMi (heavy and staged) and defer a content model until a process is needed.
- ATP-6.2.2: Try it: lead time within plan (value view, innovation target), customer-found defects per release down (user view), relative test effort at or below target (value view); conflict: lower cost against fewer defects. Now alone: no severity-1 escapes (detection percentage, product and manufacturing views), a documented repeatable process (maturity level, manufacturing view), requirements coverage (product view); "reputation" (transcendent view) has no direct metric in the syllabus.
- ATP-6.2.3: Try it: objective: median acceptance time at or below a stated number of days; scope: the acceptance level in two squads first; exclude development process changes because they need other resources. Now alone: approach: model-based for the auditor plus an analytic step for classification; objectives: all defects classified in nine months (measured as percentage); scope: general process (change management), test process (defect management), levels (system and acceptance), project scope (one product); risks: auditor expectations; first review at month three.
- ATP-6.3.2: Try it: a neutral private room away from the manager; open question "walk me through the last release"; "never mind" is a codependent indicator, so ask what would change if time allowed and cross-check with another interview. Now alone: tester, test manager, developer, project manager, business owner and environment manager; cross-check the scope-cut subject in two interviews; script: opening with confidentiality, closing with next steps; pitfall: leading questions.
- ATP-6.3.3: Try it: six lines: vision, scope, strength (static reviews), weakness (environment control and no cause field), open issue, and the blame-sensitive finding worded as "a process gap" with no names. Now alone: one slide with scope, three evidenced findings, two recommendations and the decision wanted; anticipated questions: cost, timescale, what happens if we do nothing.
- ATP-6.3.5: Try it: R-01 booking and smoke check (impact full, short term, low cost, quick win); R-02 test data refresh script (impact partial, medium term, depends on R-01). Now alone: R-01 regression selection by change impact; R-02 add a cause field to defects; R-03 static review of late changes; R-04 a metrics dashboard; order R-02, R-03, R-01, R-04; R-04 depends on R-02; not yet: a tool replacement.

## 10. Sources
1. ISTQB, Certified Tester Expert Level Assessing Test Processes (CTEL-ITP-ATP) certification page — https://istqb.org/certifications/certified-tester-expert-level-assessing-test-processes-ctel-itp-atp/ — retrieved 2026-10-16 — supports [KB#651] [KB#652] [KB#653] [KB#654] [KB#655] [KB#656] [KB#683] [KB#689].
2. ISTQB, Certified Tester Expert Level Syllabus, Improving the Testing Process (Implementing Improvement and Change), 2011 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3669 — retrieved 2026-10-16 — supports [KB#657] [KB#658] [KB#659] [KB#660] [KB#661] [KB#662] [KB#664] [KB#666] [KB#667] [KB#668] [KB#669] and the objective entries of section 3. The explanations in section 4 follow the syllabus text; the extracted text was read for chapters two to seven and eight to ten.
3. ISTQB, Expert Level Exam Structure and Rules v2.32 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3834 — retrieved 2026-10-16 — supports [KB#665] [KB#670] [KB#671] [KB#672] [KB#673] [KB#674] [KB#675] [KB#676] [KB#677] [KB#678] [KB#679] [KB#680] [KB#681] [KB#682] [KB#690] [KB#1935] [KB#1936].
4. ISTQB, CTEL-ITP Part 1 Sample Exam A questions v1.1 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3670 — retrieved 2026-10-16 — [KB#684]; answers v1.1 — https://istqb.org/?sdm_process_download=1&download_id=3671 — [KB#685].
5. ISTQB, Expert Level Certification Extension Process v1.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3675 — retrieved 2026-10-16 — supports [KB#686] [KB#687] [KB#688].
6. ISTQB, CTEL-ITP-ITPI entries used for the Part 2 split of the syllabus — [KB#899] [KB#900] [KB#911].

## Recall sheet
Closed-book prompts per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 2: The Context of Improvement** [KB#661]

- a) Name four typical reasons for test improvement. [obj: ATP-2.1.1] [KB#1306]
- b) Name two business initiatives and two IT initiatives inside which test improvement happens. [obj: ATP-2.1.2] [KB#1307]
- c) Test improvement can reach beyond the process: name three things. [obj: ATP-2.2.1] [KB#1309]
- d) Name the five views of quality. [obj: ATP-2.3.1] [KB#1310]
- e) Which view of quality do defect metrics speak to? [obj: ATP-2.3.2] [KB#1311]
- f) Name the four steps of the Deming cycle. [obj: ATP-2.4.1] [KB#1312]
- g) Name the five IDEAL phases. [obj: ATP-2.4.2] [KB#1313]
- h) Give a test-improvement example for "management by processes and facts". [obj: ATP-2.4.3] [KB#1314]
- i) How does an analytical approach differ from a model-based one? [obj: ATP-2.5.1] [KB#1315]
- j) Why may a hybrid approach be necessary? [obj: ATP-2.5.2] [KB#1316]
- k) Name three ways to improve people skills. [obj: ATP-2.5.3] [KB#1317]
- l) Name one non-test tool that helps the improver. [obj: ATP-2.5.4] [KB#1318]
- m) Name three other entry points to improvement. [obj: ATP-2.5.5] [KB#1319]

**Chapter 3: Model-based Improvement** [KB#661]

- a) Name five attributes of a good improvement model. [obj: ATP-3.1.1] [KB#1320]
- b) Staged or continuous: which gives a single rating? [obj: ATP-3.1.2] [KB#1321]
- c) Name two assumptions made when using a model. [obj: ATP-3.1.3] [KB#1322]
- d) Name one advantage and one disadvantage of a model-based approach. [obj: ATP-3.1.4] [KB#1323]
- e) Where does CMMI mention testing explicitly? [obj: ATP-3.2.1] [KB#1324]
- f) Why do test-specific models exist besides CMMI and ISO/IEC 15504-5? [obj: ATP-3.2.2] [KB#1325]
- g) How many key areas does TPI Next have, and what are its whole-process levels? [obj: ATP-3.3.1] [KB#1326]
- h) Name three examples of TPI Next key areas. [obj: ATP-3.3.2] [KB#1327]
- i) Name the five maturity levels of TMMi. [obj: ATP-3.3.3] [KB#1328]
- j) Name the process areas of TMMi level 2. [obj: ATP-3.3.4] [KB#1329]
- k) Where do you read the level 3 areas, and why is this page cautious about them? [obj: ATP-3.3.5] [KB#1330]
- l) Which model is TMMi's structure largely based on? [obj: ATP-3.3.6] [KB#1331]
- m) Which two things decide between TPI Next and TMMi? [obj: ATP-3.3.7] [KB#1332]
- n) What does a TPI Next cluster prevent? [obj: ATP-3.3.8] [KB#1333]
- o) When is a TMMi level reached? [obj: ATP-3.3.9] [KB#1334]
- p) Which premise underlies STEP? [obj: ATP-3.4.1] [KB#1336]
- q) Where does this syllabus defer the STEP activities, work products and roles? [obj: ATP-3.4.2] [KB#1337]
- r) What is the basic premise of CTP? [obj: ATP-3.4.3] [KB#1338]
- s) How many critical testing processes does CTP name, and how heavily are its plans tailored? [obj: ATP-3.4.4] [KB#1339]
- t) Name the kinds of metrics commonly examined in a CTP assessment. [obj: ATP-3.4.5] [KB#1340]
- u) How does metrics use differ between a content-based and an analytic approach? [obj: ATP-3.4.6] [KB#1341]

**Chapter 4: Analytical-based Improvement** [KB#661]

- a) Write the six fishbone steps in short. [obj: ATP-4.2.1] [KB#1342]
- b) What are the two parts of the inspection-based causal analysis meeting? [obj: ATP-4.2.2] [KB#1343]
- c) What does anomaly classification show about when a fault was introduced? [obj: ATP-4.2.3] [KB#1344]
- d) Which method needs discipline in recording for every defect? [obj: ATP-4.2.4] [KB#1345]
- e) Name the four approaches to selecting defects. [obj: ATP-4.2.7] [KB#1348]
- f) Name the three levels of GQM. [obj: ATP-4.3.1] [KB#1349]
- g) Why must definitions be agreed before collecting data? [obj: ATP-4.3.4] [KB#1352]
- h) Against what do you interpret a measurement? [obj: ATP-4.3.5] [KB#1353]
- i) Name the six categories of metrics. [obj: ATP-4.4.1] [KB#1354]
- j) Write the formula of the defect detection percentage. [obj: ATP-4.4.1] [KB#1354]

**Chapter 5: Selecting the Approach** [KB#662]

- a) When is a process model best applied? [obj: ATP-5.1.1] [KB#1356]
- b) When is an analytic approach best applied?
- c) When is a content model best applied?
- d) Are the selection lists rules?
- e) Name one mixed approach.
- f) Which chapter of critical success factors also influences the choice?
- g) What trigger would you name in a recommendation?
- h) Why reject a model for a start-up that needs evidence first?
- i) Which approach fits "the root cause is outside the test owner's control"?
- j) Which approach fits a policy of reaching a maturity level?

**Chapter 6: Initiating and diagnosing** [KB#662]

- a) Name the three high-level IDEAL activities of Initiating. [obj: ATP-6.2.1] [KB#1360]
- b) Name the four scope decisions. [obj: ATP-6.2.3] [KB#1362]
- c) Name the high-level IDEAL activities of Diagnosing. [obj: ATP-6.3.1] [KB#1363]
- d) Which interview process steps does the syllabus name? [obj: ATP-6.3.2] [KB#1364]
- e) What does the assessment report contain at minimum? [obj: ATP-6.3.3] [KB#1365]
- f) Name the five ways of choosing a solution. [obj: ATP-6.3.4] [KB#1366]
- g) Name the six items every recommendation carries. [obj: ATP-6.3.5] [KB#1367]
- h) What is a reversed fishbone?
- i) Why not interview someone in front of their superior?
- j) What do tipping points help you find?

## Recall answers
Cover this part until you have answered.

**Chapter 2** [KB#661]

a) shorter time to market; earlier static testing; higher quality at a fair price; better predictability and reporting; client capability level; lower cost; lower cost of failure; compliance; b) business: total quality management, an ISO quality standard, EFQM, Six Sigma; IT: CMMI, ISO/IEC 15504 [KB#1325], ITIL, the team and personal software process; c) infrastructure, organization, testers' skills; requirements management and development practice; d) product, manufacturing, user, value, transcendent; e) the manufacturing view; f) plan, do, check, act; g) initiating, diagnosing, establishing, acting, learning; h) scope decisions made from leakage data instead of the loudest voice; i) the analytical approach starts from measures of your own process and its problems, the model-based one compares with a model of good practice; j) practices proven in your own mature projects can be transferred without relying on a standard model; k) training, coaching, mentoring, peer networks, knowledge repositories; l) a statistics or process-modelling tool; m) retrospectives, standards and regulation, environments and test data, phase-end reviews

**Chapter 3** [KB#661]

a) easy to use; publicly available; consultant support; accepted by professional bodies; tailorable; quantifiable; b) staged; c) best practice is good practice; a standard project exists; the model is not a mechanical checklist; d) advantage: a defined reference and path; disadvantage: it may not fit the context or root cause; e) validation and verification; technical solution; product integration; f) they cover testing only in general terms; g) sixteen; initial, controlled, efficient, optimizing; h) test strategy; metrics; test tools; test environment; i) initial, managed, defined, management and measurement, optimization; j) test policy and strategy; test planning; test monitoring and control; test design and execution; test environment; k) the TMMi Foundation model; the syllabus text read here does not list them; l) CMMI; m) whether a staged rating is required, and whether single trouble spots or a CMMI-like structure matter; n) one-sided improvement; o) when the goals of all its process areas, and of the levels below, are achieved; p) testing is a lifecycle activity from requirements to retirement; q) in the Advanced Level syllabus; r) certain testing processes are critical and, done well, support successful teams; s) twelve; they are tailored heavily; t) quantitative and qualitative metrics; u) content-based models use metrics inside a fixed set of processes, analytic ones start from the metrics of the problem

**Chapter 4** [KB#661]

a) effect on the right; labelled ribs; brainstorming rules; causes and checklists; incubate; cluster and Pareto; b) defect analysis and generic analysis; c) the stage where faults were introduced against where they were found; d) anomaly classification; e) Pareto analysis; statistical outliers; project retrospectives; severity categories; f) goals (conceptual), questions (operational), metrics (quantitative); g) so that every team measures the same thing; h) the organizational context, environment and goals; i) effectiveness; efficiency and cost; lead time; predictability; product quality; maturity; j) defects found by testing divided by all known defects

**Chapter 5** [KB#662]

a) a process exists; benchmarking; a maturity level is the policy; a defined path is wanted; b) a specific problem, measures available, agreement on reasons needed; c) a process must be established and the order follows business need; d) no, they are guidance; e) causal analysis inside a TMMi programme, or metrics inside a STEP programme; f) the critical success factors chapter; g) the event that would change your choice; h) a model needs a heavy path and gives a label nobody asked for; i) an analytic approach; j) a process model

**Chapter 6** [KB#662]

a) identify the stimulus; set context and sponsorship; build the improvement infrastructure; b) general process scope; test process scope; test levels; project scope; c) appraise current practice; develop recommendations and document results; d) open, ask, listen, summarise, check, close; e) a management summary, scope and objectives, results (positive, to improve, open issues), recommendations; f) pre-conceived; built into the model; demanded by a customer; solution analysis; tailored mix; g) identifier; impact; cost and benefit; timescale; risk; dependencies; h) the root-cause diagram with solutions brainstormed against its headings; i) confidentiality and honesty; j) a small focused change that breaks a vicious circle
