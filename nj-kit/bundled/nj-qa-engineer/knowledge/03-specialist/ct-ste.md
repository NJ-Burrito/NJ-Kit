# Certified Tester Security Test Engineer (CT-STE) — Syllabus v1.0.1

> **Status:** a new ISTQB release, not a renamed old product. The syllabus revision table lists version 1.0 dated 18 October 2024 [KB#254] and version 1.0.1 dated 31 January 2025 [KB#256]; Appendix C of the syllabus says "ISTQB® Security Test Engineer is a new release" [KB#258]. The issuer's page offers the sample exam questions [KB#286]. A formal "current" statement is not printed in the entries, so current status beyond that is **not confirmed**. Name check: the name "Security Test Engineer (CT-STE)" matches the official name "Certified Tester Security Test Engineer (CT-STE)" [KB#250]. The syllabus is for the Specialist Level, not the Advanced Level [KB#260].
> **Level:** Specialist [KB#260]   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, 43 points, pass mark 28 points, 75 minutes [KB#265] [KB#267] [KB#269] [KB#270]
> - explain asset security levels, information sensitivity, security audits, zero trust and open-source reuse (K2), and apply zero trust to design security tests (K3)
> - classify security tests as black-, grey- or white-box and as static or dynamic (K2), and derive security test cases from a test approach and identified risks (K3)
> - describe how to test reconciliation and recertification, identity and access management, data protection and protective technologies (K2)
> - explain the security test process, the test environment and tests per level, and implement an end-to-end security test (K2, K3)
> - use standards and the OWASP, CVE, CWE, CVSS and CWSS family, and weigh test oracles, standards and best practices (K2, K3)
> - analyse an organisational context, regulations, an attack scenario and the effect of lifecycle models on security testing (K3, K4)
> - define regression and confirmation tests, judge ISMS maturity, evaluate results, choose how to close a vulnerability and categorise tools (K2, K3)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name | Certified Tester Security Test Engineer (CT-STE) | [KB#250] |
| Syllabus version and dates | v1.0.1 [KB#252]; the revision table lists v1.0 dated 18 October 2024 and v1.0.1 dated 31 January 2025 | [KB#254] [KB#256] |
| Level | Specialist | [KB#260] |
| Prerequisite to sit it | The Foundation Level certificate shall be obtained before taking the exam; an accredited training course is **not** a prerequisite; any experience requirement: not confirmed | [KB#262] [KB#263] |
| Exam | 40 questions · 43 points · pass mark 28 points · 75 minutes, plus 25% extra time for candidates not examined in their native language | [KB#265] [KB#267] [KB#269] [KB#270] [KB#272] |
| Pass rule | 28 of 43 points is 65.1% [calc]; the issuer's rule for Specialist modules is at least 65% | [KB#535] |
| Minimum training time | 1290 minutes (about 22 hours) across nine chapters | [KB#278] [KB#274] |
| Learning objectives | 39 in total: 24 at K2, 13 at K3 and 2 at K4 (counted from the objective entries of section 3 [calc]; the syllabus prints no total) | [calc] |
| Business outcomes | STE-BO1 to STE-BO9 | [KB#280] |
| Audience | Anyone involved in testing IT-based systems for security | [KB#284] |
| Official sample exam | Offered on the issuer's page (link in the Sources section) | [KB#286] |

Two things to carry into the exam: the pass mark is **28 of 43** [calc], and the exam is mostly K2 with a block of applied K3 questions and three K4 questions: K2 = 24, K3 = 13, K4 = 3 questions [calc] from the chapter table of section 3.

## 2. Who it is for, and how to study this page
Security defects are the ones that make the news, and most teams have nobody whose job is to test for them systematically. CT-STE is for anyone involved in testing IT-based systems for security [KB#284]: testers, test analysts, developers and also managers and operations staff who need a working picture of security testing. Its angle is engineering, not hacking: methods, standards, techniques, processes and tools, tied to a risk-based view of an organisation's information security. For a fresh QA engineer it is the bridge from "functional tester" to "tester who can read a threat model, design an authorisation test and write a vulnerability report that a developer can repeat". The syllabus is clear that security testing cannot guarantee a system is free of vulnerabilities, and that testing is done only with permission.

How to study this page:
1. Read At a glance and the Syllabus map once to see the shape.
2. Work through Core concepts one chapter at a time. Each objective has its own heading with its id, so a bank item can point straight to it, and the first line of every objective cites the verified syllabus entry. The text after it is our explanation, not the syllabus wording.
3. Do the Try it and Now alone blocks with a pencil first; the answers are in the answer key of section 9.
4. Sit the practice bank (practice/ct-ste.md) once against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book. The calendar in section 9 says when.

## 3. Syllabus map
Minutes are the minimum accredited-training time per chapter; they also show where the weight sits. The syllabus uses the cognitive levels K2 (understand), K3 (apply) and K4 (analyse) [calc: from the objective entries listed above]. The exam column is quoted from the Exam Structures and Rules tables, one entry per chapter: the number of questions and the points of that chapter.

| Ch. | Title | Minutes | Share of 1290 [calc] | Exam questions and points |
|---|---|---|---|---|
| 1 | Security Paradigms | 135 [KB#276] | 10.5% [calc] | 6 questions, 6 points [KB#1940] |
| 2 | Security Test Techniques | 150 [KB#276] | 11.6% [calc] | 7 questions, 7 points [KB#1941] |
| 3 | The Security Test Process | 120 [KB#276] | 9.3% [calc] | 5 questions, 5 points [KB#1942] |
| 4 | Security Testing Standards and Best Practices | 195 [KB#276] | 15.1% [calc] | 4 questions, 4 points [KB#1943] |
| 5 | Adjusting Security Testing to the Organizational Context | 195 [KB#276] | 15.1% [calc] | 4 questions, 6 points [KB#1944] |
| 6 | Adjusting Security Testing to Software Development Lifecycle Models | 165 [KB#276] | 12.8% [calc] | 4 questions, 5 points [KB#1945] |
| 7 | Security Testing as Part of an Information Security Management System | 105 [KB#276] | 8.1% [calc] | 4 questions, 4 points [KB#1946] |
| 8 | Reporting Security Test Results | 135 [KB#276] | 10.5% [calc] | 3 questions, 3 points [KB#1947] |
| 9 | Security Testing Tools | 90 [KB#276] | 7.0% [calc] | 3 questions, 3 points [KB#1948] |

Shares are rounded to one decimal and add up to 100.0% [calc]. The chapter questions add up to 40 and the points to 43 [calc], matching the exam totals [KB#265] [KB#267]. The K split of every chapter is in the same entries; across the nine chapters it sums to K2 = 24, K3 = 13 and K4 = 3 [calc], and the K4 questions all sit in chapters five and six. Chapters four and five are the heaviest in training time.

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| STE-1.1.1 | K2 | Explain different security levels of assets and their corresponding protection level | [KB#1199] |
| STE-1.1.2 | K2 | Explain the relationship between information sensitivity and security testing | [KB#1200] |
| STE-1.2.1 | K2 | Describe the role of security testing in the context of security audits | [KB#1201] |
| STE-1.3.1 | K2 | Explain the concept of zero trust | [KB#1202] |
| STE-1.3.2 | K3 | Apply the zero trust in security testing | [KB#1203] |
| STE-1.4.1 | K2 | Exemplify the concept of open-source software reuse in software development and its impact on security testing | [KB#1204] |
| STE-2.1.1 | K2 | Give examples for security test types according to a black-box, white-box and grey- box security context | [KB#1205] |
| STE-2.1.2 | K2 | Give examples for security test types according to static security testing or dynamic security testing | [KB#1206] |
| STE-2.2.1 | K3 | Apply security test cases, based on a given security test approach, along with identified functional and structural security risks | [KB#1207] |
| STE-2.2.2 | K2 | Describe how to test reconciliation and recertification for identities and permissions | [KB#1208] |
| STE-2.2.3 | K2 | Describe how to test identity and access management control | [KB#1209] |
| STE-2.2.4 | K2 | Describe how to test data protection control | [KB#1210] |
| STE-2.2.5 | K2 | Describe how to test protective technologies | [KB#1211] |
| STE-3.1.1 | K2 | Explain different activities, tasks, and responsibilities within a security test process | [KB#1212] |
| STE-3.1.2 | K2 | Understand the key elements and characteristics of an effective security test environment | [KB#1213] |
| STE-3.2.1 | K2 | Give examples for security tests on the component test level based on a given code base | [KB#1214] |
| STE-3.2.2 | K2 | Give examples for security tests on the component integration level based on a given design specification | [KB#1215] |
| STE-3.2.3 | K3 | Implement an end-to-end security test which validates one or more security requirements related to one or more business processes | [KB#1216] |
| STE-4.1.1 | K3 | Explain different sources of standards and best practices and their applicability | [KB#1217] |
| STE-4.2.1 | K3 | Apply the concept of the Open Web Application Security Project, Common Vulnerability Enumeration, Common Weakness Enumeration, the Common Vulnerability Scoring System and the Common Weakness Scoring System and how to leverage them for security testing | [KB#1218] |
| STE-4.3.1 | K2 | Explain the advantages and disadvantages of test oracles used for security testing | [KB#1219] |
| STE-4.3.2 | K3 | Understand the advantages and disadvantages of using security best standards and best practices | [KB#1220] |
| STE-5.1.1 | K3 | Analyze a given organizational context and determine which specific aspects to consider for security testing | [KB#1221] |
| STE-5.2.1 | K3 | Analyze the impact of regulations on security policies and how to test them | [KB#1222] |
| STE-5.3.1 | K4 | Analyze an attack scenario and identify possible sources and motivation of the attack | [KB#1223] |
| STE-6.1.1 | K2 | Summarize why security testing activities should cover the software development lifecycle | [KB#1224] |
| STE-6.1.2 | K4 | Analyze how security testing activities are impacted by different software development lifecycle models | [KB#1225] |
| STE-6.2.1 | K3 | Define and perform security regression tests and confirmation tests based on a change to a system | [KB#1226] |
| STE-6.2.2 | K2 | Analyze security test results to determine the nature of a vulnerability and its potential technical impact | [KB#1227] |
| STE-7.1.1 | K2 | Understand acceptance criteria of security testing and how they influence selecting security testing approaches and test techniques | [KB#1228] |
| STE-7.2.1 | K2 | Understand the role of security testing for an effective information security management system | [KB#1229] |
| STE-7.3.1 | K3 | Evaluate information security management system maturity by bringing in different test approaches, new test objects or improved coverage | [KB#1230] |
| STE-7.3.2 | K2 | Understand measurability within an information security management system | [KB#1231] |
| STE-8.1.1 | K2 | Understand the criticality of security test results and how this affects their handling and communication | [KB#1232] |
| STE-8.2.1 | K3 | Evaluate test results from a given security test to identify vulnerabilities | [KB#1233] |
| STE-8.3.1 | K3 | Evaluate different techniques for closing identified vulnerabilities | [KB#1234] |
| STE-9.1.1 | K3 | Analyze different use cases and apply categorizations for security testing tools | [KB#1235] |
| STE-9.2.1 | K2 | Understand the usage and concepts of dynamic security testing tools | [KB#1236] |
| STE-9.2.2 | K2 | Understand the usage and concepts of static security testing tools | [KB#1237] |

## 4. Core concepts, explained
Each objective has its own heading with its id and level, and its first line cites the verified syllabus entry. Every chapter opens with its length and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied objectives (K3 and K4) end with three blocks: a *Worked example*, a *Try it* with the first steps given, and a *Now alone* with new data. All data in those blocks is illustrative.

**Chapter 1: Security Paradigms (135 minutes) [KB#276]; exam: 6 questions, K2 = 5, K3 = 1, K4 = 0 [KB#1940]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Security testing / security audit | Testing exercises the controls to find weaknesses; an audit is an independent review of conformance to criteria, broader than testing, and is itself a form of static testing. |
| Confidentiality / integrity / availability | No unauthorised disclosure; no unauthorised change or deletion; information is there when it is needed. |
| Sensitivity / protection level | Sensitivity says how bad a breach would be; the protection level is the strength of the safeguards chosen in response. |
| Zero trust / perimeter security | Zero trust grants no trust by network position and verifies every request; perimeter security trusts whatever is inside the network. |
| Open source / secure by default | Openness helps defenders look at the code and helps attackers too; reuse spreads one flaw into many systems. |

### STE-1.1.1 Explain different security levels of assets and their corresponding protection level (K2) {#STE-1.1.1}
Syllabus objective [KB#1199].

An **asset** is anything that has value to an organisation and therefore needs protection: people, information, software, hardware, functions, processes, even reputation. The value rests on three pillars, the CIA triad: **confidentiality** (no unauthorised disclosure), **integrity** (no unauthorised modification or deletion) and **availability** (information is there when needed). Each pillar is classified high, medium or low, and the higher the level, the stronger the safeguards must be: security functions and constraints, personnel security, and the security of physical structures and devices. Asset classification therefore decides which controls and which protection level an asset gets, and, as the next objective shows, how hard it must be tested.

### STE-1.1.2 Explain the relationship between information sensitivity and security testing (K2) {#STE-1.1.2}
Syllabus objective [KB#1200].

Sensitivity is the degree to which information needs protection of its confidentiality, integrity and availability. The syllabus ties it to testing effort. Low sensitivity (its example is traffic information, where availability matters to a mass of people) may need little or no security testing. Medium sensitivity (accurate information from trusted sources, where integrity matters) makes security testing necessary. High sensitivity (personal data about employees, where confidentiality matters) makes it a must. A security risk assessment done from the sensitivity view is a rich source for planning and prioritising tests, because the highest risks get the most rigorous tests, but it is only a snapshot in time based on limited information. Security testing evaluates controls, finds weaknesses and supports confirmation tests that track patches; it cannot guarantee that a system is free of vulnerabilities.

### STE-1.2.1 Describe the role of security testing in the context of security audits (K2) {#STE-1.2.1}
Syllabus objective [KB#1201].

A **security audit** is an independent review of how well an information system conforms to set criteria, done by internal or external auditors. It looks at physical components, applications and patches, user rights and privileges, network vulnerabilities, how employees collect, share and store information, intrusion detection and breach response plans. An audit is a type of static testing: manual examination of work products or automated review with audit tools. It can be a one-off assessment (a new platform or integration) or a regular routine. Audit and testing work together: auditing identifies deficiencies and areas worth testing, and security testing proves or disproves that the controls are in place and work. The scope of an audit is much larger than security testing, and neither guarantees that every vulnerability is found.

### STE-1.3.1 Explain the concept of zero trust (K2) {#STE-1.3.1}
Syllabus objective [KB#1202].

Zero trust is a security model built on strict access control and not trusting anyone by default, even inside the network perimeter: "trust nothing, verify everything", with the network viewed as already compromised and access given per request on a least-privilege basis. It moves defence from static, network-based perimeters to users, assets and resources, which matters because data now sits across cloud vendors and perimeter models lose force. The syllabus lists three benefits: a smaller attack surface, less damage because a breach is restricted to a small area (and recovery costs less), and less impact from stolen credentials and phishing because several authentication factors are required.

### STE-1.3.2 Apply the zero trust in security testing (K3) {#STE-1.3.2}
Syllabus objective [KB#1203].

Turn the zero trust principles into test cases. The principles are continuous monitoring and verification (sessions and connections time out and are re-verified), least-privilege access, multifactor authentication, monitoring of endpoint devices, microsegmentation, no lateral movement without continuous validation, and protection of data by encryption and access restrictions. The syllabus names the areas to test: the **network** (traffic that crosses segments), **data** (endpoints that expose or store data unencrypted), **identity** (people, devices and processes holding more access than they need), **devices** (secure software, central monitoring, penetration testing) and the **blast radius** (regular tests showing how far a breach could spread). Method: take each principle, name one thing an attacker or an over-privileged user would try, and state the expected safe result.

*Worked example.* Illustrative HR portal. Principle to test to expected result:
- Microsegmentation: from the payroll subnet, try to reach the recruiting database port; expected: connection refused and logged.
- Least privilege: log in as an HR assistant and request the CEO's salary record by changing the record id in the URL; expected: HTTP 403, no data returned.
- Continuous verification: leave a session idle past the timeout, then replay the old session token; expected: token rejected, re-authentication required.
- Data protection: capture traffic between the app and its database in the test network; expected: traffic encrypted, no plaintext personal data.
- Blast radius: disable one compromised account in a segment and try lateral moves with its token; expected: other segments stay closed.

*Try it.* A payroll API runs in segment S1 and the reporting tool in segment S2. Write the test for microsegmentation: who attacks from where, what is attempted, and what must happen. Then write the test for multifactor authentication on the password-reset flow. First step given: "From a host in S2, open a connection to the database port of S1."

*Now alone.* A clinic app has three roles (doctor, nurse, receptionist), one patient database in the same subnet as the printers, and laptops that connect from home. Write one zero trust test for each area: network, data, identity, devices and blast radius, each with an expected result.

### STE-1.4.1 Exemplify the concept of open-source software reuse in software development and its impact on security testing (K2) {#STE-1.4.1}
Syllabus objective [KB#1204].

Open-source software (OSS) is developed through open collaboration and can be used, changed and redistributed freely. Its main benefit is code transparency: many people can inspect the code and fix defects quickly. The cost is more attack vectors than closed software: anyone can add a deliberate backdoor, vulnerabilities spread through reuse, and a published exploit for one component may reach thousands of systems at once. For the tester this means identifying open-source vulnerabilities and doing code reviews as part of shift left, and thinking like an attacker with use and misuse scenarios. The consumer's side and the producer's side both review. OWASP offers free automated vulnerability detection tools for open-source projects and NIST publishes guidance on supply-chain security for OSS.

**Chapter 2: Security Test Techniques (150 minutes) [KB#276]; exam: 7 questions, K2 = 6, K3 = 1, K4 = 0 [KB#1941]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Black-box / grey-box / white-box | None, some or full knowledge of the internals (network map, an account, source code and configuration). |
| Static / dynamic security testing | Static examines work products and code without running the system; dynamic runs the system and tries to bypass its security functions. |
| Reconciliation / recertification | Reconciliation compares accounts and rights with a trusted identity source; recertification is the regular review of whether access is still justified. |
| Identification / authentication / authorization | Asserting who you are; proving it with a token; checking what you may do. |
| Horizontal / vertical privilege escalation | Reaching another user's data at the same level; reaching functions of a higher role. |
| Symmetric / asymmetric encryption | One shared secret key; a public and a private key, with certificates and PKI. |

### STE-2.1.1 Give examples for security test types according to a black-box, white-box and grey-box security context (K2) {#STE-2.1.1}
Syllabus objective [KB#1205].

The box colour says how much the tester knows. **Black-box**: nothing is known of the internals and the running system is tested from outside, as an outsider would. **Grey-box**: some knowledge, for example part of a network map or one user account. **White-box**: full information: architecture, source code, data flows, network design, firewall rules, authentication and password requirements, log management. The more the tester knows, the more effective and efficient the tests and the more unusual flaws they can find, but black-box tests stay closest to what an external attacker can do. An example of each: a port scan against an unknown host (black-box), a test with one low-privilege account (grey-box), a code and firewall-rule review (white-box).

### STE-2.1.2 Give examples for security test types according to static security testing or dynamic security testing (K2) {#STE-2.1.2}
Syllabus objective [KB#1206].

**Static security testing** examines the security risk analysis, the security requirements (gaps in user management, authentication, authorization, confidentiality, integrity, accountability, session management, transport security, tier segregation and compliance), the architecture documentation, the source code, configurations and infrastructure, without running the system. **Dynamic security testing** runs the system to check that its security functions work and cannot be bypassed; black-box tests of security functions and penetration testing are the typical examples. Run dynamic tests in development (the first chance), in the test or pre-production environment (as production-like as possible with the same security measures) and, with great care not to disable the system, in production, for example to check that known vulnerabilities are fixed. DAST tools can be put into a CI/CD pipeline after a build or run against production as a vulnerability scanner.

### STE-2.2.1 Apply security test cases, based on a given security test approach, along with identified functional and structural security risks (K3) {#STE-2.2.1}
Syllabus objective [KB#1207].

Security test design can draw on regulations and laws, a completed risk analysis, threat models, a security test approach, security requirements, the artefacts of the lifecycle, the tester's experience, previous incidents and a reference guide such as the OWASP Test Guide; in most cases a mix is best. The basic workflow is: analyse the approach, analyse the risks, threat models and requirements, then apply techniques. Security risks are either **functional** (the controls that should exist: verify they are in place, work correctly and are effective in detecting and preventing unauthorised actions) or **structural** (how user rights are set for data access, functional access and privacy, usually by administrators, and risks of the operating system, the platform, and internal or external threats). Every test case must be marked **destructive** or non-destructive; a destructive test must not harm other test activities, other environments or the business. Good security tests also trace to a requirement, name their intended testers, follow known defect profiles and are automated where possible.

*Worked example.* Illustrative web shop. Approach: risk-based, authorisation first. Risks and tests:
- Functional risk R1, "a customer can read another customer's order": test T1, log in as customer A and request the order id of customer B; expected 403 or 404; non-destructive; traced to requirement SEC-12.
- Structural risk R2, "the reporting database account has write rights it does not need": test T2, connect with that account and try an UPDATE on the orders table; expected refusal; non-destructive; needs an isolated copy of the database.
- Structural risk R3, "the web server runs default services": test T3, scan open ports and compare with the hardening list; expected only ports 80 and 443; non-destructive.
- Functional risk R4, "the login can be flooded": test T4, 5,000 login attempts in one minute; expected rate limiting; marked destructive, so run only in the isolated environment.

*Try it.* Same shop, new risk R5: "a support agent can change the price of an order line". Finish the test: say whether the risk is functional or structural, give the steps, the expected result, and whether the test is destructive. First step given: "Log in as a support agent and open an order in status Paid."

*Now alone.* A mobile banking app has these risks: R6 the transfer limit can be raised by editing the request, R7 database administrators can read all card numbers in clear text, R8 the app accepts an expired certificate. For each, state functional or structural, write one test with its expected result, and flag any destructive test.

### STE-2.2.2 Describe how to test reconciliation and recertification for identities and permissions (K2) {#STE-2.2.2}
Syllabus objective [KB#1208].

Identity and access management (IAM) decides who may access what. Two subprocesses matter to testers. **Reconciliation** compares and updates accounts, rights and privileged accounts against an authoritative trusted identity database, at the level of full (all accounts and attributes), incremental (only changes) or automatic (scheduled comparisons). **Recertification** is the regular review of accounts and rights to verify they are still required, manual (extract, present, managers review) or automated (messages to managers asking for recertification, which makes regular audits plannable). Orphan accounts of leavers and rights left behind after a move are the exploitable risks. Test conditions are new account management, modification of credentials and privileges, relocation of an account and review of all accounts. Test objectives include trying to switch to or access another role, reviewing the granularity of roles, and checking that registration requirements match business and security needs. Techniques include reviewing the process documents, checking whether registrations are vetted by a person or granted automatically, and checking that de-provisioning requests are verified and authorised. Expected evidence: no account exists in the application that the trusted source does not know.

### STE-2.2.3 Describe how to test identity and access management control (K2) {#STE-2.2.3}
Syllabus objective [KB#1209].

**Identification** asserts an identity; **authentication** verifies it with a user identifier plus a token such as a password or certificate; **authorization** verifies that the authenticated user may perform the action and sets the level of access; **accounting** logs and tracks activity (together AAA). A user who is not authenticated must have no or only restricted privileges. Penetration-style tests of authentication include default credentials, weak password policy, leaked information found by open-source intelligence, and brute-force attacks with dictionaries and rainbow tables (precomputed tables of reversed password hashes). Tests of authorization include missing input filtering (SQL injection to be authenticated without a login, buffer overflow to get a shell), forced browsing to unauthorised addresses (`../../` or `/admin`), and **horizontal privilege escalation** (reaching another user's data at the same level) and **vertical privilege escalation** (reaching a higher role's functions). A test passes when the system refuses the request, either with an access-denied answer or with a not-found answer that hides that the resource exists.

### STE-2.2.4 Describe how to test data protection control (K2) {#STE-2.2.4}
Syllabus objective [KB#1210].

Encryption protects data at rest and in transit. **Symmetric** encryption uses one shared secret key; **asymmetric** encryption uses a public and a private key with certificates and a public-key infrastructure (PKI). Two kinds of test apply: conformance of the implementation to the security requirements, and tests for vulnerabilities "by design", "by construction" and "by configuration": short keys, outdated algorithms, weak key handling and coding defects such as buffer overflow. Data obfuscation is tested with keys under strict configuration control and with brute-force or dictionary attempts against the obfuscated data. Check that unencrypted endpoints do not carry or store sensitive data, the same check the zero trust objective asks for.

### STE-2.2.5 Describe how to test protective technologies (K2) {#STE-2.2.5}
Syllabus objective [KB#1211].

Protective technologies are tested for two things: that they are configured correctly and that they cannot be bypassed. **System hardening**: the right services and roles are present and the configuration is not over-restrictive. **Firewalls**: audit the configuration, port-scan, send malformed packets and fuzz, try fragmentation attacks, and try to evade a web application firewall by encoding or obfuscating the input. **Intrusion detection**: signature-based detection can be bypassed by encoding, fragmentation or encryption; behaviour-based detection produces false positives and false negatives. **Malware scanning**: signature-based scanners can be tested without real malware; behaviour-based ones are harder. Related technique keywords are fuzz testing (malformed or random input to find unexpected behaviour), vulnerability scanning and destructive testing (trying to break the system).

**Chapter 3: The Security Test Process (120 minutes) [KB#276]; exam: 5 questions, K2 = 4, K3 = 1, K4 = 0 [KB#1942]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Security test analyst (STA) / security test engineer (STE) | The STA defines the scope, reviews the STE's work products and reports to management; the STE designs, implements and executes the tests and reports vulnerabilities as soon as possible. |
| Test analysis / test design | Analysis decides what to test (security test conditions); design decides how (high-level test cases, data, environment, traceability). |
| Component / component integration / system / acceptance security test | Code and its dependencies; interfaces and configured flows between components; end-to-end security requirements in a production-like set-up; security acceptance criteria in a pre-production set-up. |
| Isolated / representative environment | Isolation protects other environments from destructive tests; representativeness makes the results valid for production. Both are required. |

### STE-3.1.1 Explain different activities, tasks, and responsibilities within a security test process (K2) {#STE-3.1.1}
Syllabus objective [KB#1212].

Security testing is a process within the software lifecycle, aligned with development and defined for the organisation's own risks, environment and lifecycle. The syllabus maps it onto the ISTQB test process. **Planning**: take security requirements into account, define objectives and scope, identify resources, estimates and schedules, and set metrics, entry criteria and exit criteria. **Analysis**: review the test basis (risk assessments, security requirements, security architecture, policies) and define security test conditions from objectives, risks, standards and known vulnerabilities, the defences in place and the scope. **Design**: design and prioritise test cases and suites, identify the data needed for vulnerability assessment or penetration testing, design the environment and set traceability. **Implementation**: organise the cases into procedures or scripts and set up the environment. **Execution**: perform functional-suitability security tests and penetration tests, determine specific vulnerabilities and report. **Monitoring and control**, and **completion**: take corrective action, check all planned tests ran, analyse residual risk, feed results back into development, report to management and archive sensitive test data in secure places. Responsibilities: the STA is responsible for planning, scope, control and the high-level report; the STE estimates workload, designs, prioritises, implements and executes tests and communicates vulnerabilities early.

### STE-3.1.2 Understand the key elements and characteristics of an effective security test environment (K2) {#STE-3.1.2}
Syllabus objective [KB#1213].

Security testing has risks of its own, even on virtual or container-based infrastructure: destructive tests, contamination of the system under test, and corruption or disclosure of data. That calls for a separate environment that protects development, component, integration, system and acceptance environments and production. The environment needs test management, security test and automation tools so as many vulnerabilities as possible are found in the time available with few false positives and false negatives. The four characteristics are: **isolated** at the right level (filtered communication, or the system and its dependants cut off from other environments, such as a merchant website with its own payment service); **representative of the target** (production's exact version and configuration, or results do not carry over); **productive** (all the tools to plan, prepare, execute and report, manual or automated); and **recoverable** (tests can be repeated and corruption repaired). The STE analyses the architecture, interfaces and behaviour of the system to estimate the impact of testing and choose the most effective environment.

### STE-3.2.1 Give examples for security tests on the component test level based on a given code base (K2) {#STE-3.2.1}
Syllabus objective [KB#1214].

At component level the test basis includes the risk analysis, requirements and detailed design of security functions (APIs, algorithms), data models and build rules; the test objects are components, their dependencies such as third-party libraries, source code and database modules. Typical defects: incorrect code and logic, input filtering weaknesses, data-flow and call-flow problems, dead code and deliberately inserted malicious code. The tests have four aims. Verify that security functions behave as required, using specification-based techniques such as equivalence partitioning and boundary value analysis traced to the detailed specification. Build confidence in secure coding by testing against a best-practice checklist (validate inputs, heed compiler warnings, default denial, least privilege, defence in depth, sanitise data sent to other systems, adopt a coding standard). Find vulnerabilities, for example by fuzz testing a component's API with SAST or DAST tools. Mitigate risk. Coverage can be measured as the share of security requirements tested, of abuse cases tested, of critical security functions tested, or of source code covered (to spot dead code or backdoors).

### STE-3.2.2 Give examples for security tests on the component integration level based on a given design specification (K2) {#STE-3.2.2}
Syllabus objective [KB#1215].

Components come from other teams, subcontractors, off-the-shelf products or cloud services, and the integration approach (top-down or bottom-up) changes when security concerns show up; stubs and drivers may be needed for incomplete paths. Based on the level of trust in each part, the tests cover: the global security architecture against the technical architecture document; configured integrated flows (authorised or not, and the level of confidentiality, integrity and availability); integrated APIs (missing controls, or misunderstood APIs); the security configuration of integrated components (an unsigned component should have limited access); and that external, open-source or closed-source components are free of known vulnerabilities. Coverage measures include the share of APIs used and tested, the share of interactions between components tested, the number of findings at this level, the number of findings that should have been found at component level, and the efficiency of tools (false positives and false negatives).

### STE-3.2.3 Implement an end-to-end security test which validates one or more security requirements related to one or more business processes (K3) {#STE-3.2.3}
Syllabus objective [KB#1216].

System security testing is the first chance to exercise the whole integrated system end to end, in an approximation of production. It checks that all security requirements are implemented in the security functions and that the operational configuration is secured, and it can show emergent properties that cannot be seen before integration. Security acceptance testing is the last level: users or their representatives build confidence that the system delivers its capabilities securely in the production environment, against the security-related acceptance criteria, for example by installing into pre-production, running security tests on the criteria and deciding acceptance. To implement an end-to-end test, take one security requirement, follow the business process it protects across every system and role, and write a test that attacks the requirement at each hand-over. Coverage at this level is the share of security processes and scenarios tested, of security requirements tested and of operational secure-configuration items tested.

*Worked example.* Requirement SEC-30: "A refund above 500 needs approval by a second person and is logged." Business process: refund. Systems: shop front end, order service, payment gateway, audit log.
- Step 1: agent A creates a refund of 800 in the shop; expected: status Waiting for approval, no money moves.
- Step 2: agent A tries to approve it with the same session; expected: refused.
- Step 3: approver B approves with a valid token; expected: payment gateway receives one refund call of 800.
- Step 4: replay B's approval request; expected: no second refund, an error is logged.
- Step 5: read the audit log; expected: three entries (created by A, approved by B, replay rejected) with time and account.
- A defect in any step is a failed requirement, not just a failed function.

*Try it.* Requirement SEC-31: "A user who is locked out after five failed logins stays locked for 15 minutes, on every channel (web, mobile app, API)." Write the end-to-end test. First step given: "On the web channel, make five failed logins for user U."

*Now alone.* Requirement SEC-32: "An exported customer report is visible only to the manager who requested it and is deleted from the file store after 24 hours." Write an end-to-end test of at least five steps across the systems involved (reporting service, file store, e-mail link), with the expected result of each.

**Chapter 4: Security Testing Standards and Best Practices (195 minutes) [KB#276]; exam: 4 questions, K2 = 1, K3 = 3, K4 = 0 [KB#1943]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Standard / best practice | A standard is a consensus document approved by a recognised body; a best practice is a less formal group of tasks that improves efficiency or effectiveness and is implementable, replicable, transferable and adaptable. |
| CWSS / CVSS | CWSS scores a weakness found proactively in software before release; CVSS scores an existing, known vulnerability. |
| CWE / CVE / CAPEC | CWE lists weakness types; CVE catalogues publicly disclosed vulnerabilities, each with a number; CAPEC catalogues attack patterns. |
| Mandatory / voluntary application | Mandatory comes from contracts or regulation; voluntary is management's choice for a security level, evidence of awareness or marketing. |
| Industry / de facto / manufacturer-specific standard | Established over years in many contexts; so widely accepted it nearly counts as the highest level; the proprietary specification of one manufacturer. |

### STE-4.1.1 Explain different sources of standards and best practices and their applicability (K3) {#STE-4.1.1}
Syllabus objective [KB#1217].

A **standard** is a document set by a consensus of subject-matter experts and approved by a recognised body that gives guidance on design, use or performance. The highest level of recognition is the International Organization for Standardization (ISO); other recognised bodies create industry standards (the Internet Engineering Task Force is an important one), de facto standards (TCP is the example: once an industry standard, now so accepted it is nearly highest level) and manufacturer-specific standards (a client follows one manufacturer's own specification). **Best practices** come from less formal groups, even single companies, and are defined as groups of tasks that improve efficiency or effectiveness and are implementable, replicable, transferable and adaptable across industries. Classification in real life has fuzzy overlaps. Standards are mature and widely trusted but slow to change; best practices adapt faster but may come and go and be harder to substantiate. Applicability depends on the context: choose the source whose focus and preconditions fit the system, the sector and the contract.

*Worked example.* Illustrative payment start-up. Source to type to applicability:
- ISO information-security management standard: recognised-body standard; applicable, because the investors ask for a certified management system.
- A cloud vendor's hardening guide: manufacturer-specific standard; applicable to the workloads hosted there only.
- A community checklist published last month on a blog: best practice of unknown quality; use as an idea source, not as an oracle.
- A decade-old IETF protocol document that every library implements: industry standard that became de facto; applicable to all network tests.

*Try it.* A hospital must follow a national health-data regulation and wants a source for its web-application tests. Classify (a) the regulation's referenced standard, (b) the OWASP Test Guide, (c) the scanner vendor's recommended configuration, as standard or best practice and say whether each is mandatory or voluntary. First step given: "(a) is a standard from a recognised body; it is mandatory because the regulation refers to it."

*Now alone.* A small agency builds a marketing website for a retailer who writes "must comply with a recognised secure-development standard" into the contract. List three candidate sources, classify each, and say which one you would test against and why.

### STE-4.2.1 Apply the concept of the Open Web Application Security Project, Common Vulnerability Enumeration, Common Weakness Enumeration, the Common Vulnerability Scoring System and the Common Weakness Scoring System and how to leverage them for security testing (K3) {#STE-4.2.1}
Syllabus objective [KB#1218].

Know what each reference is for and when it applies. **OWASP** is a community that publishes the Top Ten risk ranking, the Test Guide and free tools; it is a test design source. **CAPEC** (MITRE) is a catalogue of common attack patterns, a starting point to find attacks that fit a test object. **CWE** (MITRE) is the list of software and hardware weakness types; each weakness is a place to test whether an attack works. **CVE** is the database of publicly disclosed vulnerabilities with unique numbers: a CVE is a specific instance of a weakness that was found in a product. **CWSS** scores weaknesses **proactively**, in software not yet released, from three metric groups (base finding, attack surface, environmental) combined into one score. **CVSS** scores a vulnerability that **already exists** in deployed software and is used to prioritise known vulnerabilities. A related threat-modelling aid is STRIDE (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege). The syllabus treats the standards themselves as references: you need the idea and the use, not their text.

*Worked example.* Illustrative. Three findings and the right reference for each:
- The code review of a new login module finds user input concatenated into an SQL statement, before release. Type: weakness (CWE-89, SQL injection). Score it with CWSS because nothing is deployed. Design tests from the OWASP Test Guide chapter on injection.
- The dependency scan of the live shop shows a library with a published CVE entry. Type: known vulnerability. Score it with CVSS (base score 9.8 in this invented case) and rank it against the other deployed vulnerabilities.
- The team wants attack ideas for the password-reset page. Use CAPEC attack patterns as the idea list and OWASP for the test method.

*Try it.* A penetration test of the deployed portal reports a missing server-side authorisation check, with an exploit already published for the framework version. Name the type, the scoring system and the first reference to look the weakness up. First step given: "The exploit is published and the software is deployed, so the scoring system is CVSS."

*Now alone.* Classify and choose the scoring system for each: (a) the static analyser flags a hard-coded password in code that is still in the feature branch; (b) a supplier tells you that the router firmware you operate has a vulnerability with a CVE number; (c) you need a list of attack patterns for session handling; (d) you need a free guide for testing authentication.

### STE-4.3.1 Explain the advantages and disadvantages of test oracles used for security testing (K2) {#STE-4.3.1}
Syllabus objective [KB#1219].

A **test oracle** is the source that tells you the expected result. At application level the oracle is usually the security requirement section of the specification. On lower levels (included libraries, the operating system, network traffic) standards and best practices are powerful oracles, for example a list of known vulnerabilities for a component. The advantage is that the expected result is independent, documented and reusable; the disadvantages are that a standard is reactive and may not fit the context, that a wrong or poorly chosen source gives wrong verdicts, and that a standard says nothing about a new attack technique. Always name the oracle for a security test, or the pass or fail verdict cannot be defended.

### STE-4.3.2 Understand the advantages and disadvantages of using security best standards and best practices (K3) {#STE-4.3.2}
Syllabus objective [KB#1220].

Mandatory use comes from contracts (require compliance with one standard instead of listing every security requirement) and regulation (banking regulators often use standards). Voluntary use is management's decision for: a high level of security by reusing established knowledge, well-known evidence of awareness, and marketing. **Advantages**: consistent terminology; reuse of expert knowledge; a benchmark and completeness double-check for the organisation's own test framework; better commitment between supplier and client; easy communication about the achieved level of security. **Disadvantages**: wrong selection (each source has its own focus and preconditions); best practices applied in the wrong context, since they may come and go; missing customisation of the parameters a standard leaves open; commodity effect (a popular standard creates no uniqueness); and operational blindness (new threats get less attention if the standard is not updated in time). The skill tested is to weigh these for a given situation.

*Worked example.* Illustrative. A logistics company asks whether to require a security standard from a new software supplier.
- For: the contract needs only one sentence, the supplier's test evidence is comparable, and the client can explain the level to its own customers.
- Against: the standard may focus on management processes while the risk is in the API; the supplier may certify only a small part of its business; a certificate can lull the client into skipping its own tests.
- Decision: require the standard for the supplier's hosting service, add API-specific security tests to the contract, and accept the standard as a benchmark only.

*Try it.* A start-up wants to adopt a newly published best practice for container security that has no track record. List two advantages and two disadvantages for this start-up and decide. First step given: "Advantage: it reuses the knowledge of experts. Disadvantage: it may not fit our context yet."

*Now alone.* A bank must follow a national regulation and also wants a voluntary standard for marketing. Weigh the advantages and disadvantages of each use, name one risk of operational blindness, and give your recommendation.

**Chapter 5: Adjusting Security Testing to the Organizational Context (195 minutes) [KB#276]; exam: 4 questions, K2 = 0, K3 = 2, K4 = 2 [KB#1944]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Functional / divisional / matrix structure | Grouped by function; grouped by product with an extra administrative layer; grouped by both at once, with a higher risk of conflicting decisions. |
| Security policy / security service | A high-level document of principles, approach and objectives; a capability that supports a security goal, such as key management, access control or authentication. |
| Regulation / policy / control | Regulation drives the content of policy; policy drives the control framework; the test cases test the controls. |
| Attack steps / incident-handling steps | The attacker gathers information, gains access, persists and clears tracks; the defender prepares, detects and analyses, contains, eradicates and recovers, and reviews afterwards. |
| Script kiddie / scammer / private hacker / professional / government | By skill and resources: tools used without understanding; simple mass techniques such as phishing; solid skill out of interest; very high skill for a living; whole teams with large resources. |

### STE-5.1.1 Analyze a given organizational context and determine which specific aspects to consider for security testing (K3) {#STE-5.1.1}
Syllabus objective [KB#1221].

Information security cannot rely on technology alone: people fall for social engineering, and processes such as emergency response may be missing or wrong, so the STE covers people and processes too. The structure matters for two reasons. First, the result of a test is influenced by the department that ordered and planned it (a visiting penetration tester makes a department follow policy, at least for a while). Second, each structure has typical weaknesses an attacker could use: in a **functional** structure employees may not know the people in other departments, awareness is lower where only non-technical staff work, and information about an incident may stay in one department; **divisional** structures repeat these weaknesses inside each division, though services such as IT administration are often central; in a **matrix** structure conflicts between administrative and product management can be exploited. Study the security policy, which may reveal attack vectors by showing the constraints on staff and on adversaries; it may not be public. Partners and outsourced services are possible targets too, through limited virtual-private-network access, and so is the supply chain; the sector (a music service versus a hospital's medical device) changes the requirements.

*Worked example.* Illustrative. A hospital group has a central IT department, three hospitals run as divisions, and a payroll supplier with VPN access.
- Observation: each hospital has its own front desk and its own incident log; the central IT office is in another city. Test idea: phone the front desk as "IT support" and ask for a password reset; measure whether the incident is reported centrally.
- Observation: the payroll supplier's VPN account is shared by four people. Test idea: check what the account can reach; include the supplier in the scope if the contract allows.
- Observation: the group security policy is on an internal wiki only. Test idea: read it for constraints (for example, USB sticks allowed in the nurses' stations) and test those rules.
- Aspects to test: people (social engineering), process (incident reporting, joiners and leavers), supplier access.

*Try it.* A retailer has a matrix organisation (country managers and product managers), a central security team that writes the policy, and an outsourced call centre. Finish the analysis. First step given: "In a matrix structure, find two decisions where the country manager and the product manager could disagree about security."

*Now alone.* A software house is organised functionally (development, testing, operations, sales), has a policy that only the security officer has read, and hosts customers' data at a partner data centre. List four aspects an STE would test and one test idea for each.

### STE-5.2.1 Analyze the impact of regulations on security policies and how to test them (K3) {#STE-5.2.1}
Syllabus objective [KB#1222].

Governments make regulations to force critical organisations to a minimum level of security; non-compliance can bring fines or a temporary shutdown. Levels: global, regional (for example the GDPR and the NIS directive in the EU) and national; and sector regulations such as HIPAA for health insurance, UNECE rules for automotive, aviation security rules and PCI DSS for card payment. Regulations are often unspecific about technology, because technology changes and they must fit many sectors, so the *state of the art* published by bodies such as TeleTrusT or NIST fills the gap. Besides technology, three cornerstones matter: resources, personnel (awareness, knowledge for their role, acceptance of the processes, special clearances) and information security processes (responsibilities and a single point of contact, joiners, movers and leavers, alert and reporting duties, partners and suppliers, regular review, audit preparation). These are part of a working ISMS. The flow is: regulation drives the content of the security policy, which drives the control framework (developed by the STA), and the STE writes and runs test cases that test the controls. The STE has a high responsibility here because non-compliance costs money and regulated sectors have more serious incidents. Check that the measures are still sufficient, for example whether an encryption algorithm is now considered weak, and use previous audit results as input; findings implemented after an audit are confirmation-tested, never assumed correct.

*Worked example.* Illustrative clinic that stores patient records and takes card payments. Chain regulation to policy to control to test:
- Health-data regulation requires access to records only for treating staff. Policy: role-based access, reviewed every quarter. Control: roles in the record system. Test: log in as a receptionist and try to open a record that is not on today's schedule; expected: refused and logged.
- Card-payment standard requires strong cryptography in transit. Policy: only current protocol versions. Control: TLS settings on the payment page. Test: connect with an old protocol version; expected: handshake refused.
- Regulation requires reporting a serious incident within 72 hours. Policy: named single point of contact. Control: on-call list. Test: simulate an incident at 23:00 and time the report; expected: reported within 72 hours and the contact reachable.
- Audit finding from last year (patching of the booking server) was marked fixed. Test: confirmation test; do not assume.

*Try it.* A bank in the EU runs an online-banking site. Regulation requires that a leaver loses access on the last working day. Write the policy sentence, the control and a test with its expected result. First step given: "Policy: accounts of leavers are disabled by the end of the last working day."

*Now alone.* An energy supplier (critical infrastructure) must name a single point of contact, report incidents to a national agency, and keep its remote-maintenance access under review. For each of the three obligations write one test of the control and its expected result.

### STE-5.3.1 Analyze an attack scenario and identify possible sources and motivation of the attack (K4) {#STE-5.3.1}
Syllabus objective [KB#1223].

Attacks differ in technique, attacker and motivation, but nearly all follow four steps: **information gathering**, **exploitation (gaining access)**, **persisting (maintaining access)** and **clearing tracks**. NIST describes incident handling in four steps: **preparation**, **detection and analysis**, **containment, eradication and recovery**, and **post-incident activity**. Attackers are classified by skill and resources: **script kiddies** (little skill, existing tools, few resources), **scammers** (simple techniques such as phishing against many people), **private hackers** (solid skill, interested or curious), **professional hackers** (very high skill, sophisticated attacks for a living) and **governments** (whole teams for spying, hacking or sabotage, with far more resources). Motivation can be personal, political or professional. The analysis task has four moves: find the step of the attack the scenario shows, infer the likely attacker type and motivation from effort, skill and target, find the incident-handling step that applied, and name the security test that would have found or limited the weakness. Ransomware aims at as many systems as possible, whereas malware built for one class of target points to a better-resourced attacker.

*Worked example.* Illustrative scenario. A regional hospital finds that three weeks ago an unknown user logged into a nurse's mailbox from abroad. Next, a remote-access tool was installed on a ward PC that runs at start-up, and the system log of that PC was cleared two days ago. Yesterday the scheduling database was encrypted and a payment demand appeared.
- Steps shown: gathering (mailbox read, three weeks), exploitation (stolen credentials), persisting (remote tool at start-up), clearing tracks (cleared log); then the final action.
- Attacker: a professional group working for money (patient, multi-step, mass-style ransomware at the end); motivation: professional.
- Incident handling: detection came late; containment is the current step; preparation was weak (no alert on foreign logins).
- Tests that would have limited it: multifactor authentication test on mail login, test of lateral movement and microsegmentation (zero trust), test that logs are written to a separate store, backup and restore test.

*Try it.* A student defaces the website of a rival society by using a ready-made exploit from a forum and boasts about it on social media. Name the attacker type, the motivation, the attack step visible, and two tests that would have found the weakness. First step given: "Ready-made tool, little skill, boasting: script kiddie; motivation personal."

*Now alone.* A foreign state agency reads the e-mail of a ministry for a year, uses a flaw that was unknown to the vendor, and removes its traces after each session. Analyse it: attacker type, motivation, the steps shown, the incident-handling step that failed first, and two tests that would have shown part of the problem.

**Chapter 6: Adjusting Security Testing to Software Development Lifecycle Models (165 minutes) [KB#276]; exam: 4 questions, K2 = 2, K3 = 1, K4 = 1 [KB#1945]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Sequential / Agile / DevOps security testing | Late and planned per phase; per sprint with security stories and a growing, unstable test basis; automated in the pipeline with immediate feedback. |
| Shift left / shift right | Earlier reviews and static checks; checks after release in operation. |
| Security regression test / confirmation test | Regression checks that no new vulnerabilities appeared and that defences still work after a change; confirmation checks that a fixed vulnerability is really gone. |
| DevOps / DevSecOps | Delivery of small changes quickly with operations; the same with security testing jobs built into the pipeline and security as a team responsibility. |
| Vulnerability / its technical impact | A weakness that can be exploited; what exploiting it would let an attacker do to the system (not yet the business impact). |

### STE-6.1.1 Summarize why security testing activities should cover the software development lifecycle (K2) {#STE-6.1.1}
Syllabus objective [KB#1224].

The usual lifecycle phases are planning, analysis, design, development, test, implementation, maintenance and termination; how they are arranged depends on whether the model is sequential or agile. Information security and security verification should be an integrated part of all lifecycle processes; only then is the approach holistic, and only then can required activities be performed in time. Security is a design problem as well as a testing problem: NIST describes comprehensive security as a combination of hardware, software, communications, physical, personnel and procedural safeguards. Therefore every phase needs its security test: reviews of requirements and design early, dynamic tests later, and regression tests after every change, because late discovery makes remediation slow and costly.

### STE-6.1.2 Analyze how security testing activities are impacted by different software development lifecycle models (K4) {#STE-6.1.2}
Syllabus objective [KB#1225].

Compare models along the syllabus attributes: development duration, deployment size, allowed testing time, team independence, team cross-functionality, automation level, management principles and test environment. **Sequential** (waterfall, V-model): there is time to plan and prepare security testing; requirements and risks are defined early, but new threats may not be reflected in updated requirements, security testing is often late, and remediation at the end is hard because deadlines were fixed at the start. **Agile**: every iteration contains analysis, design, coding and testing including security; security requirements belong in the product backlog; functionality that grows or is deleted makes the test basis unstable; options are to test some security in each sprint, to run a complete security test in a dedicated sprint or, worst, in one late sprint; an enabler team or an outside tester often supplies the skill; regression testing is needed every sprint. The four Agile principles applied to security: developers and testers over security specialists, securing as you work over securing afterwards, implementing features securely over adding security features, and mitigating risks over fixing defects. **DevOps** and DevSecOps: iterations as short as an hour, results almost at once, pipeline jobs for SAST and DAST, trunk-based or feature-based branching, the question whether to run security tests per pipeline or at night; security is a team responsibility. Challenges: security seen as a specialist task, over-prioritising security at the cost of performance or usability, and loss of team autonomy. Practices from the DevOps literature apply: keep a flow of small tasks, give instant feedback, build a security culture.

*Worked example.* Illustrative. Compare two teams. Team A: waterfall, release once a year, a test phase of six weeks, no automation. Team B: DevOps, release several times a day, a pipeline with SAST and DAST, no dedicated security specialist.
- Duration and deployment size: A has a large batch, so a large attack surface per release; B has tiny changes, so each security test can be specific.
- Testing time: A has a block of time but non-functional tests are usually unplanned; B has no extra time, so tests must be fast and automated.
- Impact on activities: A plans reviews of requirements and a penetration test before go-live and plans a late remediation buffer; B puts SAST, SCA and a quick DAST in the pipeline and schedules heavier scans overnight.
- Risks: A finds problems late; B may over-rely on tools and neglect authorisation logic.
- Recommendation: A adds earlier reviews of requirements; B adds a short manual authorisation review per sprint.

*Try it.* Team C is Agile with a two-week sprint, a product backlog, no security specialist and a manager who wants all security tests in the last sprint before release. Analyse the impact on security testing and propose a plan. First step given: "Late tests resemble the sequential model: findings arrive when the test basis is unstable and changes are expensive."

*Now alone.* A company moves a legacy payroll system from a yearly release (V-model) to monthly releases with Scrum. List what changes in four attributes (duration, deployment size, allowed testing time, automation level) and what the security tester must change as a result.

### STE-6.2.1 Define and perform security regression tests and confirmation tests based on a change to a system (K3) {#STE-6.2.1}
Syllabus objective [KB#1226].

Security testing continues after release. Changes come from security updates, middleware, firmware, hardware, the technical environment, external systems and integrations, and from planned and unplanned changes to the system itself. Every change needs at least periodic **security regression testing**, and a large change may need a new security test. The aims are to ensure that no new vulnerabilities were introduced and that existing defences are still effective, including after enhancements to usability or performance. **Confirmation testing** repeats the failed test to show that a specific fixed vulnerability is closed. Maintenance also means keeping firewalls and other security technology current, and continuous monitoring can reveal suspicious activity that needs action at once. To define the tests for a change, list what the change touches (code, configuration, interfaces, data, access rights), choose the confirmation tests from earlier findings, and choose the regression tests from the security controls near the change; run the full regression set when the fix is a code change.

*Worked example.* Illustrative change: a web shop upgrades its session library (to fix an old session-fixation vulnerability) and adds an endpoint for gift cards.
- Confirmation test: repeat the earlier session-fixation attack (set a session id before login and reuse it after); expected: a new id is issued at login and the old one is rejected.
- Regression tests on the neighbours of the change: login with wrong password, logout invalidates the session, idle timeout, cookie flags, role-based access to order history.
- New endpoint: authorisation test that user A cannot read user B's gift card, rate limit on code guessing.
- Scope decision: the library is used by every page, so run the full security regression suite, not only the cookie checks.

*Try it.* A firewall rule set is changed to open a port for a new partner, and a patch fixes an SQL injection in the search page. Define the confirmation tests and the regression tests. First step given: "Confirmation: replay the exact SQL injection payload from the finding and expect an error or an empty result, never data."

*Now alone.* The operations team updates the operating system of the web server and replaces the TLS certificate. Define six security tests (confirmation and regression), say which earlier findings they come from, and say what you would run first.

### STE-6.2.2 Analyze security test results to determine the nature of a vulnerability and its potential technical impact (K2) {#STE-6.2.2}
Syllabus objective [KB#1227].

A failed security test is a potential vulnerability. Read the evidence to answer: what weakness is it (classify it, for example by a weakness type), which of confidentiality, integrity and availability does it violate, how far can an attacker get with it (one record, one account, the whole database, the host), and what does it need (a login, a certain role, network access). This gives the technical impact. The business impact is a separate judgement made with stakeholders in the next chapter. A good report holds the environment, preconditions, data, procedure, expected and actual result, which lets another tester repeat the test.

**Chapter 7: Security Testing as Part of an Information Security Management System (105 minutes) [KB#276]; exam: 4 questions, K2 = 3, K3 = 1, K4 = 0 [KB#1946]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Acceptance criteria / test objectives | Criteria say in advance what result lets the system be accepted, partly accepted or rejected; objectives say what the test aims to find out. |
| Goal / starting point (PDCA) | After Plan and Do, the Check step shows whether the goal was reached; its result is the starting point of the Act step and the next cycle. |
| Additional test objects / approaches / coverage | A new system or component brought into scope; a different kind of test such as a static test next to a dynamic one; more test cases, more cycles or more automation on the same object. |
| ISMS / security test report | The ISMS is the management system of policies, procedures and controls; the test report is evidence for it and does not improve security by itself. |
| Metric / key performance indicator | A measured value; a metric chosen to steer improvement in the PDCA loop. |

### STE-7.1.1 Understand acceptance criteria of security testing and how they influence selecting security testing approaches and test techniques (K2) {#STE-7.1.1}
Syllabus objective [KB#1228].

Security testing can be a one-off activity before go-live or a continuous, systematic part of development; both give results, but their value as evidence differs. Security requirements are rarely clear, complete or consistent, and testing against poor requirements yields results of unknown worth. Two further traps are questionable techniques (no technique is best on its own; without a test objective any technique seems to fit) and questionable coverage (most techniques define no coverage target). To avoid them, define **acceptance criteria** before any security testing: they state what must be fulfilled before test results are used to find deviations or action items, and what counts as accepted. The test report should reflect the criteria and give the basis for the acceptance decision. To select the approach: read the criteria carefully, list the techniques of chapter two that could support the decision (a technique may cover zero or many criteria), and build a suite for these criteria using two guiding questions: is the technique possible for this system (are tools available?) and does it give the best results for the cost, time and quality available.

### STE-7.2.1 Understand the role of security testing for an effective information security management system (K2) {#STE-7.2.1}
Syllabus objective [KB#1229].

Testing does not improve quality or security by itself; it provides information. An **information security management system (ISMS)** takes a systematic approach to securing the confidentiality, integrity and availability of corporate information assets: policies, procedures and other controls involving people, processes and technology, based on regular risk assessments. It looks at process, technology and behaviour together. Each vulnerability found by security testing may have its root in process or behaviour and may be fixed there. Reasons to run an ISMS that testing supports are strategic management of risk, customer confidence, regulatory requirements and internal effectiveness. Testing shows the status quo of a system and so serves as evidence for a goal that was planned and as evidence of a starting point for new actions. The Plan-Do-Check-Act (PDCA) cycle models this: the Check step, supported by security tests, establishes whether the goal was reached, and the Act step uses the deviations as the basis of the next cycle. For both uses, acceptance criteria are defined in advance, and the technique, tools, suites and all results (positive and negative) are reported and stored so that tests are repeatable and objective.

### STE-7.3.1 Evaluate information security management system maturity by bringing in different test approaches, new test objects or improved coverage (K3) {#STE-7.3.1}
Syllabus objective [KB#1230].

An ISMS improves through the proactive controls it derives from its current security status, and each PDCA iteration improves the set of controls. To raise maturity, the STE brings in things not yet planned, along three dimensions. **Additional test objects**: every system that must reach a security level should be considered in its real environment (behind a firewall, connected to a central database, with an external API, controlled by a daily batch job), because any one of them may be the risky component. **Additional test approaches**: if the Check step is a dynamic black-box test, add a static test, or the reverse, to show other weaknesses. **Improved coverage** on the same object and approach: more test cases with structured fuzz-test tools or rainbow tables, more test cases per unit of time through automation, more test cycles. Evaluating maturity means judging what each addition would reveal, at what cost, and whether the new findings feed a control.

*Worked example.* Illustrative. Current practice: once a year an outside firm runs a black-box dynamic test of the customer portal, 40 test cases, no tests for the admin tool or the batch interface.
- New test object: the admin tool and the nightly batch interface (the portal is only one of three entry points); effect: most likely to reveal missing access controls.
- New approach: a static review of the portal's configuration and a SAST run; effect: finds hard-coded secrets that a black-box test cannot see.
- Improved coverage: add fuzz tests for the five input fields of the login and registration, and automate the 40 cases so they run each release; effect: more cycles, earlier findings.
- Evaluation: objects first (largest new attack surface), approaches second, coverage third; each result goes to a PDCA Act step as a new control or a changed policy.

*Try it.* A company's Check step is a quarterly vulnerability scan of its public web server (dynamic, black-box). Propose one addition in each of the three dimensions and rank them by expected maturity gain. First step given: "New object: the mail gateway and the VPN, which the scan never touches."

*Now alone.* An ISMS covers only the office network. The STE has budget for one improvement. Compare an additional test object (the cloud storage used by sales), an additional approach (a security audit of the backup process) and improved coverage (automate the existing tests), and decide with reasons.

### STE-7.3.2 Understand measurability within an information security management system (K2) {#STE-7.3.2}
Syllabus objective [KB#1231].

The STE can improve ISMS maturity with a metrics-based feedback loop: metrics, usually key performance indicators, support continuous improvement in the PDCA cycle by checking the effectiveness of the preceding Plan and Do actions. The more objective the metric, the better. Even where a policy touches the processes only indirectly, the effect can be measured: the syllabus gives training in secure coding conventions (an examination at the end of each session) and a simulated phishing campaign that counts the unwanted clicks, where a higher click rate means users fail to notice the attempt. Feedback loops built on hard facts from security testing improve things faster and more reliably than loops built on subjective feelings.

**Chapter 8: Reporting Security Test Results (135 minutes) [KB#276]; exam: 3 questions, K2 = 1, K3 = 2, K4 = 0 [KB#1947]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Vulnerability demarcation / adjusting likelihood / adjusting impact | Find the extent of the flaw with similar tests; compare test and production conditions; ask the business (impact) and operations (production parameters). |
| Hide / avoid a vulnerability | Hide changes the exposure and leaves the defect (blocking traffic, virtual patch, switching a feature off, reducing scope); avoid removes it by patching. |
| Ethical (white-hat) / grey-hat disclosure | Inform the developer first so the flaw can be mitigated; a grey-hat hacker may publish to apply pressure. |
| Passed test / secure system | A passed suite shows only that this attack vector was not exploitable with these tests. |
| Confirmation / regression test after a mitigation | The first re-runs the failed test; the second runs the whole regression suite for side effects. |

### STE-8.1.1 Understand the criticality of security test results and how this affects their handling and communication (K2) {#STE-8.1.1}
Syllabus objective [KB#1232].

Every security test ends in a report; without it there is no evidence to decide on. A failed security test means a violation of at least one aspect of the CIA triad. A failed-test report records the test environment (addresses, whitelisting, accounts), preconditions, test data, procedure, and expected and actual results, in enough detail to repeat the test; tools and screenshots may be named as evidence. Security reports are confidential: if leaked, they could damage the organisation's reputation and be used to attack the very systems they describe. The more failed tests a report holds, the more critical and sensitive it is, so produce versions by need to know. **Responsible disclosure** is the habit of ethical (white-hat) hackers: inform only the developer first so the risk can be mitigated before the report is public; a grey-hat hacker may publish to put pressure on the owner. Communicate with care both inside the organisation and with suppliers.

### STE-8.2.1 Evaluate test results from a given security test to identify vulnerabilities (K3) {#STE-8.2.1}
Syllabus objective [KB#1233].

A passed suite never proves absence of defects: it says that with these tests the examined attack vector was not exploitable. A failed test flags a potential vulnerability, and three steps come **before** any remediation. (1) **Vulnerability demarcation**: a failed test usually shows one vulnerability, but other tests may show the same one (an empty parameter that takes over the application may work in many parameters), so run similar tests to find the extent and the root cause. (2) **Adjust risk likelihood**: a test environment is never identical to production, and production controls may hide or block the flaw; the vulnerability still exists but may not be directly exploitable. (3) **Adjust risk impact**: the STE's view is technical, so the business impact needs the business stakeholders, who have the final say on impact, while the operations team has the final say on production parameters. Beware that stakeholders may try to steer the adjustment. If the remaining risk is too high, a mitigation plan is made and **management** decides the urgency: stop operation or go-live now; continue running with intensive monitoring; or add the mitigation to the normal release plan. Each mitigation needs confirmation and regression tests.

*Worked example.* Illustrative. A DAST scan on staging reports SQL injection in the `/search` endpoint.
- Demarcation: the same payload works in the `/search/export` parameter too: two entry points, one root cause (string concatenation in the query builder).
- Likelihood: production sits behind a web application firewall that blocks obvious payloads, but a double-encoded variant gets through in staging with the firewall in monitor mode; adjusted likelihood: still high.
- Impact: the search database holds only public catalogue data, so the business owner rates impact low; but the same database user can read other schemas, so the technical impact is high; the STE flags this and the owner raises the rating to medium.
- Decision by management: add a firewall virtual patch this week (hide), schedule the code fix with parameterised queries for the next release (avoid), require confirmation tests and the full regression suite before deployment.

*Try it.* A penetration test fails at the login page: a very long username crashes the service (denial of service) on staging. Evaluate: demarcate, adjust likelihood and impact, and propose the urgency level. First step given: "Demarcation: try the long input on every other text field and on the API login."

*Now alone.* A scan reports a directory listing on the `/backup` path of the test server. Production has the same path behind an access list, and the folder holds old configuration files with database passwords. Evaluate the result: demarcation, adjusted likelihood, adjusted impact, the owner of each decision, and the urgency level with the reason.

### STE-8.3.1 Evaluate different techniques for closing identified vulnerabilities (K3) {#STE-8.3.1}
Syllabus objective [KB#1234].

Two high-level ways to close a vulnerability: **hide** it by reducing the expected risk, or **avoid** it by patching the affected system; they can be combined, with hiding as the short-term fix and the proper patch later. The idea of hiding is like distinguishing a defect that causes a failure from one that does not: the system is changed so that the defect no longer shows to an attacker. Forms of hiding: traffic blocking (a firewall blocks the traffic pattern needed for the exploit), virtual patching (a policy layer that converts or filters traffic so the flaw cannot be exploited), switching off or reconfiguring a feature with a limited scope, and reducing the scope (for example IP filters so that only known machines reach the vulnerable one). Avoiding is slow and expensive and has steps: locate the vulnerability, understand it, identify the mitigation action, execute it, run a confirmation test, run the complete regression test, deploy, and watch closely for a period after deployment. The STE must apply every hiding approach again when confirmation testing, to prove the flaw is no longer exploitable. To evaluate, weigh urgency, time to patch, side effects, cost and whether the hiding can be verified.

*Worked example.* Illustrative. Three vulnerabilities and the technique chosen.
- V1: SQL injection in a search page; the code fix takes two weeks, the shop is live. Choice: hide first (firewall virtual patch the same day), avoid later (parameterised queries); confirmation test of the virtual patch with the exploit payload, full regression after the fix.
- V2: an old admin interface exposed to the internet that nobody uses. Choice: hide by switching the feature off now; avoid by removing the code in the next release.
- V3: outdated encryption library in an internal batch job that only talks to one trusted server. Choice: hide by reducing scope (IP filter); avoid when the vendor delivers the patch; monitoring in the meantime.
- Shared rule: every choice has a confirmation test and a place in the regression suite.

*Try it.* A mobile API returns full customer records to any logged-in user (an authorisation flaw), the app store review for a new version takes five days, and the business refuses to take the API offline. Choose hide, avoid or both, and list the steps. First step given: "Hide first: a gateway rule that filters the record id against the token owner; then locate the missing check in the code."

*Now alone.* A legacy intranet application has a cross-site scripting flaw. The supplier has gone out of business, the source code is not available, and the application is used by 30 staff for payroll queries. Evaluate which closing techniques are possible, which are not, and what you would recommend.

**Chapter 9: Security Testing Tools (90 minutes) [KB#276]; exam: 3 questions, K2 = 2, K3 = 1, K4 = 0 [KB#1948]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| SAST / DAST | SAST reads code and configuration without running the application; DAST attacks the running application from outside. |
| IAST / DAST | IAST puts an agent inside the running application and combines static and dynamic ideas; DAST works only from outside. |
| SAST / SCA | SAST analyses the organisation's own code; SCA analyses the open-source components and dependencies, usually against a vulnerability database. |
| White-box / black-box / grey-box tool | Needs code-level access; needs a running production-like system; needs some information and a running system. |
| Open-source / closed-source tool | Customisable, transparent and community-driven, with uncertain support; supported by a vendor under licence fees, with vendor dependence and unknown backdoors. |

### STE-9.1.1 Analyze different use cases and apply categorizations for security testing tools (K3) {#STE-9.1.1}
Syllabus objective [KB#1235].

The syllabus presents three principal categorisations. **White-box versus black-box versus grey-box** tools: white-box tools need code-level access and tell you about code, configuration and libraries; black-box tools need a running, production-like system and treat it as a black box; grey-box tools mix the two. **Static versus dynamic**: static tools (SAST for the own code, SCA for open-source components and their known vulnerabilities) do not need a running system and can run on incomplete code; dynamic tools (DAST, IAST) interact with the running system. **Open-source versus closed-source**: open source can be customised and is inspected by a community, but may lack professional support, bring licence issues and need development skills; closed source gives support contracts but costs fees, can hide backdoors or unknown flaws and creates vendor dependence. To categorise a tool for a use case, state what the tool needs (code, a running system, an agent), what it finds, and what it misses. Selection advice: focus on what needs to be verified, avoid dependence on one supplier for the same result, scan the market regularly and build your own library of tools for your domain.

*Worked example.* Illustrative. Case to category to tool type:
- A pull request to the payment service must be checked in 3 minutes for insecure code: static, white-box; SAST in the pipeline.
- The monthly dependency inventory must be checked for known vulnerabilities: static; SCA against a vulnerability database.
- The finished build runs on a staging server and needs an automated attack on its web interface: dynamic, black-box; DAST.
- A tester explores a staging app with an agent that reports which source lines the attack reaches: dynamic and static ideas combined; IAST.
- Caution: DAST does not reliably cover all of the OWASP Top Ten; a clean DAST report is not proof.

*Try it.* A bank wants to check a closed-source library that the team uses but cannot read, and also wants to find insecure code in its own services. Choose the category for each. First step given: "No source for the library, so SAST cannot read it; SCA can look for its known vulnerabilities."

*Now alone.* Four needs: (a) catch hard-coded passwords before merge; (b) simulate attacks against a deployed test site; (c) see which vulnerable open-source packages ship in the container image; (d) test a mobile backend you may only reach over the internet. Give the category and tool type of each, and one limitation of each.

### STE-9.2.1 Understand the usage and concepts of dynamic security testing tools (K2) {#STE-9.2.1}
Syllabus objective [KB#1236].

Dynamic tools exercise the running system and are tied to black-box and grey-box testing. **DAST** is used in a DevSecOps pipeline: a configurable black-box scan simulates real-time attacks against the running application, typically for the OWASP Top Ten classes such as injections (SQL, cross-site scripting, command injection), broken access control, cross-site request forgery, race conditions, business-logic errors and known vulnerable components. DAST tests are slower and heavier than static checks because they run against a live system, and automated DAST only scans predefined attack vectors, so other tests and checks stay mandatory. **IAST** installs an agent in the environment where the application runs; the agent monitors the application and finds vulnerabilities while the tester or a dynamic tool interacts with it. Because continuous delivery needs security checked on every increment, dynamic tools are scheduled in the pipeline and their results need triage for false positives and negatives.

### STE-9.2.2 Understand the usage and concepts of static security testing tools (K2) {#STE-9.2.2}
Syllabus objective [KB#1237].

Static tools do not run the application. They are effective when knowledge of the system exists, can be used while the application is incomplete, are strongly related to white-box testing, and are well suited to find unsecured code or misconfiguration early. They need read access to the complete source code and configuration, compare it with predefined sets of best practices and known vulnerabilities, and are cost-effective through automation. Their weakness is that they are not context-aware, so they often report false positives, and SAST rarely covers the infrastructure. **SAST** runs automatically in a pipeline whenever code changes; it works for all open-source systems because the code is available, but not for closed-source software. **SCA** analyses the dependencies and open-source components of an application against known vulnerabilities. Permission to analyse the target is a prerequisite for any tool.

## 5. How it is done in practice — step by step
A first-week procedure for a new system that must be security tested, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer with yes or no. Section 6 runs one story through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Get permission and fix the scope | the request, the system list, the contract | a written authorisation with scope, environments and the rule for destructive tests | the authorisation is signed and names what may not be touched |
| 2. Classify the assets and read the risk assessment | the asset list, the existing risk assessment | each asset rated high, medium or low for confidentiality, integrity and availability, and a ranked risk list | every asset has three ratings and the list is sorted by risk |
| 3. Collect the test sources | requirements, threat model, regulations, earlier incidents, the OWASP Test Guide | a source list per risk and a list of the references that apply (standards, CWE and CAPEC entries) | each risk names at least one source and the oracle for its expected result |
| 4. Write acceptance criteria and prepare the environment | the risk list, the sources, the architecture | acceptance criteria (accepted, partly accepted, rejected) and an isolated, representative, productive, recoverable test environment | the criteria are agreed in writing and a restore of the environment has been tried once |
| 5. Design the tests | the risk list, the sources, the approach | static reviews first, then dynamic tests (authentication, authorization, input handling, session management, encryption, hardening), each marked destructive or not, black-, grey- or white-box | every risk has a test, every test traces to a requirement or a risk and has an expected result |
| 6. Automate what repeats | the pipeline, the tool categories | SAST and SCA on each change, DAST on each build in the test environment, heavier scans at night | the jobs run on a clean checkout and their false-positive rate is known |
| 7. Execute and record | the tests and the environment | a log of environment, data, steps, expected and actual results, screenshots as evidence | another tester could repeat each failed test from the log alone |
| 8. Triage the failed tests | the failed tests | per finding: demarcation, adjusted likelihood and impact (business and operations asked), weakness class and score, and a proposed urgency for management | each finding has the three steps written down and an owner |
| 9. Report, close and feed the ISMS | the triaged findings | need-to-know versions of the report, the hide or avoid decision, confirmation and regression tests, and metrics for the ISMS | every closed finding has a confirmation test and the report versions are stored with access limits |

Tools that fit: a tracker for findings, a SAST and SCA scanner in the pipeline, a DAST scanner against the test environment, and a test management tool for traceability. Never run a tool against a system you do not have written permission to test.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** "Nile Pay" (fictional) is a payments start-up that moves its card-token service to microservices in a cloud environment. It must show an investor security review in two months. The team of eight has one tester.

**Problem.** Outside penetration tests were done once a year; the last report listed many findings, some critical, and nobody retested. Developers saw security tests as someone else's job.

*Worked example.* The case run through the nine steps of section 5 (all data illustrative):
1. **Permission and scope.** The CTO signs a scope of the staging environment and the token service; production is out of scope; destructive tests only in a cloned database. Done when: the signed page lists the exclusions.
2. **Assets and risks.** Card tokens and customer identities: confidentiality high; the status page: availability high; the marketing site: low. Ranked risks: token disclosure first, payment manipulation second, status-page outage third. Done when: every asset has three ratings.
3. **Sources.** A STRIDE threat model of the payment API gives 24 test ideas; the OWASP Test Guide chapters on authorisation and session management; the card-industry standard as a voluntary benchmark. Done when: each risk names its source and oracle.
4. **Criteria and environment.** Accept the token service if no high or critical finding stays open and every authorisation test passes; a cloned staging stack with the same gateway rules is isolated from the real payment provider. Done when: the stack is restored from backup in 20 minutes.
5. **Design.** Zero trust tests: service-to-service calls without a token, microsegment crossing, role changes. Authorisation tests for horizontal and vertical escalation on every object type. Static review of the configuration. Done when: all 24 ideas are mapped to tests.
6. **Automate.** SAST and SCA run on each commit; SCA flags an outdated library with a known CVE entry; DAST runs nightly against staging. Done when: the pipeline adds 6 minutes to each build and no job needs a manual step.
7. **Execute.** The authorisation tests show that a valid token of customer A returns the payment history of customer B on one endpoint. A reconciliation test finds 11 orphan service accounts. Done when: both are logged with request, response and time.
8. **Triage.** Demarcation: the same flaw exists in two more endpoints (one root cause: the ownership check is missing in a shared controller). Likelihood: high, since the gateway does not filter by owner. Impact: the business owner rates it critical (payment data). Management chooses: a gateway rule today (hide), a code fix next sprint (avoid). Done when: each finding has owner and urgency.
9. **Report and feed the ISMS.** A report for management without exploit details and a full version for developers with access restricted; confirmation tests for the gateway rule and the fix; the full regression suite before deployment; metrics: open critical findings, orphan accounts, time to fix. Done when: the critical findings show confirmation tests that passed.

**Outcome.** The yearly outside test became a confirmation of work the team already did: the serious flaw was found in the third week instead of the next audit, orphan accounts fell to none, and the investor review raised only low-risk items.

**Lesson.** The strategy was not "buy a scanner"; it was to classify the assets, test authorisation on every object, put the repeatable checks in the pipeline, and treat every finding as a demarcate, adjust, decide, confirm cycle.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Testing without permission or scope | Eagerness to show results | Written authorisation, agreed environments, a rule for destructive tests | Nobody can say who approved the scan |
| Treating a clean scan as "secure" | Tools give comfort | State that passed tests show only what was tested; combine techniques | A report says "no vulnerabilities" with no coverage statement |
| Relying on DAST alone | It is easy to run | Add static review, SAST, SCA and manual authorisation tests | Authorization defects are found only by customers |
| Ignoring authorization | Attention goes to the login | Test horizontal and vertical escalation on every object type | Record ids in URLs are sequential and unchecked |
| Sharing reports too widely | Wanting visibility | Need-to-know versions and restricted storage | Vulnerability details sit in a public ticket |
| Skipping confirmation and regression tests | Time pressure | Make both part of the mitigation task | A fix is deployed without a retest |
| Using scores without context | A number looks objective | Adjust likelihood and impact with business and operations | Everything is "critical" or nothing is |
| Testing only in development | Easy access | Also test pre-production with production-like controls | The firewall or hardening differs in production |
| Leaving orphan accounts and stale rights | Joiners, movers and leavers are managed by hand | Reconciliation and recertification tests | Former employees can still log in |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** the CIA triad, authentication versus authorization, the STRIDE categories and the difference between CWSS and CVSS. Then read the current OWASP Top Ten on owasp.org; the syllabus names it, but the list changes over time.

**Practise this week:** in a deliberately vulnerable practice application that you run yourself, do an authorization test of the horizontal and the vertical kind, and write a one-page report that another person can repeat. Set up a free SAST or SCA scanner on a small repository and read three findings.

**A mistake juniors make:** running a scanner and forwarding its report. Triage first: is it real, how far does it reach, and what does it mean for the business?

**How to show this at work:** add a security acceptance criterion to two user stories and a negative authorization test to the regression suite. Managers remember the written criterion; developers respect a finding with a repeatable procedure.

## 9. Exam preparation
Format: 40 questions, 43 points, pass mark 28 points, 75 minutes [KB#265] [KB#267] [KB#269] [KB#270]. That is 1.9 minutes a question on average [calc]. Candidates not examined in their native language get 25% extra time [KB#272]. The chapter questions and points are in the Syllabus map [KB#1940] [KB#1941] [KB#1942] [KB#1943] [KB#1944] [KB#1945] [KB#1946] [KB#1947] [KB#1948].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes of [KB#276] on a budget of 30 hours of new material: hours = 30 x chapter minutes / 1290, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Security Paradigms | 3 [calc] | CIA, sensitivity levels, audit versus testing, zero trust test cases |
| 2 Security Test Techniques | 3 [calc] | box types, static versus dynamic, risks to tests, AAA, escalation |
| 3 Security Test Process | 3 [calc] | activities and who does them, the four environment traits, levels |
| 4 Standards and Best Practices | 5 [calc] | CWSS versus CVSS, CWE, CVE, CAPEC, OWASP, mandatory versus voluntary |
| 5 Organizational Context | 5 [calc] | structures, regulation chain, attack steps and attacker types |
| 6 Lifecycle Models | 4 [calc] | sequential versus Agile versus DevOps, regression versus confirmation |
| 7 ISMS | 2 [calc] | acceptance criteria, PDCA, three maturity dimensions |
| 8 Reporting | 3 [calc] | the three steps before remediation, hide versus avoid, disclosure |
| 9 Tools | 2 [calc] | SAST, SCA, DAST, IAST, open versus closed source |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the study hours add up to 41 [calc] including recall and mocks. Recall cells of 15 minutes are taken from the week's hours: redo the closed-book Recall prompts of a chapter one, three, seven and fourteen days after you first studied it [calc]. The practice bank (practice/ct-ste.md) is one full mock of 40 questions with the official chapter and K split; sit it once in week seven and once again in week eight with the questions you got wrong re-read first.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 6 [calc] | chapters 1 and 2 | the chapter 1 prompts on the days named above | none |
| 2 | 8 [calc] | chapters 3 and 4 | chapters 1 and 2 | the Try it blocks of chapters 3 and 4 |
| 3 | 6 [calc] | chapter 5 | chapters 3 and 4, mixed | the Try it blocks of chapter 5 |
| 4 | 6 [calc] | chapters 6 and 7 | chapters 1 to 5, mixed | the Try it blocks of chapters 6 and 7 |
| 5 | 5 [calc] | chapters 8 and 9 | chapters 4 to 7, mixed | the Try it blocks of chapters 8 and 9 |
| 6 | 4 [calc] | none | the prompts of your weakest three chapters | all the Now alone blocks, then the error log |
| 7 | 3 [calc] | none | the objectives in your error log | the mock, then review every error |
| 8 | 3 [calc] | none | all chapters, mixed | the mock again, then the official sample exam |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-ste-__ | STE-_.__ | | |

**Ready when:** the mock scores at least 32 of 40 [calc] (80%, because this bank is easier than the real exam, so we ask for more than the pass mark of 28), and no objective has two open rows in the error log. Then sit the official sample exam under exam conditions. A score on this bank is not a score on the exam: the issuer's own sample exam is the readiness test.

**Traps in the wording.** "Which is NOT...", "BEST describes", "MOST likely". K3 and K4 items give a scenario and ask you to apply or analyse: answer from your own analysis (attacker type, step, technique, urgency) before you look at the options. Pairs that the exam swaps on purpose are in the often-confused tables: CWSS (proactive, before release) and CVSS (existing deployed vulnerability); reconciliation (compare with a trusted source) and recertification (review whether access is still justified); static (does not run the system, audits included), DAST (needs a running system) and IAST (agent inside it); hide and avoid; the adjust-likelihood and adjust-impact steps come before the urgency decision, and business stakeholders decide impact while operations decide production parameters. A passed security test never proves the absence of vulnerabilities.

Practice: the original bank in practice/ct-ste.md holds one mock of 40 items [calc] (the sum of the chapter questions), one objective per item, with the same chapter and K split as the exam table [KB#1940] [KB#1941] [KB#1942] [KB#1943] [KB#1944] [KB#1945] [KB#1946] [KB#1947] [KB#1948]; its key and the reason for every wrong option are apart in practice/ct-ste.key.md. The official sample exam is published by ISTQB (link only, we do not copy it): https://istqb.org/?sdm_process_download=1&download_id=5109 [KB#286].

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A tester has the source code, the firewall rules and the password policy of a system. Which kind of security testing is this? a) Black-box   b) Grey-box   c) White-box   d) Penetration testing only

*Try it.* Taster 2. Which scoring system rates a weakness found in code before release, from base finding, attack surface and environmental metrics? a) CVSS   b) CWSS   c) CVE   d) CAPEC

*Try it.* Taster 3. A comparison shows 19 differences between the HR records and the application accounts, among them 14 enabled accounts of former staff. Which process found them and what is the risk? a) Recertification; stale approvals   b) Reconciliation; orphan accounts   c) Fuzz testing; crashes   d) Hardening review; open ports

*Try it.* Taster 4. A security test fails. What should the STE do before management decides on the mitigation? a) Deploy a patch at once   b) Demarcate the vulnerability and adjust likelihood and impact   c) Publish the report to all staff   d) Mark the test as passed in production

*Try it.* Taster 5. Alice can read Bob's order by changing the order id in the request. Which vulnerability is this? a) Vertical privilege escalation   b) Horizontal privilege escalation   c) A buffer overflow   d) A brute-force weakness

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: c. Full knowledge of code and configuration is white-box; a penetration test is a technique, not a knowledge level.
- 2: b. CWSS scores weaknesses proactively before release; CVSS scores vulnerabilities that already exist in deployed software.
- 3: b. Comparing accounts with a trusted source is reconciliation, and enabled accounts of leavers are orphan accounts. Recertification would review whether rights are still justified.
- 4: b. Demarcation, then likelihood and impact adjustment, come before any remediation decision.
- 5: b. Same level, another user's data: horizontal. Vertical would reach a higher role's functions.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- STE-1.3.2: Try it: attacker host in S2 opens a connection to the database port of S1; expected refused and logged; MFA: reset the password, log in with the new password only; expected refused until the second factor is given. Now alone: network, a printer-network host tries the patient database port, refused; data, capture app-to-database traffic, encrypted; identity, a receptionist requests a doctor's note, 403; devices, a home laptop without the security agent tries to connect, blocked by the device check; blast radius, disable one doctor's account and replay its token across segments, no access.
- STE-2.2.1: Try it: R5 is functional (a control that should exist); log in as an agent, open a Paid order on a test copy, send the price change request; expected refused; non-destructive. Now alone: R6 functional, change the limit parameter in the request, expect rejection; R7 structural, read the card column with the administrator role, expect masked or encrypted data; R8 functional (certificate check), present an expired certificate through a proxy, expect the connection to be refused; none destructive.
- STE-3.2.3: Try it: five failed web logins lock U; a correct password on the mobile app is refused; the API login is refused; after 15 minutes all three channels accept the login; the lock and the unlock are in the log. Now alone: manager M requests the report; the e-mail link works for M; manager N opens the same link, refused; the file exists in the store; after the 24 hours (clock advanced in the test stack) the file is deleted and the link says not found; the audit log shows request, download, refused attempt and deletion.
- STE-4.1.1: Try it: (a) standard, mandatory; (b) best practice, voluntary; (c) manufacturer-specific recommendation, voluntary. Now alone: candidates: an ISO secure-development standard (standard, recognised body), a community secure-coding checklist (best practice), the hosting vendor's guide (manufacturer-specific); test against the ISO standard because the contract says "recognised", and use the checklist as a source of test ideas.
- STE-4.2.1: Try it: a known vulnerability in deployed software; CVSS; look up the weakness type in CWE first, then the published entry in CVE. Now alone: (a) weakness, CWSS; (b) known vulnerability, CVSS, identified by its CVE number; (c) CAPEC; (d) the OWASP Test Guide.
- STE-4.3.2: Try it: advantages, reuse of expert knowledge and a benchmark; disadvantages, best practices may come and go and may not fit the context; decision, use it as a source of ideas and not as the only baseline until it has a track record. Now alone: the regulation is mandatory, so it gives legal clarity but needs customisation to the bank; the voluntary standard gives marketing value and a completeness benchmark but becomes a commodity; operational blindness: new threats ignored because the standard has not changed; recommendation: comply with the regulation as the baseline and add the voluntary standard only where it adds testable controls.
- STE-5.1.1: Try it: decisions where the two managers disagree: which security fix goes first in the release, and who owns an incident that touches a country and a product; the outsourced call centre is tested by phone-based social engineering and its access to customer data; the central policy is compared with local practice. Now alone: people, social engineering of developers; process, incident reporting between departments; policy awareness, a quiz or phone test of staff who never read the policy; partner, the data centre's physical and network access and the supply chain.
- STE-5.2.1: Try it: control, the human-resources leaver event disables the account and revokes sessions; test, mark a test user as leaver at 17:00, check at the end of the day and next morning; expected disabled and token rejected. Now alone: point of contact, call the named person at night, expect an answer and a written procedure; reporting, simulate an incident and check the report reaches the agency within the required time; remote maintenance, list vendor accounts, check the date of the last review and try an expired account, expect refusal.
- STE-5.3.1: Try it: script kiddie; personal motivation; exploitation is the visible step; tests: a scan with a software composition tool for known vulnerabilities and a patch management check. Now alone: government; political motivation (spying); steps: exploitation of an unknown flaw, persisting for a year, clearing tracks; detection and analysis failed first; tests: log integrity and separate log storage, monitoring and intrusion detection, multifactor authentication on mail, fuzzing of the mail gateway.
- STE-6.1.2: Try it: late tests mean costly rework and an unstable test basis; plan: security stories in the backlog, SAST in the pipeline, security tests in most sprints, a dedicated sprint now and then, regression every sprint, an enabler team for the skill. Now alone: duration shorter; deployment size smaller; allowed testing time per release shorter; automation level higher; the tester must automate regression and put checks in the pipeline.
- STE-6.2.1: Try it: confirmation, replay the exact injection payload and expect an error or an empty result; confirm the firewall change by connecting to the new port from the partner address (open) and from another address (closed); regression, other injection points, a port scan against the baseline, login and session checks. Now alone: six tests: re-run last finding about an old TLS version; check the certificate chain and host name; port scan against the baseline; authentication and session regression; services after the update against the hardening list; logging and monitoring still work; run the confirmation tests and the port scan first.
- STE-7.3.1: Try it: object, the mail gateway and the VPN; approach, an authenticated scan or a configuration review; coverage, a monthly scan with more checks; ranking, objects first, approach second, coverage third. Now alone: the cloud storage is a new object and the largest unseen attack surface; the backup audit is a new static approach that finds process weaknesses; automation only raises coverage of the old object; decision: the cloud storage first.
- STE-8.2.1: Try it: demarcation, the same long input in every other text field and in the API login; likelihood, check whether production has a rate limit or a proxy that cuts long input; impact, ask the business what an outage of the login costs; urgency, add to the normal release if production is protected, otherwise intensive monitoring. Now alone: demarcation, check other paths for listings; likelihood, production has an access list but staff can reach it; impact, database passwords mean a high technical impact, the business owner decides business impact; operations decide production parameters; urgency, continue running with intensive monitoring, remove the files and rotate the passwords now, fix the setting in the next release.
- STE-8.3.1: Try it: both: hide first with a gateway rule that filters the record id against the token owner (no app update needed), then avoid by fixing the check in the server code with locate, understand, mitigate, confirm, regression and deploy. Now alone: avoiding is impossible without source code; possible: a virtual patch or filter in front, restricting access to the staff network, switching off the feature; recommend hide by virtual patch and scope reduction and plan a replacement.
- STE-9.1.1: Try it: the closed-source library, SCA for known vulnerabilities (no source, so no SAST) and dynamic tests for behaviour; the own services, SAST (static, white-box). Now alone: (a) SAST, static white-box, false positives; (b) DAST, dynamic black-box, only predefined attack vectors; (c) SCA, static, only known vulnerabilities; (d) DAST on the reachable interface with permission, partial coverage of the vulnerability classes.

## 10. Sources
1. ISTQB, Certified Tester Security Test Engineer (CT-STE) certification page — https://istqb.org/certifications/certified-tester-security-test-engineer/ — retrieved 2026-10-16 — supports [KB#250] [KB#265] [KB#267] [KB#269] [KB#270] [KB#272] [KB#280] [KB#284] [KB#286].
2. ISTQB, CT-STE Syllabus v1.0.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=5103 — retrieved 2026-10-16 — supports [KB#252] [KB#254] [KB#256] [KB#258] [KB#260] [KB#262] [KB#263] [KB#274] [KB#278] and the 39 objective entries [KB#1199] to [KB#1237] of section 3; the descriptive material of section 4 follows its chapters one to nine and is our explanation.
3. ISTQB, Exam Structures & Rules Tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1940] [KB#1941] [KB#1942] [KB#1943] [KB#1944] [KB#1945] [KB#1946] [KB#1947] [KB#1948], the chapter questions and points of section 3.
4. ISTQB, Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-16 — supports [KB#535].
5. ISTQB, CT-STE Sample Exam Questions v1.0.1 (link only) — https://istqb.org/?sdm_process_download=1&download_id=5109 — retrieved 2026-10-16 — listed on the official page [KB#286].

Worked examples, the case study and the study plan are original illustrative material. No tool command in this page was executed.

## Recall sheet
Closed-book prompts, ten per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Security Paradigms** [KB#276]

- a) Name the three pillars of the CIA triad.
- b) How does the security testing effort change as sensitivity goes from low to high?
- c) Is a security audit static or dynamic testing, and which is broader, the audit or security testing?
- d) Give the zero trust slogan.
- e) Name four zero trust principles.
- f) Name the areas in which zero trust is tested.
- g) Name two benefits of zero trust.
- h) Give two reasons why open-source software has more attack vectors.
- i) Name the two tasks of the STE for open-source software.
- j) Can security testing guarantee that a system is free of vulnerabilities?

**Chapter 2: Security Test Techniques** [KB#276]

- a) Which box type knows nothing of the internals, and which knows everything?
- b) Which kind of security testing needs a running system?
- c) Name three sources for security test design.
- d) What must be decided for every security test case about its effect?
- e) Define reconciliation and recertification in one line each.
- f) Name the three levels of reconciliation.
- g) What do the three letters AAA stand for?
- h) Define horizontal and vertical privilege escalation.
- i) Contrast symmetric and asymmetric encryption.
- j) Name two ways to get past signature-based intrusion detection.

**Chapter 3: The Security Test Process** [KB#276]

- a) Who defines the scope of security testing, the STA or the STE?
- b) Who designs, implements and executes the tests?
- c) Name the activities of the security test process in order.
- d) Name the four characteristics of an effective security test environment.
- e) Why must a security test environment be separate from other environments?
- f) Name two typical security defects at component level.
- g) Name two coverage measures at component level.
- h) Name two things tested at component integration level.
- i) At which level can the integrated system first be tested end to end?
- j) What do security acceptance tests check against?

**Chapter 4: Standards and Best Practices** [KB#276]

- a) Define a standard.
- b) Define a best practice.
- c) Name the three kinds of standards made by recognised bodies below the international level.
- d) Which is proactive, CWSS or CVSS?
- e) What does a CVE entry identify?
- f) What does CWE list?
- g) What does CAPEC catalogue?
- h) Name the two mandatory uses of standards.
- i) Name two advantages of using standards and best practices.
- j) Name two disadvantages.

**Chapter 5: Organizational Context** [KB#276]

- a) Name the three organisational structures.
- b) Name two weaknesses of a functional structure.
- c) Why does an STE read the security policy?
- d) Why are partners and suppliers part of the context?
- e) What is the order of regulation, policy, control and test?
- f) Name the three cornerstones of regulation besides technology.
- g) Why are audit findings that were fixed still confirmation-tested?
- h) Name the four steps of a typical attack.
- i) Name the four steps of NIST incident handling.
- j) Name the five attacker types.

**Chapter 6: Lifecycle Models** [KB#276]

- a) Why must security testing cover the whole lifecycle?
- b) When is security testing often done in a sequential model, and what is the risk?
- c) Name two ways to place security tests in sprints.
- d) Name the four Agile principles applied to security.
- e) What does DevSecOps add to DevOps?
- f) Name two challenges of security testing in DevOps.
- g) Name the two aims of security regression testing.
- h) What does a confirmation test show?
- i) Name three triggers for security tests after release.
- j) What does an analysis of the technical impact have to answer?

**Chapter 7: Security Testing and the ISMS** [KB#276]

- a) What are security acceptance criteria for?
- b) Name two pitfalls of testing without them.
- c) What does ISMS stand for and what does it combine?
- d) What does PDCA stand for?
- e) Which PDCA step do security tests support?
- f) Name the two roles of testing for an ISMS.
- g) Name the three dimensions in which an STE can raise ISMS maturity.
- h) Name two ways to improve coverage on the same test object.
- i) What do key performance indicators do in the PDCA loop?
- j) What does a phishing simulation count?

**Chapter 8: Reporting** [KB#276]

- a) Name five items of a failed security test report.
- b) Why are security test reports confidential?
- c) What is responsible disclosure?
- d) What does a passed security suite prove?
- e) Name the three steps before any remediation.
- f) Who has the final say on business impact, and who on production parameters?
- g) Name the three urgency options for management.
- h) Name two ways to hide a vulnerability.
- i) Name the steps to avoid a vulnerability.
- j) Which tests follow every mitigation action?

**Chapter 9: Tools** [KB#276]

- a) Name the three categorisations of security testing tools.
- b) Contrast SAST and SCA.
- c) Contrast DAST and IAST.
- d) What does an IAST tool install?
- e) Which tool type needs read access to the source code?
- f) Name one limit of DAST.
- g) Name one limit of static tools.
- h) Name one advantage and one disadvantage of open-source tools.
- i) Name two disadvantages of closed-source tools.
- j) Name two pieces of advice for selecting tools.

## Recall answers
Check each answer against the explanation under the objective named in the Syllabus map.

**Chapter 1** [KB#276]

- a) Confidentiality, integrity, availability.
- b) Low sensitivity may need little or no security testing, medium needs it, high makes it a must.
- c) Static; the audit is broader than security testing.
- d) "Trust nothing, verify everything"; treat the network as compromised.
- e) Continuous monitoring and verification, least privilege, multifactor authentication, endpoint monitoring, microsegmentation, no lateral movement without validation, data protection.
- f) Network, data, identity, devices, blast radius.
- g) A smaller attack surface; a smaller breach area and lower recovery cost; less impact from stolen credentials and phishing.
- h) Anyone can add backdoors; flaws spread through reuse; published exploits hit many systems.
- i) Identify open-source vulnerabilities and do code reviews as part of shift left.
- j) No; it evaluates controls and finds weaknesses only.

**Chapter 2** [KB#276]

- a) Black-box knows nothing; white-box knows everything.
- b) Dynamic security testing.
- c) Regulations, risk analysis, threat models, test approach, requirements, experience, previous incidents, a test guide.
- d) Whether it is destructive or non-destructive.
- e) Reconciliation compares accounts and rights with a trusted identity source; recertification regularly reviews whether access is still needed.
- f) Full, incremental, automatic.
- g) Authentication, authorization, accounting (the framework starts from identification).
- h) Horizontal: another user's data at the same level; vertical: functions of a higher role.
- i) One shared secret key versus a public and a private key with certificates and PKI.
- j) Encoding, fragmentation, encryption.

**Chapter 3** [KB#276]

- a) The STA.
- b) The STE.
- c) Planning, analysis, design, implementation, execution, monitoring and control, completion.
- d) Isolated, representative of the target, productive, recoverable.
- e) Destructive tests and contamination could damage other environments or data.
- f) Incorrect logic, input filtering weaknesses, data-flow or call-flow problems, dead code, malicious code.
- g) Share of security requirements tested, of abuse cases, of critical functions, of source code.
- h) Integrated APIs, configured flows, the security architecture, component configuration, external components.
- i) System security testing.
- j) The security-related acceptance criteria, in a production-like set-up.

