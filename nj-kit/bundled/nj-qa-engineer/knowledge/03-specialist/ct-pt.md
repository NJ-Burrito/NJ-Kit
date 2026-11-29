# Certified Tester Performance Testing (CT-PT) — Version 2018

> **Status:** current status not confirmed. The official page offers the syllabus and a sample exam as downloads [KB#228]; a text search of the fetched page found no retirement or replacement notice (a search, not a verified entry), but the page never says "current" either. Re-check on istqb.org before you book an exam. The official name carries the prefix "Certified Tester" [KB#225].
> **Level:** Foundation Level specialist-stream certification (not Advanced) [KB#243]   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, pass mark 26, 90 minutes [KB#230] [KB#232] [KB#233]
> - explain the principles, the types and the failure modes of performance testing, and the three ways to generate load (K2)
> - explain which metrics matter to which stakeholder and why raw results are aggregated (K2)
> - analyse performance risks and choose the testing activities for each lifecycle phase (K4)
> - derive objectives, outline a performance test plan and present it to stakeholders (K4)
> - build operational and load profiles and compute throughput and concurrency with the syllabus formula (K4)
> - implement a performance test script with timers, checks, parameterisation and think time (K3)
> - analyse and report results, and evaluate a load tool for a project (K4)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / version / release date | Certified Tester Performance Testing (CT-PT) [KB#225] · "Version 2018" [KB#226] (the ISTQB page labels the download "v1.0 2018" [KB#228]) · syllabus general release 9 December 2018 | [KB#225] [KB#226] [KB#228] |
| Prerequisite | the Certified Tester Foundation Level (CTFL) certificate [KB#229] | [KB#229] |
| Exam | 40 questions [KB#230] · 40 points [KB#231] · pass mark 26 [KB#232] · 90 minutes, plus 25 percent extra time for non-native-language candidates [KB#233] | [KB#230] [KB#231] [KB#232] [KB#233] |
| Pass rule | 26 / 40 = 65% [calc] | [KB#232] [KB#231] |
| Recommended training time | the syllabus gives a minimum training time per objective and prints the total in each chapter heading [KB#242]; no overall figure is printed. The five chapter figures are in section 3 and sum to 875 minutes [calc] | [KB#242] |
| Business outcomes | nine, PTFL-1 to PTFL-9 | |
| Learning objectives | 28 examinable objectives, counted from this page's objective entries in section 3 [calc]; levels K1 Remember, K2 Understand, K3 Apply, K4 Analyze [KB#244] | [calc] [KB#244] |

Anything not in a cell above is "not confirmed" in this knowledge base. In particular the current or retired status and the exact pass percentage per question type are **not confirmed**.

Two numbers worth memorising now: **26 of 40** [KB#232] [KB#230], and the fact that most exam weight sits in the tasks chapter (20 of the 40 questions [KB#1908]) with nine K4 questions in total [calc].

## 2. Who it is for, and how to study this page
Nearly every system you test will one day meet more users than the team imagined. Functional testing tells you the "Pay" button works for one person; performance testing tells you whether it still works, and how fast, when thousands press it at once. CT-PT teaches the vocabulary, the planning discipline and the arithmetic to answer that with evidence instead of opinion. It is aimed at testers, analysts and developers who hold the Foundation certificate [KB#229] and want to be the person on the team who can say "here is the load profile, here is the percentile response time, here is the bottleneck". For a fresh QA engineer it is also the quickest way to stop treating "the site feels slow" as a bug report and start treating it as a measurable, reproducible finding.

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape; note that the tasks chapter carries most of the exam.
2. Work through the Core concepts section chapter by chapter. Every objective has its own heading with its id, so a bank item can point straight to it.
3. Do the Worked example, Try it and Now alone blocks with a pencil; check them against the Answer key in section 9 only afterwards.
4. Sit the practice bank (practice/ct-pt.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book. The calendar in section 9 says when.

## 3. Syllabus map
Minutes are the chapter-heading times printed in the syllabus. The syllabus has five chapters with examinable content [KB#234]. The syllabus uses four cognitive levels [KB#244].

| Ch. | Title | Minutes | Share of 875 [calc] | Exam questions |
|---|---|---|---|---|
| 1 | Basic Concepts | 60 [KB#235] | 6.9% [calc] | 6 [KB#1905] |
| 2 | Performance Measurement Fundamentals | 55 [KB#236] | 6.3% [calc] | 4 [KB#1906] |
| 3 | Performance Testing in the Software Lifecycle | 195 [KB#237] | 22.3% [calc] | 7 [KB#1907] |
| 4 | Performance Testing Tasks | 475 [KB#238] | 54.3% [calc] | 20 [KB#1908] |
| 5 | Tools | 90 [KB#239] | 10.3% [calc] | 3 [KB#1909] |

Shares are rounded to one decimal, so they add up to 100.1% [calc]. The exam-questions column and the K-level split of each chapter are quoted from the sentences of the Exam Structures & Rules tables ("There is a total of N questions required for Chapter k"), one entry per chapter [KB#1905] [KB#1906] [KB#1907] [KB#1908] [KB#1909]. The K totals are their sums: K1 = 2, K2 = 25, K3 = 4, K4 = 9 [calc]. Which objectives share one exam question (the official groups) cannot be read cleanly from the table text, so it is not confirmed.

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| PTFL-1.1.1 | K2 | Understand the principles of performance testing | [KB#1605] |
| PTFL-1.2.1 | K2 | Understand the different types of performance testing | [KB#1606] |
| PTFL-1.3.1 | K1 | Recall testing types in performance testing | [KB#1607] |
| PTFL-1.4.1 | K2 | Understand the concept of load generation | [KB#1608] |
| PTFL-1.5.1 | K2 | Give examples of common failure modes of performance testing and their causes | [KB#1609] |
| PTFL-2.1.1 | K2 | Understand the typical metrics collected in performance testing | [KB#1610] |
| PTFL-2.2.1 | K2 | Explain why results from performance testing are aggregated | [KB#1611] |
| PTFL-2.3.1 | K2 | Understand the key sources of performance metrics | [KB#1612] |
| PTFL-2.4.1 | K1 | Recall the typical results of a performance test | [KB#1613] |
| PTFL-3.1.1 | K2 | Understand the principal performance testing activities | [KB#1614] |
| PTFL-3.2.1 | K2 | Explain typical categories of performance risks for different architectures | [KB#1615] |
| PTFL-3.3.1 | K4 | Analyze performance risks for a given product across the software development lifecycle | [KB#1616] |
| PTFL-3.4.1 | K4 | Analyze a given project to determine the appropriate performance testing activities for each phase of the software development lifecycle | [KB#1617] |
| PTFL-4.1.1 | K4 | Derive performance test objectives from relevant information | [KB#1618] |
| PTFL-4.1.2 | K4 | Outline a performance test plan which considers the performance objectives for a given project | [KB#1619] |
| PTFL-4.1.3 | K4 | Create a presentation that enables various stakeholders to understand the rationale behind the planned performance testing | [KB#1620] |
| PTFL-4.2.1 | K2 | Give examples of typical protocols encountered in performance testing | [KB#1621] |
| PTFL-4.2.2 | K2 | Understand the concept of transactions in performance testing | [KB#1622] |
| PTFL-4.2.3 | K4 | Analyze operational profiles for system usage | [KB#1623] |
| PTFL-4.2.4 | K4 | Create load profiles derived from operational profiles for given performance objectives | [KB#1624] |
| PTFL-4.2.5 | K4 | Analyze throughput and concurrency when developing performance tests | [KB#1625] |
| PTFL-4.2.6 | K2 | Understand the basic structure of a performance test script | [KB#1626] |
| PTFL-4.2.7 | K3 | Implement performance test scripts consistent with the plan and load profiles | [KB#1627] |
| PTFL-4.2.8 | K2 | Understand the activities involved in preparing for performance test execution | [KB#1628] |
| PTFL-4.3.1 | K2 | Understand the principal activities in running performance test scripts | [KB#1629] |
| PTFL-4.4.1 | K4 | Analyze and report performance test results and implications | [KB#1630] |
| PTFL-5.1.1 | K2 | Understand how tools support performance testing | [KB#1631] |
| PTFL-5.2.1 | K4 | Evaluate the suitability of performance testing tools in a given project scenario | [KB#1632] |

## 4. Core concepts, explained
Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Each syllabus part opens with its length, its share of the exam and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied objectives (K3 and K4) carry a Worked example, a Try it and a Now alone block, in that order; their answers are in the Answer key of the Exam preparation section.

**Chapter 1: Basic Concepts (60 minutes) [KB#235]; exam: 6 questions, K1 = 1, K2 = 5, K3 = 0, K4 = 0 [KB#1905]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Stress / spike testing | Stress goes at or beyond the limits (or shrinks resources); spike is a sudden burst of peak load followed by a check that the system returns to a steady state. |
| Load / capacity testing | Load handles increasing realistic load; capacity finds how many users or transactions are supported while the stated objectives are still met. |
| Endurance / scalability testing | Endurance watches stability over an operational time frame (leaks, pools); scalability finds the limits of growth so thresholds can be set for production. |
| Concurrency / load testing | Concurrency is about specific actions happening at the same instant; load is about a controlled number of users over time. |
| Static / dynamic performance testing | Static reviews the requirements, schema, architecture and code; dynamic runs the system, starting at unit level. |
| Slow at all loads / slow only under heavy load | The first points to design, network or background load; the second to resource saturation or varying background load. |

### PTFL-1.1.1 Understand the principles of performance testing (K2) {#PTFL-1.1.1}
Syllabus objective [KB#1605].

Performance efficiency is a non-functional quality characteristic with three sub-characteristics: time behaviour (response within a specified time), resource utilization (for example memory) and capacity (limits such as users or data volumes). All three affect the ability to scale. Performance testing is often experimentation: you measure and analyse parameters, iteratively, to support architecture decisions and shape stakeholder expectations. The syllabus names the principles that exam questions paraphrase:
- Tests are aligned to the expectations of users, system designers and operations staff.
- Tests are reproducible: repeating them on an unchanged system gives statistically identical results within a stated tolerance.
- Results are understandable and comparable to stakeholder expectations.
- Tests may run on complete or partial environments that are representative of production.
- Tests are affordable and fit the project timeframe.

### PTFL-1.2.1 Understand the different types of performance testing (K2) {#PTFL-1.2.1}
Syllabus objective [KB#1606].

Performance testing is the umbrella term for testing the responsiveness of a system or component under different volumes of load. Seven types sit under it, and which apply depends on the objective of the test:

| Type | Question it answers | Example |
|---|---|---|
| Load | Can we handle the realistic, expected load as it grows? | Normal weekday traffic of an online shop |
| Stress | What happens at or beyond the limit, or when resources shrink? | Double the expected users; half the memory |
| Scalability | Can we grow without breaking today's requirements, and where are the limits? | Add data and users step by step until response time breaks |
| Spike | Do we survive a sudden burst and return to a steady state? | A ticket sale opening at an exact second |
| Endurance | Is the system stable over a realistic duration? | A full day at average load, watching memory and connection pools |
| Concurrency | What happens when specific actions occur at once? | Everyone logs in at the start of the shift |
| Capacity | How many users or transactions are supported while the objectives are still met? | The highest order rate that keeps the response-time target |

Keep stress and spike apart: stress goes at or beyond the limit; spike is a sudden burst followed by a check that the system returns to a steady state.

### PTFL-1.3.1 Recall testing types in performance testing (K1) {#PTFL-1.3.1}
Syllabus objective [KB#1607].

The testing types in performance testing are static and dynamic testing. Static testing is often more important here than for functional testing, because so many critical performance defects are born in architecture and design: requirements that never stated response-time, throughput or resource targets, a weak database schema, a poor network design. Static activities are reviews of requirements, of database schemas and queries, of system and network architecture and of critical code such as complex algorithms. Dynamic testing starts as soon as possible: profiling and dynamic analysis during unit testing, key workflows at component integration, end-to-end behaviour under load at system test, inter-system data flows at system integration, and at acceptance testing to build confidence and tune the system (generally not to find performance defects). In Agile and iterative lifecycles, put both kinds into early iterations. Simulators can stand in for new hardware early, but move to the real hardware soon, because simulators miss resource constraints.

### PTFL-1.4.1 Understand the concept of load generation (K2) {#PTFL-1.4.1}
Syllabus objective [KB#1608].

A performance test load differs from a functional input in three ways: it represents many users, not one; it may need dedicated hardware and tools; and it only works if no functional defect blocks execution. Four ways to generate it:
- **Via the user interface:** the most representative end to end, but practical only for few users, and fragile when the UI changes.
- **Using crowds:** many real testers on real devices from anywhere in the world, but less reproducible and precise, and harder to organise.
- **Via the API:** less sensitive to UI changes and allows many more simulated users per machine.
- **Using captured communication protocols:** record the traffic at protocol level and replay it, which simulates very many users in a repeatable and reliable way (the classic tool-based approach, detailed under script structure below).

### PTFL-1.5.1 Give examples of common failure modes of performance testing and their causes (K2) {#PTFL-1.5.1}
Syllabus objective [KB#1609].

| Failure mode | Typical causes |
|---|---|
| Slow response under all load levels | bad database design or implementation, network latency, background load |
| Slow response under moderate-to-heavy load | saturation of one or more resources, varying background load |
| Degraded response over time | memory leaks, disk fragmentation, increasing network load, repository or database growth |
| Inadequate or graceless error handling under heavy or over-limit load | insufficient resource pools, undersized queues and stacks, too-rapid time-out settings |

The first mode can often be seen in functional and usability testing too, so test analysts should report it. Other examples in the syllabus: a web page that does not respond within the usual rule of thumb of seven seconds, a crash under a sudden flood of requests, a batch run that is unable to finish before online processing is needed, and a real-time component that cannot compute updates at the rate the next component needs.

**Chapter 2: Performance Measurement Fundamentals (55 minutes) [KB#236]; exam: 4 questions, K1 = 1, K2 = 3, K3 = 0, K4 = 0 [KB#1906]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Response time / throughput / resource utilization | Response time is a user concern, throughput a business concern, resource utilization a system concern. |
| Technical / business / operational metrics | Technical describe the system; business describe the work done and agreements met; operational cover start-up, backup, restore and alerts. |
| Test tool / monitoring tool / log analysis tool | The test tool reports what it generated; the monitoring tool watches the system continuously; the log tool compiles metrics from server logs. |
| Average / percentile | The average can be skewed by outliers; the percentile shows what most users reach. |
| Functional oracle / performance oracle | A functional result is right or wrong; performance results often have no clear expected value, so objectives and baselines stand in. |
| Probe effect / load effect | The probe effect is the cost of measuring; the load effect is what the test deliberately imposes. |

### PTFL-2.1.1 Understand the typical metrics collected in performance testing (K2) {#PTFL-2.1.1}
Syllabus objective [KB#1610].

Without agreed metrics you cannot tell whether performance meets operational objectives, requirements are not measurable, trends are invisible and results become somebody's opinion. Metrics are grouped by environment. **Technical:** response time (per transaction, per user, page load), resource utilization (CPU, memory, bandwidth, latency, disk, I/O, threads), throughput of key transactions, batch processing time, errors affecting performance, completion time, background load on shared resources. **Business:** efficiency of a business process, throughput of orders or rows, SLA compliance or violation rates, scope, concurrency and timing of usage (for example orders at peak). **Operational:** start-up, backup, shutdown and restoration times, and the time for the system to raise an alert. Collecting more metrics is not better: each needs consistent collection and reporting. Goal-Question-Metric (GQM) helps align metrics with goals, though some health metrics are not linked to any goal. A metric such as response time must itself be defined in context (time of day, concurrent users, data volume).

### PTFL-2.2.1 Explain why results from performance testing are aggregated (K2) {#PTFL-2.2.1}
Syllabus objective [KB#1611].

At detail level it is hard to draw the right conclusion, especially for business stakeholders, whose main concern is that response time is within acceptable limits. Once the detail is understood, aggregating lets business and project stakeholders see the big picture, lets trends be identified and lets metrics be reported in an understandable way. Dashboards and summary charts are the usual vehicle.

### PTFL-2.3.1 Understand the key sources of performance metrics (K2) {#PTFL-2.3.1}
Syllabus objective [KB#1612].

Three sources: **performance test tools** (every tool reports metrics, in text or in dashboards, often exportable), **performance monitoring tools** (supplement the test tool, watch the system on an ongoing basis, alert administrators and can detect suspicious behaviour such as denial-of-service attacks) and **log analysis tools** (scan server logs for high resource usage, memory errors, deadlocks, SQL exceptions and time-outs). The volume, accuracy and speed required make tools mandatory, and the collection must cause only minimal disturbance to the system (the "probe effect"). Combining tools can add redundancy and other problems.

### PTFL-2.4.1 Recall the typical results of a performance test (K1) {#PTFL-2.4.1}
Syllabus objective [KB#1613].

Functional tests usually have a clear expected result; performance tests often lack a test oracle, stakeholders are poor at stating performance requirements and testers get little guidance. When you evaluate results, look closely: raw results can be misleading, with failures hidden under apparently good overall figures. The syllabus's own illustration is resource utilization comfortably low on every candidate bottleneck while the throughput or response time of key transactions is an order of magnitude too slow. The results to evaluate are the metrics of the measurement section above.

**Chapter 3: Performance Testing in the Software Lifecycle (195 minutes) [KB#237]; exam: 7 questions, K1 = 0, K2 = 5, K3 = 0, K4 = 2 [KB#1907]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Multi-tier / distributed system | Multi-tier has fixed server roles; distributed servers may change dynamically (for example by user location) and add unreliable remote links. |
| Virtualized / cloud-based system | Virtualized risks are host overload and misconfigured hosts; cloud risks are mis-configured self-scaling. |
| Client-server / mobile application | Mobile adds limited and variable device resources and connectivity to the client-server risks. |
| Sequential / iterative lifecycle | Sequential puts performance criteria into acceptance criteria and verifies them phase by phase; iterative uses non-functional user stories and may add a dedicated iteration. |
| Test analysis / test design (performance) | Analysis picks load levels, timings and test types from the test basis; design writes modular test cases. |
| Risk mitigation / residual risk | Mitigation reduces the risk; the residual risk must still be reported realistically, never "it is fine". |

### PTFL-3.1.1 Understand the principal performance testing activities (K2) {#PTFL-3.1.1}
Syllabus objective [KB#1614].

Performance testing is iterative: each test result is used to correct or tune the system, and the next test shows the effect, until the objectives are reached. The activities follow the ISTQB test process. **Planning** is especially important because environments, data, tools and people must be allocated; scope and risks are set here. **Monitoring and control** defines control measures (more load generation capacity, changed hardware or network, changed software) and checks exit criteria. **Analysis** uses requirements, objectives, SLAs, architecture and process models and decides load levels, timings, transactions and test types. **Design** produces modular test cases. **Implementation** orders them into procedures, resets the environment before each run and builds production-like test data. **Execution** runs the test with tools, evaluates results and reports defects. **Completion** delivers a summary report with aggregated metrics and archives scripts, data and other testware.

### PTFL-3.2.1 Explain typical categories of performance risks for different architectures (K2) {#PTFL-3.2.1}
Syllabus objective [KB#1615].

Architecture shapes the risks, and a real system often combines several categories, so all their risks apply:
- **Single computer:** excessive resource consumption (memory leaks), background activities, slow storage, inefficient algorithms.
- **Multi-tier:** the single-computer risks plus poor or non-scalable database design, network bottlenecks, inadequate capacity on any one server.
- **Distributed:** adds critical flows through unreliable or unpredictable remote servers.
- **Virtualized:** overload of the shared hardware and improper configuration of the host.
- **Dynamic or cloud-based:** self-scaling features that were not configured properly at set-up or after an update.
- **Client-server:** code on the client, connection speed and reliability, congestion (public Wi-Fi), firewalls, packet inspection, load balancing.
- **Mobile:** client-server and web risks plus limited, variable device resources (battery, memory, temperature), slow sensor or radio data flows and heavy interaction with other apps and web services.
- **Embedded real-time:** mobile-like risks, but a slowdown can be a safety issue (braking systems) rather than an annoyance.
- **Mainframe:** predictable when used as designed, but new API or web access can create unexpected load.
Other technical choices matter too (a language with manual memory management invites leaks; relational and non-relational databases behave differently; recursive versus iterative algorithms).

### PTFL-3.3.1 Analyze performance risks for a given product across the software development lifecycle (K4) {#PTFL-3.3.1}
Syllabus objective [KB#1616].

The syllabus process for performance risks has four steps: identify risks to product quality (time behaviour, resource utilization, capacity); assess them in terms of likelihood and impact with clearly defined criteria, making sure the relevant architecture categories are covered; take mitigation actions suited to each risk's nature and level; manage risks on an ongoing basis until release. Participants must include business stakeholders who know how slow behaviour hurts customers (usage, criticality, financial and reputational damage, legal liability) and technical stakeholders who know the implications of architecture, design and implementation. Start the analysis early and repeat it, because late discovery of performance defects, caused by early decisions, can be extremely costly and can cancel projects. Mitigation spans the whole lifecycle (for example a design that allows on-demand scalability when user numbers cannot be known early). Risk is never fully removed, so report the residual risk concretely, such as the share of customers likely to wait beyond a threshold.

*Worked example.* A "FastTable" app lets diners book tables through a mobile client, a web tier and a cloud database. Risks are scored likelihood x impact on a scale of 1 to 5.
- R1 Evening peak overloads the booking API (cloud-based, multi-tier): likelihood 4, impact 5, level 20. Mitigation: load and spike tests from the design phase; auto-scaling rules reviewed.
- R2 Slow many-to-many joins in the reservation schema (multi-tier): likelihood 3, impact 4, level 12. Mitigation: database review by an experienced engineer before implementation, then a large-data test at system test.
- R3 App drains the battery and stalls on weak mobile networks (mobile): likelihood 3, impact 3, level 9. Mitigation: network emulation tests, resource profiling on devices.
- Order: R1, R2, R3. Residual risk after mitigation is reported as "about 2% of bookings may wait more than 3 seconds at peak", not "still possible".
*Try it.* A "ShipTrack" tracking site (web client, load balancer, three app servers, one database, a nightly batch import from a mainframe) expects a seasonal peak. Finish: name the architecture categories that apply, give two risks with likelihood, impact and level, and say when in the lifecycle each risk should first be analysed.

*Now alone.* A hospital's bedside tablet app talks to an on-premises server cluster and a cloud notification service. List four performance risks across at least three architecture categories with a level for each, and state the residual risk you would report to the project board.

### PTFL-3.4.1 Analyze a given project to determine the appropriate performance testing activities for each phase of the software development lifecycle (K4) {#PTFL-3.4.1}
Syllabus objective [KB#1617].

In a **sequential model** performance criteria belong to the acceptance criteria defined at the outset, and each activity builds on the prior one: concept (goals defined as acceptance criteria), requirements (performance requirements defined and correct), analysis and design (the design reflects them), coding (efficient code), component testing and component integration testing (performance tests at those levels), system testing (production-representative hardware, software, procedures and data; interfaces may be simulated if they give a true representation), system integration testing (the entire system, representative of production) and acceptance testing (validate against the original user needs). In **iterative and incremental models** performance testing can be part of the first iteration or a dedicated iteration, possibly by a separate team. Lifecycle activities: release planning (risks assessed across all iterations, final performance testing planned), iteration planning, user story creation (non-functional stories with acceptance criteria), test design from those criteria, coding (component-level tuning), testing or evaluation (maybe a dedicated iteration) and delivery (monitor in production). In **continuous integration**, performance tests must fit a build: an on-demand environment (often cloud), a chosen subset of tests, tests designed to show that a change does not hurt performance, and the ability to run tests on parts of the system. In **COTS and supplier-acquirer** models the customer is responsible for validating performance; for custom software the requirements and acceptance criteria belong in the contract, and for COTS the customer tests in a realistic environment before deployment.

*Worked example.* A bank runs an Agile project with two-week iterations and a CI pipeline; a new payments service goes live in six iterations.
- Release planning: list performance risks (peak payroll day), plan a final system-level load test in the last iteration.
- Iteration planning and user stories: add the non-functional story "a payment confirms in under 3 seconds at 200 concurrent users" with acceptance criteria.
- CI: a build-level test of the payment API with 10 virtual users for 2 minutes against an on-demand environment; fail the build if the 90th percentile grows by more than 10% against the baseline.
- Dedicated iteration 5: full load, stress and endurance tests by the performance specialists.
- Delivery: monitor response time and errors in production against the same criteria.
*Try it.* A hospital buys a COTS scheduling product with a four-phase sequential rollout (requirements, configuration, system test, acceptance). Finish: who owns performance validation, which activity belongs in each of the four phases, and what must be in the contract for the customised report module.

*Now alone.* A start-up ships weekly from a CI pipeline and has no performance tests. Choose the activities for release planning, the pipeline and a monthly dedicated session, and justify one test you would not automate in CI.

**Chapter 4: Performance Testing Tasks (475 minutes) [KB#238]; exam: 20 questions, K1 = 0, K2 = 10, K3 = 4, K4 = 6 [KB#1908]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Operational profile / load profile | An operational profile is a pattern of interaction (who does what, how often); a load profile puts a number of instances running operational profiles over time. |
| Ramp-up / step | Ramp-up increases steadily; a step is an instantaneous change. |
| System throughput / network throughput | System throughput counts transactions per unit of time; network throughput is the data moved over the network. |
| Concurrency / throughput | Concurrency is simultaneous sessions; equal throughput can use different resources at different concurrency. |
| Closed / open system | A closed system has a fixed user population; in an open system new users keep arriving even when the current ones wait. |
| Parameterization / correlation | Parameterization replaces fixed data with values from a list; correlation replaces recorded dynamic identifiers with values extracted from responses. |
| Transaction response time / elapsed time | Elapsed time is the transaction response time plus the think time. |
| Confirmation test / baseline test | A baseline snapshots performance for later comparison; a confirmation test checks that a fix addressed the root cause. |

### PTFL-4.1.1 Derive performance test objectives from relevant information (K4) {#PTFL-4.1.1}
Syllabus objective [KB#1618].

Stakeholders (users, business people, technical people) set the objectives, the terminology and the criteria for achievement. Distinguish user-based objectives (end-user satisfaction and business goals; users only want to do what they need to do) from technical objectives (scaling, and under what conditions degradation appears). Key objectives of performance testing: identify risks, find opportunities for improvement and identify necessary changes. Ask every stakeholder: which transactions will be executed and what average response time is expected; which system metrics are captured and with what expected values; what improvement is expected compared with the previous test cycle.

*Worked example.* Interview notes for an online exam portal: "students must not wait" (product owner), "we have 4,000 students sitting at the same time twice a year" (registrar), "keep the database below 70% CPU" (operations).
- User-based objective: submitting an answer page responds in at most 2 seconds for 90% of the 4,000 students.
- Business objective: no failed submission during the 2-hour exam window.
- Technical objective: database CPU stays at or below 70% at the full load; find the load at which it is exceeded.
- Open questions to ask: which transactions (login, load paper, submit), what the baseline is, and what improvement the new release should show.
*Try it.* A food-delivery app owner says "the app is slow at lunch", operations say "we saw 90% memory on two servers", and marketing plans a promotion for 20,000 more users. Finish: write one user-based, one business and one technical objective in measurable form, and list two questions you still need answered.

*Now alone.* A university library website will host an online reading week. The librarian wants "no queues", IT wants to know the scaling limit, and the dean wants no complaints. Derive three measurable objectives and say which type each is.

### PTFL-4.1.2 Outline a performance test plan which considers the performance objectives for a given project (K4) {#PTFL-4.1.2}
Syllabus objective [KB#1619].

The performance test plan (PTP) is created before any performance testing, is referred to by the test plan, and is updated once testing begins. Its parts: **objective** (goals, strategies and methods; a quantifiable answer about adequacy and readiness under load), **test objectives** per stakeholder type, **system overview**, **types of testing** with the purpose of each, **acceptance criteria** (related to the objectives, SLAs and baseline values; a baseline compares current with previously achieved measurements), **test data** (user accounts, user inputs, a pre-populated database; extraction from production, import, creation, backups for restoring, and masking or anonymising personal data, which adds risk because masked data may not behave like real data), **system configuration** (architecture, hardware, software and versions, external systems, build identifier), **test environment** (usually a smaller copy of production, with a statement of how results will be extrapolated; testing in production only with its specific risks discussed), **test tools** (to simulate transactions, to generate load from several points of presence, to monitor), **profiles** (operational profiles aggregated into a load profile, also called a scenario), **relevant metrics** (not too many, because measuring costs performance) and **risks** (unmeasured areas, interfaces that cannot be simulated, insufficient load, a scaled-down environment).

*Worked example.* Outline for the exam portal of the previous objective, filled from the project facts.
- Objective: show that the portal supports a full exam session with the agreed response time.
- Acceptance criteria: 90th percentile of "submit page" at most 2 s; error rate below 1%; compared with the baseline run on the current release.
- Test data: 4,000 student accounts, 120 question papers, a database copy at full volume with names masked.
- Environment: a cloud copy at half production size; results extrapolated with a documented factor; an agreed risk that the factor is unreliable.
- Tools: an open-source load generator with two generator machines, a monitoring stack for server metrics.
- Risks: payment of exam fees is stubbed; the identity provider cannot be loaded.
*Try it.* For the "ShipTrack" site from the risk objective, finish the PTP outline: write the acceptance criteria (tie them to a baseline), the test data list and the environment statement, and name one risk of the plan itself.

*Now alone.* Outline a PTP for a ticketing site selling seats for one big concert. Cover objectives, types of tests, acceptance criteria, data, environment and two risks.

### PTFL-4.1.3 Create a presentation that enables various stakeholders to understand the rationale behind the planned performance testing (K4) {#PTFL-4.1.3}
Syllabus objective [KB#1620].

Adapt the message to the audience. **Business-focused stakeholders** care less about the functional versus non-functional distinction and about tooling, scripting and load generation. Show the link between product risks and test objectives, the balance between the cost of the planned tests and how representative the results are, the repeatability of the tests, the project risks (set-up constraints, infrastructure such as hardware, tools, data, bandwidth, environment, dependence on key staff) and a broad plan with costs, schedule and milestones. **Technology-focused stakeholders** need the approach to generating the load profiles and their own expected involvement, the detailed set-up and execution steps and how they relate to architectural risks, the steps to make tests repeatable, the schedule of shared environments, the mitigation of impact on real users if testing is done in production, and clarity about who does what and when.

*Worked example.* Two audiences for the exam-portal plan.
- Registrar (business): slide 1 the risk "exam day failure"; slide 2 the cost of the test against the cost of a failed exam; slide 3 a repeatable test before each term; slide 4 milestones and the staff needed on the test day.
- Operations lead (technology): slide 1 the load profile (ramp to the full student count, hold, ramp down); slide 2 environment schedule so tests do not clash with other teams; slide 3 which monitors need access; slide 4 what happens to real users if one run must happen in production.
*Try it.* The finance director asks why a month of testing is needed. Finish a three-slide outline: choose the first message, one risk to quantify and one trade-off to show.

*Now alone.* Prepare a four-slide outline for the head of infrastructure, who must lend two servers for a weekend. State what the audience must decide and what you need from them.

### PTFL-4.2.1 Give examples of typical protocols encountered in performance testing (K2) {#PTFL-4.2.1}
Syllabus objective [KB#1621].

Protocols are communication rules between systems, and tests that target a specific part of the system must use the right one. Protocols are often described by the OSI layers, and performance testing mostly works from the session layer up to the application layer; low-level embedded architectures bring lower layers into focus. Examples: database (ODBC, JDBC, vendor-specific), web (HTTP, HTTPS, HTML), web service (SOAP, REST), network (DNS, FTP, IMAP, LDAP, POP3, SMTP, sockets, CORBA), mobile, remote access (Citrix ICA) and service-oriented (message queues, JSON). To emulate a user from the browser end to end you use HTTP or HTTPS, which lets you bypass the GUI and focus on backend communication; a two-tier client-server application needs a database protocol such as ODBC.

### PTFL-4.2.2 Understand the concept of transactions in performance testing (K2) {#PTFL-4.2.2}
Syllabus objective [KB#1622].

A transaction is the set of activities from initiation until one or more processes (requests, operations) have completed. Its response time is measured to find components needing correction. Simulated transactions include think time to mirror a real person (for example before pressing "SEND"). The rule: **transaction response time plus think time equals the elapsed time for that transaction.** Measured under growing load, transaction times let you correlate the cause of degradation with specific transactions. Transactions can be **nested**: measure "search item", "add to cart", "pay" and "confirm" and also the whole "order" in one run.

### PTFL-4.2.3 Analyze operational profiles for system usage (K4) {#PTFL-4.2.3}
Syllabus objective [KB#1623].

An operational profile is a distinct pattern of interaction with the system by users or other components; an application can have several. Three steps: identify the data (user personas and roles, generic tasks at business-process level, estimated users per role and task per unit of time), gather it (stakeholder interviews and workshops, functional specifications and user stories in the "As a ..." form, usage metrics and logs from similar or current systems, observing users on set tasks, ideally coordinated with usability tests) and construct the profiles. Construct top down: start broad and refine only if the objectives need it; single out profiles for frequent tasks, critical or frequent transactions between components, or large data transfers; review and refine with the principal stakeholders. Profiles also apply to off-line batch systems (focus on throughput and finishing within the window) and to systems of systems (inputs from other systems, buffers and queues).

*Worked example.* Access-log summary for a library site in one peak hour: 6,000 visits; 70% search the catalogue, 20% log in to renew, 10% download an e-book.
- Roles: guest (search only), member (search, renew), student (download).
- Operational profile "search": 4,200 per hour = 70 per minute.
- Operational profile "renew": 1,200 per hour = 20 per minute, needs login.
- Operational profile "download": 600 per hour = 10 per minute, large data volume, therefore singled out for the heavy-transfer test.
- Review with the librarian before building load profiles.
*Try it.* An HR portal logs 2,400 sessions in the busiest hour: 60% read payslips, 30% request leave, 10% HR staff run reports (heavy queries). Finish: per-minute rates for each profile and which profile you single out and why.

*Now alone.* From these interview notes build the operational profiles: "about 900 shoppers an hour on a normal day; half only browse, a third add to cart and leave, the rest buy; staff update prices twice an hour". Give roles, tasks and rates.

### PTFL-4.2.4 Create load profiles derived from operational profiles for given performance objectives (K4) {#PTFL-4.2.4}
Syllabus objective [KB#1624].

A load profile specifies the activity a system may experience in production: a designated number of instances (virtual users when the instances are users) performing predefined operational profiles over a time period. Inputs: the objective of the test, the operational profiles, known throughput and concurrency issues, and the quantity and time distribution of execution. Shapes named in the syllabus are **ramp-up** (steadily increasing load, for example one virtual user per minute), **ramp-down** (steadily decreasing), **steps** (instantaneous changes, for example adding a hundred virtual users every five minutes) and predefined distributions that mimic daily or seasonal cycles. The syllabus diagram builds a stress profile from a constant background load and a ramp to a higher level held for two hours, combined into a three-hour stress period.

*Worked example.* Goal: stress the order-search service.
- Profile 1: background load of 50 virtual users running "browse catalogue" for the whole 3-hour test.
- Profile 2: ramp-up of 150 "search and order" users at one new user every 20 seconds, so 150 x 20 s = 3,000 s = 50 minutes to reach the target; hold 90 minutes; ramp down.
- At peak the system sees 50 + 150 = 200 concurrent virtual users.
- Check: the 3-hour window holds 50 + 90 = 140 minutes plus the ramp-down of 40 minutes, so the ramp-down needs a rate of 150 / 40 = 3.75 users per minute.
*Try it.* Goal: spike test of a ticket site. Background 100 virtual users for the whole test (60 minutes). Spike: add 400 users at once at minute 20, hold 10 minutes, then drop to zero. Finish: draw the combined profile as a list of (minute range, users) and give the peak concurrency.

*Now alone.* Build a load profile for an endurance test of 8 hours: a daily-cycle distribution with a morning peak of 300 users at hour 2, a lunch trough of 100 at hour 5 and an afternoon peak of 250 at hour 7, starting and ending at 20 users. Give (hour, users) points and the peak.

### PTFL-4.2.5 Analyze throughput and concurrency when developing performance tests (K4) {#PTFL-4.2.5}
Syllabus objective [KB#1625].

System throughput is the number of transactions of a given type processed per unit of time (orders per hour, requests per second); distinguish it from network throughput. It defines the load. Teams often define load by the number of concurrent users because that number is easy to find and because tools define load that way, but without an operational profile (what each user does and how intensely) the user count is a poor measure. Workload modelling uses virtual users and think time, but processing time also counts and grows with load. The formula: **system throughput = virtual users / (processing time + think time)**. When processing time increases, throughput may drop sharply even though everything else is the same. Concurrency is the number of simultaneous threads or users; it matters because each parallel session may use its own resources, so equal throughput can use different resources. Test set-ups are usually closed systems (fixed population); many public systems are open (new users keep arriving even if the current ones wait).

*Worked example.* An online-banking test runs 200 virtual users; each does one transfer, the system takes 2 s to process and the user thinks for 8 s.
- Throughput = 200 / (2 + 8) = 20 transactions per second = 72,000 per hour.
- After a release processing time rises to 12 s under the same load: throughput = 200 / (12 + 8) = 10 transactions per second. Same users, same think time, half the work: a report that said only "200 users" would hide this.
- The syllabus's own illustration: 500 users each running a short query once a minute is 30,000 queries per hour; the same 500 users running one query per hour is 500 per hour, a 60-times difference from an identical user count.
- Define load by throughput and operational profile, not by head-count. (Practitioners know this identity as Little's Law; the name is not in the syllabus.)
*Try it.* A test uses 300 virtual users, processing time 3 s and think time 12 s. Finish: system throughput per second and per hour, then the throughput if processing time doubles.

*Now alone.* Operations want 36,000 transactions per hour with a think time of 15 s and an expected processing time of 5 s. Compute the number of virtual users needed, and the number if processing time degrades to 10 s.

### PTFL-4.2.6 Understand the basic structure of a performance test script (K2) {#PTFL-4.2.6}
Syllabus objective [KB#1626].

A script simulates a user or component activity that contributes load: it issues requests to the server in the proper order and at a given pace. Ways to create one depend on the load-generation approach: **record at protocol level** and play back after parameterising and documenting (scalable and maintainable, but parameterising takes time); **record at GUI level** (one client captured with a test execution tool and replayed to represent many); **program** it with protocol requests, GUI actions or API calls (the exact request sequence must be determined, which is not trivial). Overall structure: an **initialisation** section, **main** sections that may run many times, and a **clean-up** section. **Data collection:** put timers around a meaningful unit of logical work such as "add item to order"; protocol-level scripts measure server and network time only, GUI scripts measure end-to-end time. **Result verification and error handling:** default tool checks are minimal (often just the HTTP code), so add checks of what the response actually contains, verify indirectly (for example in the database) and implement clean-up after errors. **Synchronization points** make virtual users wait for each other so an action occurs concurrently. A script is software: test and quality-assure it with the whole range of input data.

### PTFL-4.2.7 Implement performance test scripts consistent with the plan and load profiles (K3) {#PTFL-4.2.7}
Syllabus objective [KB#1627].

Scripts are built from the plan and the load profiles, in an IDE or script editor, usually for one operational profile (several can be combined with conditions). Recording gives an exact copy of what the real system does; programming relies on knowing the request sequence. After protocol-level recording, replace recorded context identifiers (a session or user id returned at login) with variables extracted from the responses: this is **correlation**, a part of parameterisation (the word has nothing to do with the statistical meaning), and missing or wrong correlation is the main reason recorded scripts fail on playback. Running many virtual users with the same user name and data gives misleading results: data gets cached (too good) or locked (too bad). So **parameterise** the data from a list that is different enough, and insert or adjust think times so the number of requests matches the operational profile and throughput. Some data must be unique for the test to run twice (an order name). Scripts for separate operational profiles are combined into a scenario that implements the whole load profile: how many users start with each script, when and with which parameters.

*Worked example.* A runnable stand-alone sketch (Python standard library only, with its own local server so it needs no outside target; output differs per run). It shows the structure of the syllabus: initialisation, main section, clean-up, parameterised users, correlation of a session value, timers around each logical step, a content check beyond the HTTP code, think time.
```python
import http.server, json, threading, time, urllib.request, statistics, random

class App(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        time.sleep(0.02 + random.random() * 0.03)                       # simulated processing time
        if self.path.startswith("/login"):
            body = {"session": "S-" + self.path.split("=")[1]}         # dynamic value to correlate
        else:
            body = {"ok": self.path.split("session=")[1].startswith("S-")}
        data = json.dumps(body).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

def call(base, path):
    t0 = time.perf_counter()
    with urllib.request.urlopen(base + path) as r:
        body = json.load(r)
    return body, time.perf_counter() - t0

def virtual_user(base, user, think, timings, failures):
    login, t1 = call(base, f"/login?user={user}")                       # parameterised user name
    timings["login"].append(t1)
    time.sleep(think)                                                   # think time
    res, t2 = call(base, f"/order?session={login['session']}")          # correlation
    timings["order"].append(t2)
    if not res.get("ok"):                                               # check beyond the status code
        failures.append(user)

def run(vus=20, think=0.1):
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), App)     # initialisation
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"
    timings, failures = {"login": [], "order": []}, []
    users = [f"user{i:03d}" for i in range(vus)]
    threads = [threading.Thread(target=virtual_user, args=(base, u, think, timings, failures)) for u in users]
    [t.start() for t in threads]; [t.join() for t in threads]           # main section, many users
    server.shutdown(); server.server_close()                            # clean-up
    return timings, failures

timings, failures = run()
for name, xs in timings.items():
    xs = sorted(xs)
    print(name, "n =", len(xs), "median ms =", round(statistics.median(xs) * 1000), "p90 ms =", round(xs[int(0.9 * len(xs)) - 1] * 1000))
assert not failures
```
*Try it.* The sketch uses 20 users and a think time of 0.1 s. Finish: change it so that each user does the order step twice with a different item id per step, and say which line must change to keep every value unique per virtual user.

*Now alone.* A recorded script fails on the second run with "order name already exists", and on playback every user gets "not logged in". Name the two scripting defects, the fix for each, and one check you would add.

### PTFL-4.2.8 Understand the activities involved in preparing for performance test execution (K2) {#PTFL-4.2.8}
Syllabus objective [KB#1628].

Preparation means setting up the system under test, deploying the environment, and setting up load generation and monitoring tools so that all needed information is collected. The environment should be as close to production as possible; if it is not, understand the differences and how results will be projected. Performance is a non-linear function of the environment, so the further it is from production, the less reliable the projections. The most important parts are the data (size and structure change results dramatically), hardware and software configuration, and network configuration. Restore changed data before the next cycle. If a part is unavailable (a credit-card processor, say), use a stub or service virtualisation. Deployment options: internal labs, cloud infrastructure (IaaS), or load generation as a service (SaaS). An isolated lab suits measuring small effects of an optimisation; the cloud suits end-to-end load and short, cost-limited tests. Configure to the test objective (for example adjust memory parameters if test machines are smaller). Emulate networks for mobile systems and place load generators near users for global systems. Monitor the load generators themselves. Validate the set-up with a controlled run and check that logging and monitors work.

### PTFL-4.3.1 Understand the principal activities in running performance test scripts (K2) {#PTFL-4.3.1}
Syllabus objective [KB#1629].

Execution generates load according to the load profile, monitors all parts of the environment and keeps all results. Tests usually focus on a **steady state**; getting there is the ramp-up and finishing is the ramp-down. Transient states (many users logging in, spike tests) need careful monitoring because averages can mislead. During ramp-up use incremental load states; at steady state check that load and responses are stable. Specify how failures are handled (a user should log out on failure so resources are released). Start stand-alone monitors and log analysis separately and time-synchronise every tool. Watch the console and real-time logs so an expensive test that goes wrong is stopped or adjusted. To verify a protocol-level load test, run functional GUI scripts or manual flows in parallel: reported times should differ only by the client-side time. In CI, checks must be automatic, with alerts on deviations; this is easier for regression performance tests than for exploratory or very large tests.

### PTFL-4.4.1 Analyze and report performance test results and implications (K4) {#PTFL-4.4.1}
Syllabus objective [KB#1630].

Compare data with the test objective first, then draw conclusions and recommend actions (change hardware, software or network). The data to analyse, in order: **status of virtual users first** (did they complete their tasks? errors taint all other data); **transaction response time** (minimum, maximum, average, a high percentile: the average can be skewed by outliers and the percentile is often the goal; requiring full compliance with every objective is not recommended because the resources needed may be large for a minor effect on users); **transactions per second** (system throughput); **transaction failures** (a failed transaction is far faster than a complete one, so it invalidates transactions per second); **hits per second**; **network throughput** in bits per second; **HTTP responses** by code. Techniques include comparing with requirements, trends, statistical quality control, finding errors, comparing with earlier results and checking components. Correlating metrics shows where degradation starts (at what transaction rate CPU reached its limit). Analysis supports finding the root cause; a confirmation test shows whether the fix worked. A report contains an executive summary, test results (summary, baseline test, a high-level architecture diagram, detailed tables and charts), test logs (date and time, duration, scripts, data files, configuration, average and peak CPU and RAM, notes, defects) and recommendations (technical changes, areas for further analysis, extra monitoring).

*Worked example.* A checkout transaction runs 20 times. Response times in seconds, sorted: 0.8, 0.9, 1.0, 1.0, 1.1, 1.1, 1.2, 1.2, 1.3, 1.4, 1.5, 1.5, 1.6, 1.7, 1.8, 2.0, 2.1, 2.4, 6.5, 9.0.
- Average = 41.1 / 20 = 2.06 s. Median = (1.4 + 1.5) / 2 = 1.45 s. Maximum = 9.0 s.
- 90th percentile (nearest rank: the 18th of 20 values) = 2.4 s.
- The average is 42% above the median because of two outliers, so it describes nobody's experience. The 90th percentile is a better goal, but note what it hides: two of twenty users (10%) waited more than 6 s. Report the percentile and the maximum, and investigate the tail.
- Failed transactions: if 5 of the 20 had failed instantly at 0.1 s, the average would fall and transactions per second would rise, which is why failures are checked before response times.
*Try it.* Ten response times in seconds: 1.0, 1.1, 1.2, 1.2, 1.3, 1.4, 1.5, 1.6, 3.9, 8.0. Finish: average, median, the 90th percentile by nearest rank, and one sentence for the report.

*Now alone.* A test report says "average 1.1 s, throughput 50 transactions per second, CPU 40%, so we pass the 2 s goal for 90% of users" while 12% of virtual users failed. List what is wrong with the report in the order you would examine the data, and give two recommendations.

**Chapter 5: Tools (90 minutes) [KB#239]; exam: 3 questions, K1 = 0, K2 = 2, K3 = 0, K4 = 1 [KB#1909]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Load generator / load management console | The generator creates the virtual clients and collects metrics; the console starts and stops them, aggregates metrics and shows reports. |
| Load generator / monitoring tool | The generator creates load; the monitoring tool supervises the system (and the generator itself) while it runs. |
| Seat or site licence / pay-as-you-go / open source | Full ownership with fixed cost; cloud usage-based cost; free to use in a defined environment, but all models cost time and training. |
| Compatibility / scalability / understandability / monitoring | Protocols, interfaces and platforms; number of simulated users and points of presence; skill needed; sufficiency and correlation of monitoring. |

### PTFL-5.1.1 Understand how tools support performance testing (K2) {#PTFL-5.1.1}
Syllabus objective [KB#1631].

Three kinds of tool. **Load generators** (through an IDE, script editor or tool suite) create and run many client instances following an operational profile, and collect metrics; to be realistic they often need several points of presence so the load does not come from one network (intermediate hops can skew results). The **load management console** starts and stops the generators, aggregates metrics from the defined transactions and shows reports and graphs for analysis. **Monitoring tools** run alongside the system under test, supervise and record its behaviour (web-server queues, memory, disk space), support root-cause analysis and can also watch production and the load generator itself. Licence models: seat or site licence with full ownership, cloud pay-as-you-go and open source; each has a cost structure and learning the tool takes time and budget.

### PTFL-5.2.1 Evaluate the suitability of performance testing tools in a given project scenario (K4) {#PTFL-5.2.1}
Syllabus objective [KB#1632].

Choose a tool for the organisation, not only for one project, against four factors. **Compatibility:** the protocols the system uses, interfaces to external components (such as CI) and platforms. **Scalability:** the maximum number of licences, load-generation hardware needs and the ability to generate load from several points of presence. **Understandability:** the technical knowledge required; unskilled use configures tests wrongly and gives inaccurate results, so complex scenarios need people with the right skills. **Monitoring:** is the tool's monitoring sufficient, can other tools supplement it, can it be correlated with the defined transactions, and can a separate monitoring stack watch production too?

*Worked example.* Scenario: a mobile banking back end (REST over HTTPS), 5,000 virtual users from two regions, a team that knows Python, CI on a cloud runner.
- Tool A (open source, scripts in code): protocol REST and HTTPS fit; scales by adding generators; understandability is good for this team; monitoring is weak, so add a monitoring stack. Verdict: suitable.
- Tool B (commercial, GUI recorder, limited to 1,000 virtual users per licence): protocol fit, but 5 licences are needed for the load; skills fit a record-and-replay approach; built-in monitoring correlates with transactions. Verdict: suitable but costly; check the licence model.
- Tool C (desktop recorder for a legacy protocol): fails compatibility. Verdict: not suitable.
*Try it.* A mainframe-fronted insurance portal uses a message-queue protocol and needs load from three countries. Tool X supports HTTP only and runs on one machine; Tool Y supports queues and distributed generators but needs scripting skill the team lacks. Finish: score both tools on the four factors and state the decision and the follow-up action.

*Now alone.* Evaluate an open-source tool and a cloud SaaS load service for a public marketing site with a weekly campaign spike, a team of two testers and no budget for licences. State the factor that decides and one risk you accept.

## 5. How it is done in practice — step by step
A first-week procedure for a performance test of one service, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Get stakeholder objectives | interviews with users, business and technical staff | a list of user-based and technical objectives, each with a measurable criterion | every objective names a transaction, a metric and a target |
| 2. Write the performance test plan | the objectives, system facts, risks | a plan with objective, acceptance criteria, data, environment, tools and risks | each acceptance criterion ties to an objective, an SLA or a baseline |
| 3. Build operational profiles | logs, user stories, interviews | roles, tasks and rates per unit of time | the profiles are reviewed by the product owner |
| 4. Build load profiles | operational profiles and the test type | ramp, hold and ramp-down per profile; peak concurrency | the throughput formula gives the planned rate |
| 5. Script and parameterise | the load profiles, the protocol | scripts with timers, checks, correlation, parameter data and think time | one script runs alone with several different users |
| 6. Prepare the environment | the plan and scripts | deployed system, load generators, monitors, restored data | a short controlled run completes and all monitors record |
| 7. Run the baseline, then planned tests | scripts and environment | a log per run: time, duration, scripts, data, configuration | one variable changed per run and every run is logged |
| 8. Analyse | results and monitor data | status of users, response times, throughput, failures, correlation with resources, the bottleneck | virtual-user completion was examined before everything else |
| 9. Report and confirm | the analysis | summary, results, logs and recommendations; a confirmation test after a fix | each recommendation has evidence, and the fix is re-tested |

Tools that fit: an open-source load tool or a commercial suite as generator and console, a monitoring stack for server metrics, and a tracker for defects and recommendations.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** A mid-size online ticket seller ("TixNow", fictional) opens sales for a stadium concert. Previous sales peaked at a few hundred concurrent users; marketing expects many thousands in the first minute. The only evidence so far is "the site was fine at the last sale", nobody has a target response time, and the staging database holds a small fraction of production volume.

*Worked example.* The story run through the nine steps of section 5 (all figures illustrative):
1. **Objectives.** With the product owner and operations: the 90th percentile of "reserve seat" at most 2 s, error rate below 1%, 5,000 users arriving within 60 seconds. Done when: each has a transaction, a metric and a target.
2. **Plan.** Baseline from the last sale (90th percentile 1.4 s at 800 users). Test data: production data copied and masked at full volume, because small data sets mislead. A payment-provider stub (service virtualisation). Static review found a seat-reservation query with no index on the event column.
3. **Operational profiles.** "Browse" 70% of users and "reserve and pay" 30%.
4. **Load profile.** A spike: a step to 5,000 users within 60 seconds, held 10 minutes, ramp-down. Throughput check: 5,000 / (2 s + 8 s think) = 500 transactions per second expected.
5. **Scripts.** Protocol-level scripts with correlation of the seat token, parameterised accounts, timers on "reserve seat".
6. **Environment.** Cloud copy at production size; generators monitored; controlled 100-user run passes.
7. **Run.** Baseline, then the spike test, one change at a time.
8. **Analyse.** All virtual users completed. At about 3,200 users the 90th percentile of "reserve seat" climbs from 1.4 s to 11 s while app-tier CPU stays under 60%, but database connections are exhausted: a pool of 100 connections is the bottleneck, not CPU.
9. **Report and confirm.** Recommendation: add the index and raise the pool. Confirmation test: 90th percentile 1.9 s at 5,000 users.

**Outcome (scenario figures).** Failed reservations in the rehearsal fell from about one in seven to well under one in a hundred; on sale day no incident was raised.

**Lesson.** The average CPU graph said "healthy"; only correlating response-time percentiles with the connection pool showed the real limit, which is exactly the syllabus point that raw results can hide a failure.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Defining load as a number of users | The tool asks for a user count | Define throughput and operational profile; use the formula | Nobody can say how often each user acts |
| Reporting only the average | It is one number and easy to graph | Report percentile, maximum and the tail; compare with the median | The average looks fine but support calls arrive |
| Testing on a tiny database | Production data is hard to copy | Use full-size masked data; document differences | Queries are suddenly fast in test |
| No baseline | Nobody ran the system before the change | Record a baseline test first | "Is this slower?" cannot be answered |
| The load generator is the bottleneck | The generator has its own CPU or network limit | Monitor the generators; add generators | Flat throughput with an idle server |
| Ignoring failed transactions | Failures are quick, which flatters response time | Check virtual-user status and failures first | Throughput rises while the error count rises |
| Running one big test | Time pressure | Iterate: baseline, one change, re-run | You cannot say which change helped |
| Same user and data for every virtual user | Playback of a recording is easy | Parameterise users and data; correlate dynamic values | Everything is cached, or everything waits on locks |
| Late performance testing | "We will do it before release" | Static reviews and early dynamic tests; early iterations in Agile | Design reviews never mention performance |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** the difference between response time, throughput and resource utilization and who owns each, then the throughput formula. Everything else hangs on these.

**Practise this week:** run the script in the objective on implementing scripts, then change the number of users and the think time and read the percentile output. Compute the percentile by hand for a list of values, like the worked example, so the tool's number is not magic. Ask for the production access-log numbers to build an operational profile.

**A mistake juniors make:** they report "the site handled a thousand users" with no profile, no think time and no error rate. A number without its profile is not a result.

**How to show this at work:** bring a one-page performance test plan to the next planning session with two measurable acceptance criteria and a baseline, and offer to run the confirmation test after the fix.

## 9. Exam preparation
Format: 40 questions, 40 points, pass at 26, 90 minutes, 25 percent extra time for non-native candidates [KB#230] [KB#231] [KB#232] [KB#233]. That is 2.25 minutes a question [calc].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes: hours = 30 x chapter minutes / 875, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Basic concepts | 2 [calc] | the seven types, load generation options, failure modes |
| 2 Measurement | 2 [calc] | metrics per stakeholder, the three sources, hidden failures |
| 3 Lifecycle | 7 [calc] | architecture risks, risk analysis steps, activities per lifecycle |
| 4 Tasks | 16 [calc] | compute throughput, percentiles and load profiles by hand; plan, scripts, preparation, reporting |
| 5 Tools | 3 [calc] | tool kinds, licence models, the four selection factors |

**Spaced calendar, seven weeks** (our suggestion). New material follows the table above, so the study hours add up to 30 [calc]. Recall cells of 15 minutes are taken from the week's hours: redo the closed-book Recall prompts of a chapter one, three, seven and fourteen days after you first studied it [calc].

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 4 [calc] | chapters 1 and 2 | the chapter 1 prompts on the days named above | none |
| 2 | 7 [calc] | chapter 3 | chapters 1 and 2 | the Try it blocks of chapter 3 |
| 3 | 6 [calc] | chapter 4, part A: objectives, plan, presentation, protocols, transactions, operational profiles | chapter 3, then chapters 1 and 2 | the Try it blocks |
| 4 | 6 [calc] | chapter 4, part B: load profiles, throughput and concurrency, script structure, implementing scripts | chapter 4 part A, then chapter 3 | the Try it blocks |
| 5 | 4 [calc] | chapter 4, part C: preparation, execution, analysis and reporting | chapter 4 parts A and B | the Now alone blocks |
| 6 | 3 [calc] | chapter 5 | chapters 1 to 4, mixed | the Now alone blocks |
| 7 | 4 [calc] | none | the prompts of your weakest three chapters | the practice bank as a timed mock, then review every error |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-pt-__ | PTFL-_.__ | | |

**Ready when:** the mock scores at least 32 of 40 [calc] (80%, because this bank is easier than the real exam, so we ask for more than the pass mark), twice, a week apart if you can rebuild the order of the items, and no objective has two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** "Which is NOT...", "BEST describes", "MOST likely". K4 items give a scenario with numbers: read every number and compute before looking at the options. Pairs that are swapped on purpose are in the often-confused tables: stress and spike, load and capacity, operational and load profile, system and network throughput, parameterization and correlation.

Practice: the original practice bank is one mock of forty items with the same chapter and K-level split as the exam table [KB#1905] [KB#1906] [KB#1907] [KB#1908] [KB#1909], in practice/ct-pt.md; its key and the reason for every wrong option are apart in practice/ct-pt.key.md. The official sample exam is listed on the ISTQB page ("ISTQB CT-PT Sample Exam A- Questions v1.3" [KB#228]); link only, we do not copy it: https://istqb.org/?sdm_process_download=1&download_id=3592

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A test uses 300 virtual users, processing time 3 s and think time 12 s. What is the system throughput? a) 15 per second   b) 20 per second   c) 25 per second   d) 100 per second

*Try it.* Taster 2. A team reports "average response time 1.1 s, so we meet the 2 s goal for 90% of users". What is wrong? a) nothing, the average proves it   b) the average says nothing about the 90th percentile, which must be computed from the distribution   c) the goal should be the maximum   d) response time cannot be measured

*Try it.* Taster 3. Which finding most strongly suggests a memory leak? a) slow at all load levels   b) slow only at the highest user count   c) response time degrading steadily over a long run at constant load   d) errors only when the load ramps up

*Try it.* Taster 4. Why does a failed transaction make a transactions-per-second figure unreliable? a) it uses more network   b) it takes far less time than a complete one, so it inflates the rate   c) it is never counted   d) it locks the database

*Try it.* Taster 5. A tester runs the load generators on a laptop and sees flat throughput with an idle server. Which is the most likely cause and check? a) a database defect; read the slow-query log   b) the generator is saturated; monitor the generator's CPU and network and add generators   c) the network is too fast   d) the think time is too long, so remove it

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. 300 / (3 + 12) = 20 [calc].
- 2: b. The average can be skewed by outliers; the 90th percentile must be computed.
- 3: c. Degraded response over time is the failure mode with memory leaks as a typical cause.
- 4: b. A failed transaction takes far less time, so counting it inflates the rate.
- 5: b. A saturated load generator caps the load while the server idles; monitor the generators.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- PTFL-3.3.1: Try it: categories client-server, multi-tier, mainframe batch; for instance R1 peak overload of the app servers (likelihood 4, impact 5, level 20, analyse at planning), R2 batch import overrunning into online hours (likelihood 3, impact 4, level 12, analyse at design). Now alone: any four risks with levels, such as weak ward Wi-Fi (mobile), cluster saturation (multi-tier), notification service latency (cloud), battery drain (mobile); a residual risk stated as a share of requests beyond a threshold.
- PTFL-3.4.1: Try it: the customer owns validation; requirements (performance criteria in the acceptance criteria), configuration (check sizing), system test (realistic load on the production-like environment), acceptance (validate against the original needs); the contract for the customised report must state the performance requirements and acceptance criteria. Now alone: release planning lists the risks; the pipeline runs small build-level tests against a baseline; the monthly session runs the full load and endurance tests; do not automate the long endurance test in CI.
- PTFL-4.1.1: Try it: user-based "searching a restaurant responds within 3 s for 90% of requests at the lunch peak"; business "no more than 1% abandoned orders during the promotion"; technical "memory stays under 75% at 20,000 extra users; find the break point"; questions: what is the baseline and which transactions. Now alone: user-based (page loads within 3 s at 90th percentile), technical (find the concurrent-user limit before errors), business (zero failed logins during the reading week).
- PTFL-4.1.2: Try it: acceptance criteria tied to the peak-season baseline; masked production-size data; an environment smaller than production with a stated extrapolation; a risk such as an unsimulated mainframe interface. Now alone: a plan with the parts of the syllabus outline, quantified criteria and a spike test type.
- PTFL-4.1.3: Try it: first message the risk and cost of an unplanned failure, quantify the risk, show the cost against representativeness. Now alone: decision on lending the servers, dates, the risk to the other teams, the repeatability.
- PTFL-4.2.3: Try it: payslips 1,440 per hour = 24 per minute; leave 720 per hour = 12 per minute; reports 240 per hour = 4 per minute, singled out for heavy queries. Now alone: browsers 450 per hour, add-and-leave about 300 per hour, buyers about 150 per hour, staff price update 2 per hour; roles shopper and staff.
- PTFL-4.2.4: Try it: minutes 0 to 20 have 100 users; minutes 20 to 30 have 500; minutes 30 to 60 have 100 again; peak 500. Now alone: (0, 20), (2, 300), (5, 100), (7, 250), (8, 20); peak 300.
- PTFL-4.2.5: Try it: 300 / 15 = 20 per second = 72,000 per hour; at double processing time 300 / (6 + 12) = about 16.7 per second. Now alone: 36,000 per hour is 10 per second, so users = 10 x (15 + 5) = 200; at 10 s processing 10 x 25 = 250.
- PTFL-4.2.7: Try it: loop the order step twice and build the item id from the user index and the loop count (the line that builds the path); Now alone: the order name was not parameterised (make it unique per user and run) and the session id was not correlated (extract it from the login response); add a content check of the confirmation text.
- PTFL-4.4.1: Try it: average 2.22 s, median 1.35 s, 90th percentile (9th of 10 values) 3.9 s; the mean is skewed by the 8.0 s outlier and the tail should be investigated. Now alone: first the virtual-user failure (12% failed), then response times (the average hides the tail), then transaction failures invalidate the throughput; recommend a rerun after fixing the failures and reporting percentile and maximum.
- PTFL-5.2.1: Try it: Tool Y fits compatibility and scalability, Tool X fails both; training is the follow-up for understandability; decision Y with a training plan. Now alone: the deciding factor is understandability or scalability for two testers and a spike; accept a risk such as a learning curve or generator limits.

## 10. Sources
1. ISTQB, Certified Tester Performance Testing (CT-PT) certification page — https://istqb.org/certifications/certified-tester-performance-testing-ct-pt/ — retrieved 2026-10-15 — supports [KB#225] [KB#228] [KB#229] [KB#230] [KB#231] [KB#232] [KB#233] [KB#243].
2. ISTQB, CT-PT Syllabus, Version 2018 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3591 — retrieved 2026-10-16 — supports [KB#226] [KB#234] [KB#235] [KB#236] [KB#237] [KB#238] [KB#239] [KB#242] [KB#244] and the 28 objective entries of section 3.
3. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1905] [KB#1906] [KB#1907] [KB#1908] [KB#1909], the chapter question counts of sections 3 and 4.
4. ISTQB, Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-15 — the exam figures of section 1.
5. ISTQB, CT-PT Sample Exam A, Questions v1.3 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3592 — retrieved 2026-10-16 — listed on the official page [KB#228].
6. Research checkpoint: research/ct-pt.md and the raw text research/_raw/ct-pt/ (the explanations follow the syllabus text; worked numbers were computed in this run; the script of the scripting objective was run once, see samples/ct-pt/vu_script.py).

## Recall sheet
Closed-book prompts, ten to twelve per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Basic Concepts** [KB#235]

- a) Name the seven types of performance testing.
- b) What separates stress testing from spike testing?
- c) Name the three sub-characteristics of performance efficiency.
- d) Name the five principles of performance testing in short.
- e) Why is static testing often more important for performance than for functional testing?
- f) Name the four ways to generate load.
- g) Which load-generation way is the most representative end to end, and what is its weakness?
- h) Name the four failure modes.
- i) What typically causes degraded response over time?
- j) Why are acceptance tests not mainly for finding performance defects?

**Chapter 2: Performance Measurement Fundamentals** [KB#236]

- a) Name the three metric environments.
- b) Which stakeholder cares most about response time, throughput and resource utilization?
- c) What is Goal-Question-Metric for?
- d) Why are results aggregated?
- e) Name the three sources of metrics.
- f) What is the probe effect?
- g) Why can raw results mislead?
- h) Why does performance testing often lack a test oracle?
- i) Name two operational metrics.

**Chapter 3: Performance Testing in the Software Lifecycle** [KB#237]

- a) Name the seven performance testing activities.
- b) Which activity defines control measures and checks exit criteria?
- c) Name four architectures with typical risks.
- d) Which architecture adds self-scaling features, and what is its risk?
- e) Name the four steps of the performance risk process.
- f) Who must take part in the risk analysis?
- g) Why must risk analysis be early and repeated?
- h) What must be in the acceptance criteria of a sequential project from the start?
- i) Name two concerns of performance tests in CI.
- j) Who validates performance of a COTS product?
- k) Why report residual risk concretely? [obj: PTFL-3.3.1] [KB#1616]

**Chapter 4: Performance Testing Tasks** [KB#238]

- a) What is the difference between user-based and technical objectives?
- b) Name six parts of a performance test plan.
- c) What does a baseline do?
- d) Name three differences between communicating with business and with technology stakeholders. [obj: PTFL-4.1.3] [KB#1620]
- e) Which OSI layers matter most in performance testing?
- f) Write the rule relating response time, think time and elapsed time.
- g) What are the three steps to identify operational profiles?
- h) Name four load profile shapes.
- i) Write the system throughput formula.
- j) What is the difference between a closed and an open system?
- k) Name the three sections of a script structure.
- l) What is correlation, and what happens without it?
- m) Why are the same user and data a problem?
- n) What is the steady state?
- o) Which data do you examine first when analysing results?
- p) Name the parts of a performance report.

**Chapter 5: Tools** [KB#239]

- a) Name the three tool types.
- b) What does the load management console do?
- c) Name the three licence models.
- d) Name the four selection factors.
- e) Why does understandability matter?
- f) What should you ask about a tool's monitoring?
- g) Why use several points of presence?

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#235]

a) load; stress; scalability; spike; endurance; concurrency; capacity; b) stress goes at or beyond the limits, spike is a sudden burst followed by a return to a steady state; c) time behaviour; resource utilization; capacity; d) aligned to stakeholder expectations; reproducible; understandable and comparable; on representative environments; affordable and in time; e) many critical defects are introduced in architecture and design; f) through the user interface; using crowds; via the API; using captured communication protocols; g) through the user interface; it is impractical for many users and fragile to UI changes; h) slow under all load levels; slow under moderate-to-heavy load; degraded over time; graceless error handling under heavy load; i) memory leaks, disk fragmentation, growth of repositories or databases; j) they build confidence and tune the system under real conditions

**Chapter 2** [KB#236]

a) technical; business; operational; b) users, business, and the system respectively; c) aligning metrics with performance goals; d) to show the big picture, identify trends and report understandably; e) performance test tools; monitoring tools; log analysis tools; f) the impact of collecting the metrics on the system's performance; g) failures can hide beneath apparently good overall figures; h) stakeholders are poor at stating performance requirements; i) backup time, restoration time or the time to raise an alert

**Chapter 3** [KB#237]

a) planning; monitoring and control; analysis; design; implementation; execution; completion; b) monitoring and control; c) single computer, multi-tier, mobile, mainframe (or any in the syllabus list); d) dynamic or cloud-based; misconfigured self-scaling; e) identify; assess; mitigate; manage; f) both business and technical stakeholders; g) late discovery of defects from early decisions is costly; h) the performance criteria; i) the environment on demand and choosing which tests to automate; j) the customer; k) a vague statement gives no idea of the mitigation done or the risk that remains

