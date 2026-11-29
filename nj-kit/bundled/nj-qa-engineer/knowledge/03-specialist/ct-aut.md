# Certified Tester Automotive Software Tester (CT-AuT) — v2.1.1

> **Status:** the ISTQB page offers the syllabus v2.1.1 as a download [KB#750]; the syllabus is dated 2025/12/21 (an errata release for issues found in the German localization of v2.1) [KB#749]. Whether it is the current product is not confirmed: no official text read says "current" in words, so re-check before booking. The product name is "Certified Tester Automotive Software Tester (CT-AuT)" [KB#746] and the syllabus title is "Certified Tester Automotive Software Tester Syllabus" [KB#747].
> **Level:** a specialist certification that requires CTFL [KB#751] [KB#770]; no verified entry prints a level word for the certificate itself, so a formal level label is **not confirmed**   ·   **Last checked:** 2026-10-16
>
> **By the end you can**
> - recall the exam facts: 40 questions, 40 points, pass mark 26, 60 minutes [KB#752] [KB#753] [KB#754] [KB#755]
> - explain how standards, the six lifecycle stages and the release process shape automotive testing (K1, K2)
> - explain the two dimensions, capability levels and test-specific processes of ASPICE, and use verification measures for software unit verification (K1, K2, K3)
> - explain functional safety, the safety lifecycle and ASIL, and use the method tables of ISO 26262 [KB#1445] (K1, K2, K3)
> - recall AUTOSAR objectives and compare ASPICE, ISO 26262 and CTFL test levels [KB#1449] (K1, K2)
> - explain closed-loop against open-loop systems and the MiL, SiL and HiL test environments, and assign tests to them (K1, K2, K3)
> - explain MISRA-C, apply a requirements review with ISO 29148 characteristics [KB#1464] and design MC/DC tests (K2, K3)
> - explain back-to-back and fault injection testing, recall requirements-based testing and choose techniques by context (K1, K2, K3)

## 1. At a glance

| Item | Value | Source |
|---|---|---|
| Official code / version / release date | Certified Tester Automotive Software Tester (CT-AuT) · syllabus v2.1.1 · dated 2025/12/21 (errata release) | [KB#746] [KB#748] [KB#749] |
| Prerequisite | Certified Tester Foundation Level (CTFL); the syllabus states it shall be obtained before the exam | [KB#751] [KB#770] |
| Exam | 40 questions · 40 points · pass mark 26 · 60 minutes, plus 25% extra time for non-native-language candidates | [KB#752] [KB#753] [KB#754] [KB#755] |
| Questions by cognitive level | K1 = 14, K2 = 19, K3 = 7, K4 = 0 (total 40) | [KB#1934] |
| Pass rule | 26 / 40 = 65% [calc]; the ISTQB Exam Structures and Rules ask for at least 65% | [KB#535] [calc] |
| Training time | at least 12 hours of instruction for accredited courses; the four chapters add up to 30 + 300 + 160 + 230 = 720 minutes = 12 hours [calc] | [KB#763] [KB#758] [KB#759] [KB#760] [KB#761] |
| Chapters with examinable content | four; timing is given at chapter level only | [KB#757] [KB#769] |
| Business outcomes | not confirmed (the verified entry for them was withdrawn) | not confirmed |
| Cognitive levels used | K1, K2 and K3 only | [KB#768] |
| Learning objectives | 43, with a verified entry each (counted from section 3 [calc]): K1 = 21, K2 = 16, K3 = 6 [calc] | [calc] |
| Scope | testing E/E systems in the automotive environment on the basis of Automotive SPICE, ISO 26262, AUTOSAR and testing in virtual environments including XiL | [KB#767] |

Two numbers worth memorising: **26 of 40** [KB#754] [KB#752], and **only 7 of the 40 questions are K3** [KB#1934]. Chapter 2 alone is 18 of the 40 questions [KB#1931].

Not confirmed: the current or retired status of the product, a formal level label, the business outcomes, and which objectives share one official question group.

## 2. Who it is for, and how to study this page

A modern car runs dozens of electronic control units (ECUs) with millions of lines of software, and a defect can mean a recall, a lost contract or an injury. The industry therefore works under process standards (Automotive SPICE) and safety standards (ISO 26262) that decide how much and how rigorously you test [KB#767]. CT-AuT is for testers, test analysts, engineers and developers in automotive projects, and for anyone who works with vehicle makers and suppliers. For a fresh QA engineer it explains why automotive test plans differ from web test plans: tests run on models, software and hardware rigs before there is a car; the required rigour depends on a safety classification (ASIL); and every test must be traceable. Model-based testing, simulation environments, MC/DC coverage and fault injection also appear in medical, rail and aerospace software.

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape.
2. Work through the Core concepts section chapter by chapter. Each objective has its own heading with its id, so a bank item can point straight to it. The text after the first line of each objective is our reading of the syllabus, not its wording.
3. Do the Worked example, Try it and Now alone blocks with a pencil and check them against the answer key in section 9 only afterwards.
4. Sit the practice bank (practice/ct-aut.md) against the clock, log each error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book.

## 3. Syllabus map

The syllabus prints its objective ids as AuT-n.n; this book writes the prefix as AUT (AUT-n.n) because its checking tools accept only capital letters before the hyphen. The syllabus uses three cognitive levels: K1 Remember, K2 Understand, K3 Apply [KB#768]. The ids that the syllabus numbering skips (for example the informative sections) have no objective entry and are not examined as objectives.

| Ch. | Title | Minutes | Share of 720 [calc] | Exam questions | K split of the exam questions |
|---|---|---|---|---|---|
| 1 | Introduction to Automotive Software Testing | 30 [KB#758] | 4.2% [calc] | 3 [KB#1930] | K1 = 2, K2 = 1, K3 = 0 [KB#1930] |
| 2 | Standards for the Testing of Electric/Electronic (E/E) Systems | 300 [KB#759] | 41.7% [calc] | 18 [KB#1931] | K1 = 6, K2 = 10, K3 = 2 [KB#1931] |
| 3 | Testing in a Virtual Environment | 160 [KB#760] | 22.2% [calc] | 13 [KB#1932] | K1 = 5, K2 = 6, K3 = 2 [KB#1932] |
| 4 | Static Testing and Dynamic Testing | 230 [KB#761] | 31.9% [calc] | 6 [KB#1933] | K1 = 1, K2 = 2, K3 = 3 [KB#1933] |

Shares are rounded to one decimal and add up to 100.0% [calc]. The chapter question counts add up to 40 and the K totals to K1 = 14, K2 = 19, K3 = 7 [calc], which equals the official totals row [KB#1934]. Chapter 2 holds 41.7% of the training minutes and 18 of the 40 questions [calc]; chapter 4 has 31.9% of the minutes but only 6 questions, and half of them are K3 [KB#1933].

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| AUT-1.1 | K2 | Explain and give examples of the challenges of automotive product development that arise from divergent project objectives and increasing product complexity | [KB#1470] |
| AUT-1.2 | K1 | Recall project aspects that are influenced by standards (e.g., time, cost, quality, project risks and product risks) | [KB#1428] |
| AUT-1.3 | K1 | Recall the six generic stages in the system lifecycle per ISO/IEC/IEEE 24748-1 | [KB#1429] |
| AUT-1.4 | K1 | Recall the role (i.e., contribution and collaboration) of the tester in the release process | [KB#1430] |
| AUT-2.1.1.1 | K1 | Recall the two dimensions of ASPICE | [KB#1431] |
| AUT-2.1.1.3 | K2 | Explain the capability levels 0 to 3 of ASPICE | [KB#1432] |
| AUT-2.1.2.1 | K1 | Recall the purpose of the test-specific processes of ASPICE | [KB#1433] |
| AUT-2.1.2.2 | K2 | Explain the meaning of the four rating levels and the capability indicators of ASPICE from the testing perspective | [KB#1434] |
| AUT-2.1.2.3 | K2 | Explain the requirements of ASPICE for a test strategy including the criteria for regression verification | [KB#1435] |
| AUT-2.1.2.4 | K1 | Recall the requirements of ASPICE for testware | [KB#1436] |
| AUT-2.1.2.5 | K3 | Use verification measures for software unit verification | [KB#1437] |
| AUT-2.1.2.6 | K2 | Explain the different traceability requirements of ASPICE from the testing perspective | [KB#1438] |
| AUT-2.2.1.1 | K2 | Explain the objective of functional safety for E/E systems | [KB#1439] |
| AUT-2.2.1.2 | K1 | Recall the testers’ contribution to the safety culture | [KB#1440] |
| AUT-2.2.2 | K2 | Discuss the role of the tester in the framework of the safety lifecycle per ISO 26262 | [KB#1441] |
| AUT-2.2.3.2 | K1 | Recall the parts of ISO 26262 that are relevant to the tester | [KB#1442] |
| AUT-2.2.4.1 | K1 | Recall the criticality levels of ASIL | [KB#1443] |
| AUT-2.2.4.2 | K2 | Explain the influence of ASIL on test techniques and test types for static testing and dynamic testing and the resulting test scope | [KB#1444] |
| AUT-2.2.5 | K3 | Use the method tables of ISO 26262 | [KB#1445] |
| AUT-2.3.1 | K1 | Recall the project objectives of AUTOSAR | [KB#1446] |
| AUT-2.3.3 | K1 | Recall the influence of AUTOSAR on the work of the tester | [KB#1447] |
| AUT-2.4.1 | K1 | Recall the different objectives of ASPICE and ISO 26262 | [KB#1448] |
| AUT-2.4.2 | K2 | Explain the differences between ASPICE and ISO 26262 and CTFL® regarding test levels | [KB#1449] |
| AUT-3.1.1 | K1 | Recall the motivation behind a test environment in automotive development | [KB#1450] |
| AUT-3.1.2 | K1 | Recall the general parts of an automotive specific test environment | [KB#1451] |
| AUT-3.1.3 | K2 | Recall the differences between closed-loop systems and open-loop systems | [KB#1452] |
| AUT-3.1.4 | K1 | Recall the essential functions, databases and protocols of an ECU | [KB#1453] |
| AUT-3.2.1.1 | K1 | Recall the structure of a MiL test environment | [KB#1454] |
| AUT-3.2.1.2 | K2 | Explain the application area and the boundary conditions of a MiL test environment | [KB#1455] |
| AUT-3.2.2.1 | K1 | Recall the structure of a SiL test environment | [KB#1456] |
| AUT-3.2.2.2 | K1 | Recall the application areas and the boundary conditions of an SiL test environment | [KB#1457] |
| AUT-3.2.3.1 | K1 | Recall the structure of a HiL test environment | [KB#1458] |
| AUT-3.2.3.2 | K2 | Explain the application areas and the boundary conditions of a HiL test environment | [KB#1459] |
| AUT-3.2.4.1 | K2 | Summarize the advantages and disadvantages of testing using criteria for the XiL test environments | [KB#1460] |
| AUT-3.2.4.2 | K3 | Apply criteria for the assignment of a given extent of the test to one or more test environments | [KB#1461] |
| AUT-3.2.4.3 | K1 | Outline the XiL test environments in the V-model | [KB#1462] |
| AUT-4.1.1 | K2 | Explain the purpose and requirements of the MISRA-C guidelines with the help of examples | [KB#1463] |
| AUT-4.1.2 | K3 | Apply requirements review using quality characteristics of the ISO/IEC/IEEE 29148 standard that are relevant to testers | [KB#1464] |
| AUT-4.2.1 | K3 | Design test cases to achieve modified condition/decision testing coverage | [KB#1465] |
| AUT-4.2.2 | K2 | Explain the use of back-to-back testing by giving examples | [KB#1466] |
| AUT-4.2.3 | K2 | Explain fault injection testing by giving examples | [KB#1467] |
| AUT-4.2.4 | K1 | Recall the principles of requirements-based testing | [KB#1468] |
| AUT-4.2.5 | K3 | Apply context dependent criteria for the choice of suitable and necessary test techniques and test approaches | [KB#1469] |

## 4. Core concepts, explained

Each objective has its own heading with its id and level, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording; sentences that rest on a content entry carry its cite. Each syllabus chapter opens with its length, its exam share and an often-confused table: the exam swaps these pairs on purpose. The applied objectives (K3) carry a Worked example, a Try it and a Now alone block, in that order; the answers are in the Answer key of the Exam preparation section.

**Chapter 1: Introduction to Automotive Software Testing (30 minutes) [KB#758]; exam: 3 questions, K1 = 2, K2 = 1, K3 = 0 [KB#1930]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Concept stage / development stage | Concept: test planning for the test strategy and objectives; development: analysis to completion, which ensures quality [KB#2030]. |
| Production stage / utilization stage | Production: end of line testing; utilization: typically no test activities [KB#2030]. |
| Support stage / retirement stage | Support: maintenance testing; retirement: migration testing [KB#2030]. |
| Tester's release role / release decision | The tester informs with the final test report and a recommendation; the release is declared when goals are verified [KB#2031]. |

### AUT-1.1 Explain and give examples of the challenges of automotive product development that arise from divergent project objectives and increasing product complexity (K2) {#AUT-1.1}
Syllabus objective [KB#1470].

OEMs and suppliers launch more models more often under cost pressure, so they build several models as variants of one platform, which is far more complex to control than one model. The customer wants more functions, more configurations and the same or higher quality. Time, cost and scope compete, with quality often seen as part of scope, so development must become more efficient: shorter times despite more complexity and smaller budgets [KB#2033]. Example: one door-control ECU must serve many trim levels, each with its own configuration, and every variant needs evidence that the old functions still work.

### AUT-1.2 Recall project aspects that are influenced by standards (e.g., time, cost, quality, project risks and product risks) (K1) {#AUT-1.2}
Syllabus objective [KB#1428].

Standards raise the efficiency of processes (uniform naming, transparency, easier collaboration, reuse, consolidated best practice), help to find risks and defects early, are the basis for audits and are often part of contractual or regulatory provisions [KB#2032]. The syllabus names ISO 26262 and ASPICE as standardized processes and methods, and AUTOSAR as a standardized software architecture [KB#767].

### AUT-1.3 Recall the six generic stages in the system lifecycle per ISO/IEC/IEEE 24748-1 (K1) {#AUT-1.3}
Syllabus objective [KB#1429].

The six stages with their typical test activities are concept (test planning), development (test analysis, design, implementation, execution, monitoring, control and completion), production (end of line testing), utilization (typically no test activities), support (maintenance testing) and retirement (migration testing) [KB#2030]. The product development process often condenses them into three main stages, concept, development and production, where most testing and release work happens. Milestones with entry and exit criteria separate the stages.

### AUT-1.4 Recall the role (i.e., contribution and collaboration) of the tester in the release process (K1) {#AUT-1.4}
Syllabus objective [KB#1430].

A project declares a release once the goals are verified as achieved; the release item then has the maturity needed for its intended use. The tester feeds the decision with the final test report: tested items, evaluated quality characteristics, known defects, product metrics and information for a release recommendation against the exit criteria of the release level [KB#2031]. The tester also helps to prioritize changes and the order in which features are implemented.

**Chapter 2: Standards for the Testing of Electric/Electronic (E/E) Systems (300 minutes) [KB#759]; exam: 18 questions, K1 = 6, K2 = 10, K3 = 2 [KB#1931]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| ASPICE / ISO 26262 | ASPICE assesses the capability of the development process and does not depend on the ASIL; ISO 26262 avoids risks from failures and its requirements depend on the ASIL [KB#2054]. |
| Process dimension / capability dimension | Process dimension: the reference model of processes; capability dimension: process attributes that divide the capability levels [KB#2034]. |
| Capability level one / level two / level three | Performed (may be inconsistent) / managed (planned, supervised, reviewed) / established (standardized, findings used for improvement) [KB#2035]. |
| Rating N / P / L / F | None, Partly, Largely, Fully fulfilled; a level needs L or F [KB#2036]. |
| Vertical / horizontal traceability | Vertical: stakeholder requirements down to units; horizontal: development results to test specifications and results [KB#2041]. |
| Highly recommended / recommended / no recommendation | Must apply / apply or give a rationale / neither for nor against, and it never replaces a recommended method [KB#2048]. |
| Method with alternatives / method without alternatives | Choose and justify a combination of the lettered rows; all highly recommended methods are mandatory [KB#2051]. |
| ASIL / QM | ASIL A to D are safety relevant; requirements below ASIL A are often marked QM [KB#2046]. |
| "System" in ISO 26262 and ASPICE / "system" in CTFL | The first includes hardware; CTFL means software only [KB#2055]. |

### AUT-2.1.1.1 Recall the two dimensions of ASPICE (K1) {#AUT-2.1.1.1}
Syllabus objective [KB#1431].

The process dimension holds the process reference model: for each process its purpose, results, base practices and information items. The capability dimension holds process attributes (measurable characteristics) that divide the capability levels; the assessment of process capability rests on an ISO/IEC standard [KB#2034]. Together they let an assessor judge how capable each process is.

### AUT-2.1.1.3 Explain the capability levels 0 to 3 of ASPICE (K2) {#AUT-2.1.1.3}
Syllabus objective [KB#1432].

Level zero is the incomplete process, which is not implemented or does not reach its purpose. Level one is the performed process: it achieves its purpose but maybe inconsistently. Level two is the managed process: the project plans and supervises the test process, defines requirements for work products, and has them reviewed and approved. Level three is the established process: a standardized process whose findings feed improvement, for example an organizational test strategy that the test manager keeps developing [KB#2035]. Levels four and five are currently not in the focus of the automotive industry.

### AUT-2.1.2.1 Recall the purpose of the test-specific processes of ASPICE (K1) {#AUT-2.1.2.1}
Syllabus objective [KB#1433].

ASPICE has verification processes for software and for the system: software unit verification (SWE.4) checks the software units against the detailed design, software component verification and integration verification (SWE.5) checks the integrated software against the architecture, software verification (SWE.6) checks it against the software requirements, system integration and integration verification (SYS.4) checks the integrated system against the system architecture and system verification (SYS.5) checks it against the system requirements [KB#2037].

### AUT-2.1.2.2 Explain the meaning of the four rating levels and the capability indicators of ASPICE from the testing perspective (K2) {#AUT-2.1.2.2}
Syllabus objective [KB#1434].

The assessor judges process attributes (for example process performance, performance management, work product management, process definition and process deployment) through indicators: base practices and information items, plus generic practices. The fulfilment of each indicator is rated N (None) from 0% up to 15%, P (Partly) above 15% up to 50%, L (Largely) above 50% up to 85% and F (Fully) above 85% up to 100%. A process reaches a capability level only if the indicators are largely or fully fulfilled [KB#2036]. From the testing view: the tester follows the test process (performance), plans and controls the test activities (management) and checks the quality of the testware (work product management).

### AUT-2.1.2.3 Explain the requirements of ASPICE for a test strategy including the criteria for regression verification (K2) {#AUT-2.1.2.3}
Syllabus objective [KB#1435].

ASPICE requires a test strategy for every test process starting with capability level two, and the criteria for regression verification are an essential part of it [KB#2038]. The test manager develops it in test planning from test guidelines, project objectives and contractual and regulatory requirements. Because test environments at higher levels are far more expensive (prototype hardware), the strategy states the level-specific test environments and which tests run where. Regression criteria define the objective and approach for choosing regression tests, for example risk-based with an impact analysis, or simply all automated tests for each release.

### AUT-2.1.2.4 Recall the requirements of ASPICE for testware (K1) {#AUT-2.1.2.4}
Syllabus objective [KB#1436].

ASPICE does not impose requirements on testware itself. It requires documentation of two information items: verification measures (simulations, dynamic tests, static tests), typically documented in a test plan, and verification results (logs, test reports, defect reports) [KB#2039]. Characteristics of each information item serve as objective indicators that the process was executed.

### AUT-2.1.2.5 Use verification measures for software unit verification (K3) {#AUT-2.1.2.5}
Syllabus objective [KB#1437].

For software unit verification the tester defines verification measures that show how evidence is provided that a unit meets its detailed design and its functional and non-functional requirements. Typical measures are unit test cases with test data, tool-supported static analysis against coding guidelines such as MISRA-C, and reviews for the parts that static analysis cannot assess. A change to a unit also needs regression verification: the changed code, confirmation testing and the repeated static and dynamic verification of the unchanged parts [KB#2040].

*Worked example.* Unit: the function `limitSpeed(rain, speed)` of a wiper controller; the detailed design says the wiper speed stage is 0 without rain (value 0), 1 for light rain (values 1 to 49) and 2 for heavy rain (50 and above).
- Dynamic measure: unit tests with data. Values 0, 1, 49 and 50 give the stages 0, 1, 1 and 2; one more value of 80 gives stage 2.
- Static measure: a static analysis run for MISRA-C compliance; 2 findings are rated advisory and accepted, 0 required findings remain.
- Review measure: a review of the part of the design that says "gentle on the glass", which no tool can judge.
- A developer changes the threshold from 50 to 60: verify the changed line (new boundary tests 59 and 60), confirm the old failure test, and repeat the static analysis and the unit tests of the unchanged functions.

*Try it.* Unit: `isDoorLocked(state, speed)` locks all doors when speed is above 15 km/h. First step done for you: dynamic measure = unit tests with the boundary values 15 and 16. Finish: name one static measure, one review measure and what you repeat after the threshold changes to 20.

*Now alone.* Unit: `ledBrightness(ambient)` returns 20% for ambient below 100 lux, 60% from 100 to 500 lux and 100% above 500 lux. Write the verification measures: unit test data with boundaries, one static measure, one review measure and the regression verification after a bug fix in the 60% branch.

### AUT-2.1.2.6 Explain the different traceability requirements of ASPICE from the testing perspective (K2) {#AUT-2.1.2.6}
Syllabus objective [KB#1438].

ASPICE requires bidirectional traceability, which lets the tester analyze the impact of changes, evaluate coverage and track status, and keeps linked elements consistent. Vertical traceability links stakeholder requirements across all levels down to the software units; horizontal traceability links development results to the corresponding test specifications and results [KB#2041]. A supporting process also requires links between change requests and the work products they affect; since a defect often starts a change request, defect reports are linked to change requests too. A consistent tool chain makes the many links manageable.

**Chapter 2, part functional safety**

### AUT-2.2.1.1 Explain the objective of functional safety for E/E systems (K2) {#AUT-2.2.1.1}
Syllabus objective [KB#1439].

Functional safety means ensuring that electrical and electronic systems operate without causing unreasonable risk due to hazards from malfunctioning behavior; the foundation standard is IEC 61508, from which ISO 26262 was adapted [KB#2042]. It is different from information security, product safety and occupational safety, although a lack of cybersecurity can endanger functional safety. Rising complexity raises the chance of an unrecognized defect in a system that can harm life and limb, so safety engineers analyze risks and choose measures that bring them to an acceptable level.

### AUT-2.2.1.2 Recall the testers’ contribution to the safety culture (K1) {#AUT-2.2.1.2}
Syllabus objective [KB#1440].

Everybody, including external partners and suppliers, must understand how their own work affects the safety of the final product, because each step contributes to the safety-relevant requirements and the responsibility continues to the end of the safety lifecycle. Testers contribute by taking part responsibly in the lifecycle phases and by working with a continuous view of the overall product context [KB#2043].

### AUT-2.2.2 Discuss the role of the tester in the framework of the safety lifecycle per ISO 26262 (K2) {#AUT-2.2.2}
Syllabus objective [KB#1441].

The safety lifecycle has three phases: concept; product development, which ends with the release for production; and production, operation, service and decommissioning. The tester works primarily in the first two [KB#2044]. Test planning normally takes place in the concept phase, though documents may need changes in any phase; test execution takes place mainly at the transitions between sub-phases (implementation to software integration to hardware-software integration). A change in the third phase sends the work back to the first or second phase, so the tester takes part in modifications and contributes to the transition into the third phase.

### AUT-2.2.3.2 Recall the parts of ISO 26262 that are relevant to the tester (K1) {#AUT-2.2.3.2}
Syllabus objective [KB#1442].

For the tester, software verification and, at least partly, system validation matter most. Parts four and six give requirements for software verification measures at system and software level, part five holds hardware-specific aspects, and part eight describes the process-specific characteristics of verification at all test levels and supporting processes such as configuration management and tool qualification [KB#2045]. Part twelve holds adapted method tables for motorcycle projects. The vocabulary is in part one.

### AUT-2.2.4.1 Recall the criticality levels of ASIL (K1) {#AUT-2.2.4.1}
Syllabus objective [KB#1443].

The ASIL (Automotive Safety Integrity Level) measures the risk reduction that functional safety measures must achieve. A team performs a hazard analysis and risk assessment (HARA) and gives each hazard an ASIL; safety goals and safety requirements inherit it. There are four levels, ASIL A for low up to ASIL D for high; requirements below ASIL A are not handled by functional safety measures but by the normal quality management system and are often marked QM [KB#2046].

### AUT-2.2.4.2 Explain the influence of ASIL on test techniques and test types for static testing and dynamic testing and the resulting test scope (K2) {#AUT-2.2.4.2}
Syllabus objective [KB#1444].

A higher ASIL means more extensive and detailed recommended measures; for low levels they are often optional. The standard has three recommendation levels: no recommendation, recommended and highly recommended; "highly recommended" must be applied, "recommended" should be applied or a rationale for not doing so given, and "no recommendation" never replaces a recommended method [KB#2048]. Example: equivalence partitioning and boundary value analysis are merely recommended for ASIL A and highly recommended for ASIL B or higher [KB#2049]. The ASIL belongs to a safety goal and its derived requirements, not to the whole product, so one product can have very different test effort for different requirements [KB#2047]; the tester plans test scope per requirement.

### AUT-2.2.5 Use the method tables of ISO 26262 (K3) {#AUT-2.2.5}
Syllabus objective [KB#1445].

The standard gives recommendations in method tables, found in parts four, five, six, eight and twelve [KB#2050]. A method may be a test technique, a technique for test execution, a test type, a test environment or a static technique. Each row shows per ASIL (A to D) whether a method is recommended (+), highly recommended (++) or has no recommendation (o). Rows with letter suffixes (3a, 3b) are equivalent alternatives: choose a suitable combination and justify it; rows without alternatives need all highly recommended methods [KB#2051]. Other methods than the listed ones are allowed if their usefulness is justified, and tailoring of the test strategy to the project is allowed.

*Worked example.* The syllabus's example table, read for a requirement at ASIL C:
- Row 1, method x: A o, B +, C ++, D ++
- Row 2, method y: A o, B o, C +, D +
- Row 3a, method z1: A +, B ++, C ++, D ++
- Row 3b, method z2: A ++, B +, C o, D o
- At ASIL C: x is highly recommended, so it must be applied. y is recommended, so apply it or give a rationale for omitting it. z1 and z2 are alternatives; z1 has ++ at ASIL C and z2 only o, so choose at least z1.
- At ASIL A: x and y have no recommendation; z2 is ++ and z1 is +, so choose z2.

*Try it.* A table: row 1 method p: A +, B ++, C ++, D ++; row 2a method q1: A o, B +, C ++, D ++; row 2b method q2: A o, B ++, C +, D +. For a requirement at ASIL B. First step done for you: p is ++ at ASIL B, so it must be applied. Finish: the position of q1 and q2, and which you choose.

*Now alone.* A table: row 1 method r: A o, B o, C +, D ++; row 2 method s: A +, B +, C ++, D ++; row 3a method t1: A ++, B ++, C +, D o; row 3b method t2: A o, B +, C ++, D ++. List what you must do, what you should do, and your choice for ASIL D and for ASIL A.

**Chapter 2, part AUTOSAR and the comparison**

### AUT-2.3.1 Recall the project objectives of AUTOSAR (K1) {#AUT-2.3.1}
Syllabus objective [KB#1446].

AUTOSAR (AUTomotive Open System Architecture) aims at portability of software, scalability across architectures and hardware variants, support for different functional domains, data exchange with non-AUTOSAR systems, an open architecture, dependable systems (availability, reliability, safety, integrity, maintainability, usability), collaboration between partners and support of international automotive standards and state-of-the-art technologies [KB#2052].

### AUT-2.3.3 Recall the influence of AUTOSAR on the work of the tester (K1) {#AUT-2.3.3}
Syllabus objective [KB#1447].

AUTOSAR matters most at four places. Software component and integration testing in a virtual environment (SiL): the tester simulates the basic software (BSW) and the runtime environment (RTE) and tests a software component (SW-C) early. The same tests on the real ECU: the tester gets access to RTE communication and can observe and control a SW-C at run time. The AUTOSAR acceptance test checks compliance of the AUTOSAR functionality at the communication and application levels and is optional. System integration testing: ECUs are integrated, and simulating functions not yet built lets the tester judge system behavior early [KB#2053].

### AUT-2.4.1 Recall the different objectives of ASPICE and ISO 26262 (K1) {#AUT-2.4.1}
Syllabus objective [KB#1448].

ISO 26262 aims at avoiding risks from failures in hardware and software, and the requirements it sets for test processes and methods depend on the ASIL of the item. ASPICE aims at determining the capability of the development process in assessments, with criteria that are independent of the ASIL [KB#2054].

### AUT-2.4.2 Explain the differences between ASPICE and ISO 26262 and CTFL® regarding test levels (K2) {#AUT-2.4.2}
Syllabus objective [KB#1449].

Both standards describe test levels, but not fully consistent with CTFL, so testers need a common understanding. The words "system" in ASPICE and "system" and "item" in ISO 26262 mean a product with hardware and software, while CTFL uses "system" for software only [KB#2055]. ASPICE and CTFL assign techniques to levels loosely and leave the choice to the tester; ISO 26262 has a separate method table per test level. The mapping below is our reading of the syllabus table (the table itself is not carried by a KB entry).

| CTFL test level | ISO 26262 | ASPICE |
|---|---|---|
| Acceptance testing | safety validation (only covers part of acceptance) | validation, VAL.1 (only part of acceptance) |
| System integration testing | system and item integration and testing | system integration and integration verification, SYS.4 |
| System of systems testing | system and item integration and testing | system verification, SYS.5 |
| System testing | testing of the embedded software | software verification, SWE.6 |
| Component integration testing | software integration and verification | software component verification and integration verification, SWE.5 |
| Component testing | software unit verification | software unit verification, SWE.4 |

**Chapter 3: Testing in a Virtual Environment (160 minutes) [KB#760]; exam: 13 questions, K1 = 5, K2 = 6, K3 = 2 [KB#1932]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Point of control / point of observation | Control: the tester drives the inputs of the test object; observation: the tester reads the results [KB#2057]. |
| Closed-loop / open-loop | Closed: outputs return through an environment model to the inputs (controllers); open: the tester defines the inputs directly (lights, switches) [KB#2058]. |
| MiL / SiL / HiL test object | Executable model / compiled code on a normal computer through a wrapper / real ECU [KB#2060] [KB#2061] [KB#2062]. |
| Simulation time / real time | MiL and SiL run in simulation time and can be paused; HiL always runs in real time and cannot pause [KB#2060] [KB#2062]. |
| Component HiL / system HiL | One ECU under test / a combination of several ECUs with focus on data exchange [KB#2063]. |
| Database / communication protocol | The database defines the signals; the protocol defines how values travel on the physical interface [KB#2059]. |
| Wrapper / environment model | The wrapper gives access points to compiled code; the environment model simulates the surroundings [KB#2061]. |

### AUT-3.1.1 Recall the motivation behind a test environment in automotive development (K1) {#AUT-3.1.1}
Syllabus objective [KB#1450].

The tester must test early to find defects early, but also needs a realistic environment to find the defects of the finished product. Suitable test environments for each development phase resolve this conflict: tests run before the finished ECU exists, and the tester can simulate situations that are hard to reproduce in vehicles, such as short circuits, open circuits in wiring harnesses and overloaded network communication [KB#2056].

### AUT-3.1.2 Recall the general parts of an automotive specific test environment (K1) {#AUT-3.1.2}
Syllabus objective [KB#1451].

A test environment lets the tester control the inputs of the test object (point of control) and observe the results (point of observation). It consists of hardware (control computer, real-time computer when needed, test bench), software (operating system, simulation software, environment models), facilities of communication (network access, data logger), tools (oscilloscope, measuring tools) and a laboratory [KB#2057]. The environment model represents real-world aspects such as engine, transmission, sensors, other ECUs, driver and road, and different access points let the tester observe, measure and control the test object.

### AUT-3.1.3 Recall the differences between closed-loop systems and open-loop systems (K2) {#AUT-3.1.3}
Syllabus objective [KB#1452].

In a closed-loop system (also called in-the-loop) the output of the test object goes through an environment model back to its input, which forms a control loop; it is used to test controllers such as motor and gear controls, ABS and vehicle dynamics control. In an open-loop system the outputs have no relation to the inputs and the tester defines the inputs directly in the test procedure; it is preferred for reactive, state-machine-like behavior, as in lights and switches of the interior and chassis electronics [KB#2058].

### AUT-3.1.4 Recall the essential functions, databases and protocols of an ECU (K1) {#AUT-3.1.4}
Syllabus objective [KB#1453].

An ECU is an embedded system of hardware and software. It reads analogue and digital inputs (voltage, current, temperature) and bus data from sensors and other ECUs, processes them in memory and writes outputs to analogue and digital pins, bus systems or diagnostic interfaces. The databases define the input and output signals with descriptions and conversion formulas; the communication protocols describe the data exchange over the physical interface and define which voltage or bit sequence stands for which value [KB#2059]. Diagnostic access needs the right database and protocol for the ECU function.

### AUT-3.2.1.1 Recall the structure of a MiL test environment (K1) {#AUT-3.2.1.1}
Syllabus objective [KB#1454].

In a MiL (model-in-the-loop) environment the test object is an executable model, not compiled for special hardware. The environment is usually implemented in the same development environment as the model and can contain an environment model; access points can be placed anywhere in the model of the test object and in the environment model. The model and the environment model are connected, so a closed-loop system is easy to build [KB#2060].

### AUT-3.2.1.2 Explain the application area and the boundary conditions of a MiL test environment (K2) {#AUT-3.2.1.2}
Syllabus objective [KB#1455].

MiL tests the functional design early (the left side of the V-model) and can cover single components up to a whole system. It needs a computer, simulation software and an environment model; the environment model grows complex with the function scope and execution time rises disproportionately, so the effort stops being worthwhile from some development phase on. The environment model usually does not simulate bus or diagnostic functions or physical effects such as cable breaks; other environments do that better. Execution runs in simulation time, not real time, and the tester can pause at any moment for analysis [KB#2060].

### AUT-3.2.2.1 Recall the structure of a SiL test environment (K1) {#AUT-3.2.2.1}
Syllabus objective [KB#1456].

In SiL (software-in-the-loop) the source code is compiled for a computer architecture and the test object is binary machine code. A wrapper, additional software that gives access to inputs and signals but performs no functional task, connects the test object to the environment; an environment model is needed. Tests run on a computer without special hardware, and a tool must create the wrapper [KB#2061].

### AUT-3.2.2.2 Recall the application areas and the boundary conditions of an SiL test environment (K1) {#AUT-3.2.2.2}
Syllabus objective [KB#1457].

SiL is the first place to see differences between a model and the code generated from it, caused by data types (floating point in the model, fixed point in code) or memory; back-to-back testing compares the behavior [KB#2061]. Tests run in simulation time, which may be shorter or longer than real time, and can be paused. Functional suitability, interface and regression tests are very common in SiL, whereas performance efficiency and reliability tests are unusual because the target hardware mostly decides them.

### AUT-3.2.3.1 Recall the structure of a HiL test environment (K1) {#AUT-3.2.3.1}
Syllabus objective [KB#1458].

Typical parts of a HiL (hardware-in-the-loop) environment are a power supply for different supply voltages, a real-time capable computer for the environment model, several real parts not in the model, a signal processing unit for signal type and amplitude, a fault insertion unit (FIU) for cable breaks and shorts, a breakout box as extra access in the cable harness and a remaining bus that simulates missing bus participants [KB#2062].

### AUT-3.2.3.2 Explain the application areas and the boundary conditions of a HiL test environment (K2) {#AUT-3.2.3.2}
Syllabus objective [KB#1459].

HiL is more complex than MiL and SiL because of its many parts and serves component, integration and system tests to find functional and non-functional defects in software and hardware. With a single ECU as test object it is a component HiL; with several ECUs it is a system HiL, where the focus is data exchange between the ECUs [KB#2063]. Access points are diverse and the wrong one can make results useless. Simulation always runs in real time because the software runs on real hardware; pausing or stopping is not possible [KB#2062].

### AUT-3.2.4.1 Summarize the advantages and disadvantages of testing using criteria for the XiL test environments (K2) {#AUT-3.2.4.1}
Syllabus objective [KB#1460].

The syllabus compares the three environments by criteria (our qualitative summary of its table):

| Criterion | MiL | SiL | HiL |
|---|---|---|---|
| Closeness to reality | low: reality is abstracted | low to medium: real compiled code without hardware | high: integrated system |
| Time and effort in debugging | low: defects are in the model | medium: defects are in the software | high: defects are at system level |
| Effort to implement and maintain | low: environment model | medium: model and wrapper | high: model and wired hardware |
| Effort for test preparation | low | medium | high |
| Needed maturity of the test object | low: system models are simulated | medium: first functions on target software | high: executable ECUs or partial systems |
| Needed detail of the test basis | medium: an incomplete specification is enough | medium to high: component-level details | high: complete system specification |
| Access to the test object | high: all signals in the model | medium: only signals in the wrapper | low: only hardware and protocol signals |

In short: MiL finds general design defects, SiL mostly technical software defects and HiL technical hardware and software defects, consistent with shift left.

### AUT-3.2.4.2 Apply criteria for the assignment of a given extent of the test to one or more test environments (K3) {#AUT-3.2.4.2}
Syllabus objective [KB#1461].

To assign a test, ask what the test needs: realism (real-time behavior, faults on cables, hardware effects), the maturity of the test object, the detail of the test basis, access to signals, and the cost of building the environment and debugging there. Choose the cheapest environment that can show the defect; use HiL for what only it can show. The test strategy assigns test scope to environments, and testers synchronize regularly so tests are not duplicated and each runs where it fits its development phase [KB#2064].

*Worked example.* Tests for an adaptive-cruise-control function:
- (1) Logic of the target-distance control with ideal sensor models: MiL, because it is earliest and cheapest and can be paused.
- (2) Check that generated C code gives the same output as the model for the same stimuli: SiL with back-to-back testing.
- (3) Behavior when the radar message is lost for 200 ms and when the supply voltage dips: HiL, because it needs real-time execution and a fault insertion unit.
- (4) Fuel-economy figures on a test track: the vehicle, not an XiL environment at all.

*Try it.* Four tests for a window-lift ECU: (a) the control logic with a simulated motor model, (b) the diagnostic response of the compiled software before any ECU is available, (c) the reaction to a short circuit on the motor line, (d) interface calls between the application and the generated code. First step done for you: (a) belongs in MiL because it only needs the model. Finish: place (b), (c) and (d) and give one reason each.

*Now alone.* A team wants to test: (1) a state machine for a turn-signal function that exists only as a model, (2) fixed-point rounding differences after code generation, (3) the behavior of an airbag ECU when a crash signal arrives with a delay of 5 ms, (4) the response time of the whole ECU network under load. Assign each to MiL, SiL, HiL or the vehicle, with the deciding criterion.

### AUT-3.2.4.3 Outline the XiL test environments in the V-model (K1) {#AUT-3.2.4.3}
Syllabus objective [KB#1462].

On the left side of the V-model the technical system design is tested with MiL, and with a further developed model also component and integration tests. SiL suits component and integration tests once units are programmed and compiled (the right side). HiL is used for system tests once functions are fully developed. Assigning environments to test levels minimizes product risk (level-specific failure types, such as performance at system level in HiL), minimizes cost (move tests to earlier, cheaper virtual levels) and conforms to standards (the method tables recommend environments by ASIL) [KB#2064].

**Chapter 4: Static Testing and Dynamic Testing (230 minutes) [KB#761]; exam: 6 questions, K1 = 1, K2 = 2, K3 = 3 [KB#1933]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| MISRA-C rule / directive | Rules can be verified by static analysis tools; directives refer to process or documents and are not entirely verifiable by tools [KB#2065]. |
| Advisory / required / mandatory | Follow if the effort is reasonable / follow, exceptions officially approved / follow without exception [KB#2065]. |
| Condition testing / multiple condition testing / MC/DC | Each condition true and false / all combinations / only combinations where a condition independently changes the outcome [KB#2067]. |
| Back-to-back testing / regression testing | Back-to-back compares two variants with one as pseudo-oracle; a regression test uses an earlier version of the same test object as the pseudo-oracle [KB#2069]. |
| Classic fault injection / run-time fault simulation | Manipulate the physical object / simulate at run time in HiL with an FIU or in SiL with debugger tools [KB#2070]. |
| Requirements-based testing / negative testing | Positive tests confirm stated requirements; negative tests come from EP, error guessing or exploratory testing [KB#2071]. |

### AUT-4.1.1 Explain the purpose and requirements of the MISRA-C guidelines with the help of examples (K2) {#AUT-4.1.1}
Syllabus objective [KB#1463].

Coding guidelines are the state of the art, help avoid anomalies and support maintainability and portability; the safety standard recommends adhering to them for safety-relevant software [KB#1463]. MISRA-C gives guidelines for the C language as rules (verifiable by static analysis tools, example: no nested comments) and directives (not entirely verifiable, referring to process or documents, example: the developer sufficiently documents the implemented behavior). Each guideline is advisory, required or mandatory, and an organization may raise but never lower the level [KB#2065].

### AUT-4.1.2 Apply requirements review using quality characteristics of the ISO/IEC/IEEE 29148 standard that are relevant to testers (K3) {#AUT-4.1.2}
Syllabus objective [KB#1464].

Defects in specifications are expensive when found late, so during test analysis the tester reviews the test basis. The characteristics of ISO 29148 relevant for testers are verifiable (can be proven realized correctly), unambiguous (clear test conditions), consistent (in itself and with the others), complete (no room for interpretation or implicit knowledge) and singular (not divisible into meaningful partial requirements). The tester turns them into specific checklist items, for example "Are terms used consistently over all requirements?" for consistency [KB#2066]. Other characteristics of the standard (feasible, correct and so on) are hard for a tester to judge.

*Worked example.* Requirement: "The wiper shall react quickly to rain and shall be gentle on the glass."
- Verifiable? No: "quickly" and "gentle" have no measure.
- Unambiguous? No: no clear test condition.
- Singular? No: two behaviors in one statement.
- Rewrite: R1 "When the rain sensor value exceeds threshold T for 0.5 s, the wiper shall start in speed stage 1 within 300 ms." R2 "The wiper speed in stage 1 shall be 40 +/- 5 sweeps per minute." Two atomic, verifiable requirements.

*Try it.* Requirement: "The system shall be robust and fast and shall log all errors." First step done for you: it fails singular because it holds three behaviors. Finish: name two more failed characteristics and write the rewritten requirements with measurable values.

*Now alone.* Requirement: "The door shall close properly when the driver leaves, unless it is raining, in which case it should close earlier." Review it against the five characteristics, write two checklist items and rewrite it.

### AUT-4.2.1 Design test cases to achieve modified condition/decision testing coverage (K3) {#AUT-4.2.1}
Syllabus objective [KB#1465].

These white-box techniques derive tests from the structure of the code. A decision has one or more conditions, each true or false. Decision testing needs both outcomes. For several conditions: condition testing covers true and false of each condition (a bad choice reaches full condition coverage but one decision outcome only); multiple condition testing covers all combinations (the most tests); MC/DC considers only combinations in which individual conditions independently influence the outcome, so it needs fewer tests than multiple condition testing [KB#2067]. In the syllabus example the decision outcome is E = B1 AND B2, and test cases TC 1 (true, false), TC 2 (false, true) and TC 3 (true, true) give 100% MC/DC coverage; TC 4 (false, false) is not needed [KB#2068].

*Worked example.* Decision: `warn = (speedAbove5 AND doorOpen) OR overrideActive`, conditions A, B, C. All 8 combinations were enumerated.
- T1: A F, B T, C F gives F
- T2: A F, B T, C T gives T
- T3: A T, B F, C F gives F
- T4: A T, B T, C F gives T
- Independence pairs: A by T1 and T4 (only A changes, B T, C F, outcome F to T); B by T3 and T4 (only B changes, outcome F to T); C by T1 and T2 (only C changes, outcome F to T).
- So 100% MC/DC with 4 tests instead of the 8 of multiple condition testing; 4 = n + 1 for n = 3 conditions.

*Try it.* Decision: `E = B1 OR B2`. First step done for you: TC 1 = (B1 F, B2 F) gives F. Finish: find the two further tests that show each condition alone changing the outcome, and give the number of tests.

*Now alone.* Decision: `D = A AND (B OR C)`. Find a set of tests with 100% MC/DC, name the independence pair for each condition and give the number of tests.

### AUT-4.2.2 Explain the use of back-to-back testing by giving examples (K2) {#AUT-4.2.2}
Syllabus objective [KB#1466].

Back-to-back testing runs the same test case on all variants and compares the results; if they are identical the test passes, if they differ the cause is analyzed. One variant serves as pseudo-oracle for the other. The variants can be different versions of the same software (like a regression test) or an executable model and the code generated from it, a form of model-based testing [KB#2069]. The variants must rest on the same requirements, but the requirements supply inputs; they do not define expected results. Example: identical wheel-speed sequences fed to the model (MiL) and to the compiled controller (SiL); three sequences show a deviation that comes from floating-point types in the model against fixed-point code, and the team decides whether it is within the tolerance of the requirement.

### AUT-4.2.3 Explain fault injection testing by giving examples (K2) {#AUT-4.2.3}
Syllabus objective [KB#1467].

Fault injection assesses how a component or system reacts to adverse conditions, such as a defect. The tester inserts defects in external components (implausible sensor values), in interfaces (short circuits, lost messages) or in the application (internal defects) [KB#2070]. In classic injection the tester manipulates the physical test object; external and interface defects are typically simulated at run time in a HiL environment with an FIU; software defects are often simulated in SiL or the development environment with debuggers or XCP (Universal Measurement and Calibration Protocol).

### AUT-4.2.4 Recall the principles of requirements-based testing (K1) {#AUT-4.2.4}
Syllabus objective [KB#1468].

The tester analyzes textual requirements, breaks them into atomic requirements (each a single behavior or condition that can be verified alone), derives test conditions and test cases and executes them. Requirements coverage is the ratio of atomic requirements covered by at least one test case to all atomic requirements [KB#2071]. The cases are typically positive; negative cases come from complementary techniques (EP, error guessing, exploratory testing) or from requirements that state negative conditions.

### AUT-4.2.5 Apply context dependent criteria for the choice of suitable and necessary test techniques and test approaches (K3) {#AUT-4.2.5}
Syllabus objective [KB#1469].

Candidates are requirements-based testing, equivalence partitioning, boundary value analysis, statement and branch testing, MC/DC, error guessing, fault injection and back-to-back testing. The choice depends on four factors [KB#2072]. State of the art: the standards for test techniques and the safety standard guide it, and deviations must be considered and justified. Test basis: partitions need parameters, boundaries need a linear range. Risk: a boundary test is useful only if boundary violations are a risk with impact. Test level: white-box fits when source code is the basis and coverage is measurable; black-box needs an observable test object, and a sensor partition may be cheaper to test at system level.

*Worked example.* Safety requirement "the pinch protection shall reverse the window within 100 ms", ASIL B.
- State of the art: requirements-based testing, EP and BVA are highly recommended at ASIL B (method table), so they are selected.
- Test basis: the threshold has a linear range, so BVA is possible.
- Risk: a wrong boundary means a trapped finger, so the risk is high and BVA is necessary.
- Level: timing can only be shown with the real ECU, so the test goes to system level in HiL; the decision logic gets MC/DC at unit level.

*Try it.* Requirement: "The interior light turns off 30 s after the doors close", QM. First step done for you: the state of the art asks for no safety technique at QM. Finish: pick two techniques, say whether BVA fits, and name the test level.

*Now alone.* Requirement: "The engine ECU shall limit torque to 80% when the temperature sensor value is implausible", ASIL C. Choose techniques by the four factors and name the environments.

## 5. How it is done in practice — step by step

A procedure for one safety-relevant function, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same eight steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Read the contract and the safety plan | contract, safety goals, requirements | a list of requirements with their ASIL or QM, and the targeted ASPICE capability level [KB#2046] | every requirement has an ASIL or QM |
| 2. Review the requirements | the requirements | defects raised, and requirements split into atomic ones [KB#2066] | every requirement passes the five characteristics or has a defect report |
| 3. Write the test strategy | the ASIL list, the method tables | levels, environments, regression criteria and the chosen methods with justifications [KB#2038] [KB#2051] | each highly recommended method is applied and each choice among alternatives has a written reason |
| 4. Design the tests | atomic requirements, method choice | requirements-based tests, EP and BVA tables, MC/DC tests for complex decisions, fault injection tests [KB#2067] [KB#2070] | each test names the atomic requirement or coverage item it covers |
| 5. Assign tests to environments | the tests | an environment per test: MiL, SiL, HiL or vehicle [KB#2064] | no test sits in a more expensive environment than it needs |
| 6. Execute and trace | the tests and a build | results with links requirement - test - result - defect - change request [KB#2041] | every link exists in both directions |
| 7. Analyze regression impact | each change | the regression tests chosen by the strategy [KB#2040] | the chosen set follows the written criteria |
| 8. Report for release | all results | the final test report with tested items, quality characteristics, known defects, metrics and a recommendation [KB#2031] | the recommendation is checked against the exit criteria |

Tools that fit: a requirements tool with links to tests, a test management tool, a simulation tool for MiL and SiL, a HiL rig and a static analysis tool for MISRA-C.

## 6. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A supplier ("MotorWays", fictional) delivers a door-control ECU to a vehicle maker. Requirements include a pinch-protection function rated ASIL B and comfort functions rated QM. The contract demands ASPICE capability level two for the software verification processes.

**Problem.** In the last project only vehicle tests found a timing defect in the anti-pinch reversal; the customer complained about missing traceability and about rig cost overruns.

*Worked example.* The story through the eight steps of section 5 (all data illustrative):
1. **Read the contract.** Requirement R-7 (pinch protection) ASIL B; R-9 (courtesy light) QM. Done when: both have a level.
2. **Review.** R-7 reads "react quickly and stay safe": not verifiable, not singular. It is split into R-7a (reverse within 100 ms of a current spike) and R-7b (stop after reversal). Eleven ambiguous statements are removed in the whole document, nine compound ones are split.
3. **Strategy.** The method table at ASIL B makes EP and BVA highly recommended; for the structural coverage the team chooses MC/DC and writes the reason next to the alternative row. Regression criteria: risk-based by impact analysis.
4. **Design.** For R-7a: BVA on the current threshold; MC/DC on the three-condition pinch decision (4 tests instead of 8); a fault injection test with an open circuit on the current sensor.
5. **Environments.** Logic in MiL; generated code back-to-back in SiL; timing and the open-circuit case in a component HiL with FIU.
6. **Execute and trace.** The requirements tool links R-7a to its tests, results and one defect with its change request.
7. **Regression.** The fix changes one comparison; the strategy selects the unit tests of that unit plus the HiL timing test.
8. **Report.** Tested items, one known low defect, a recommendation to release against the exit criteria.

**Outcome (hypothetical).** Defects found on the HiL rig fall from twenty-three to nine because earlier environments catch logic and code-generation differences; the customer's assessment rates the verification processes at capability level two; rig hours fall by a third.

**Lesson.** Choosing the cheapest environment that can show a defect, and tracing each test to an atomic requirement, saved both rig time and audit pain.

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Treating ASIL as a product-wide label | Simplification | Read ASIL per safety goal and requirement [KB#2047] | One test plan for everything |
| Skipping the justification for chosen alternatives | Time pressure | Record the rationale next to the method table row [KB#2051] | An auditor asks why not the other row |
| Using HiL for everything | HiL feels most real | Apply the XiL criteria; start in MiL and SiL [KB#2064] | A rig queue and late defects |
| Non-atomic requirements | Written by many authors | Review with "singular" and split [KB#2066] | One test covers several statements |
| Confusing ASPICE and ISO 26262 | Both appear in contracts | ASPICE assesses process capability; ISO 26262 is safety, ASIL-dependent [KB#2054] | Capability and safety questions mixed in one answer |
| MC/DC by guessing | Truth tables look tedious | Enumerate combinations and find independence pairs [KB#2067] | The coverage tool shows less than full MC/DC |
| Using the generated code as the only oracle | Convenient | Back-to-back against a model, with inputs from requirements [KB#2069] | The same defect appears in both variants |
| Ignoring traceability | "We know it" | Tool-supported bidirectional links [KB#2041] | Impact analysis takes days |

## 8. Mentor notes for a fresh QA engineer

- **Learn first:** the difference between ASPICE and ISO 26262 [KB#2054], then ASIL A to D, then MiL, SiL and HiL. Draw a one-page diagram of how a requirement flows to a test in each.
- **Practise this week:** do the MC/DC worked example with a decision of your own from any code base you can read; find the independence pairs by hand, then check the test count against n + 1.
- **A mistake juniors make:** asking "which test technique is best?" instead of "what does the standard require for this ASIL, and what can I justify?".
- **How to show this at work:** bring a traceability matrix and a requirements-review checklist built from the five characteristics to the next requirements meeting.

## 9. Exam preparation

Format: 40 questions, 40 points, pass at 26, 60 minutes, 25% extra time for non-native-language candidates [KB#752] [KB#753] [KB#754] [KB#755]. That is 90 seconds a question on average [calc]. Only K1, K2 and K3 are tested [KB#768]: expect recall, explanation and application, not analysis. The ISTQB timing guideline gives K1 questions one minute, K2 one to two minutes and K3 three minutes [KB#536], so 14 x 1 + 19 x 1 + 7 x 3 = 54 minutes at the low end [calc].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours = 1.2 x the chapter's training hours, to the nearest half hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Introduction | 0.5 [calc] | lifecycle stages and the release report |
| 2 Standards | 6 [calc] | capability levels, rating levels, ASIL, method tables by hand |
| 3 Virtual environments | 3 [calc] | MiL, SiL, HiL side by side, assigning tests |
| 4 Static and dynamic testing | 4.5 [calc] | MC/DC by hand, review characteristics, technique selection |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the new-material hours add up to 14 [calc]; recall cells of 15 minutes come out of each week and are closed-book. From week three each week redoes the prompts of the week before and of the week three earlier.

| Week | New material | Recall cell (closed-book) | Check |
|---|---|---|---|
| 1 | chapter 1, then ASPICE (2 h [calc]) | none | none |
| 2 | ASPICE capability and rating levels, traceability (1.5 h [calc]) | chapter 1 prompts | the 2.1.2.5 Try it |
| 3 | ISO 26262, safety lifecycle and ASIL (1.5 h [calc]) | ASPICE prompts | none |
| 4 | method tables, AUTOSAR and the comparison (1.5 h [calc]) | ISO 26262 prompts and chapter 1 prompts | the 2.2.5 Try it and Now alone |
| 5 | chapter 3: environments (3 h [calc]) | chapter 2 prompts | the 3.2.4.2 Try it |
| 6 | chapter 4, part A: MISRA-C, reviews, MC/DC (2.5 h [calc]) | chapter 3 prompts and ASPICE prompts | the 4.2.1 Now alone |
| 7 | chapter 4, part B: back-to-back, fault injection, selection (2 h [calc]) | chapter 4 part A prompts and chapter 2 prompts | all Now alone blocks |
| 8 | none | the objectives in your error log | the practice bank as a timed mock, then the official sample exam |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-aut-__ | AUT-_.__ | | |

**Ready when:** the bank scores at least 32 of 40 [calc] (80%, higher than the pass rule because this bank is easier than the real exam), on two sittings a week apart, with no objective having two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** "Highly recommended" (++) means must apply; "recommended" (+) means apply or justify; "o" never replaces another method. The ASIL belongs to a safety goal, not to the product. MiL and SiL can pause; HiL always runs in real time. MC/DC needs each condition to change the outcome independently; it is not the same as full condition coverage. "Which is NOT..." and "BEST describes" turn up in recall questions at the lowest level about lists, so know each list by heart.

Practice: the original practice bank is one mock of forty items, with the same chapter and K-level split as the exam table [KB#1930] [KB#1931] [KB#1932] [KB#1933] [KB#1934], in practice/ct-aut.md; its key and the reason for each wrong option are apart in practice/ct-aut.key.md. The official sample exam (link only, we do not copy it): Sample Exam Set A Questions (https://istqb.org/?sdm_process_download=1&download_id=3616) and Answers (https://istqb.org/?sdm_process_download=1&download_id=3617).

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. For a requirement at ASIL A, a method is marked "o" and an alternative method is marked "++". What should the tester do? a) Apply the "o" method only   b) Choose the "++" method or justify another suitable combination   c) Apply neither because ASIL A has no methods   d) Apply both without justification

*Try it.* Taster 2. The decision `X = A AND B AND C` has three conditions. How many tests give 100% MC/DC? a) 3   b) 4   c) 6   d) 8

*Try it.* Taster 3. A test needs a fault insertion unit and must run in real time. Which environment? a) MiL   b) SiL   c) HiL   d) Pure model review

*Try it.* Taster 4. Which statement about ASPICE rating levels is correct? a) F means fulfilled above 85%   b) N means fulfilled up to 50%   c) L means fulfilled above 15% up to 50%   d) P means fully fulfilled

*Try it.* Taster 5. Which characteristic does "The system shall be robust and fast" fail most obviously? a) Singular only   b) Verifiable and unambiguous   c) Complete only   d) None of them

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. "++" is highly recommended; for alternatives the tester chooses a suitable combination and justifies it.
- 2: b. n + 1 = 4 tests for three conditions.
- 3: c. Only HiL has a fault insertion unit and real-time execution.
- 4: a. F is above 85% up to 100%; N is up to 15%, P above 15% up to 50%, L above 50% up to 85%.
- 5: b. "Robust" and "fast" have no measure and are open to interpretation; it also holds two behaviors.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- AUT-2.1.2.5: Try it: static measure: a MISRA-C static analysis run; review measure: a review of the documented lock behavior; after the change to 20 repeat the tests with the new boundary values 20 and 21, confirm the earlier failure test, and repeat the static analysis and the tests of the unchanged parts. Now alone: boundaries 99, 100, 500, 501 with expected 20%, 60%, 60%, 100%; static analysis against MISRA-C; a review of how the lux value is filtered; after the fix, test the changed branch and rerun everything else.
- AUT-2.2.5: Try it: at ASIL B q1 is + and q2 is ++ and they are alternatives, so choose at least q2 (the higher recommendation) and justify the combination. Now alone: at ASIL D, r and s are both ++, so both must be applied; nothing is only recommended; t1 is o and t2 is ++, so choose t2 and justify the combination. At ASIL A: r is o, so it gives no recommendation; s is +, so apply it or give a rationale; t1 is ++ and t2 is o, so choose t1.
- AUT-3.2.4.2: Try it: (b) SiL, compiled software with a wrapper, before any ECU exists; (c) HiL, a short circuit needs a fault insertion unit; (d) SiL, interface tests are common there. Now alone: (1) MiL, only a model exists; (2) SiL, differences between model and code appear there; (3) HiL, delays in real time; (4) HiL with several ECUs (system HiL) or the vehicle.
- AUT-4.1.2: Try it: also not verifiable (no measure for robust and fast) and not unambiguous; rewrite as three requirements with measures, for example response within 200 ms, and every error written to the log within 1 s. Now alone: it fails singular (closing and rain), unambiguous ("properly", "earlier"), verifiable and complete; checklist items such as "Does each requirement hold one behavior?" and "Is every term measurable?"; rewrite as separate requirements with numbers.
- AUT-4.2.1: Try it: (T,F) gives T and (F,T) gives T; with TC 1 these show each condition alone changing the outcome; 3 tests (n + 1). Now alone: tests (T,T,F) T, (F,T,F) F, (T,F,F) F, (T,F,T) T; A by the first two, B by the first and third, C by the third and fourth; 4 tests.
- AUT-4.2.5: Try it: two techniques: requirements-based testing and EP; BVA fits because the time has a linear range; the test level is system test, and it can be run in HiL or the vehicle. Now alone: requirements-based testing and equivalence partitioning on the sensor values, fault injection with implausible sensor values (highly recommended at ASIL C), MC/DC on the decision logic; fault injection in HiL, decision logic in SiL.

## 10. Sources
1. ISTQB — Certified Tester Automotive Software Tester (CT-AuT) certification page — https://istqb.org/certifications/certified-tester-automotive-software-tester-ct-aut/ — retrieved 2026-10-15 — supports [KB#746] [KB#750] [KB#752] [KB#753] [KB#754] [KB#755] [KB#767].
2. ISTQB — CT-AuT Syllabus v2.1.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3615 — retrieved 2026-10-15 and 2026-10-16 — supports [KB#747] [KB#748] [KB#749] [KB#751] [KB#757] [KB#763] [KB#768] [KB#769] [KB#770], the 43 objective entries [KB#1428] to [KB#1470] of section 3 and the content entries [KB#2030] to [KB#2072] of section 4.
3. ISTQB — Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1930] [KB#1931] [KB#1932] [KB#1933] [KB#1934].
4. ISTQB — Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-15 — supports [KB#535] [KB#536].
5. ISTQB — CT-AuT Sample Exam Set A, Questions (link only) — https://istqb.org/?sdm_process_download=1&download_id=3616 — retrieved 2026-10-16 — listed on the official page.

**How to read the citations.** An exam fact (name, version, date, exam numbers, chapter minutes, learning objectives with K-levels) is stated in the cited KB entry, which was checked against the ISTQB text. Content entries (numbers from 2030) each quote a passage of the syllabus and were verified by a second agent; where a sentence has no cite it is our reading of the same syllabus chapter (for example the comparison table of the XiL environments, the mapping of test levels and the examples). Numbers marked "illustrative", "hypothetical" or [calc] and all study-plan suggestions are the author's, not ISTQB's.

## Recall sheet
Closed-book prompts per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Introduction to Automotive Software Testing** [KB#758]

- a) [obj: AUT-1.1] Name three causes of the challenges in automotive product development. [KB#1470]
- b) [obj: AUT-1.2] Name three project aspects that standards influence. [KB#1428]
- c) [obj: AUT-1.3] Name the six generic stages of the system lifecycle. [KB#1429]
- d) [obj: AUT-1.3] In which stage are typically no test activities performed? [KB#1429]
- e) [obj: AUT-1.4] What does the tester put in the final test report for the release? [KB#1430]

**Chapter 2: Standards for the Testing of Electric/Electronic (E/E) Systems** [KB#759]

- a) [obj: AUT-2.1.1.1] Name the two dimensions of ASPICE. [KB#1431]
- b) [obj: AUT-2.1.1.3] Name capability levels zero to three. [KB#1432]
- c) [obj: AUT-2.1.2.1] Name the five ASPICE verification processes by their ids. [KB#1433]
- d) [obj: AUT-2.1.2.2] Name the four rating levels. [KB#1434]
- e) [obj: AUT-2.1.2.3] From which capability level does ASPICE require a test strategy? [KB#1435]
- f) [obj: AUT-2.1.2.4] Which two information items does ASPICE name for test activities? [KB#1436]
- g) [obj: AUT-2.1.2.5] Name three verification measures for software units. [KB#1437]
- h) [obj: AUT-2.1.2.6] What is the difference between vertical and horizontal traceability? [KB#1438]
- i) [obj: AUT-2.2.1.1] What does functional safety ensure? [KB#1439]
- j) [obj: AUT-2.2.1.2] How do testers contribute to the safety culture? [KB#1440]
- k) [obj: AUT-2.2.2] In which phases of the safety lifecycle does the tester work primarily? [KB#1441]
- l) [obj: AUT-2.2.3.2] Which parts of ISO 26262 matter most for the tester? [KB#1442]
- m) [obj: AUT-2.2.4.1] Name the ASIL levels and the level below them. [KB#1443]
- n) [obj: AUT-2.2.4.2] What does a highly recommended method require? [KB#1444]
- o) [obj: AUT-2.2.5] What do letter suffixes in a method table mean? [KB#1445]
- p) [obj: AUT-2.3.1] Name three AUTOSAR objectives. [KB#1446]
- q) [obj: AUT-2.3.3] Where does AUTOSAR influence the tester most? [KB#1447]
- r) [obj: AUT-2.4.1] Which standard is independent of the ASIL? [KB#1448]
- s) [obj: AUT-2.4.2] How does the word system differ between ISO 26262 and CTFL? [KB#1449]

**Chapter 3: Testing in a Virtual Environment** [KB#760]

- a) [obj: AUT-3.1.1] Why does the tester need test environments? [KB#1450]
- b) [obj: AUT-3.1.2] Name the five parts of a test environment. [KB#1451]
- c) [obj: AUT-3.1.3] Which loop type uses an environment model to feed outputs back? [KB#1452]
- d) [obj: AUT-3.1.4] What do the database and the protocol of an ECU define? [KB#1453]
- e) [obj: AUT-3.2.1.1] What is the test object in MiL? [KB#1454]
- f) [obj: AUT-3.2.1.2] Why does MiL stop being worthwhile in later phases? [KB#1455]
- g) [obj: AUT-3.2.2.1] What is a wrapper in SiL? [KB#1456]
- h) [obj: AUT-3.2.2.2] Which differences can SiL show for the first time? [KB#1457]
- i) [obj: AUT-3.2.3.1] Name four parts of a HiL environment. [KB#1458]
- j) [obj: AUT-3.2.3.2] What is the difference between a component HiL and a system HiL? [KB#1459]
- k) [obj: AUT-3.2.4.1] Which environment has the highest closeness to reality and the highest effort? [KB#1460]
- l) [obj: AUT-3.2.4.2] Where would you test cable breaks? [KB#1461]
- m) [obj: AUT-3.2.4.3] Which environment suits the system test in the V-model? [KB#1462]

**Chapter 4: Static Testing and Dynamic Testing** [KB#761]

- a) [obj: AUT-4.1.1] What is the difference between a rule and a directive in MISRA-C? [KB#1463]
- b) [obj: AUT-4.1.2] Name the five characteristics of ISO 29148 relevant for testers. [KB#1464]
- c) [obj: AUT-4.2.1] How many tests does MC/DC need for n conditions in typical decisions? [KB#1465]
- d) [obj: AUT-4.2.2] What acts as pseudo-oracle in back-to-back testing? [KB#1466]
- e) [obj: AUT-4.2.3] Where can faults be injected? [KB#1467]
- f) [obj: AUT-4.2.4] How is requirements coverage computed? [KB#1468]
- g) [obj: AUT-4.2.5] Name the four factors that drive the choice of techniques. [KB#1469]

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#758]

a) rising number of models and platform variants; wider range of functions and configurations; higher quality requirements while time, cost and scope compete; b) time, cost, quality, project risks, product risks; c) concept, development, production, utilization, support, retirement; d) utilization; e) tested items, evaluated quality characteristics, known defects, product metrics and information for a release recommendation

**Chapter 2** [KB#759]

a) process dimension and capability dimension; b) incomplete; performed; managed; established; c) SWE.4, SWE.5, SWE.6, SYS.4, SYS.5; d) None, Partly, Largely, Fully; e) capability level two; f) verification measures (test plan) and verification results; g) unit test cases with data; tool-supported static analysis; reviews; h) vertical links stakeholder requirements down to units; horizontal links development results to test specifications and results; i) that E/E systems operate without unreasonable risk from malfunctioning behavior; j) by taking part responsibly in the lifecycle phases with a view of the whole product; k) concept and product development; l) parts four, five, six and eight, with part one for vocabulary; m) ASIL A to D, and QM below; n) it must be applied; o) equivalent alternatives: choose and justify a combination; p) portability; scalability; open architecture; dependable systems; collaboration between partners; q) software component and integration testing, the acceptance test and system integration testing; r) ASPICE; s) in ISO 26262 a system includes hardware, in CTFL it means software only [KB#1449]

**Chapter 3** [KB#760]

a) to test early and still realistically, before the finished ECU exists; b) hardware, software, facilities of communication, tools, laboratory; c) closed-loop; d) the database defines the signals; the protocol defines how values are carried on the interface; e) an executable model not compiled for hardware; f) the environment model and execution time grow with the function scope; g) software that gives access to inputs and signals without functional tasks; h) differences between model and generated code, from data types and memory; i) power supply; real-time computer; fault insertion unit; breakout box; remaining bus; signal processing; j) one ECU against several ECUs and their data exchange; k) HiL; l) HiL with a fault insertion unit; m) HiL

**Chapter 4** [KB#761]

a) rules can be checked by tools; directives refer to process or documents; b) verifiable, unambiguous, consistent, complete, singular; c) n + 1; d) one variant, for example the model or the earlier version; e) in external components, interfaces, and the application; f) atomic requirements covered by at least one test over all atomic requirements; g) state of the art, test basis, risk-based testing, test level