**Chapter 4** [KB#276]

- a) A document set by expert consensus and approved by a recognised body that gives guidance.
- b) A less formal group of tasks that improves efficiency or effectiveness and is implementable, replicable, transferable and adaptable.
- c) Industry, de facto and manufacturer-specific standards.
- d) CWSS.
- e) A publicly disclosed vulnerability with a unique number.
- f) Software and hardware weakness types.
- g) Common attack patterns.
- h) Contract requirements and regulation.
- i) Consistent terminology, reuse of expert knowledge, benchmark, better supplier-client commitment, easy communication.
- j) Wrong selection, wrong context, missing customisation, commodity effect, operational blindness.

**Chapter 5** [KB#276]

- a) Functional, divisional, matrix.
- b) Staff do not know other departments; lower awareness among non-technical staff; incident information stays in one department.
- c) It reveals constraints on staff and adversaries and so possible attack vectors.
- d) They may have limited network access and supply chains can be attacked.
- e) Regulation drives policy, policy drives the control framework, the STE tests the controls.
- f) Resources, personnel, information security processes.
- g) Fixes may be wrong or incomplete; never assume.
- h) Information gathering, exploitation, persisting, clearing tracks.
- i) Preparation, detection and analysis, containment eradication and recovery, post-incident activity.
- j) Script kiddies, scammers, private hackers, professional hackers, governments.