**Chapter 4** [KB#238]

a) user-based objectives concern satisfaction and business goals; technical ones concern scaling and degradation; b) objective; test objectives; system overview; types of testing; acceptance criteria; test data; system configuration; environment; tools; profiles; metrics; risks; c) compares current with previously achieved measurements; d) business: link risks to objectives, cost against representativeness, high-level plan; technology: load approach, set-up steps, shared-environment schedule; e) the session layer up to the application layer; f) transaction response time plus think time equals the elapsed time; g) identify the data; gather it; construct the profiles; h) ramp-up; ramp-down; steps; predefined distributions; i) system throughput = virtual users / (processing time + think time); j) a closed system has a fixed population; in an open system new users keep arriving; k) initialisation; main sections; clean-up; l) replacing recorded dynamic identifiers with values from responses; the recorded script fails on playback; m) caching makes results too good and locks make them too bad; n) the stage when all users are active and behaviour is stable; o) the status of the virtual users; p) executive summary; test results; test logs; recommendations

**Chapter 5** [KB#239]

a) load generators; load management console; monitoring tools; b) starts and stops generators, aggregates metrics and shows reports; c) seat or site licence; cloud pay-as-you-go; open source; d) compatibility; scalability; understandability; monitoring; e) unskilled use configures tests wrongly and gives inaccurate results; f) whether it is sufficient, whether other tools can supplement it and whether it correlates with transactions; g) so the load does not come from a single network, which adds realism
