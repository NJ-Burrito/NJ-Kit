# Certified Tester Security Tester (CT-SEC) — Advanced Level Syllabus, Version 2016

> **Status:** current status **not confirmed**. The ISTQB page offers the syllabus and sample exams as downloads and prints no retirement or replacement notice (a scripted text search of the fetched page, logged in the research note; a search, not a verified entry), but no official text I read says "current". The syllabus itself was formally released by the ISTQB General Assembly on March 18, 2016 [KB#296], so check with ISTQB or your exam provider before booking. **Name and level check:** you wrote "Security Tester (CT-SEC)" and said Advanced. Confirmed: the official name is "ISTQB Security Tester (CT-SEC)" [KB#287], and the syllabus is titled "Advanced Level Syllabus" with the subject "Security Tester" [KB#289]. CT-SEC (Advanced, 2016) and CT-STE (Specialist) are two different products; no text I read says one replaces the other, so that relationship is **not confirmed**.
> **Level:** Advanced [KB#289]   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 45 questions, 80 points, pass mark 52, 120 minutes [KB#302] [KB#304] [KB#306] [KB#307]
> - identify assets and rate risk, and use a risk assessment to aim security tests (K2, K4)
> - define security test objectives, scope, approach and stakeholders, and judge KPIs (K3, K4)
> - plan, design and evaluate security tests, including tests that validate policies, and build an isolated, complete, restorable environment (K2, K3, K4)
> - place security activities in a sequential or iterative lifecycle and analyse requirements and designs for security deficiencies (K3, K4)
> - test hardening, authentication and authorization, encryption, firewalls, intrusion detection, malware scanning, obfuscation and security training (K2, K3)
> - analyse attacker reconnaissance, motivations and social engineering, and raise security awareness (K2, K3, K4)
> - report security results confidentially, choose tools and apply standards (K2, K4)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name | ISTQB Security Tester (CT-SEC); the syllabus is titled 'Advanced Level Syllabus', subject 'Security Tester' | [KB#287] [KB#289] |
| Version and release | the page lists the download as 'ISTQB CT-SEC Syllabus v1.0 2016' [KB#295]; formally released by the ISTQB General Assembly on March 18, 2016 [KB#296] | [KB#295] [KB#296] |
| Prerequisite | the Certified Tester Foundation Level certificate and not less than 3 (three) years of relevant academic, practical, or consulting experience | [KB#300] |
| Exam | 45 questions · 80 points · pass mark 52 points · 120 minutes, +25% for non-native-language candidates | [KB#302] [KB#304] [KB#306] [KB#307] |
| Pass rule | 52 / 80 = 65% [calc], the same as the general ISTQB rule | [calc] |
| Recommended training time | no total is printed. The syllabus says there are ten chapters [KB#308] and prints minutes for the chapters 105 + 130 + 140 + 225 + 240 + 105 + 70 + 55 + 40 = 1110 [calc] [KB#309] | [KB#308] [KB#309] |
| Learning objectives | 71 in total: 35 K2, 22 K3, 14 K4, none K1 (counted from this book's objective entries in section 3 [calc]; the syllabus prints no total) | [calc] |
| Business outcomes | the page lists business outcomes for Advanced Level testers who have passed the Advanced Security Tester module exam | [KB#293] |
| Audience | people who have some experience in security testing | [KB#312] |
| Exam questions per chapter | 4 + 6 + 6 + 8 + 8 + 5 + 2 + 2 + 2 = 43 [calc], two short of the 45 total | [KB#1894] [KB#1895] [KB#1896] [KB#1897] [KB#1898] [KB#1899] [KB#1900] [KB#1901] [KB#1902] |
| Sample exams | the certification page offers sample exams for download (link only) | [KB#313] |

Two numbers worth memorising now: **52 of 80 points**, and **thirty-six objectives at K3 or K4** [calc] (22 K3 and 14 K4). Thinking and applying, not recall, carry this exam.

## 2. Who it is for, and how to study this page
CT-SEC is for testers who already work near security and want an Advanced-level, risk-driven method: plan, perform and evaluate security tests from several perspectives (policy, risk, standards, requirements, vulnerability), test security mechanisms such as hardening, authentication, encryption, firewalls and intrusion detection, and understand the attacker's mind. The audience on the official page is people who have some experience in security testing [KB#312]. For a fresh QA engineer it is a long-term target, but its content is a superb syllabus for self-study now: it teaches you to start from assets and risk, to align tests with the organisation's security policy, and to report in a way that stakeholders can act on.

How to study this page:
1. Read At a glance and the Syllabus map once to see the shape; thirty-six objectives are applied or analytical (K3 or K4), and those carry the exam weight.
2. Work through Core concepts chapter by chapter. Each objective has its own heading with its id, so a bank item can point straight to it.
3. Do the Worked example, Try it and Now alone blocks with a pencil; check yourself against the answer key in section 9 only afterwards.
4. Sit the practice bank (practice/ct-sec.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book.
5. Only test systems you are authorised to test. Every test idea on this page is for authorised, written-approved work (section 5, step A).

## 3. Syllabus map
Minutes are the chapter times printed in the chapter headings; chapter 0 is the introduction and has none. The levels in this certificate are K2 understand, K3 apply, K4 analyze (read from the objective verbs below). The 9.x objectives are printed in the syllabus without the AS- prefix [KB#1855]; this page writes AS-9.x.y for uniformity. Per-chapter objective counts are counted from the rows below [calc].

| Ch. | Title | Minutes | Share of 1110 [calc] | Objectives [calc] | Exam questions |
|---|---|---|---|---|---|
| 1 | The Basis of Security Testing | 105 [KB#309] | 9.5% [calc] | 6 [calc] | 4 questions, K2 = 2, K3 = 0, K4 = 2 [KB#1894] |
| 2 | Security Testing Purposes, Goals and Strategies | 130 [KB#309] | 11.7% [calc] | 10 [calc] | 6 questions, K2 = 2, K3 = 3, K4 = 1 [KB#1895] |
| 3 | Security Testing Processes | 140 [KB#309] | 12.6% [calc] | 8 [calc] | 6 questions, K2 = 2, K3 = 2, K4 = 2 [KB#1896] |
| 4 | Security Testing Throughout the Software Lifecycle | 225 [KB#309] | 20.3% [calc] | 12 [calc] | 8 questions, K2 = 2, K3 = 4, K4 = 2 [KB#1897] |
| 5 | Testing Security Mechanisms | 240 [KB#309] | 21.6% [calc] | 16 [calc] | 8 questions, K2 = 4, K3 = 4, K4 = 0 [KB#1898] |
| 6 | Human Factors in Security Testing | 105 [KB#309] | 9.5% [calc] | 7 [calc] | 5 questions [KB#1899] |
| 7 | Security Test Evaluation and Reporting | 70 [KB#309] | 6.3% [calc] | 4 [calc] | 2 questions, K2 = 2, K3 = 0, K4 = 0 [KB#1900] |
| 8 | Security Testing Tools | 55 [KB#309] | 5.0% [calc] | 4 [calc] | 2 questions, K2 = 1, K3 = 0, K4 = 1 [KB#1901] |
| 9 | Standards and Industry Trends | 40 [KB#309] | 3.6% [calc] | 4 [calc] | 2 questions, K2 = 2, K3 = 0, K4 = 0 [KB#1902] |

The exam table prints 43 questions across the nine chapters [calc] against the 45 questions of the exam [KB#302]; it does not say where the other two sit, so which chapters hold them is **not confirmed**. The K-level split of the whole exam is likewise not a verified entry here.

| Objective | Level | Text | Source |
|---|---|---|---|
| AS-1.1.1 | K2 | Understand the role of risk assessment in supplying information for security test planning and design and aligning security testing with business needs | [KB#1778] |
| AS-1.1.2 | K4 | Identify the significant assets to be protected, the value of each asset and the data required to assess the level of security needed for each asset | [KB#1779] |
| AS-1.1.3 | K4 | Analyze the effective use of risk assessment techniques in a given situation to identify current and future security threats | [KB#1780] |
| AS-1.2.1 | K2 | Understand the concept of security policies and procedures and how they are applied in information systems | [KB#1781] |
| AS-1.2.2 | K4 | Analyze a given set of security policies and procedures along with security test results to determine effectiveness | [KB#1782] |
| AS-1.3.1 | K2 | Understand the purpose of a security audit | [KB#1783] |
| AS-2.2.1 | K2 | Understand why security testing is needed in an organization, including benefits to the organization such as risk reduction and higher levels of confidence and trust | [KB#1784] |
| AS-2.3.1 | K2 | Understand how project realities, business constraints, software development lifecycle, and other considerations affect the mission of the security testing team | [KB#1785] |
| AS-2.4.1 | K2 | Explain why security testing goals and objectives must align with the organization's security policy and other test objectives in the organization | [KB#1786] |
| AS-2.4.2 | K3 | For a given project scenario, demonstrate the ability to identify security test objectives based on functionality, technology attributes and known vulnerabilities | [KB#1787] |
| AS-2.4.3 | K2 | Understand the relationship between information assurance and security testing | [KB#1788] |
| AS-2.5.1 | K3 | For a given project, demonstrate the ability to define the relationship between security test objectives and the need for strength of integrity of sensitive digital and physical assets | [KB#1789] |
| AS-2.6.1 | K4 | Analyze a given situation and determine which security testing approaches are most likely to succeed | [KB#1790] |
| AS-2.6.2 | K4 | Analyze a situation in which a given security testing approach failed, identifying the likely causes of failure | [KB#1791] |
| AS-2.6.3 | K3 | For a given scenario, demonstrate the ability to identify the various stakeholders and illustrate the benefits of security testing for each stakeholder group | [KB#1792] |
| AS-2.7.1 | K4 | Analyze KPIs (key performance indicators) to identify security testing practices needing improvement and elements not needing improvement | [KB#1793] |
| AS-3.1.1 | K3 | For a given project, demonstrate the ability to define the elements of an effective security test process | [KB#1794] |
| AS-3.2.1 | K4 | Analyze a given security test plan, giving feedback on strengths and weaknesses of the plan | [KB#1795] |
| AS-3.3.1 | K3 | For a given project, implement conceptual (abstract) security tests, based on a given security test approach, along with identified functional and structural security risks | [KB#1796] |
| AS-3.3.2 | K3 | Implement test cases to validate security policies and procedures | [KB#1797] |
| AS-3.4.1 | K2 | Understand the key elements and characteristics of an effective security test environment | [KB#1798] |
| AS-3.4.2 | K2 | Understand the importance of planning and obtaining approvals before performing any security test | [KB#1799] |
| AS-3.5.1 | K4 | Analyze security test results to determine the following: • Nature of security vulnerability • Extent of security vulnerability • Potential impact of security vulnerability • Suggested remediation • Optimal test reporting methods | [KB#1800] |
| AS-3.6.1 | K2 | Understand the importance of maintaining security testing processes given the evolving nature of technology and threats | [KB#1801] |
| AS-4.1.1 | K2 | Explain why security is best achieved within a lifecycle process | [KB#1802] |
| AS-4.1.2 | K3 | Implement the appropriate security-related activities for a given software lifecycle (e.g., iterative, sequential) | [KB#1803] |
| AS-4.2.1 | K4 | Analyze a given set of requirements from the security perspective to identify deficiencies | [KB#1804] |
| AS-4.3.1 | K4 | Analyze a given design document from the security perspective to identify deficiencies | [KB#1805] |
| AS-4.4.1 | K2 | Understand the role of security testing during component testing | [KB#1806] |
| AS-4.4.2 | K3 | Implement component level security tests (abstract) given a defined coding specification | [KB#1807] |
| AS-4.4.3 | K4 | Analyze the results from a given component level test to determine the adequacy of code from the security perspective | [KB#1808] |
| AS-4.4.4 | K2 | Understand the role of security testing during component integration testing | [KB#1809] |
| AS-4.4.5 | K3 | Implement component integration security tests (abstract) given a defined system specification | [KB#1810] |
| AS-4.5.1 | K3 | Implement an end-to-end test scenario for security testing which verifies one or more given security requirements and tests a described functional process | [KB#1811] |
| AS-4.5.2 | K3 | Demonstrate the ability to define a set of acceptance criteria for the security aspects of a given acceptance test | [KB#1812] |
| AS-4.6.1 | K3 | Implement an end-to-end security retest/regression test approach based on a given scenario | [KB#1813] |
| AS-5.1.1 | K2 | Understand the concept of system hardening and its role in enhancing security | [KB#1814] |
| AS-5.1.2 | K3 | Demonstrate how to test the effectiveness of common system hardening mechanisms | [KB#1815] |
| AS-5.2.1 | K2 | Understand the relationship between authentication and authorization and how they are applied in securing information systems | [KB#1816] |
| AS-5.2.2 | K3 | Demonstrate how to test the effectiveness of common authentication and authorization mechanisms | [KB#1817] |
| AS-5.3.1 | K2 | Understand the concept of encryption and how it is applied in securing information systems | [KB#1818] |
| AS-5.3.2 | K3 | Demonstrate how to test the effectiveness of common encryption mechanisms | [KB#1819] |
| AS-5.4.1 | K2 | Understand the concept of firewalls and the use of network zones and how they are applied in securing information systems | [KB#1820] |
| AS-5.4.2 | K3 | Demonstrate how to test the effectiveness of existing firewall implementations and network zones | [KB#1821] |
| AS-5.5.1 | K2 | Understand the concept of intrusion detection tools and how they are applied in securing information systems | [KB#1822] |
| AS-5.5.2 | K3 | Demonstrate how to test the effectiveness of existing intrusion detection tool implementations | [KB#1823] |
| AS-5.6.1 | K2 | Understand the concept of malware scanning tools and how they are applied in securing information systems | [KB#1824] |
| AS-5.6.2 | K3 | Demonstrate how to test the effectiveness of existing malware scanning tool implementations | [KB#1825] |
| AS-5.7.1 | K2 | Understand the concept of data obfuscation tools and how they are applied in securing information systems | [KB#1826] |
| AS-5.7.2 | K3 | Demonstrate how to test the effectiveness of data obfuscation approaches | [KB#1827] |
| AS-5.8.1 | K2 | Understand the concept of security training as a software lifecycle activity and why it is needed in securing information systems | [KB#1828] |
| AS-5.8.2 | K3 | Demonstrate how to test the effectiveness of security training | [KB#1829] |
| AS-6.1.1 | K2 | Explain how human behavior can lead to security risks and how it impacts the effectiveness of security testing | [KB#1830] |
| AS-6.1.2 | K3 | For a given scenario, demonstrate the ability to identify ways in which an attacker could discover key information about a target and apply measures to protect the environment | [KB#1831] |
| AS-6.1.3 | K2 | Explain the common motivations and sources for performing computer system attacks | [KB#1832] |
| AS-6.1.4 | K4 | Analyze an attack scenario (attack performed and discovered) and identify possible sources and motivation for the attack | [KB#1833] |
| AS-6.2.1 | K2 | Explain how security defenses can be compromised by social engineering | [KB#1834] |
| AS-6.3.1 | K2 | Understand the importance of security awareness throughout the organization | [KB#1835] |
| AS-6.3.2 | K3 | Given certain test outcomes, apply appropriate actions to increase security awareness | [KB#1836] |
| AS-7.1.1 | K2 | Understand the need to revise security expectations and acceptance criteria as the scope and goals of a project evolve | [KB#1837] |
| AS-7.2.1 | K2 | Understand the importance of keeping security test results confidential and secure | [KB#1838] |
| AS-7.2.2 | K2 | Understand the need to create proper controls and data-gathering mechanisms to provide the source data for the security test status reports in a timely, accurate, and precise fashion (e.g., a security test dashboard) | [KB#1839] |
| AS-7.2.3 | K4 | Analyze a given interim security test status report to determine the level of accuracy, understandability, and stakeholder appropriateness | [KB#1840] |
| AS-8.1.1 | K2 | Explain the role of static and dynamic analysis tools in security testing | [KB#1841] |
| AS-8.2.1 | K4 | Analyze and document security testing needs to be addressed by one or more tools | [KB#1842] |
| AS-8.2.2 | K2 | Understand the issues with open source tools | [KB#1843] |
| AS-8.2.3 | K2 | Understand the need to evaluate the vendor’s capabilities to update tools on a frequent basis to stay current with security threats | [KB#1844] |
| AS-9.1.1 | K2 | Understand the benefits of using security testing standards and where to find them | [KB#1855] |
| AS-9.1.2 | K2 | Understand the difference in applicability of standards in regulatory versus contractual situations | [KB#1856] |
| AS-9.2.1 | K2 | Understand the difference between mandatory (normative) and optional (informative) clauses within any standard | [KB#1857] |
| AS-9.3.1 | K2 | Understand where to learn of industry trends in information security | [KB#1858] |

## 4. Core concepts, explained

**Chapter 1: The Basis of Security Testing (105 minutes) [KB#309]; exam: 4 questions, K2 = 2, K3 = 0, K4 = 2 [KB#1894]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Risk assessment / security audit | The assessment estimates risk to assets; the audit is an independent review against the policy or a standard. |
| Policy / procedure | A policy states what must hold; a procedure says the steps to follow it. |
| Asset / threat / vulnerability | An asset is what is worth protecting; a threat is a source of harm; a vulnerability is the weakness that lets the threat work. |
| Likelihood / impact | Risk is a function of both; one without the other does not rank a risk. |


### AS-1.1.1 Understand the role of risk assessment in supplying information for security test planning and design and aligning security testing with business needs (K2) {#AS-1.1.1}
Syllabus objective [KB#1778].

Functional testing is based on requirements, use cases and models. Security testing is based on the **security aspects** of those, and also on security risks, policies and procedures, attacker behaviour and known vulnerabilities. **Risk** is a function of the adverse impact if an event occurs and the likelihood that it occurs. A **security risk assessment** tells you which assets are at risk and by how much; that lets you aim the most rigorous testing at the areas of greatest exposure and align the tests with the business's security objectives.

An assessment is a snapshot: repeat it regularly, ask several people so that risks are not missed, and use an established methodology (the syllabus points to NIST's guide for conducting risk assessments) as a checklist. To prepare, fix the purpose, scope, assumptions and constraints, information sources and the risk model. To conduct it, identify threat sources and events, vulnerabilities and predisposing conditions, then likelihood and impact. Then communicate and share the results with the stakeholders: customers and users, the public and society, regulators.

### AS-1.1.2 Identify the significant assets to be protected, the value of each asset and the data required to assess the level of security needed for each asset (K4) {#AS-1.1.2}
Syllabus objective [KB#1779].

**Asset identification** asks five questions. Which assets are valuable (customer data, business plans, source code, intellectual property, employee records, physical prototypes, reputation)? How valuable (future revenue, value to a competitor, effort to recreate, fines for loss or for the inability to produce data)? Where are they located (servers, mobile devices, the cloud, forgotten USB drives, paper)? How are they accessed (the LAN, a VPN, e-mail, media passed from person to person)? How are they secured (encryption, authentication, authorisation)? Non-digital assets count too. The value and the location decide how much security is needed and where the tests go.

*Worked example.* A dental clinic with one reception PC, a patient database on a rented server, and paper X-ray folders in a cabinet.
- Asset: patient records. Value: high (fines for leaks, loss of trust). Location: rented server and one backup disk. Access: staff over VPN. Security: password only.
- Asset: X-ray folders. Value: medium. Location: unlocked cabinet. Access: anyone in the clinic. Security: none.
- Data needed to assess the level of security: who may read each asset, what a breach costs, and what protection exists today.
- Result: the records need the strongest tests (authentication, encryption); the cabinet is a physical finding for the audit.

*Try it.* A small online shop holds a customer table, card tokens held by a payment provider, product photos and the owner's e-mail archive. List the assets, rate each value high, medium or low, and say where each is located.

*Now alone.* A school keeps pupil grades in a web portal, exam papers on a teacher's laptop and a printed staff phone list at the gate. For each asset give value, location, how it is accessed and how it is secured today, and name the one asset that needs the first test.


### AS-1.1.3 Analyze the effective use of risk assessment techniques in a given situation to identify current and future security threats (K4) {#AS-1.1.3}
Syllabus objective [KB#1780].

A risk assessment technique is effective when it finds the threats that matter now and the ones that are coming. Effective use means: an established methodology used as a checklist; several people with different views (developers, operations, the business); a complete asset list as the starting point; scores for likelihood and impact that stakeholders recognise; and a repeat when the system, the interfaces or the threats change. Future threats come from new technology, new interfaces, expiring protections, and attackers' growing resources; an assessment that only lists today's incidents misses them.

*Worked example.* Situation: a retailer's risk assessment was made once, two years ago, by one security officer, from a list of servers.
- Weakness 1: one person, so risks that other roles see are missed.
- Weakness 2: a list of servers, not of assets, so paper records, laptops and the mobile app are missing.
- Weakness 3: never repeated, so the new payment API and the move to the cloud are not in it.
- Verdict: not effective for current or future threats. Fix: use a methodology as a checklist, run a workshop with several roles, add all assets, and repeat on every major change and at least every year.

*Try it.* An assessment lists only attacks that already happened to the company. Is it effective for future threats? Give two reasons.

*Now alone.* A bank's assessment is repeated every year with the same three people and the same template, but the bank just launched a mobile wallet and opened a partner API. Analyse the assessment: name three weaknesses and the change that would fix each.


### AS-1.2.1 Understand the concept of security policies and procedures and how they are applied in information systems (K2) {#AS-1.2.1}
Syllabus objective [KB#1781].

Security **policies** derive from the risk assessment and state what must be protected and how; **procedures** say how to follow them step by step. The syllabus lists examples: acceptable use, minimum access, network access, remote access, Internet access, user account management, data classification, configuration and change management, server security, mobile devices. A data classification example is public, confidential, highly confidential, private and secret. Policies apply to information systems through technical controls (permissions, configuration) and through people's behaviour.

### AS-1.2.2 Analyze a given set of security policies and procedures along with security test results to determine effectiveness (K4) {#AS-1.2.2}
Syllabus objective [KB#1782].

Testers analyse policies together with test results to judge whether the policy is effective. A policy can be missing (no rule for a risky area), ambiguous (cannot be tested), or well written but not implemented (the test shows the system does not follow it). A minimum-access policy is only as good as the authorisation tests that show that it holds. The result of the analysis is a finding about the policy or about the implementation, with the evidence.

*Worked example.* Policy: "Accounts lock after three failed logins." Test results: the web login locks at the third failure; the mobile API accepts forty failed attempts without locking.
- Policy statement: clear and testable.
- Implementation: followed on the web, not followed on the mobile API.
- Finding: the policy is effective only on one channel; the mobile API violates it (severity high, brute force becomes possible).
- Recommendation: enforce the lock in the shared authentication service, and add the mobile channel to the regression tests.

*Try it.* Policy: "Passwords must be changed every month." A password audit tool shows that many users alternate between two passwords. Is the policy effective? What is the finding?

*Now alone.* Policy: "Only the payroll team may see bank details." Test results: a payroll clerk, a manager and a contractor account can all open the bank-details page; an audit log exists but nobody reviews it. Analyse the policy and the test results and state two findings and a recommendation.


### AS-1.3.1 Understand the purpose of a security audit (K2) {#AS-1.3.1}
Syllabus objective [KB#1783].

A **security audit** is an independent review of the organisation against the policy or a standard; it supplements testing and shows where to test. Typical audit findings in the syllabus: inadequate physical security (reports thrown in the bin), inadequate password maintenance, inadequate control of user rights and sharing, inadequate server-level security (ports, data, accounts), vendor security updates not applied, inadequate intrusion detection, and no response plans for a breach. The purpose is evidence and improvement, not blame.

**Chapter 2: Security Testing Purposes, Goals and Strategies (130 minutes) [KB#309]; exam: 6 questions, K2 = 2, K3 = 3, K4 = 1 [KB#1895]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Information assurance / security testing | Information assurance is the wider discipline; security testing is one way to gain evidence, as testing is to quality assurance. |
| Test objective / test approach | An objective says what is verified; an approach says how and by whom. |
| Coverage KPI / effectiveness KPI | Coverage KPIs say how much was tested; effectiveness KPIs say how well, from vulnerabilities found before and after release. |
| Scope too small / scope too large | Too small and confidence is not achieved; too large and the resources run out. |


### AS-2.2.1 Understand why security testing is needed in an organization, including benefits to the organization such as risk reduction and higher levels of confidence and trust (K2) {#AS-2.2.1}
Syllabus objective [KB#1784].

Security testing cannot guarantee safety, but it identifies risks, evaluates the existing defences, shows due diligence (which may help in a legal defence) and builds the confidence and trust of customers. Benefits to the organisation are risk reduction and higher confidence and trust. Security often cannot be tested in; it must be built in through requirements, design and secure coding, and testing checks that this was done.

### AS-2.3.1 Understand how project realities, business constraints, software development lifecycle, and other considerations affect the mission of the security testing team (K2) {#AS-2.3.1}
Syllabus objective [KB#1785].

The mission of the security testing team depends on project realities (budget, schedule, staff), business constraints (regulation, contracts, customers), the software lifecycle and the culture of the organisation. A team in a regulated bank, an Agile start-up and a public agency each get a different mission from the same syllabus. Understand the context first, then set the mission.

### AS-2.4.1 Explain why security testing goals and objectives must align with the organization's security policy and other test objectives in the organization (K2) {#AS-2.4.1}
Syllabus objective [KB#1786].

Security testing goals and objectives must align with the organisation's security policy and with the other test objectives. Without alignment, unauthorised tests happen, tests have no purpose, or the tests contradict what the organisation allows. The security testing policy states which tests are permitted and who approves them.

### AS-2.4.2 For a given project scenario, demonstrate the ability to identify security test objectives based on functionality, technology attributes and known vulnerabilities (K3) {#AS-2.4.2}
Syllabus objective [KB#1787].

**Test objectives** should exist for each security feature and reflect the technology attributes (web, mobile, cloud, LAN) and known vulnerabilities. Examples from the syllabus: verify that password authentication applies the correct strength rule; verify that all data entry fields are input validated to prevent SQL injection; verify that customer data files are encrypted at the correct strength. Write each objective so it can be checked: what is tested, against which rule, with which result.

*Worked example.* Scenario: a hospital's appointment web app with a patient login, a payment page and a mobile client, hosted in the cloud; a known issue class for web forms is SQL injection.
- Functionality: login. Objective: verify that a password that breaks the strength rule is rejected and that five failed logins lock the account.
- Technology attribute (web, cloud): objective: verify that all traffic to the app uses an encrypted protocol and that the storage of patient files is encrypted.
- Known vulnerability (SQL injection): objective: verify that every data entry field is input validated and that injected commands are rejected.

*Try it.* Scenario: a mobile banking app with a transfer function and a fingerprint login. Write one security test objective for the transfer function, one for the technology (mobile) and one for a known vulnerability.

*Now alone.* Scenario: a company intranet, hosted on its own LAN, with a file upload for HR documents and single sign-on. Write four checkable security test objectives, one each from functionality, technology attributes, a known vulnerability and the security policy "documents with personal data are confidential".


### AS-2.4.3 Understand the relationship between information assurance and security testing (K2) {#AS-2.4.3}
Syllabus objective [KB#1788].

**Information assurance** is the wider concept: it covers the confidentiality, integrity and availability of information through its whole life, including people and process. Security testing is one way to gain assurance, as testing is one part of quality assurance. The relationship is like quality assurance to testing: the wider discipline sets the goals, the narrower activity produces evidence.

### AS-2.5.1 For a given project, demonstrate the ability to define the relationship between security test objectives and the need for strength of integrity of sensitive digital and physical assets (K3) {#AS-2.5.1}
Syllabus objective [KB#1789].

The scope and coverage of security testing must match the strength of integrity that the sensitive digital and physical assets need. If the scope is too small, confidence is not achieved; if it is too large, the resources run out. Link each asset's classification to a test depth: public data gets light checks, highly confidential data gets rigorous, repeated tests with independent review.

*Worked example.* Assets and classification: marketing brochure (public), employee addresses (confidential), customer card data and health records (highly confidential).
- Brochure: a light check of the publishing process (one day).
- Employee addresses: access-control and encryption tests (five days).
- Card data and health records: full risk-based tests, code review of input validation, encryption tests, independent penetration test (twenty days).
- Relationship: the stronger the integrity needed for the asset, the deeper and more repeated the test objectives that cover it.

*Try it.* Three assets: a public price list, an internal wiki and a database of payment cards. Order them by the integrity strength they need and say which gets the deepest tests.

*Now alone.* A company can afford thirty days of security testing. Assets: patient records (highly confidential), staff rota (internal), public website (public). Allocate the days with reasons, and say what the risk of putting equal days on each is.


### AS-2.6.1 Analyze a given situation and determine which security testing approaches are most likely to succeed (K4) {#AS-2.6.1}
Syllabus objective [KB#1790].

To choose an approach that is likely to succeed, consider: the source of the system (built in-house, bought, outsourced), previous security testing, the policies, previous risk assessments, the technical environment, the skills of the team, common risks, and the constraints and assumptions. Include stakeholders from several groups. The answer to a K4 task is a choice plus the reason from these factors.

*Worked example.* Situation: a bought booking system, customised by a supplier; no source code access; the last test was a scan two years ago; the team has two testers with web experience; a regulator audit in three months.
- Source: bought, no code, so no white-box review of the base product.
- Previous testing: old, so a fresh risk assessment first.
- Skills: web testers, so black-box web tests and configuration checks are realistic; a penetration test is bought.
- Constraint: three months. Approach: risk assessment, black-box web tests on the customised parts, policy-validating tests, external penetration test of the highest risks. Reason: matches the access, the skills and the deadline.

*Try it.* Situation: an in-house application with full source access, two security-trained developers and no prior testing. Name two approach elements that are likely to succeed and the factor behind each.

*Now alone.* Situation: a cloud service built by a supplier, source not available, strict regulation, a team without penetration-testing skills, six weeks. Select an approach (three elements) and give the factor behind each.


### AS-2.6.2 Analyze a situation in which a given security testing approach failed, identifying the likely causes of failure (K4) {#AS-2.6.2}
Syllabus objective [KB#1791].

Analysing a failed approach means finding the likely causes by root cause. The syllabus lists: lack of executive leadership or resources, lack of skills or tools, misalignment with policy, poor understanding of the risks or of the system's purpose, and missing technical information. For each cause, ask what evidence in the failure points to it and what change would have prevented it.

*Worked example.* Failure: a security test of a customer portal missed a serious flaw that a customer found.
- Evidence: tests covered the login page only; the file upload (new) was not in scope; testers had no web skills; the plan was never reviewed with the product owner.
- Causes: poor understanding of the system's purpose (the upload was a core feature), lack of skills, no stakeholder input.
- Prevention: involve the product owner in the scope, train or hire web testers, repeat the risk assessment when features are added.

*Try it.* A penetration test found nothing, yet two months later the company was breached through a forgotten test server. Name two likely causes of failure of the approach.

*Now alone.* An approach failed: security tests were run by the developers who built the system, with a scanner nobody understood, on a test server that differed from production; management never saw the results. Identify four likely causes and one fix for each.


### AS-2.6.3 For a given scenario, demonstrate the ability to identify the various stakeholders and illustrate the benefits of security testing for each stakeholder group (K3) {#AS-2.6.3}
Syllabus objective [KB#1792].

Identify the stakeholders and what each gains from security testing. Typical groups: executive management (risk reduction, due diligence), the business owner (protected revenue), developers (early, precise findings), operations (fewer incidents), the security officer and auditors (evidence for the policy), customers and users (trust), and regulators (compliance). The benefit statement differs per group, and so does the report.

*Worked example.* Scenario: a payment app of a mid-size bank.
- Executive management: lower risk of a breach and demonstrable due diligence.
- Product owner: protected revenue and a safer launch.
- Developers: findings early, with reproduction steps, so fixes are cheap.
- Operations: fewer incidents at night.
- Auditors and regulator: evidence that the policy is tested.
- Customers: trust that their money and data are safe.

*Try it.* For a hospital's patient portal, name three stakeholder groups and one benefit of security testing for each.

*Now alone.* A city council tests its tax-payment site. Name five stakeholder groups and, for each, the benefit and the one thing you would put in their report.


### AS-2.7.1 Analyze KPIs (key performance indicators) to identify security testing practices needing improvement and elements not needing improvement (K4) {#AS-2.7.1}
Syllabus objective [KB#1793].

To improve security testing practices, first evaluate the existing ones against objective measures taken from the goals. Key metrics: coverage levels of security risks by tests, of security policies and practices by tests, and of security requirements by tests; and the effectiveness of past security testing, based on when and where vulnerabilities were found, before and after release. Evaluate in the short and long term, process and organisation, people, tools, systems and techniques. Keep what works and change what does not.

*Worked example.* KPIs of last year: risk coverage by tests 90%; policy coverage 40%; requirements coverage 85%; vulnerabilities found before release 12, found after release 9.
- Risk and requirements coverage are good: do not change the approach for them.
- Policy coverage is low: policy-validating tests are the practice that needs improvement.
- Effectiveness: 9 of 21 found after release is 43%, too many escapes; look at where they were introduced and which tests missed them.
- Decision: add policy-validating tests and a post-release analysis; leave risk-based planning as is.

*Try it.* KPIs: risk coverage 50%, policy coverage 95%, requirements coverage 90%, escapes after release 1 of 20. Which practice needs improvement and which does not?

*Now alone.* KPIs: risk coverage 70%, policy coverage 60%, requirements coverage 95%, vulnerabilities found before release 30 and after release 15. Analyse the KPIs: name the practices that need improvement, the one that does not, and one action.


**Chapter 3: Security Testing Processes (140 minutes) [KB#309]; exam: 6 questions, K2 = 2, K3 = 2, K4 = 2 [KB#1896]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Conceptual (abstract) test / concrete test | The abstract test names the target and the secure result; the concrete test adds data and commands. |
| Isolated / complete / restorable | Isolated keeps tests and malware away from other systems; complete includes the production controls; restorable allows repeat and recovery. |
| Test planning / approval | The plan says what is tested; the approval is the written permission to do it. |
| Incident report / final security report | The incident report is per vulnerability, with steps; the final report summarises the effort and may be confidential. |


### AS-3.1.1 For a given project, demonstrate the ability to define the elements of an effective security test process (K3) {#AS-3.1.1}
Syllabus objective [KB#1794].

The security test process follows the general ISTQB process: planning and control (define objectives, scope, resources, estimates, metrics, entry and exit criteria, monitor), analysis and design (review the test basis such as risk assessments, requirements and policies, define conceptual tests), implementation and execution (build the environment, run the tests, log), evaluation (compare results with criteria, report) and maintenance (change tests as threats change). The goal of the planning step is a scope of testing that corresponds to the security risks.

*Worked example.* Project: a patient portal, release in ten weeks.
- Planning and control: scope = login, records, payments, API; objectives from the risk assessment; two testers; exit criteria: no open high vulnerability.
- Analysis and design: review the risk assessment, requirements and policies; define abstract tests per risk.
- Implementation and execution: isolated production-like environment; approval to test; run tests in risk order; log evidence.
- Evaluation: compare results with exit criteria; report in the agreed outline.
- Maintenance: update the tests when the threat model changes.

*Try it.* Name the five steps of the security test process and the main output of each.

*Now alone.* A new online-voting pilot needs a security test process. Define one element for each of the five steps and name one entry or exit criterion.


### AS-3.2.1 Analyze a given security test plan, giving feedback on strengths and weaknesses of the plan (K4) {#AS-3.2.1}
Syllabus objective [KB#1795].

A security test plan contains the approach, the risks and threat models, the requirements, the test design techniques, cases and scenarios, the test environment, the entry and exit criteria, the schedule and the approvals. Analysing a plan means checking each element for presence, fit to the risks and feasibility, and giving feedback on strengths and weaknesses.

*Worked example.* Plan extract: "Run an automated scan on all servers in the last week. Environment: the shared QA server. Exit criterion: the scan finishes. Approvals: none needed."
- Strengths: a clear activity and time.
- Weaknesses: no link to risks or threat models; scan only, no design techniques; the shared QA server is not isolated and not production-like; the exit criterion is an activity, not a result; no approval for an intrusive scan.
- Feedback: add the risk basis, techniques per risk, an isolated complete environment, exit criteria such as no open high vulnerability, and written approval.

*Try it.* A plan has an approach, a schedule and a tool list, nothing else. Name three missing elements.

*Now alone.* Plan extract: "Test the web shop for security in the last two days before go-live with whatever tool the team knows; results are reported to the project manager only; the test runs on production at night." Give two strengths and four weaknesses with feedback.


### AS-3.3.1 For a given project, implement conceptual (abstract) security tests, based on a given security test approach, along with identified functional and structural security risks (K3) {#AS-3.3.1}
Syllabus objective [KB#1796].

A **conceptual (abstract) security test** states what is attacked or verified and what the secure result is, without concrete data or tool commands. Derive them from the chosen approach and from the functional and structural security risks: for each risk, one or more abstract tests, later made concrete. Example forms: "verify that the system rejects input that contains database commands in every entry field", "verify that a user cannot reach a function outside their role by changing the address". Keep them traceable to the risk.

*Worked example.* Risks of an online-banking transfer page: injection through the amount field (functional risk), access to another user's account by changing the account number (functional), and unvalidated data reaching the database layer (structural).
- Abstract test 1: verify that the amount and reference fields reject input that contains database commands.
- Abstract test 2: verify that changing the account number in the request does not show another customer's account.
- Abstract test 3: verify that the data layer rejects a malformed value even if the page validation is bypassed.
- Each test is traceable to its risk and is made concrete later with data and tools.

*Try it.* A login page has the risks password guessing and session theft. Write one abstract test for each.

*Now alone.* A file-sharing feature has the risks unauthorised download of another user's file (functional) and unvalidated file names reaching the file system (structural). Write three abstract tests and trace each to a risk.


### AS-3.3.2 Implement test cases to validate security policies and procedures (K3) {#AS-3.3.2}
Syllabus objective [KB#1797].

Test cases that **validate security policies and procedures** turn a policy statement into steps and an expected result. Example from the syllabus: a policy that an account is locked after three unsuccessful logins; the test attempts three wrong logins, verifies the lock and issues a temporary password and tests it. Each case names the policy clause it validates, the steps and the result that shows compliance.

*Worked example.* Policy: "A session ends after fifteen minutes of inactivity; a password must have at least ten characters and one digit."
- Case 1: log in, wait sixteen minutes without action, click; expected: the session is ended and login is required.
- Case 2: set the password "abcdefghi1" (ten characters, one digit); expected: accepted.
- Case 3: set the password "abcdefghij" (no digit); expected: rejected with the rule shown.
- Case 4: set the password "abc1" (too short); expected: rejected.

*Try it.* Policy: "Passwords are never shown in clear on screen." Write two test cases that validate it.

*Now alone.* Policy: "After three failed logins the account is locked for thirty minutes and the user is told to contact support." Write four cases: the lock, the boundary, the unlock and the message.


### AS-3.4.1 Understand the key elements and characteristics of an effective security test environment (K2) {#AS-3.4.1}
Syllabus objective [KB#1798].

An effective **security test environment** is **isolated** (from other systems, depending on the malware risk), **complete** (reflecting production, including its security controls such as the firewall and the web application firewall) and **restorable** (so tests can be repeated and the environment recovered after corruption). A shared QA server, or one that lacks the production controls, makes the results unreliable.

### AS-3.4.2 Understand the importance of planning and obtaining approvals before performing any security test (K2) {#AS-3.4.2}
Syllabus objective [KB#1799].

Planning and approvals come before any security test. Obtain written authorisation for the scope, the environments, the destructive limits, the time window and the person to call if something breaks. Inform operations so that tests are not mistaken for real attacks. Unapproved security testing can be a legal and employment problem.

### AS-3.5.1 Analyze security test results to determine the following: • Nature of security vulnerability • Extent of security vulnerability • Potential impact of security vulnerability • Suggested remediation • Optimal test reporting methods (K4) {#AS-3.5.1}
Syllabus objective [KB#1800].

Analyse a security test result to determine five things: the **nature** of the vulnerability, its **extent**, its **potential impact**, the **suggested remediation**, and the **best way to report** it. A security incident report states at least the tester, the test environment, the test steps (so that results can be recreated), the nature, the extent, the potential impact and the suggested remediation. Reports get a special category and may need restricted access, for example when the testers are independent, when a vulnerability is not immediately resolved, or when insiders are a possible threat.

*Worked example.* Result: the search field of a booking site returns the full customer table when the input contains a database command.
- Nature: SQL injection in the search parameter.
- Extent: all queries built by the same function; three other pages use it.
- Potential impact: disclosure of 80,000 customer records; legal and reputation damage.
- Remediation: parameterised queries in the shared function, input validation, least-privilege database account; retest.
- Reporting: restricted report to the security officer and the development lead now; summary without details for management.

*Try it.* Result: a test server accepts the old TLS protocol version. Give nature, extent, potential impact and remediation in one line each.

*Now alone.* Result: any logged-in user can read other users' invoices by changing the invoice number in the address. Analyse the result: nature, extent (how would you find out), impact, remediation and who gets which report.


### AS-3.6.1 Understand the importance of maintaining security testing processes given the evolving nature of technology and threats (K2) {#AS-3.6.1}
Syllabus objective [KB#1801].

The security testing targets and threats change daily, so the security test process must be designed to change easily. Maintenance often means adding new types of tests in response to new types of threats, retiring tests for removed features, and evaluating new tools that add power or flexibility. Without it, old tests pass while new attack paths stay open.

**Chapter 4: Security Testing Throughout the Software Lifecycle (225 minutes) [KB#309]; exam: 8 questions, K2 = 2, K3 = 4, K4 = 2 [KB#1897]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| White-box / black-box fuzzing | White-box fuzzing uses code instrumentation on small blocks and finds memory problems faster; black-box fuzzing sends random input from outside. |
| Component / component integration testing | Component tests look at one unit's controls; integration tests look at the interfaces and the trust between components. |
| System / acceptance testing | System testing is the first end-to-end run; acceptance testing is in a realistic operational environment against acceptance criteria. |
| Retest / regression | Retest confirms the fix; regression confirms that nothing else broke, end to end for security. |


### AS-4.1.1 Explain why security is best achieved within a lifecycle process (K2) {#AS-4.1.1}
Syllabus objective [KB#1802].

Security is best achieved within a lifecycle process, because the lifecycle gives a prescribed time for security-related activities (for example asking about security needs when user needs are captured, and applying secure coding while coding), checkpoints for review (security requirements, code changes) and for testing (component tests of secure coding), and entry and exit criteria (no component enters an integrated environment until its security activities are done). Finding such flaws late is difficult and costly, because many other components may need the same fix. The concepts apply to sequential and iterative lifecycles.

### AS-4.1.2 Implement the appropriate security-related activities for a given software lifecycle (e.g., iterative, sequential) (K3) {#AS-4.1.2}
Syllabus objective [KB#1803].

Implement the security-related activities that fit the given lifecycle. Sequential: security requirements and risk assessment in analysis, design review, secure coding and static analysis, component and integration tests, system tests with end-to-end scenarios, acceptance criteria, maintenance regression. Iterative: a short security check on every story (abuse cases in refinement), automated security tests in the pipeline per increment, a risk review at the start of each iteration, a hardening step before release.

*Worked example.* Lifecycle: iterative, two-week sprints, a customer web portal.
- Refinement: ask the security questions for each story (who may do this, which data, abuse cases).
- Development: secure coding checklist, static analysis in the build, component security tests.
- Sprint end: automated security regression (login, access control, input validation) in the pipeline.
- Release: a risk review and a hardening check of configuration before go-live.
- Compare with sequential: the same activities, but spread per increment, not once per phase.

*Try it.* Sequential lifecycle: name the security activity for each of requirements, design, coding and maintenance.

*Now alone.* A team moves from sequential to Scrum. Re-plan five security activities, say in which ceremony or step of the sprint each goes, and give one entry criterion for the integrated environment.


### AS-4.2.1 Analyze a given set of requirements from the security perspective to identify deficiencies (K4) {#AS-4.2.1}
Syllabus objective [KB#1804].

Analyse a set of requirements from the security perspective to identify deficiencies: missing requirements (no rule about who may do what), vague ones ("the system shall be secure", untestable), conflicting ones, requirements that ignore the security policy or the risk assessment, and missing abuse cases. Security requirements should be complete, unambiguous and testable, and typically read as "in the process of doing x, the system must not allow y".

*Worked example.* Requirements: R1 "The system shall be secure." R2 "Users log in with a username and password." R3 "Admins can export all customer data."
- R1: untestable; deficiency: vague. Replace with measurable security requirements.
- R2: missing the password strength, lock-out and session rules; deficiency: incomplete.
- R3: no restriction, no logging, no approval; deficiency: missing control for a high-risk function; no abuse case.
- Result: three deficiencies reported to the analyst, each with a suggested rewrite.

*Try it.* Find the deficiency in the requirement: Customer data shall be protected.

*Now alone.* Requirements: R1 "Files may be uploaded." R2 "Passwords shall be strong." R3 "All actions are logged." Identify at least one security deficiency in each and a testable rewrite.


### AS-4.3.1 Analyze a given design document from the security perspective to identify deficiencies (K4) {#AS-4.3.1}
Syllabus objective [KB#1805].

Analyse a design document from the security perspective to identify deficiencies. Check the design against sound principles: validate all input from untrusted sources, define explicit validation, use cryptography correctly, identify the sensitive data and where it flows, consider the integration with external components, apply least privilege and defence in depth, and plan for change. A deficiency is a place where the design does not say how a principle is met. Passwords, connection strings or other sensitive information should not be stored in clear text on client machines, so a login token kept in a plain file on a mobile device is a deficiency.

*Worked example.* Design extract: "The web tier passes the search text directly to the database layer. Customer data is stored in one table. The app calls a partner API over HTTP and trusts the reply. A single admin role exists."
- Untrusted input reaches the database unvalidated: deficiency, injection risk.
- Sensitive data in one table with no mention of encryption: deficiency, protection missing.
- Partner API over HTTP and trusted reply: deficiency, no encryption, no validation of external data.
- Single admin role: deficiency, no least privilege.
- Report four findings with the principle each one violates.

*Try it.* Design says: "Passwords are stored so that support can read them to users." Which principle is violated?

*Now alone.* Design extract: "Upload files are stored under the web root with their original names; the mobile app keeps the login token in plain text; the system has no plan for key changes." Identify three deficiencies, the violated principle and a design change for each.


### AS-4.4.1 Understand the role of security testing during component testing (K2) {#AS-4.4.1}
Syllabus objective [KB#1806].

During component testing, **white-box (structural)** security testing uses visibility into the code: static analysis and security scanning tools, coverage of statements, decision outcomes or paths, and **fuzz testing** (inputting massive amounts of random data; white-box fuzzing on small blocks gives usable results faster than a black-box tool and detects memory corruption and buffer overflow by instrumenting the code). It can find buffer overflows, malicious code inserted by an insider, and backdoors. **Functional** security testing checks the specified security requirements and also probes what the developers overlooked.

### AS-4.4.2 Implement component level security tests (abstract) given a defined coding specification (K3) {#AS-4.4.2}
Syllabus objective [KB#1807].

Component-level security tests are derived from the coding specification and from secure coding practice. The syllabus quotes the CERT list of the ten secure coding practices as a checklist: validate input, heed compiler warnings, architect and design for security policies, keep it simple, default deny, adhere to least privilege, sanitise data sent to other systems, practise defence in depth, use effective quality assurance techniques, and adopt a secure coding standard. An abstract test states which practice is verified and what the secure result is.

*Worked example.* Specification: function transfer(amount, account) accepts an amount from one cent to 10,000 and an account of exactly ten digits; any other input must be rejected without a database call.
- Abstract test 1 (validate input): amount zero, negative, 10,001 and a text value are rejected.
- Abstract test 2 (validate input): an account with nine digits, eleven digits, letters or an injected command is rejected.
- Abstract test 3 (default deny): a request with an unknown currency code is rejected.
- Abstract test 4 (sanitise output): the query sent on is built with parameters, never by string concatenation.

*Try it.* Specification: a function takes a file name of at most 40 letters or digits. Write two abstract security tests.

*Now alone.* Specification: function reset(email) sends a reset link only to registered users, the link is valid for 30 minutes and works once. Write four abstract tests, each naming the secure coding practice it verifies.


### AS-4.4.3 Analyze the results from a given component level test to determine the adequacy of code from the security perspective (K4) {#AS-4.4.3}
Syllabus objective [KB#1808].

Analyse the results of a component-level test to decide whether the code is adequate from the security perspective. One key measure of adequacy is coverage: requirements-based (percentage of requirements, use and abuse cases, critical functions tested), data-driven (equivalence classes, pairwise), model-based (states, transitions) and structural (percentage of statements, branches, paths; cyclomatic complexity shows how many independent paths exist). Coverage tells you where tests are missing; the failures tell you where the code is weak. Judge both.

*Worked example.* Results for the module "payment": 40 abuse cases specified, 28 tested; statement coverage 92%, branch coverage 61%; fuzz testing found one buffer overflow; two high-risk functions have no negative tests.
- Requirements/abuse coverage: 28 / 40 = 70%, not adequate for a high-risk module.
- Statement coverage is good but branch coverage 61% means many decision outcomes (often error paths) were never taken.
- Fuzz finding: a real vulnerability, the code is not adequate until it is fixed and retested.
- Verdict: not adequate. Needed: the 12 missing abuse cases, negative tests for the two functions, branch coverage raised, retest of the overflow.

*Try it.* A module shows 100% statement coverage and 40% branch coverage. Is that adequate for security? Why?

*Now alone.* Results: requirements covered 95%, abuse cases tested 50%, branch coverage 85%, fuzzing found no failure in 10 minutes of a single run, no negative tests for the password reset. Analyse adequacy and name three actions.


### AS-4.4.4 Understand the role of security testing during component integration testing (K2) {#AS-4.4.4}
Syllabus objective [KB#1809].

Security testing during **component integration** focuses on the interfaces between components: the data passed, the trust each side places in the other, the protocols and the error handling. Components that are secure alone can be insecure together, for example when one trusts the other's output without validation. Information about the organisation and its employees that is published changes over time, so a test built earlier for an interface may stop covering the risk.

### AS-4.4.5 Implement component integration security tests (abstract) given a defined system specification (K3) {#AS-4.4.5}
Syllabus objective [KB#1810].

Abstract component-integration security tests are derived from the system specification: for each interface, verify authentication between components, validation of data crossing the boundary, handling of failed calls, and what is logged. State the interface, the threat and the secure result.

*Worked example.* System specification: the web front end calls an orders service, which calls a payment service and stores data in a database.
- Interface front end to orders: verify that the orders service rejects a call without a valid session token.
- Interface orders to payment: verify that the payment service rejects an amount changed in transit and that the call is encrypted.
- Interface orders to database: verify that data from the front end cannot reach the database as a command.
- Failure handling: verify that when payment is unreachable no order is confirmed and no internal error text is shown.

*Try it.* Two components exchange customer data. Write two abstract integration security tests.

*Now alone.* A mobile app calls an API gateway, which calls a profile service and a notification service. Write four abstract integration tests, one per interface or failure case.


### AS-4.5.1 Implement an end-to-end test scenario for security testing which verifies one or more given security requirements and tests a described functional process (K3) {#AS-4.5.1}
Syllabus objective [KB#1811].

An **end-to-end security test scenario** verifies one or more security requirements through a described functional process. System testing is the first end-to-end exercise of the integrated components and reveals emergent properties. Security requirements are typically written as "in the process of doing x the system should not allow y"; use cases, abuse cases, process models and state-transition models give the steps. Run the functional process and probe the security constraint along the way.

*Worked example.* Requirement: in the process of placing an order, the system should not allow a customer to see or change another customer's order.
- Scenario: customer A logs in, adds a product, places an order and notes the order number.
- Attack step: customer B logs in and requests the order number of A in the address; B also tries to cancel it.
- Expected: B receives an access-denied response; A's order is unchanged and the attempt is logged.
- Verifies the security requirement end to end, through login, order and access control.

*Try it.* Requirement: in the process of resetting a password, the system should not reveal whether an e-mail address is registered. Outline the scenario.

*Now alone.* Requirement: in the process of approving a payment above a limit, the system should not allow one person to approve it alone. Write an end-to-end scenario with the functional steps, the attack step and the expected result.


### AS-4.5.2 Demonstrate the ability to define a set of acceptance criteria for the security aspects of a given acceptance test (K3) {#AS-4.5.2}
Syllabus objective [KB#1812].

Acceptance testing happens in a realistic operational environment, where external threat agents seek weaknesses every day. Security needs belong in the **acceptance criteria**, defined before development or purchase, so that the supplier and the acquirer share an understanding. Criteria can be global (apply to all functions: authentication, user rights, encryption levels, audit trails) or specific (a payment above a limit needs two approvers). Criteria that change during the project must be analysed for their effect on the security tests.

*Worked example.* Acceptance test of a purchased HR system.
- Global criteria: all functions require authentication; access follows the role matrix; personal data is encrypted in storage and transit; every change to personal data is in the audit trail.
- Specific criteria: a salary change above 10% needs approval by a second person; a terminated user cannot log in on the next day.
- Each criterion is verifiable by a test in the production-like acceptance environment.

*Try it.* Write two global and one specific security acceptance criterion for a patient portal.

*Now alone.* A company buys a payment-processing service. Define five security acceptance criteria (global and specific), each testable, and state when they must be agreed.


### AS-4.6.1 Implement an end-to-end security retest/regression test approach based on a given scenario (K3) {#AS-4.6.1}
Syllabus objective [KB#1813].

Security regression testing confirms that the system still resists attempts to defeat its controls after a change, and that the change introduced no new vulnerability. Tests built on individual functions are often insufficient; **end-to-end regression scenarios** give higher confidence that complete transactions run securely. Define a set of scenarios and run it on every change to software, hardware, configuration files, operating systems, databases or networking. Enhancements to usability or efficiency are especially prone to weaken security controls.

*Worked example.* Change: the login page gets a "remember me" feature.
- Regression scenario 1: a user logs in, completes a purchase and the personal data stays protected.
- Regression scenario 2: a user can perform only the actions allowed by their role (a payroll clerk can add an employee but not see bank data).
- New-risk tests: the remember-me token cannot be reused on another device and expires.
- Run all three on every release; add a scenario whenever a vulnerability is fixed.

*Try it.* A configuration change opens a new port for monitoring. Name one end-to-end regression scenario and one new-risk test.

*Now alone.* An update changes the session handling of a banking site. Define the end-to-end security regression set (three scenarios) and one new-risk test, and say when it runs.


**Chapter 5: Testing Security Mechanisms (240 minutes) [KB#309]; exam: 8 questions, K2 = 4, K3 = 4, K4 = 0 [KB#1898]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Authentication / authorization | Authentication proves who; authorization decides what that identity may do. |
| Signature-based / behaviour-based detection | Signature-based blocks the known bad (negative security model); behaviour-based allows the known good (positive security model). |
| Hashing / encryption | Hashing is one-way; encryption can be reversed with the key. |
| Hardening / patching | Hardening reduces the attack surface in many ways; patching is one of them. |
| Firewall / intrusion detection / malware scanner | The firewall restricts traffic between zones; intrusion detection watches for attacks; the scanner looks for malicious software. |
| Obfuscation / encryption | Obfuscation hides data or code and relies on secrecy of the method; encryption relies on a secret key. |


### AS-5.1.1 Understand the concept of system hardening and its role in enhancing security (K2) {#AS-5.1.1}
Syllabus objective [KB#1814].

**System hardening** is the step-by-step reduction of the attack surface: remove unneeded software, accounts, services and ports; patch; log remotely; use strong authentication, encryption, firewalls, intrusion detection, anti-malware and obfuscation. Hardening is a role of the whole system: a hardened server with a default administrator password is not hardened.

### AS-5.1.2 Demonstrate how to test the effectiveness of common system hardening mechanisms (K3) {#AS-5.1.2}
Syllabus objective [KB#1815].

Test hardening by auditing the configuration: look for default passwords, unnecessary services and open ports, obsolete libraries and missing patches; run a vulnerability scanner and static analysis. Also check that the protections are not so restrictive that users switch them off. The pass condition comes from the hardening standard or the security policy, not from the tool.

*Worked example.* Server baseline: no default accounts, only ports for the web service and administration from the admin network, all security patches applied, remote logging on.
- Test 1: try the vendor default administrator login; expected: refused.
- Test 2: scan all ports; expected: only the two baseline ports answer.
- Test 3: run a vulnerability scanner; expected: no finding of missing security patches.
- Test 4: stop the local log service; expected: events still arrive at the remote log.

*Try it.* A new web server must be hardened. Name three tests of the hardening and the expected result of each.

*Now alone.* A database server is delivered by a supplier. Write a hardening test list of five checks from the baseline "no default accounts, only the database port open to the application servers, current patches, encrypted connections, remote logging", with the expected result each.


### AS-5.2.1 Understand the relationship between authentication and authorization and how they are applied in securing information systems (K2) {#AS-5.2.1}
Syllabus objective [KB#1816].

**Authentication** verifies who someone is; **authorization** decides what that authenticated identity may do. They work in sequence: no authorization decision is trustworthy without a trusted identity, and a strong login is worthless if every logged-in user may do everything. Typical mechanisms are passwords, multi-factor authentication, tokens and role-based access control.

### AS-5.2.2 Demonstrate how to test the effectiveness of common authentication and authorization mechanisms (K3) {#AS-5.2.2}
Syllabus objective [KB#1817].

Test authentication with brute-force and dictionary attacks (common passwords, dates of birth, pet names), with lock-out and strength rules, and with SQL injection against the login. Test authorization with forced URLs such as an admin page, by changing identifiers in requests, and by privilege escalation (a normal user tries administrator functions; an unpatched vulnerability may raise privileges). The expected result is refusal and a log entry.

*Worked example.* System: an HR web app with roles employee and manager.
- Authentication test A: try 50 common passwords for one account; expected: the account locks after the policy limit (for example five).
- Authentication test B: enter a database command in the username field; expected: rejected, no bypass.
- Authorization test C: log in as an employee and open the manager page by its address; expected: access denied.
- Authorization test D: as an employee, change the employee number in the request to a colleague's; expected: refused.

*Try it.* Name one authentication test and one authorization test for a web shop with customer and admin roles.

*Now alone.* A project-management tool has roles member, lead and admin. Write four tests, two for authentication and two for authorization, each with its expected result.


### AS-5.3.1 Understand the concept of encryption and how it is applied in securing information systems (K2) {#AS-5.3.1}
Syllabus objective [KB#1818].

**Encryption** protects data stored and data in transit. Know the building blocks: symmetric encryption (one shared key), asymmetric encryption (a key pair), hashing (one-way, used for passwords and integrity) and salting (random data added before hashing so equal passwords give different hashes). Encryption fails through weak algorithms, short keys, poor key management and bad random numbers, not only through the algorithm itself.

### AS-5.3.2 Demonstrate how to test the effectiveness of common encryption mechanisms (K3) {#AS-5.3.2}
Syllabus objective [KB#1819].

Test encryption in four ways. **Design** tests: modes, key size, certificate validity, replay attacks. **Construction** tests: code review for weak random number generation, fuzzing, timing attacks, power analysis. **Configuration** tests: TLS settings, cipher order, downgrade or renegotiation. **Ageing** tests: algorithms and key lengths that were fine once and are weak now. The syllabus gives an example of RSA keys that were considered insecure under a given length at the time of writing; check current guidance, not a remembered number.

*Worked example.* Target: a web service on a staging server (authorised test).
- Configuration test: connect with the oldest protocol version; expected: refused. Connect with the current version; expected: accepted.
- Configuration test: list the offered ciphers; expected: no weak cipher offered; the strongest is preferred.
- Design test: check the certificate; expected: valid dates, correct name, trusted chain.
- Ageing test: compare key length and algorithm with the current guidance; expected: meets it.

*Try it.* Name two configuration tests for the encryption of a login page.

*Now alone.* A company stores customer passwords as an unsalted fast hash. Write three tests or checks that would reveal the weakness and say which category each belongs to (design, construction, configuration, ageing).


### AS-5.4.1 Understand the concept of firewalls and the use of network zones and how they are applied in securing information systems (K2) {#AS-5.4.1}
Syllabus objective [KB#1820].

**Firewalls** restrict traffic between **network zones**: the Internet (untrusted), demilitarised zones (DMZs) that hold public-facing servers, and internal networks (the most trusted). Rules follow the policy: allow only what is needed, deny the rest. A web application firewall adds rules for web attacks. Zoning limits how far an attacker gets after one compromise.

### AS-5.4.2 Demonstrate how to test the effectiveness of existing firewall implementations and network zones (K3) {#AS-5.4.2}
Syllabus objective [KB#1821].

Test a firewall against its rule set and policy: a port scan from each zone (only the allowed ports answer), malformed packets and network fuzzing, fragmentation attacks, and for a web application firewall, attack data that is encoded, compressed or obfuscated to evade the filter. Test also that the rules do not allow more than the policy says, and that a changed rule is re-tested.

*Worked example.* Policy: from the Internet only the web port reaches the DMZ web server; the DMZ reaches the internal database on one port; nothing else.
- Test 1: port scan the DMZ from the Internet; expected: only the web port answers.
- Test 2: from the DMZ, scan the internal network; expected: only the database port on the database server answers.
- Test 3: send a request with a database command in plain text and then URL-encoded to the web application firewall; expected: both are blocked.
- Test 4: send fragmented packets that hide a forbidden request; expected: the firewall reassembles and blocks it.

*Try it.* A firewall policy allows only port 443 from the Internet. Write two tests and the expected results.

*Now alone.* A company has an Internet zone, a DMZ and an internal zone. Write four firewall tests (two for the rules, one for evasion, one for change control) with the expected results.


### AS-5.5.1 Understand the concept of intrusion detection tools and how they are applied in securing information systems (K2) {#AS-5.5.1}
Syllabus objective [KB#1822].

**Intrusion detection** tools watch traffic or hosts for attacks. **Signature-based** detection compares activity with known attack patterns (the "negative security model": block what is known to be bad). **Behaviour-based** detection learns normal behaviour and alerts on deviation (the "positive security model": allow what is known to be good). Signature-based tools miss new attacks; behaviour-based tools can create false positives and false negatives.

### AS-5.5.2 Demonstrate how to test the effectiveness of existing intrusion detection tool implementations (K3) {#AS-5.5.2}
Syllabus objective [KB#1823].

Test an intrusion detection tool by trying to evade it: encoded payloads, IP fragmentation, TCP segmentation, encryption and URL encoding, so that a known attack is sent in a form the signature does not match. For behaviour-based tools, look for false positives (normal activity flagged) and false negatives (attacks accepted as normal). Check also that alerts are raised, logged and read by a person.

*Worked example.* Tool: a signature-based network intrusion detection system.
- Test 1: send a known attack string in plain text; expected: an alert.
- Test 2: send the same string URL-encoded; expected: an alert (if none, the signature is evaded: finding).
- Test 3: split the attack across fragmented packets; expected: an alert after reassembly.
- Test 4: send normal traffic with a heavy but legal query; expected: no alert (false positive check).
- Check that every alert reaches the log and the responsible person.

*Try it.* Name two evasion tests for a signature-based tool.

*Now alone.* A behaviour-based tool was trained on one quiet week. Design four tests: two for false negatives, two for false positives, and name the evidence you collect.


### AS-5.6.1 Understand the concept of malware scanning tools and how they are applied in securing information systems (K2) {#AS-5.6.1}
Syllabus objective [KB#1824].

**Malware scanning** tools detect malicious software by signatures (known patterns) and by heuristics or behaviour (unusual actions). They run on endpoints, mail gateways and file servers. Their weakness is the gap between the appearance of new malware and the update of signatures, and settings that exclude folders for performance.

### AS-5.6.2 Demonstrate how to test the effectiveness of existing malware scanning tool implementations (K3) {#AS-5.6.2}
Syllabus objective [KB#1825].

Test the effectiveness of a malware scanner without writing malware: use harmless industry test files for signature-based tools, and for behaviour-based detection use unsigned executables that make unusual system calls, start unusual processes or copy executables to unauthorised locations. Check that updates arrive, that excluded folders are justified, and that detections are alerted and logged.

*Worked example.* Tool: an endpoint anti-malware product.
- Test 1: save a harmless standard test file; expected: detected and quarantined at once.
- Test 2: run an unsigned program that copies itself to a user folder; expected: a behaviour alert.
- Test 3: check the last update time; expected: within the policy interval.
- Test 4: place the test file in an excluded folder; expected: undetected, so review whether the exclusion is justified.

*Try it.* Name two ways to test a signature-based scanner without real malware.

*Now alone.* A mail gateway scanner is claimed to be effective. Define four tests (signature, behaviour, update, exclusions) and the evidence for each.


### AS-5.7.1 Understand the concept of data obfuscation tools and how they are applied in securing information systems (K2) {#AS-5.7.1}
Syllabus objective [KB#1826].

**Data obfuscation** hides data so that unauthorised people cannot read it: masking, scrambling, substitution, encryption of fields, and also the anonymisation of production data for use as test data, and obfuscation of code to hinder reverse engineering. Obfuscation is not strong protection by itself: it relies on keeping the method or keys secret.

### AS-5.7.2 Demonstrate how to test the effectiveness of data obfuscation approaches (K3) {#AS-5.7.2}
Syllabus objective [KB#1827].

Test obfuscation by controlling the keys, then trying to recover the plain data: brute-force and dictionary attacks against obfuscated values, and reverse engineering of obfuscated code. For anonymised test data, test that individuals cannot be re-identified by combining fields. Check that the keys or mapping tables are stored apart and protected.

*Worked example.* Data: a test database built from production by masking names and replacing card numbers with generated ones.
- Test 1: search the test database for real names from a production sample; expected: none found.
- Test 2: combine date of birth, postal code and gender; expected: no unique person can be matched to a public list.
- Test 3: look for the mapping table; expected: not in the test environment.
- Test 4: try to recover a masked name by a dictionary attack; expected: not possible.

*Try it.* Name two tests for a masked test database.

*Now alone.* A mobile app obfuscates its code. Define three tests that check whether the obfuscation resists reverse engineering and one check on key handling.


### AS-5.8.1 Understand the concept of security training as a software lifecycle activity and why it is needed in securing information systems (K2) {#AS-5.8.1}
Syllabus objective [KB#1828].

Humans are often the weakest link, so **security training** is a lifecycle activity: it reminds people of the policies and why they exist, covers social engineering and insider threats, and is updated as policies and threats change. It is needed throughout the software lifecycle, for developers (secure coding), testers, operations and general staff.

### AS-5.8.2 Demonstrate how to test the effectiveness of security training (K3) {#AS-5.8.2}
Syllabus objective [KB#1829].

Test the effectiveness of training by observing behaviour: a social-engineering call to get a password, looking for passwords on sticky notes under keyboards, running a password audit tool (the person running it may see passwords, which is a risk), an unauthorised physical entry attempt to see documents left in the open. A vulnerability such as unvalidated SQL input may show that a developer needs training; then examine the practice of other developers too.

*Worked example.* Training topic: strong, confidential passwords.
- Test 1: a fake support call asks ten employees for their password; result: two reveal it, so the training did not work for them.
- Test 2: walk the office; result: three sticky notes with passwords.
- Test 3: run an authorised password audit; result: 15% weak passwords.
- Conclusion: repeat the training with the call scenario, and track the three rates after.

*Try it.* Name two tests that measure whether password training worked.

*Now alone.* A developer's code let a tester inject a database command into a form. Define three actions that test and follow up the effectiveness of secure-coding training.


**Chapter 6: Human Factors in Security Testing (105 minutes) [KB#309]; exam: 5 questions [KB#1899]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Passive / active reconnaissance | Passive uses public information without touching the target; active probes the target (pings, port scans). |
| Phishing / spear phishing | Phishing is a general lure; spear phishing is individualised for one target. |
| Motivation / source | Motivation is why (money, revenge, curiosity); the source is who or what group. |
| Awareness / training | Awareness keeps people alert to the changing threats; training teaches the skills and the policies. |


### AS-6.1.1 Explain how human behavior can lead to security risks and how it impacts the effectiveness of security testing (K2) {#AS-6.1.1}
Syllabus objective [KB#1830].

People are both the weakest link and a line of defence. Human behaviour creates risks: weak passwords, shared accounts, clicking links, disabling a control that gets in the way, and ignoring policies under pressure. This limits security testing: a technical test can show the system is sound while behaviour defeats it, so tests must include behaviour (awareness, social engineering) and the impact of insiders.

### AS-6.1.2 For a given scenario, demonstrate the ability to identify ways in which an attacker could discover key information about a target and apply measures to protect the environment (K3) {#AS-6.1.2}
Syllabus objective [KB#1831].

Attackers follow **reconnaissance**, then exploitation, then hiding of evidence. Passive reconnaissance uses search engines, public databases such as Shodan, social networks, Whois and DNS; active reconnaissance uses ping, port scans with Nmap, operating-system detection and service fingerprinting. Protect by limiting what is published, removing version banners, restricting zone transfers and monitoring scans.

*Worked example.* Target (authorised test): a company web server.
- Passive: Whois shows the administrator's name and e-mail; DNS reveals the mail and test host names; social networks show the technology the staff use.
- Active: a port scan shows an old web server version in its banner and an open administration port.
- Measures: use a role mailbox in Whois, remove the version banner, close the administration port to the Internet, remove old test host names from DNS, and brief staff on what they post.

*Try it.* Name one passive and one active reconnaissance method and one measure against each.

*Now alone.* Authorised test of a hospital: you find a staff list on a public page, an old test host in DNS and an open remote desktop port. List what an attacker learns from each and a protective measure for each.


### AS-6.1.3 Explain the common motivations and sources for performing computer system attacks (K2) {#AS-6.1.3}
Syllabus objective [KB#1832].

Common **motivations** for attacks: curiosity, prestige and notoriety, challenge, revenge (considered the most dangerous), money, and politics (hacktivism). Insiders cause many attacks. **Sources** range from script kiddies (use ready-made tools) through professional criminals to organised and government groups. Knowing the motivation tells you what the attacker will aim for and how hard they will try.

### AS-6.1.4 Analyze an attack scenario (attack performed and discovered) and identify possible sources and motivation for the attack (K4) {#AS-6.1.4}
Syllabus objective [KB#1833].

Analyse an attack scenario to infer the likely source and motivation, from what was attacked, how skilled the attack was, when it happened and what was taken or damaged. The analysis supports the response and the next tests. After an incident, computer forensics has three phases: acquire and authenticate the evidence, analyse, report; then eradicate the cause and recover.

*Worked example.* Scenario: at 3 a.m. the public website of a clothing shop is defaced with a political slogan; no data was taken; the attacker used a known flaw in an unpatched plug-in; logs show a standard exploit tool.
- Skill: low (known flaw, standard tool): a script kiddie.
- Motivation: notoriety and politics (a slogan, a visible target, no theft).
- Source: external; an insider is unlikely.
- Next steps: preserve logs (forensics), patch the plug-in, test for the same flaw on other sites, review patch management.

*Try it.* A competitor's price list leaks a day after a contractor was dismissed from a company. Which source and motivation are likely?

*Now alone.* Scenario: a hospital's patient records are encrypted by ransomware on a Friday evening; the entry was a phishing e-mail to a clerk; a payment is demanded. Analyse the likely source and motivation, name two clues and two follow-up actions.


### AS-6.2.1 Explain how security defenses can be compromised by social engineering (K2) {#AS-6.2.1}
Syllabus objective [KB#1834].

**Social engineering** exploits trust rather than technology, for example **phishing** (e-mails that imitate a trusted sender, and highly individualised spear phishing), **pharming**, and asking a user for a password by telephone. It defeats security defences such as strong authentication because the user hands over the secret. The countermeasures are awareness training, clear procedures for verifying a caller, and tests of the awareness.

### AS-6.3.1 Understand the importance of security awareness throughout the organization (K2) {#AS-6.3.1}
Syllabus objective [KB#1835].

Security awareness matters throughout the organisation because the threat model changes constantly: networks evolve, new applications and interfaces appear, new vulnerabilities are found, and risks that never materialised are forgotten so that safeguards are withdrawn. Regular awareness training keeps administrators and all employees alert. It can be tailored to developers, operations, management and general staff.

### AS-6.3.2 Given certain test outcomes, apply appropriate actions to increase security awareness (K3) {#AS-6.3.2}
Syllabus objective [KB#1836].

Given test outcomes, apply actions that increase awareness. Use real cases, found in security testing or actual incidents, and answer: how did they do it; what were the business consequences; what did it cost to investigate and process the incident; what did it cost to repair; how could it have been avoided; which changes will be implemented. Target the group the outcome points to.

*Worked example.* Test outcome: in a controlled phishing exercise, 30% of finance staff clicked the link and 10% entered a password; the IT staff clicked 5%.
- Group: finance staff.
- Action 1: a short session with the real exercise as the case: how it worked, what the business consequence would have been (a payment fraud), the cost, how to avoid it, the changes.
- Action 2: a "report phishing" button and a procedure.
- Action 3: repeat the exercise in three months and compare the click rate.

*Try it.* In a social-engineering test five of ten employees revealed a password by telephone. Name two awareness actions.

*Now alone.* A password audit found 25% weak passwords, mostly in the sales team, and sticky notes with passwords at six desks. Define three awareness actions for the sales team and one metric to show they worked.


**Chapter 7: Security Test Evaluation and Reporting (70 minutes) [KB#309]; exam: 2 questions, K2 = 2, K3 = 0, K4 = 0 [KB#1900]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Acceptance criteria / exit criteria | Acceptance criteria say what the acquirer accepts; exit criteria say when testing may stop. |
| Interim / final report | An interim report gives early notice so that fixing can start; the final report closes the testing. |
| Confidentiality / need-to-know | Confidentiality protects the results; need-to-know is the rule for who may read them. |


### AS-7.1.1 Understand the need to revise security expectations and acceptance criteria as the scope and goals of a project evolve (K2) {#AS-7.1.1}
Syllabus objective [KB#1837].

Measuring results and evaluating status against security expectations, exit criteria and acceptance criteria is how test completion is decided. It is hard to know all the risks at the start, and expectations change (awareness of a new threat can raise the level of security stakeholders want). Therefore revise the security expectations and acceptance criteria as the scope and goals of a project evolve, and revisit the risk assessments throughout the project.

### AS-7.2.1 Understand the importance of keeping security test results confidential and secure (K2) {#AS-7.2.1}
Syllabus objective [KB#1838].

Keep security test results **confidential and secure**: the tester knows hidden holes and strong points of the system, and spreading them has a negative impact. The good practice is need-to-know, being conservative with sharing. Mark reports with a restricted category and control access in the tracking tool.

### AS-7.2.2 Understand the need to create proper controls and data-gathering mechanisms to provide the source data for the security test status reports in a timely, accurate, and precise fashion (e.g., a security test dashboard) (K2) {#AS-7.2.2}
Syllabus objective [KB#1839].

Create controls and data-gathering mechanisms so that the source data for security test status reports is timely, accurate and precise, for example a security test dashboard fed from the test tool and the tracker. Security vulnerabilities are judged more sensitive than normal defects and are usually categorised with higher severity, so reporting must assess impact carefully and agree with management how and when they want access.

### AS-7.2.3 Analyze a given interim security test status report to determine the level of accuracy, understandability, and stakeholder appropriateness (K4) {#AS-7.2.3}
Syllabus objective [KB#1840].

Analyse an interim security test status report for **accuracy**, **understandability** and **stakeholder appropriateness**. The syllabus gives the structure of a security test report: report identifier, summary (executive summary and key findings), variances, comprehensive assessment (coverage and untested items), summary of results (resolved and unresolved vulnerabilities), evaluation against exit criteria with the risks, summary of activities, approvals. Reporting works when the timing, content, recipients and tuning to the recipients are right. Several reports may be needed for several audiences.

*Worked example.* Draft: "We found some injection problems and some weak crypto. Tested 60% of stuff." Reader: the chief financial officer and the developers.
- Accuracy: "some" has no count; "60% of stuff" has no scope.
- Understandability: no risk statement and no recommendation.
- Appropriateness: the CFO needs impact and a decision; the developers need reproducible detail.
- Better: "Of 42 planned tests, 25 (60%) are executed; 4 failed. Two high-severity failures (SQL injection in search; an old TLS version accepted) put the customer database at risk. Decision needed by Friday: delay go-live or accept a temporary firewall rule. Reproduction steps are in the restricted annex."
- Result: two versions (management summary and technical annex).

*Try it.* Criticise the sentence: "Security tests are mostly done and look okay." Name two problems.

*Now alone.* Draft interim report: "Pen test running. Several vulnerabilities. Will tell later." Recipients: management and the development lead. Analyse accuracy, understandability and appropriateness and rewrite it in three lines with illustrative figures.


**Chapter 8: Security Testing Tools (55 minutes) [KB#309]; exam: 2 questions, K2 = 1, K3 = 0, K4 = 1 [KB#1901]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Static / dynamic analysis | Static examines code or configuration without running; dynamic tests the running system. |
| Open-source / vendor tool | Open source is free to obtain but needs support capacity; a vendor tool brings support and updates for a price. |


### AS-8.1.1 Explain the role of static and dynamic analysis tools in security testing (K2) {#AS-8.1.1}
Syllabus objective [KB#1841].

**Static analysis** tools examine code or configuration without running it and find patterns of insecure coding early. **Dynamic analysis** tools run against the live application or system (scanners, fuzzers, proxies, password crackers) and find problems that appear at run time. They complement each other: static finds flaws in code that may be unreachable, dynamic finds flaws that need a running system. Many of these tools began as hacker tools, such as John the Ripper, and became legitimate testing tools.

### AS-8.2.1 Analyze and document security testing needs to be addressed by one or more tools (K4) {#AS-8.2.1}
Syllabus objective [KB#1842].

Before looking for a tool, analyse and document the security testing needs from the test basis: the organisation's security policy and test policy, the results of threat and risk analysis, requirements and specifications, architecture and design, the security test strategy, the system under test, known threats and exploits, and user profiles. They show the interfaces to test, the protocols and standards to verify, the web coding guidelines in use and the configurations to verify as hardened. Decide whether security testing is a development or an operations activity. The result is a requirements list for the tool set.

*Worked example.* Context: a company runs a customer web portal and a mobile app, has a security policy asking for encrypted traffic and input validation, and a small team.
- Interfaces: web forms, REST API, mobile client; protocols: TLS; guidelines: input validation rules.
- Needs: a web scanner (dynamic), a static analysis tool for the web code, a TLS configuration checker, a proxy to inspect traffic.
- Constraints: small team, so low learning effort; open-source acceptable, but check support and update speed.
- Documented as a requirements list with priorities; the first tool to buy or adopt is the web scanner.

*Try it.* A company only has a REST API. Name two tool types it needs and one it does not.

*Now alone.* A bank must test a mobile app, a web back end and the hardening of its servers, under a regulation that prefers certified tools. Analyse the needs, list the tool types and one constraint, and document the first two priorities.


### AS-8.2.2 Understand the issues with open source tools (K2) {#AS-8.2.2}
Syllabus objective [KB#1843].

Many security testing tools are **open source**: free to obtain, but the organisation needs the technical capacity to configure and support them, documentation is often written for a technical audience, and regulation may force certified commercial tools. Consider in the return-on-investment calculation: the limited scope of the tool, the time to learn it, the time in user forums, the time to update and upgrade, the future direction (it may go commercial or disappear) and the responsiveness of the community.

### AS-8.2.3 Understand the need to evaluate the vendor’s capabilities to update tools on a frequent basis to stay current with security threats (K2) {#AS-8.2.3}
Syllabus objective [KB#1844].

When a tool is bought, evaluate the vendor: licence types and scalability, helpdesk and support hours, user community, administration and user manuals, support and maintenance contracts, and above all the **update frequency**, because a security tool that is not updated cannot find new vulnerabilities. Ask how quickly new threats are covered.

**Chapter 9: Standards and Industry Trends (40 minutes) [KB#309]; exam: 2 questions, K2 = 2, K3 = 0, K4 = 0 [KB#1902]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Normative / informative | Normative clauses (shall) are mandatory; informative ones (should, may) are optional. |
| Regulatory / contractual | Regulatory standards are imposed; contractual standards are agreed and then binding. |


### AS-9.1.1 Understand the benefits of using security testing standards and where to find them (K2) {#AS-9.1.1}
Syllabus objective [KB#1855].

Standards give guidance and consistency. The benefits of security testing standards: they define a framework so you do not start from a blank page, describe effective defences and how to test the common attacks, can be tailored to the project, and let you demonstrate due diligence by following recognised practice. A consensus-based standard is the considered opinion of a body of experts, available for voluntary use. The syllabus lists common standards in its last chapter, and standards bodies and national agencies publish them.

### AS-9.1.2 Understand the difference in applicability of standards in regulatory versus contractual situations (K2) {#AS-9.1.2}
Syllabus objective [KB#1856].

In **regulated** activities (medical, financial, transport, energy) all parties must comply with the imposed standards; failure can delay or prevent approval and, in extreme cases, bring sanctions. In **contractual** situations a standard is a convenient basis for negotiating requirements; if a contract is awarded on a claim to comply with a standard, the supplier must follow it strictly and document deviations.

### AS-9.2.1 Understand the difference between mandatory (normative) and optional (informative) clauses within any standard (K2) {#AS-9.2.1}
Syllabus objective [KB#1857].

The language of a standard matters. The word **shall** marks mandatory (normative) requirements that must be met to claim conformance; **should** and **may** mark optional (informative) clauses. A typical misuse is to require an optional item or to treat an obligatory one as optional. Deviations must be justified, documented and agreed by all parties.

### AS-9.3.1 Understand where to learn of industry trends in information security (K2) {#AS-9.3.1}
Syllabus objective [KB#1858].

Learn about industry trends from general and industry-specific news services, publications, e-mail alerts, conferences, trade shows and professional societies or communities of practice. Electronic alerts give the fastest actionable response; pay most attention to issues specific to your industry, application area and products.

## 5. How it is done in practice — step by step
How a tester or test lead performs security testing on a release, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one project through the same ten steps (A to J).

| Step | Input | Output | Done when |
|---|---|---|---|
| Step A: Authorise | the scope request and the security policy | written approval: scope, environments, destructive limits, time window, the person to call | the approval is signed and operations knows the window |
| Step B: Assess the risk | the asset list and an established method | a risk assessment: assets with value, location, access, controls; threats with likelihood and impact | every asset has a level and the list is sorted by exposure |
| Step C: Set objectives | the assessment, features, technology, known vulnerabilities, the security testing policy | checkable security test objectives, aligned with the policy | each objective names what is verified, against which rule |
| Step D: Choose the approach | objectives, skills, tools, previous tests, constraints | the approach with the reason why it should succeed | each element names the factor behind it |
| Step E: Build the environment | the production design | an isolated, complete, restorable test environment | a snapshot can restore it and the production controls are present |
| Step F: Design the tests | objectives, policies, requirements | abstract tests, policy-validating cases, mechanism tests, abuse cases | every high risk has at least one test and each test traces to a risk |
| Step G: Execute | the tests and the environment | results with environment, data, steps and evidence | every planned test has a logged result |
| Step H: Evaluate | the results | for each vulnerability: nature, extent, impact and remediation; updated KPIs | each failure is rated by risk and has a root cause |
| Step I: Report | the evaluation | a report in the agreed outline, restricted by need-to-know | each reader gets what they need to decide or fix |
| Step J: Retest and maintain | the fixes and the threat changes | confirmation tests, end-to-end regression, updated tests | the original failure is gone and the regression set still passes |

Tools that fit: a tracker for findings with a restricted category, a spreadsheet or a risk tool for the assessment, scanners and proxies for the dynamic tests, and static analysis in the build. Use them only on systems you are authorised to test.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** "Delta Clinic Group" (fictional) runs patient booking and billing for a group of clinics. A regulator has asked for evidence that security was tested before the new patient portal goes live. Security testing had been a one-day scan by a vendor; the test environment lacked the production firewall and the last report was an unreadable tool dump.

*Worked example.* The portal run through the ten steps of section 5 (all data is illustrative):
1. **Authorise.** The scope is the portal, its API and the mobile app on the staging environment; written approval from the clinic director; window: nights; contact: the on-call administrator.
2. **Assess the risk.** Steps of the NIST guide: patient records (value high, on the database server, accessed by staff over VPN, secured by login), billing data, portal availability. Ranked by likelihood times impact.
3. **Objectives.** Per feature: password rules, input validation, encryption at rest and in transit, lock after three failed logins, role-limited access to records.
4. **Approach.** External team for penetration tests; internal testers for authorisation and policy tests; reason: skills and constraints.
5. **Environment.** Isolated, complete with the real firewall rules and web application firewall, restorable from snapshots.
6. **Design.** Mechanism tests: TLS configuration, port scan against the firewall policy, default-password audit, intrusion detection evasion with URL-encoded payloads; policy-validating tests for the lock rule; abuse cases.
7. **Execute.** Of 118 planned tests, 112 ran.
8. **Evaluate.** 9 failed, including 2 high-severity: account lock-out not enforced on the mobile API, and an old TLS version accepted on the legacy endpoint. Each rated by nature, extent, impact and remediation.
9. **Report.** A 12-page report with the risk-ranking table and a restricted annex for the details, replacing the 300-page dump.
10. **Retest.** Both high findings fixed and retested within 10 days; end-to-end regression run on the mobile API.
**Outcome (illustrative numbers).** The regulator accepted the 12-page report.

**Lesson.** Starting from assets and risks, and writing tests that validate the organisation's own policies, produced a smaller, sharper and more defensible body of evidence.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Starting with tools, not risk | Tools are tangible | Begin with assets and the risk assessment; align objectives with the policy | No one can say why a scan was chosen |
| Using an outdated risk assessment | It was done once | Repeat regularly and after change | Scores unchanged for a year despite new systems |
| A test environment unlike production | Cost or access | A complete, isolated, restorable environment with real controls | A firewall or hardening exists only in production |
| Testing only the application | The visible scope | Include the mechanisms: hardening, firewall, intrusion detection, encryption | Network and configuration findings come from outsiders |
| Ignoring human factors | They are hard to measure | Social-engineering and awareness tests; consider insiders | All findings are technical, but incidents come from phishing |
| A report written for the wrong reader | One report for all | Need-to-know versions: decisions for management, detail for developers | Developers cannot reproduce, managers cannot decide |
| Confusing scanner output with evidence | Output looks authoritative | Verify manually and rate by risk | Dozens of unrated "criticals" |
| No maintenance of tests | The project ended | Update tests as reconnaissance information and threats change | Old tests all pass while new attack paths exist |
| Testing without written approval | The tester feels sure it is fine | Get signed scope and window first | Operations treats the test as an incident |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** risk as impact times likelihood in practice, then the asset questions (which, how valuable, where, accessed how, secured how). Then the mechanism objectives until you can say a test idea for each one.

**Practise this week:** list five security risks for your own application with likelihood and impact, rank them, and allocate your test hours by exposure. Then, with written approval, run a read-only port scan and a TLS configuration check of a test server and compare the result with your policy.

**A mistake juniors make:** treating a clean scan as proof of security, or forgetting that a test environment may lack the controls production has.

**How to show this at work:** circulate a one-page risk-ranked test plan and ask the product owner to confirm the asset values; their answers show what they care about.

## 9. Exam preparation
Format: 45 questions, 80 points, pass at 52 points (65% [calc]), 120 minutes, 150 for non-native candidates [calc] [KB#302] [KB#304] [KB#306] [KB#307]. That is 2.7 minutes a question [calc]. Questions carry different weights, because 80 points exceed 45 questions. A weighting of one point for K2, two for K3 and three for K4, with 20, 15 and 10 questions, reproduces the 80 points (20 x 1 + 15 x 2 + 10 x 3 = 80 [calc]); the exam table prints suggested points per question, but this book holds no verified entry for them or for the K-level totals, so the weighting is **not confirmed**. Practical meaning: the thirty-six K3 and K4 objectives matter more than their count suggests.

**Study plan by chapter** (our suggestion, not an ISTQB figure). No training total is printed, so total study time is about twice the chapter minutes: 2 x 1110 / 60 = 37 hours, shared in proportion to the chapter minutes and rounded per chapter to 38 [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 The Basis of Security Testing | 4 [calc] | risk assessment, asset questions, policy analysis, audit purpose |
| 2 Security Testing Purposes, Goals and Strategies | 4 [calc] | objectives, scope, approach success and failure, stakeholders, KPIs |
| 3 Security Testing Processes | 5 [calc] | process elements, plan critique, abstract and policy tests, environment, results |
| 4 Security Testing Throughout the Software Lifecycle | 8 [calc] | lifecycle activities, requirements and design analysis, component and integration tests, scenarios, acceptance criteria, regression |
| 5 Testing Security Mechanisms | 8 [calc] | a hardening, authentication, encryption, firewall, detection, malware, obfuscation and training test per mechanism |
| 6 Human Factors in Security Testing | 4 [calc] | reconnaissance, motivations, social engineering, awareness |
| 7 Security Test Evaluation and Reporting | 2 [calc] | revised criteria, confidentiality, report analysis |
| 8 Security Testing Tools | 2 [calc] | static and dynamic tools, needs analysis, open source, vendors |
| 9 Standards and Industry Trends | 1 [calc] | normative and informative clauses, applicability, trends |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the study hours of weeks one to five add up to 38 and the three review weeks add 11, 49 in all [calc]. Recall cells of 15 minutes are taken from the week's hours: redo the closed-book Recall prompts of a chapter one, three, seven and fourteen days after you first studied it [calc].

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 8 [calc] | chapters 1 and 2 | none yet | the Try it blocks of the week |
| 2 | 9 [calc] | chapter 3 and the first half of chapter 4 | chapters 1 and 2 | the Try it and Now alone blocks |
| 3 | 8 [calc] | the second half of chapter 4 and the first half of chapter 5 | chapters 1 to 3 | the Now alone blocks |
| 4 | 8 [calc] | the second half of chapter 5 and chapter 6 | chapters 3 and 4, mixed | one abstract test set and one report critique from scratch |
| 5 | 5 [calc] | chapters 7, 8 and 9 | chapters 1 to 6, mixed | the Now alone blocks of chapters 7 and 8 |
| 6 | 3 [calc] | none | the prompts of your weakest three chapters | the error log of the Try it blocks |
| 7 | 4 [calc] | none | the objectives in your error log | the practice bank, whole, then review every error |
| 8 | 4 [calc] | none | the objectives in your error log | the practice bank again a week later, then the official sample exam |

**Error log** (copy it, one row per wrong answer on the bank or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-sec-__ | AS-_.___ | | |

**Ready when:** the practice bank scores at least 36 of 45 [calc] (80%, because this bank is easier than the real exam, so we ask for more than the pass rule), twice, a week apart, and no objective has two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** Information assurance is wider than security testing. Signature-based detection is the negative security model; behaviour-based is the positive one. A risk assessment is a snapshot and must be repeated. The test environment is isolated, complete and restorable, not just "like production". Normative means mandatory, informative means optional. The prerequisite is stricter than the Foundation certificate alone [KB#300]. Questions that say "analyze" want a finding with evidence, not a definition.

Practice: the original bank has 45 questions [KB#302] with the exam table's chapter counts [KB#1894] [KB#1895] [KB#1896] [KB#1897] [KB#1898] [KB#1899] [KB#1900] [KB#1901] [KB#1902] in practice/ct-sec.md; its key and the reason for every wrong option are apart in practice/ct-sec.key.md. The official sample exam is published by ISTQB (link only, we do not copy it) [KB#313]: Sample Exam A questions (https://istqb.org/?sdm_process_download=1&download_id=3600), answers (https://istqb.org/?sdm_process_download=1&download_id=3602).

### Taster questions
Original questions, not from any ISTQB paper.


*Try it.* Taster 1. One event has impact 4 and likelihood 3; another has impact 5 and likelihood 2. Under impact times likelihood scoring, which gets more test effort? a) the first, 12 against 10   b) the second, 12 against 10   c) both the same   d) the second, because impact is larger

*Try it.* Taster 2. Which detection model rejects everything that is not explicitly allowed? a) negative security model   b) positive security model   c) signature-based model   d) audit model

*Try it.* Taster 3. A security test environment equals production but is shared with other live projects. Which property is missing? a) complete   b) restorable   c) isolated   d) approved

*Try it.* Taster 4. Which word in a standard marks a clause that must be met to claim conformance? a) may   b) should   c) shall   d) could

*Try it.* Taster 5. In the accounts policy, an account locks after three failed logins. A tester tries three wrong passwords on the mobile API and the account stays open. What is the finding? a) the policy is not testable   b) the implementation violates the policy on one channel   c) the policy is effective   d) the tester must retest on the web

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: a. 4 x 3 = 12 and 5 x 2 = 10; the first has the higher exposure.
- 2: b. The positive model (behaviour-based or whitelist) allows the known good.
- 3: c. A shared environment is not isolated.
- 4: c. Shall is mandatory (normative); should and may are optional.
- 5: b. The policy is clear; the mobile API does not follow it.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- AS-1.1.2: Try it: Customer table: high, own database server. Card tokens: low for the shop (the provider holds them), high impact if the token key leaks. Photos: low, public. E-mail archive: medium, owner's mailbox in the cloud. Now alone: Grades: high, portal server, accessed by teachers and parents with login, secured by password. Exam papers: high before the exam, a laptop, local access, secured by nothing known. Phone list: low, paper at the gate, anyone passing, not secured. First test: the laptop with the exam papers (high value, no known protection).
- AS-1.1.3: Try it: No. It looks backwards only, so new technology and new interfaces are missing, and attackers with new resources are not considered. Now alone: Same three people: add other roles (mobile developers, operations, a partner manager). Same template: add the wallet and the partner API as assets and threat sources. Yearly only: repeat on major change, so after the wallet and the API launch, not a year later.
- AS-1.2.2: Try it: Not effective: the rule is followed in form, not in purpose, because alternating two passwords defeats it. Finding: add password history to the policy and the tool. Now alone: Finding 1: implementation violates the policy (manager and contractor can see bank details). Finding 2: the control that would detect misuse (the audit log) is not used. Recommendation: restrict the page by role, remove the contractor access, and assign a person to review the log regularly.
- AS-2.4.2: Try it: Transfer: verify that a transfer above the limit needs a second confirmation. Mobile: verify that data stored on the device is encrypted and that the app rejects an invalid server certificate. Known vulnerability: verify that the transfer amount and account fields reject injected commands. Now alone: Functionality: verify that an upload of an executable disguised as a document is rejected. Technology (LAN, single sign-on): verify that a user without the HR role cannot reach the upload page. Known vulnerability: verify that file names and fields are validated against path traversal and injection. Policy: verify that uploaded personal documents are stored encrypted and only the HR role can read them.
- AS-2.5.1: Try it: Card database (highest), internal wiki, price list (lowest). The card database gets the deepest tests. Now alone: Example: patient records twenty days, staff rota four, public website six (defacement and availability matter). Equal days (ten each) would over-test the rota and under-test the records, so scope would be too large for low-value assets and too small for the one that matters.
- AS-2.6.1: Try it: Static analysis and code review (source access); a first risk assessment and baseline tests (no prior testing). Factors: source of the system and previous testing. Now alone: Risk assessment and policy-validating tests (regulation); black-box tests and configuration review (no source); an external penetration test for the highest risks (skills gap), all within six weeks by risk order (constraint).
- AS-2.6.2: Try it: Poor understanding of the system (the test server was not in scope) and missing technical information (an asset list without the test server). Now alone: Lack of skills and tools (scanner not understood); misalignment with policy (no independent testers); missing technical information (test server unlike production); lack of executive leadership (results not read). Fixes: training, independent testers, a production-like environment, a reporting line to management.
- AS-2.6.3: Try it: Patients: confidence that records are private. Hospital management: fewer legal and reputation risks. Developers: early, reproducible findings. Now alone: Citizens: trust and safe payment (summary in plain words). Council management: reduced risk and due diligence (risk summary and decisions needed). Developers: vulnerabilities and steps (technical annex). Operations: fewer incidents (monitoring recommendations). Regulator or auditor: evidence of tests against policy (coverage and results).
- AS-2.7.1: Try it: Risk coverage needs improvement (50%); policy and requirements coverage and the low escape rate do not. Now alone: Needs improvement: risk coverage (70%), policy coverage (60%), and effectiveness (15 of 45 found after release is 33%). Does not: requirements coverage (95%). Action: add risk-based tests for the uncovered risks and review the escapes for common causes.
- AS-3.1.1: Try it: Planning and control (plan, scope); analysis and design (abstract tests); implementation and execution (results, logs); evaluation (report); maintenance (updated tests). Now alone: Planning: scope from the risk assessment. Analysis and design: tests from threat models. Implementation and execution: isolated environment, written approval. Evaluation: report against exit criteria. Maintenance: re-test after threat changes. Exit criterion example: no open high-severity vulnerability and all high risks covered.
- AS-3.2.1: Try it: Risks and threat models, environment, entry and exit criteria (also approvals and test design techniques). Now alone: Strengths: a defined window and a named recipient. Weaknesses: last two days (no time to fix); an unknown tool (skills and tool not fit to the risks); production at night (not isolated, risk of damage, no approval); no exit criteria or risk basis; results to one person (stakeholders and confidentiality not handled). Feedback: start earlier, base on risks, use an isolated copy, get written approval, define exit criteria and a distribution list.
- AS-3.3.1: Try it: Verify that repeated wrong passwords lead to a delay or lock; verify that a session identifier is not reusable after logout. Now alone: Download risk: verify that a user cannot open another user's file by changing the file identifier. Verify that a shared file is visible only to the named recipients. File-name risk: verify that file names containing path characters are rejected or neutralised.
- AS-3.3.2: Try it: Case 1: type a password in the login field and check that it is masked. Case 2: open the password-reset confirmation page and check that the new password is not displayed or sent in clear text. Now alone: Lock: three wrong passwords, then the correct one; expected: refused. Boundary: two wrong passwords then the correct one; expected: accepted and counter reset. Unlock: wait thirty minutes (or advance the clock) and log in; expected: accepted. Message: the lock screen tells the user to contact support.
- AS-3.5.1: Try it: Nature: weak transport encryption. Extent: all endpoints on that server (check the others). Impact: traffic can be decrypted by an attacker. Remediation: disable the old protocol version. Now alone: Nature: broken access control (insecure direct object reference). Extent: test other identifiers and functions; check all endpoints that take an id. Impact: disclosure of customer invoices and personal data, legal consequences. Remediation: check ownership on the server for every request. Reports: details to security and development (restricted), a risk summary to management.
- AS-4.1.2: Try it: Requirements: security requirements and risk assessment. Design: review of the architecture against security principles. Coding: secure coding and static analysis. Maintenance: end-to-end security regression. Now alone: Refinement: security questions and abuse cases per story. Development: static analysis and component security tests. Daily build: automated security regression. Sprint review: a risk check of new features. Before release: configuration hardening check. Entry criterion: no component enters the integrated environment before its security tests have passed.
- AS-4.2.1: Try it: Vague and untestable: it does not say against which threat, at which strength, or how it is verified. Rewrite: customer data is encrypted in storage and in transit with an agreed standard. Now alone: R1: no limit on type, size or content checks; rewrite: only listed types up to a size limit, scanned and stored outside the web root. R2: strength is undefined; rewrite: at least ten characters, one digit, checked against a list of common passwords. R3: what is logged, who can read it and how it is protected is missing; rewrite: logins, failures and admin actions are logged with time and user, and the log is read-only for admins.
- AS-4.3.1: Try it: Cryptography used incorrectly (reversible storage instead of hashing with salt) and least privilege for support staff. Now alone: Files under the web root with original names: untrusted input not validated and no separation; store outside the web root with generated names. Token in plain text: sensitive data not protected; use secure storage. No plan for key changes: no plan for change; design key rotation.
- AS-4.4.2: Try it: Validate input: a name of 41 characters and a name with path characters are rejected. Default deny: an empty name is rejected. Now alone: Default deny: an unregistered e-mail gets no link. Validate input: an e-mail with injected commands is rejected. Least privilege: the link works once only and expires after 30 minutes. Defence in depth: the response does not reveal whether the e-mail is registered.
- AS-4.4.3: Try it: No. Branch coverage is low, so many decision outcomes (typically the error and rejection paths that matter for security) were never executed. Now alone: Not adequate: only half of the abuse cases are tested, there are no negative tests for the reset function, and a short fuzzing run says little. Actions: test the missing abuse cases, add negative tests for the reset, run longer fuzzing with instrumented code.
- AS-4.4.5: Try it: Verify that the receiving component validates the data it receives and does not trust the sender; verify that the transfer is encrypted and authenticated. Now alone: App to gateway: calls without a valid token are rejected. Gateway to profile: one user's token cannot read another user's profile. Gateway to notification: message content is validated and the service rejects unauthenticated callers. Failure: when notification fails the gateway returns a generic error and logs the cause.
- AS-4.5.1: Try it: Request a reset for a registered and for an unregistered address; expected: the same neutral message and response time for both. Now alone: Steps: clerk A creates a payment above the limit and approves it; then tries to approve it a second time as the same user, and tries to approve through the API directly. Expected: the payment stays pending until a second user approves; both attempts are refused and logged.
- AS-4.5.2: Try it: Global: every function requires login; patient data is encrypted in storage and transit. Specific: a doctor can open only records of patients assigned to them. Now alone: Global: authentication for all functions; encryption of card data in storage and in transit; audit trail of every payment change. Specific: refunds above a limit need a second approver; test cards are rejected in production. Agree them before the contract is signed or development starts.
- AS-4.6.1: Try it: Scenario: a user logs in, completes a transaction and the role limits still hold. New-risk test: scan the new port for the service and check that only the monitoring system can connect. Now alone: Scenarios: login, transfer and logout with the data protected; role-limited actions hold; timeout ends the session. New-risk test: a stolen or old session identifier is rejected after logout. Run the set on every change, before release.
- AS-5.1.2: Try it: Try the vendor default password (refused); port scan (only the web ports open); check patch level against the vendor list (current). Now alone: Default accounts: login with vendor defaults is refused. Ports: a scan from outside the application network shows no database port. Patches: scanner reports no missing security patch. Connections: a plain-text connection attempt is refused. Logging: a test event appears in the remote log.
- AS-5.2.2: Try it: Authentication: repeated wrong passwords lead to a lock. Authorization: a customer opens the admin address and is refused. Now alone: Authentication: dictionary attack stops at the lock-out; weak password is rejected on registration. Authorization: a member cannot reach the lead page by address; a lead cannot change the admin settings through a direct request. All refusals are logged.
- AS-5.3.2: Try it: An old protocol version is refused; weak ciphers are not offered. Now alone: Design: check the storage algorithm and whether a salt is used (none found). Construction: review the code for the hash call and the random source. Ageing: compare the hash with current guidance (a fast unsalted hash is no longer acceptable). Expected remediation: a slow salted password hash.
- AS-5.4.2: Try it: Scan from the Internet: only 443 answers. Send a request to port 80: refused or dropped. Now alone: Rules: external scan shows only allowed ports; scan from the DMZ into the internal zone shows only the permitted flow. Evasion: an encoded attack string is blocked. Change control: after any rule change, repeat the scans and compare with the policy.
- AS-5.5.2: Try it: A known attack in URL-encoded form; the same attack split into fragments. Now alone: False negatives: a slow scan below the learned rate; an attack at the usual busy hour. False positives: the monthly batch job with heavy traffic; a legal bulk export. Evidence: alert log with time and rule, and the person's response time.
- AS-5.6.2: Try it: Use a harmless standard test file; check that the scanner updates its signatures on schedule. Now alone: Signature: a harmless test file in an attachment is blocked. Behaviour: an unsigned program with unusual system calls triggers a warning. Update: signature date within the policy interval. Exclusions: list them and test a file in each excluded path. Evidence: scanner log entries and alerts.
- AS-5.7.2: Try it: Search for real values from a production sample; try to combine fields to re-identify a person. Now alone: Decompile the app and check whether readable names and hard-coded secrets remain; try to deobfuscate with common tools; compare the effort needed with the value of the code. Key handling: keys are not stored in the app or the repository.
- AS-5.8.2: Try it: A fake support call asking for a password; a walk-around for notes with passwords. Now alone: Review the code of other developers for the same flaw; add a static analysis rule and an injection test in the pipeline; repeat the secure-coding training with this case and measure the rate of injection findings in the next releases.
- AS-6.1.2: Try it: Passive: Whois lookup (use a role address); active: port scan (close unneeded ports and monitor scans). Now alone: Staff list: names for phishing (publish roles, not names). Old test host: a weaker target (remove it from DNS). Open remote desktop: a direct way in (close it to the Internet, use a VPN and multi-factor authentication).
- AS-6.1.4: Try it: Insider (the dismissed contractor) with revenge as the motive; the timing is the main clue. Now alone: Source: an organised criminal group using a common ransomware kit. Motivation: money. Clues: the ransom demand and the phishing entry. Actions: isolate and preserve evidence (forensics), restore from backups; run a phishing awareness exercise and test the backup restore.
- AS-6.3.2: Try it: A session using the call as a real case (how, consequence, cost, avoidance); a procedure for verifying callers; a repeat test later. Now alone: Session with the audit and desk findings as real cases; a password manager and a rule against notes; a follow-up walk-around. Metric: the share of weak passwords and the number of notes at the next audit, compared with the baseline.
- AS-7.2.3: Try it: No numbers (not accurate) and no risk or decision (not understandable for a stakeholder). Now alone: Not accurate (no count), not understandable (no risk, no decision), not appropriate (one text for two readers). Rewrite: 18 of 30 tests executed; 3 vulnerabilities, 1 high (name it) and 2 medium; decision needed by Thursday; details in the restricted annex for the development lead.
- AS-8.2.1: Try it: API scanner or proxy (dynamic) and static analysis; a browser-form scanner is not needed. Now alone: Types: mobile app tests, a web scanner, a static analysis tool, a configuration/hardening checker. Constraint: certified tools preferred. Priorities: the web scanner (largest exposed surface) and the hardening checker (policy compliance).

## 10. Sources
1. ISTQB, Certified Tester Security Tester (CT-SEC) certification page — https://istqb.org/certifications/certified-tester-security-tester-ct-sec/ — retrieved 2026-10-16 — supports [KB#287] [KB#293] [KB#302] [KB#304] [KB#306] [KB#307] [KB#312] [KB#313].
2. ISTQB, CT-SEC Advanced Level Syllabus, Security Tester, Version 2016 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3599 — retrieved 2026-10-16 — supports [KB#289] [KB#295] [KB#296] [KB#300] [KB#308] and the 71 objective entries of section 3; the descriptive material in section 4 follows its chapters 1 to 9.
3. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1894] [KB#1895] [KB#1896] [KB#1897] [KB#1898] [KB#1899] [KB#1900] [KB#1901] [KB#1902].
4. ISTQB, CT-SEC Sample Exam A questions v1.1 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3600 — retrieved 2026-10-16 — listed on the official page [KB#313].
5. Research checkpoint research/ct-sec.md; raw text research/_raw/ct-sec/. Worked examples, the case study and the pitfalls are original illustrative material.

## Recall sheet
Closed-book prompts, one per objective. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: The Basis of Security Testing** [KB#309]

- a) What does a security risk assessment tell you? [obj: AS-1.1.1] [KB#1778]
- b) Name the five asset questions. [obj: AS-1.1.2] [KB#1779]
- c) Name two signs of an effective use of risk assessment techniques. [obj: AS-1.1.3] [KB#1780]
- d) How do policies relate to the risk assessment and to procedures? [obj: AS-1.2.1] [KB#1781]
- e) How do you judge a policy together with test results? [obj: AS-1.2.2] [KB#1782]
- f) What is the purpose of a security audit? [obj: AS-1.3.1] [KB#1783]

**Chapter 2: Security Testing Purposes, Goals and Strategies** [KB#309]

- a) Why is security testing needed? [obj: AS-2.2.1] [KB#1784]
- b) What affects the mission of the security testing team? [obj: AS-2.3.1] [KB#1785]
- c) Why must security test goals align with the security policy? [obj: AS-2.4.1] [KB#1786]
- d) From what do you derive security test objectives? [obj: AS-2.4.2] [KB#1787]
- e) How do information assurance and security testing relate? [obj: AS-2.4.3] [KB#1788]
- f) How does asset integrity strength affect the scope? [obj: AS-2.5.1] [KB#1789]
- g) Name four factors in choosing an approach. [obj: AS-2.6.1] [KB#1790]
- h) Name four causes of a failed approach. [obj: AS-2.6.2] [KB#1791]
- i) Name three stakeholder groups and the benefit for one. [obj: AS-2.6.3] [KB#1792]
- j) Name two key metrics for improving security testing. [obj: AS-2.7.1] [KB#1793]

**Chapter 3: Security Testing Processes** [KB#309]

- a) Name the steps of the security test process. [obj: AS-3.1.1] [KB#1794]
- b) Name six elements of a security test plan. [obj: AS-3.2.1] [KB#1795]
- c) What is a conceptual (abstract) security test? [obj: AS-3.3.1] [KB#1796]
- d) Give an example of a test that validates a policy. [obj: AS-3.3.2] [KB#1797]
- e) Name the three properties of a security test environment. [obj: AS-3.4.1] [KB#1798]
- f) What must you have before any security test? [obj: AS-3.4.2] [KB#1799]
- g) What do you determine when analysing a security test result? [obj: AS-3.5.1] [KB#1800]
- h) Why maintain the security test process? [obj: AS-3.6.1] [KB#1801]

**Chapter 4: Security Testing Throughout the Software Lifecycle** [KB#309]

- a) Why is security best achieved within a lifecycle process? [obj: AS-4.1.1] [KB#1802]
- b) Give one security activity per phase of a sequential lifecycle. [obj: AS-4.1.2] [KB#1803]
- c) Name two kinds of security deficiency in requirements. [obj: AS-4.2.1] [KB#1804]
- d) Name two design principles to check. [obj: AS-4.3.1] [KB#1805]
- e) What can white-box fuzz testing find? [obj: AS-4.4.1] [KB#1806]
- f) Name three of the secure coding practices. [obj: AS-4.4.2] [KB#1807]
- g) Name two coverage measures for component test adequacy. [obj: AS-4.4.3] [KB#1808]
- h) What is the focus of security testing in component integration? [obj: AS-4.4.4] [KB#1809]
- i) Give an abstract integration security test. [obj: AS-4.4.5] [KB#1810]
- j) How are end-to-end security scenarios derived? [obj: AS-4.5.1] [KB#1811]
- k) Give a global and a specific security acceptance criterion. [obj: AS-4.5.2] [KB#1812]
- l) Why are end-to-end scenarios better than function tests for security regression? [obj: AS-4.6.1] [KB#1813]

**Chapter 5: Testing Security Mechanisms** [KB#309]

- a) What is system hardening? [obj: AS-5.1.1] [KB#1814]
- b) Name two checks when testing hardening. [obj: AS-5.1.2] [KB#1815]
- c) Distinguish authentication from authorization. [obj: AS-5.2.1] [KB#1816]
- d) Name two authentication tests and two authorization tests. [obj: AS-5.2.2] [KB#1817]
- e) Name four building blocks of encryption. [obj: AS-5.3.1] [KB#1818]
- f) Name the four groups of encryption tests. [obj: AS-5.3.2] [KB#1819]
- g) Name the three kinds of network zone. [obj: AS-5.4.1] [KB#1820]
- h) Name two firewall tests. [obj: AS-5.4.2] [KB#1821]
- i) Contrast signature-based and behaviour-based detection. [obj: AS-5.5.1] [KB#1822]
- j) Name three evasion techniques for an intrusion detection test. [obj: AS-5.5.2] [KB#1823]
- k) How do malware scanners detect? [obj: AS-5.6.1] [KB#1824]
- l) How do you test a scanner without writing malware? [obj: AS-5.6.2] [KB#1825]
- m) Name two uses of data obfuscation. [obj: AS-5.7.1] [KB#1826]
- n) How do you test obfuscation? [obj: AS-5.7.2] [KB#1827]
- o) Why is security training a lifecycle activity? [obj: AS-5.8.1] [KB#1828]
- p) Name two tests of training effectiveness. [obj: AS-5.8.2] [KB#1829]

**Chapter 6: Human Factors in Security Testing** [KB#309]

- a) How does human behaviour limit security testing? [obj: AS-6.1.1] [KB#1830]
- b) Name the attack phases and two kinds of reconnaissance. [obj: AS-6.1.2] [KB#1831]
- c) Name four attack motivations. [obj: AS-6.1.3] [KB#1832]
- d) Name the three phases of computer forensics. [obj: AS-6.1.4] [KB#1833]
- e) How does social engineering defeat security defences? [obj: AS-6.2.1] [KB#1834]
- f) Why is awareness needed throughout the organisation? [obj: AS-6.3.1] [KB#1835]
- g) Name three questions for real-case awareness training. [obj: AS-6.3.2] [KB#1836]

**Chapter 7: Security Test Evaluation and Reporting** [KB#309]

- a) Why revise acceptance criteria during a project? [obj: AS-7.1.1] [KB#1837]
- b) Who should see security test results? [obj: AS-7.2.1] [KB#1838]
- c) Why are security defects reported more precisely? [obj: AS-7.2.2] [KB#1839]
- d) What three qualities do you check in an interim report? [obj: AS-7.2.3] [KB#1840]

**Chapter 8: Security Testing Tools** [KB#309]

- a) Contrast static and dynamic analysis tools. [obj: AS-8.1.1] [KB#1841]
- b) Name two inputs for analysing security tool needs. [obj: AS-8.2.1] [KB#1842]
- c) Name two issues with open-source tools. [obj: AS-8.2.2] [KB#1843]
- d) What vendor capability matters most for security tools? [obj: AS-8.2.3] [KB#1844]

**Chapter 9: Standards and Industry Trends** [KB#309]

- a) Name two benefits of security testing standards. [obj: AS-9.1.1] [KB#1855]
- b) Contrast regulatory and contractual applicability. [obj: AS-9.1.2] [KB#1856]
- c) Which words mark mandatory and optional clauses? [obj: AS-9.2.1] [KB#1857]
- d) Name two sources of industry trends. [obj: AS-9.3.1] [KB#1858]

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#309]

a) which assets are at risk and by how much, so the most rigorous testing goes to the greatest exposure; it is a snapshot to repeat; b) which assets, how valuable, where located, how accessed, how secured; c) an established method used as a checklist; several people involved; a complete asset list; repeated on change; looks at future threats; d) policies derive from the assessment; procedures give the steps that implement them; e) check that the policy is clear and testable and that the system follows it; report policy or implementation findings with evidence; f) an independent review against the policy or a standard that supplements testing and shows where to test

**Chapter 2** [KB#309]

a) it identifies risks, evaluates the defences, shows due diligence and builds confidence and trust; it cannot guarantee safety; b) project realities, business constraints, the lifecycle and other considerations such as culture and regulation; c) otherwise tests are unauthorised or without purpose; d) functionality, technology attributes and known vulnerabilities; e) information assurance is wider, as quality assurance is wider than testing; f) the stronger the integrity needed, the deeper and more repeated the tests; too small a scope gives no confidence, too large exhausts resources; g) source of the system, previous testing, policies, previous risk assessments, technical environment, team skills, common risks, constraints and assumptions; h) lack of leadership or resources; lack of skills or tools; misalignment with policy; poor understanding of risks or purpose; missing technical information; i) management (due diligence), developers (early findings), operations, auditors and regulators, customers (trust); j) coverage of risks, policies or requirements by tests; effectiveness from vulnerabilities found before and after release

**Chapter 3** [KB#309]

a) planning and control; analysis and design; implementation and execution; evaluation; maintenance; b) approach, risks and threat models, requirements, design techniques, environment, entry and exit criteria, schedule, approvals; c) a test that states the target and the secure result without concrete data or commands, traced to a risk; d) three wrong logins lock the account and a temporary password works; e) isolated, complete, restorable; f) written approval for scope, environments, limits, window and contact; g) nature, extent, potential impact, suggested remediation and best way to report; h) targets and threats change daily; tests must change easily and new tools should be evaluated

**Chapter 4** [KB#309]

a) it gives prescribed times for security activities, checkpoints for review and test, and entry and exit criteria; late flaws are costly; b) requirements: security requirements; design: review; coding: secure coding and static analysis; test: component to system; maintenance: regression; c) missing, vague or untestable, conflicting with policy, no abuse cases; d) validate input from untrusted sources; use cryptography correctly; identify sensitive data; least privilege; plan for change; e) memory corruption and buffer overflow by instrumenting the code; f) validate input; default deny; least privilege; sanitise data sent to other systems; defence in depth; adopt a secure coding standard; g) requirements or abuse-case coverage; statement, branch or path coverage; equivalence classes; model coverage; h) the interfaces: data passed, trust between components, error handling; i) verify that a component rejects a call without valid authentication from the caller; j) from security requirements written as "in doing x the system must not allow y", use cases, abuse cases and models; k) global: every function requires authentication; specific: a payment above a limit needs two approvers; l) they confirm that complete transactions stay secure after any change

**Chapter 5** [KB#309]

a) step-by-step reduction of the attack surface; b) default passwords; unnecessary services and ports; obsolete libraries; missing patches; protections not too restrictive; c) authentication verifies who; authorization decides what they may do; d) brute force or dictionary; SQL injection on login; forced URL to an admin page; privilege escalation; e) symmetric, asymmetric, hashing, salting; f) design, construction, configuration, ageing; g) the Internet (untrusted), DMZs, internal networks (most trusted); h) port scan against the policy; malformed packets and fuzzing; fragmentation; encoded attack data against a web application firewall; i) signature-based: negative security model, known patterns; behaviour-based: positive model, deviation from normal; j) encoding, IP fragmentation, TCP segmentation, encryption, URL encoding; k) by signatures and by heuristics or behaviour; l) harmless standard test files for signatures; unsigned executables with unusual calls for behaviour; m) hiding data from unauthorised readers; anonymising test data; hindering reverse engineering of code; n) control the keys, then try brute force or dictionary recovery and reverse engineering; check re-identification of anonymised data; o) humans are the weakest link; training must be continuous and updated as policies and threats change; p) social engineering call for a password; looking for passwords on notes; a password audit; an unauthorised entry attempt

**Chapter 6** [KB#309]

a) behaviour can defeat sound technology, so tests must include awareness and insiders; b) reconnaissance, exploitation, hiding evidence; passive and active; c) curiosity, prestige, challenge, revenge, money, politics; d) acquire and authenticate evidence, analyse, report; e) it exploits trust so the user hands over the secret; f) the threat model keeps changing and forgotten risks lead to withdrawn safeguards; g) how did they do it; what were the business consequences; what did investigation and repair cost; how could it have been avoided; what changes follow

**Chapter 7** [KB#309]

a) expectations and the threat picture change, so risk assessments are revisited; b) only those who need to know; c) their impact and sensitivity are higher, so severity is usually higher and reports must be accurate and timely; d) accuracy, understandability, stakeholder appropriateness

**Chapter 8** [KB#309]

a) static examines code or configuration without running; dynamic tests the running system; b) the security policy; threat and risk analysis; requirements; architecture; known exploits; user profiles; c) need for support capacity; learning time; documentation; future direction; possible regulatory limits; d) update frequency, so new vulnerabilities are covered

**Chapter 9** [KB#309]

a) a framework to start from; guidance on defences and tests; can be tailored; shows due diligence; b) regulatory: imposed, failure can block approval; contractual: agreed, then followed strictly with deviations documented; c) shall is mandatory (normative); should and may are optional (informative); d) news services and publications; alerts; conferences; professional societies and communities