**Chapter 6** [KB#276]

- a) Security must be part of all lifecycle processes to be holistic and timely.
- b) Late in the project, when remediation is hard because deadlines were set early.
- c) Some security in each sprint; a complete test in a dedicated sprint (all in one late sprint resembles sequential).
- d) Developers and testers over specialists; securing as you work; implementing features securely; mitigating risks over fixing defects.
- e) Security testing jobs in the pipeline, static analysis and operations monitoring, security as a team duty.
- f) Security seen as specialist work; over-prioritising security; loss of team autonomy.
- g) No new vulnerabilities introduced; existing defences still effective.
- h) That a fixed vulnerability can no longer be exploited.
- i) Security updates, changes to middleware, firmware or hardware, changes to the system or its integrations.
- j) The nature of the weakness, which pillar it violates, how far an attacker gets and what is needed to exploit it.

**Chapter 7** [KB#276]

- a) To state in advance what results allow accepting the system and so support the decision.
- b) Questionable techniques and questionable coverage.
- c) Information security management system; policies, procedures and controls across people, process and technology.
- d) Plan, Do, Check, Act.
- e) The Check step.
- f) Evidence of a planned goal and evidence of a starting point.
- g) Additional test objects, additional approaches, improved coverage.
- h) Structured fuzz testing, rainbow tables, automation, more test cycles.
- i) Measure the effectiveness of earlier Plan and Do actions.
- j) The unwanted clicks.

**Chapter 8** [KB#276]

- a) Environment, preconditions, test data, procedure, expected and actual results.
- b) Leaks harm reputation and help attackers.
- c) Informing the developer first so the risk can be mitigated before publication.
- d) Only that with these tests the attack vector was not exploitable.
- e) Vulnerability demarcation, adjusting risk likelihood, adjusting risk impact.
- f) Business stakeholders on impact; the operations team on production parameters.
- g) Stop operation or go-live; continue with intensive monitoring; add to the normal release plan.
- h) Traffic blocking, virtual patching, switching a feature off, reducing scope.
- i) Locate, understand, identify the action, execute, confirmation test, regression test, deploy.
- j) Confirmation tests and regression tests.

**Chapter 9** [KB#276]

- a) White-, black- and grey-box; static and dynamic; open-source and closed-source.
- b) SAST reads the own code; SCA checks open-source dependencies for known vulnerabilities.
- c) DAST attacks from outside; IAST uses an agent inside the running application.
- d) An agent in the environment where the application runs.
- e) Static tools such as SAST.
- f) It does not reliably cover all vulnerability classes and can give false confidence.
- g) False positives and little coverage of infrastructure.
- h) Advantage: customisable and community-inspected; disadvantage: no professional support, licence issues, needs skills.
- i) Licence fees, possible backdoors, vendor dependence, limited customisation.
- j) Focus on what must be verified; avoid dependence on one supplier; scan the market regularly.
