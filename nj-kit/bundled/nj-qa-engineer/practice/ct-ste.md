# CT-STE practice bank

One mock exam of 40 items, Q-ct-ste-01 to Q-ct-ste-40. It follows the official exam table of the CT-STE syllabus (Exam Structures and Rules tables v1.19, entries KB#1940 to KB#1948): 6 / 7 / 5 / 4 / 4 / 4 / 4 / 3 / 3 questions for chapters 1 to 9, and K2 24, K3 13, K4 3 (the K totals are the sum of the chapter entries). Each item tests one objective; every objective has one item, and the K4 objective STE-5.3.1 has two, as the chapter table requires. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam (link only, see the page) remains the readiness test. A score on this bank is not a score on the exam. The key and the reason for every wrong option are in practice/ct-ste.key.md.


### Q-ct-ste-01
type: mcq
objective: STE-1.1.1 · chapter: 1 · level: K2
stem: An online library rates its asset "reading-history database" high for confidentiality and low for availability. Which test focus follows for the protection of this asset?

- a) Failover and load tests on the servers, because they follow the availability rating of the asset
- b) Access-control and disclosure tests on the database, because they follow the confidentiality rating
- c) Backup and restore tests on the database, because they follow the integrity of the stored histories
- d) A reduced test scope for the whole asset, because it follows the low availability rating of the asset
basis: concept: §STE-1.1.1

### Q-ct-ste-02
type: mcq
objective: STE-1.1.2 · chapter: 1 · level: K2
stem: A city publishes a traffic-information feed that many people must reach at all times; it holds no personal data. What is the most reasonable view of security testing for this feed?

- a) Full-depth confidentiality testing, which is the usual view for assets that hold personal data
- b) Tests of the same depth as for the payroll records, which follows from equal treatment of all assets
- c) Little or no testing, which follows from the low sensitivity and from availability as the main pillar
- d) Testing limited to the web server, which follows from the feed holding no data of its own
basis: concept: §STE-1.1.2

### Q-ct-ste-03
type: not-stem
objective: STE-1.2.1 · chapter: 1 · level: K2
stem: Which of the following is NOT a characteristic of a security audit?

- a) It executes the system under test to reach and attack the installed controls, as dynamic testing does
- b) It can be performed by internal or external auditors, as a one-off assessment or as a regular routine
- c) It looks at aspects such as user rights, patches, network vulnerabilities and breach response plans
- d) It identifies deficiencies and areas of importance that security testing can then prove or disprove
basis: concept: §STE-1.2.1

### Q-ct-ste-04
type: roman
objective: STE-1.3.1 · chapter: 1 · level: K2
stem: Which statements describe the zero trust model?

i. Systems operate under the assumption that the network is already compromised.
ii. A user inside the perimeter gets access to every resource of the segment without further checks.
iii. Access is granted per request on a least-privilege basis.
iv. Defence moves from static network perimeters to users, assets and resources.
v. Multifactor authentication is not needed for users who log in from the office.

- a) i, ii and v only
- b) i, iii and iv only
- c) ii, iii and iv only
- d) iii, iv and v only
basis: concept: §STE-1.3.1

### Q-ct-ste-05
type: mcq
objective: STE-1.3.2 · chapter: 1 · level: K3
stem: A logistics company runs warehouse scanners, a stock database and an admin console on one flat network. Which test best applies the zero trust principles of limiting lateral movement and the blast radius?

- a) Scan the database host for open ports from the internet and compare the result with the written hardening list of operations
- b) Try the default credentials of the admin console from the office network and expect the login attempt to fail
- c) Compare the accounts of the scanners with the HR list and disable the accounts of former warehouse staff members
- d) From a compromised scanner account, try to reach the admin console and another segment's database and expect refusal
basis: concept: §STE-1.3.2

### Q-ct-ste-06
type: mcq
objective: STE-1.4.1 · chapter: 1 · level: K2
stem: A team reuses an open-source parsing library from a public repository in its product. Which statement about security testing is the most accurate?

- a) Open-source code can be read by anyone, which lets researchers find flaws before attackers do
- b) Versions of the library are signed by the repository, so a downloaded copy is known to be unmodified
- c) A published exploit reaches every product that reuses the library, so reviews and checks are needed
- d) Open-source licences require the users of a library to publish the results of their own security tests
basis: concept: §STE-1.4.1

### Q-ct-ste-07
type: mcq
objective: STE-2.1.1 · chapter: 2 · level: K2
stem: A tester receives the address of the test system and one user account with ordinary rights, and attacks the system with only that. Which context is this?

- a) Grey-box testing, in which the tester knows part of the system, here the address and one account
- b) Black-box testing, in which the tester receives only the address and must discover every account
- c) White-box testing, in which the tester receives the architecture and the source code of the system
- d) Static testing, in which the tester examines the system and its documents without executing it
basis: concept: §STE-2.1.1

### Q-ct-ste-08
type: matching
objective: STE-2.1.2 · chapter: 2 · level: K2
stem: Match the security test activities (1-4) with the category that describes them best (A-D).

1. Reviewing the security requirements for gaps in session management
2. Reading source code for dangerous instructions
3. Running a vulnerability scanner against the pre-production site
4. A manual penetration test of the login function

A. Static test of source code
B. Dynamic test with a manual attack
C. Static test of a requirements document
D. Dynamic test with a tool

- a) 1-D, 2-B, 3-A, 4-C
- b) 1-C, 2-A, 3-D, 4-B
- c) 1-A, 2-C, 3-B, 4-D
- d) 1-B, 2-D, 3-C, 4-A
basis: concept: §STE-2.1.2

### Q-ct-ste-09
type: mcq
objective: STE-2.2.1 · chapter: 2 · level: K3
stem: A web shop uses a risk-based test approach that puts authorisation first. Risk R2 reads: "the reporting database account has write rights it does not need". Which test addresses R2, and what kind of risk is it?

- a) Connect with the reporting account and try an UPDATE on the orders table; structural, as it concerns rights as set up
- b) Request another customer's order id with a customer token; functional, as it concerns the id check of the order page
- c) Send many logins to the login page in one minute on staging; functional, as logins are a function of the site
- d) Compare the open ports of the web server with a hardening list; structural, as ports are part of the set-up
basis: concept: §STE-2.2.1

### Q-ct-ste-10
type: mcq
objective: STE-2.2.2 · chapter: 2 · level: K2
stem: Every quarter, line managers receive a list of their staff's accounts and rights and must confirm which of them are still needed. Which process is this?

- a) Reconciliation compares application accounts with a trusted identity source to find accounts that differ
- b) Provisioning gives new staff the rights of their role, so that the rights are ready from the first day
- c) Authentication verifies an identity at login with a password, a token or a certificate
- d) Recertification asks managers to confirm which rights are still needed, for example after a role change
basis: concept: §STE-2.2.2

### Q-ct-ste-11
type: multi(select 2)
objective: STE-2.2.3 · chapter: 2 · level: K2
stem: Which TWO tests belong to testing authentication mechanisms?

- a) Entering ../../ in a file transfer address to reach folders the account should not see
- b) Trying the default credentials that the product ships with
- c) Requesting another user's resource by changing an id in the address
- d) Comparing the user accounts of the application with the HR database
- e) Brute-forcing passwords with a dictionary and with rainbow tables
basis: concept: §STE-2.2.3

### Q-ct-ste-12
type: mcq
objective: STE-2.2.4 · chapter: 2 · level: K2
stem: A requirement says that card numbers must be encrypted with keys under strict control. Which test targets a vulnerability "by configuration"?

- a) Checking that the card number field rejects malformed input instead of crashing the parser
- b) Checking that the key store settings reject a short key length or an outdated algorithm
- c) Checking that the accounts of the payment team match the accounts in the HR system
- d) Checking that the firewall hides internal services from a port scan of the payment network
basis: concept: §STE-2.2.4

### Q-ct-ste-13
type: not-stem
objective: STE-2.2.5 · chapter: 2 · level: K2
stem: Which of the following is NOT a way to test a firewall as a protective technology?

- a) Port scanning the protected network from outside to see which services answer the scanner
- b) Comparing the accounts of the firewall console with the identity database of the company
- c) Sending malformed and fragmented packets to see how the firewall reacts to the odd traffic
- d) Trying to evade a web application firewall with encoded or obfuscated input in the requests
basis: concept: §STE-2.2.5

### Q-ct-ste-14
type: matching
objective: STE-3.1.1 · chapter: 3 · level: K2
stem: Match the security test activities (1-4) with their typical tasks (A-D).

1. Security test planning
2. Security test analysis
3. Security test design
4. Security test completion

A. Identify test data for penetration tests and design the test environment
B. Define the scope, the resources and the exit criteria
C. Archive test results and sensitive data in secure locations
D. Review the risk assessment and policies to define security test conditions

- a) 1-C, 2-A, 3-B, 4-D
- b) 1-D, 2-B, 3-C, 4-A
- c) 1-B, 2-D, 3-A, 4-C
- d) 1-A, 2-C, 3-D, 4-B
basis: concept: §STE-3.1.1

### Q-ct-ste-15
type: mcq
objective: STE-3.1.2 · chapter: 3 · level: K2
stem: Which description fits an effective security test environment according to the syllabus?

- a) A shared development server with the newest features, so that more faults show up in the tests
- b) The production system itself, which holds the real data and shows the real behaviour under load
- c) A clone of the production stack, isolated from other environments, with tools and a restore function
- d) A minimal virtual machine kept apart from everything, with tools added only when a tester asks
basis: concept: §STE-3.1.2

### Q-ct-ste-16
type: mcq
objective: STE-3.2.1 · chapter: 3 · level: K2
stem: A component-level security test plan lists 24 security requirements. Tests written so far cover 18 of them. What is the measure "share of security requirements tested"?

- a) 33%
- b) 75%
- c) 25%
- d) 133%
basis: concept: §STE-3.2.1

### Q-ct-ste-17
type: mcq
objective: STE-3.2.2 · chapter: 3 · level: K2
stem: A design specification shows that an order service calls a payment service through an API that accepts unsigned callers. Which security test at component integration level follows from the design?

- a) Sending an oversized value to the date field of the order component and checking that it is rejected
- b) Penetrating the finished purchase flow in the production-like environment after go-live
- c) Reviewing the secure coding checklist against the code of the order component in the repository
- d) Calling the payment API without a valid caller identity and checking that access is limited as designed
basis: concept: §STE-3.2.2

### Q-ct-ste-18
type: mcq
objective: STE-3.2.3 · chapter: 3 · level: K3
stem: Requirement: "An expense above the limit must be approved by a manager other than the requester, and the approval must be logged." Which end-to-end security test validates it best?

- a) As requester E, create an over-limit expense and try to approve it; approve as manager M, replay M's request, check the log
- b) As manager M, approve an expense below the limit, check that no second approval is asked, and check the log entry
- c) As requester E, create two over-limit expenses and check that both appear in the list of the approving manager
- d) As admin A, change the limit in the settings, create an expense above it and check that approval is asked
basis: concept: §STE-3.2.3

### Q-ct-ste-19
type: mcq
objective: STE-4.1.1 · chapter: 4 · level: K3
stem: A hospital supplier must prove compliance with a national health-data regulation that refers to an ISO standard. The tester also uses a freely published community checklist. Which classification and use is correct?

- a) The ISO standard is a best practice; the checklist is a de facto standard of the testing community
- b) Both are mandatory, since the supplier works in a regulated sector and applies them in its work
- c) The ISO standard is a de facto standard; the checklist is a best practice that the regulation imposes
- d) The ISO standard is a mandatory standard from a recognised body; the checklist is a voluntary best practice
basis: KB#2082

### Q-ct-ste-20
type: mcq
objective: STE-4.2.1 · chapter: 4 · level: K3
stem: During a code review before release, a tester finds user input concatenated into an SQL statement. Which reference and scoring system fit the finding?

- a) A CVE entry for the flaw, scored with CVSS like any other flaw that is known to the public
- b) A CAPEC pattern for the flaw, scored with CVSS because patterns describe the damage that follows
- c) A CWE weakness type, scored with CWSS because the software is not deployed yet
- d) An OWASP guide chapter, scored with the CVE database because the guide lists the vulnerabilities
basis: concept: §STE-4.2.1

### Q-ct-ste-21
type: mcq
objective: STE-4.3.1 · chapter: 4 · level: K2
stem: A tester compares network traffic of an embedded library with a list of known vulnerabilities for that library to decide pass or fail. What does the list serve as, and what is a disadvantage?

- a) A test basis; it names weaknesses but cannot say what the expected result of a test is
- b) A test condition; it is chosen per release and covers the weaknesses of one library version
- c) A test oracle; it is reactive and lists only weaknesses that are already known to the public
- d) A coverage measure; it shows which share of the known weaknesses has been checked in the library
basis: concept: §STE-4.3.1

### Q-ct-ste-22
type: roman
objective: STE-4.3.2 · chapter: 4 · level: K3
stem: A company weighs a newly published security best practice without track record against a long-established standard. Which statements are true?

i. A new best practice may not fit the context yet and may be replaced soon.
ii. A widely used standard can serve as a benchmark to double-check the completeness of the company's own tests.
iii. A benchmark standard makes the company's own review of its test coverage unnecessary.
iv. Missing customisation of the parameters a standard leaves open can reduce its value.
v. A newly published best practice is safer to apply than an established standard, as it reflects current threats.

- a) iii, iv and v only
- b) i, ii and iv only
- c) i, iii and v only
- d) ii, iii and iv only
basis: concept: §STE-4.3.2

### Q-ct-ste-23
type: mcq
objective: STE-5.1.1 · chapter: 5 · level: K3
stem: A company has functional departments, one central IT team at its head office and a payroll provider with VPN access. Which test idea best uses this organisational context?

- a) Run a dynamic scan against the public website of the payroll provider and list the findings for the report
- b) Check which encryption algorithm the VPN gateway uses and compare it with the current state of the art
- c) Test the buffer handling of the HR application with long strings in all of its input fields and forms
- d) Phone a branch office as IT support, ask for a password reset and check whether the central IT team hears about it
basis: concept: §STE-5.1.1

### Q-ct-ste-24
type: mcq
objective: STE-5.2.1 · chapter: 5 · level: K3
stem: A regulation requires a bank to deactivate the access of leavers by the end of their last working day. How should the STE test the policy?

- a) Mark a test user as a leaver in the HR system and check at day end that the account is disabled and sessions are rejected
- b) Mark a test user as a leaver in the HR system and check that the mailbox is archived within thirty days
- c) Mark a test user as absent in the HR system and check that the account is locked until the user returns
- d) Read the regulation and the HR procedure and check that both contain the same sentence about leavers
basis: concept: §STE-5.2.1

### Q-ct-ste-25
type: mcq
objective: STE-5.3.1 · chapter: 5 · level: K4
stem: For weeks, someone read the mail of a procurement officer from abroad, installed a tool that starts with the PC, deleted its own log entries and finally encrypted files with a payment demand. Which analysis is best?

- a) Gathering and exploitation are visible; a hacktivist with a political motive; detection came late in the process
- b) Exploitation and persisting are visible; a state actor with a political motive; the incident was contained in time
- c) Persisting and clearing tracks are visible; an insider with a personal motive; preparation was missed in handling
- d) All four attack steps are visible; a professional attacker working for money; detection failed early in the process
basis: concept: §STE-5.3.1

### Q-ct-ste-26
type: mcq
objective: STE-5.3.1 · chapter: 5 · level: K4
stem: A company finds its portal defaced with the signature of a political group. The attacker used a known flaw for which a patch had existed for months. The team has isolated the web server. Which analysis is best?

- a) Persisting is visible; a government is the source; the team is still in the preparation step of incident handling
- b) Exploitation is visible; a script kiddie or private hacker with a political motive; the team is in containment
- c) Information gathering is the only step; a professional hacker acts for money; the team is in the post-incident step
- d) Clearing tracks is visible; the source is a scammer with a personal motive; the team has not started detection
basis: concept: §STE-5.3.1

### Q-ct-ste-27
type: mcq
objective: STE-6.1.1 · chapter: 6 · level: K2
stem: Why should security testing activities cover the whole software development lifecycle?

- a) Because security and its verification must be integrated in all processes to be holistic and to happen in time
- b) Because security tests are cheaper in the late phases and the lifecycle standard asks for them at the end
- c) Because the lifecycle model requires every phase to end with a penetration test before the next phase starts
- d) Because the organisation that publishes the syllabus fixes the phases and one test activity for each phase
basis: concept: §STE-6.1.1

### Q-ct-ste-28
type: mcq
objective: STE-6.1.2 · chapter: 6 · level: K4
stem: Team X releases once a year using the V-model. Team Y deploys small changes many times a day through a DevOps pipeline and has no security specialist. Which analysis of the impact on security testing is best?

- a) X relies on SAST and DAST in the pipeline; Y plans reviews and a late test phase before each release
- b) Both teams run all security tests in one late sprint, so that the delivery pipeline stays free of delays
- c) X drops regression testing since its releases are rare; Y keeps it since its changes are small and frequent
- d) X plans reviews and a late test phase but finds flaws late; Y automates small checks such as SAST and DAST
basis: concept: §STE-6.1.2

### Q-ct-ste-29
type: mcq
objective: STE-6.2.1 · chapter: 6 · level: K3
stem: A patch fixes a session-fixation flaw in the login library. Which set of tests best covers the change?

- a) Run the unit tests of the library and a static scan of the patched code, as the fix touched only that library
- b) Replay the fixation attack as a confirmation test, then run a load test on the login page of the product
- c) Replay the fixation attack as a confirmation test, then run regression tests on login, logout and timeouts
- d) Run a network penetration test of the whole site, since it covers more ground than a confirmation test
basis: concept: §STE-6.2.1

### Q-ct-ste-30
type: multi(select 2)
objective: STE-6.2.2 · chapter: 6 · level: K2
stem: A failed test shows that a crafted request returns the payment history of other customers to any logged-in user. Which TWO statements describe the technical impact?

- a) The confidentiality of customer data is violated
- b) The availability of the payment service is reduced for all customers
- c) The attacker needs only an ordinary login
- d) The flaw can be used only with physical access to the data centre
- e) The business owner has already rated the business impact as low
basis: concept: §STE-6.2.2

### Q-ct-ste-31
type: mcq
objective: STE-7.1.1 · chapter: 7 · level: K2
stem: Why should acceptance criteria for security testing be defined before the testing starts?

- a) To let the team write a shorter report, since the criteria already state what the results must be
- b) To let the results support an acceptance decision and to choose techniques and coverage that fit the criteria
- c) To let the team apply the same set of techniques in every project, since fixed criteria need fixed methods
- d) To let the criteria stand in for the security requirements, since objectives are easier to measure
basis: concept: §STE-7.1.1

### Q-ct-ste-32
type: mcq
objective: STE-7.2.1 · chapter: 7 · level: K2
stem: In the Plan-Do-Check-Act cycle of an ISMS, what is the role of security tests in the Check step?

- a) They write the policy for the next period, taking the test findings as the input of the Plan step
- b) They deploy the planned controls into production after approval, which completes the Do step
- c) They show whether the planned goal was reached and give the starting point for the Act step
- d) They replace the risk assessment of the Plan step, since the results show the remaining risks
basis: concept: §STE-7.2.1

### Q-ct-ste-33
type: mcq
objective: STE-7.3.1 · chapter: 7 · level: K3
stem: An ISMS check consists of an annual black-box test of a web portal. The STE can fund one change. Which proposal adds a new test object?

- a) Test the admin tool and the batch interface, which are reachable but have not been tested before
- b) Run the black-box test of the portal twice a year, since the portal changes with every release
- c) Add a static review of the portal's configuration next to the black-box test, which has not been done before
- d) Automate the portal test cases to run weekly, which the ISMS check has not done before
basis: concept: §STE-7.3.1

### Q-ct-ste-34
type: mcq
objective: STE-7.3.2 · chapter: 7 · level: K2
stem: A phishing simulation to 200 employees produced 40 unwanted clicks in January and 10 in June. What does the change show for the ISMS?

- a) The click rate fell by 30%, a measurable sign that the awareness actions work
- b) The click rate fell from 40% to 10%, a measurable sign that the awareness actions work
- c) The click rate fell from 25% to 6%, a measurable sign that the awareness actions work
- d) The click rate fell from 20% to 5%, a measurable sign that the awareness actions work
basis: concept: §STE-7.3.2

### Q-ct-ste-35
type: mcq
objective: STE-8.1.1 · chapter: 8 · level: K2
stem: A researcher finds a vulnerability in a product. Which action matches responsible disclosure as practised by ethical hackers?

- a) Publishing the details after one week, so that public pressure makes the owner close the flaw quickly
- b) Informing the developer first, so that the risk can be mitigated before anything is public
- c) Posting the details in a closed forum of researchers so that they can confirm the flaw first
- d) Sending the details to all staff of the vendor, so that everybody can help to speed up the repair
basis: concept: §STE-8.1.1

### Q-ct-ste-36
type: mcq
objective: STE-8.2.1 · chapter: 8 · level: K3
stem: A scan on staging reports SQL injection in the search function. What must the STE do before any remediation?

- a) Fix the code, look for similar flaws on other pages, and deploy once the team accepts the fix
- b) Ask management for the urgency, adjust the impact if it is urgent, and plan the fix for the next release
- c) Rate the finding by the staging result, adjust the likelihood by the severity score, and plan the fix
- d) Demarcate with similar tests, adjust likelihood against production, adjust impact with business and operations
basis: concept: §STE-8.2.1

### Q-ct-ste-37
type: roman
objective: STE-8.3.1 · chapter: 8 · level: K3
stem: A live shop has a SQL injection flaw and the code fix needs two weeks. Which statements about closing it are true?

i. A virtual patch can hide the flaw until the code is fixed.
ii. A virtual patch counts as the fix, so the confirmation test and the regression suite can be skipped.
iii. The fix needs a confirmation test and the full regression suite.
iv. Blocking the traffic pattern of the exploit at the firewall is a form of hiding.
v. Avoiding the flaw means switching the affected page off permanently.

- a) i, iii and iv only
- b) i, ii and iii only
- c) ii, iv and v only
- d) i, iv and v only
basis: concept: §STE-8.3.1

### Q-ct-ste-38
type: matching
objective: STE-9.1.1 · chapter: 9 · level: K3
stem: Match the needs (1-4) with the tool type that fits (A-D).

1. Check the open-source packages in a container image for known vulnerabilities
2. Attack a deployed test website automatically
3. Find hard-coded passwords in the team's own code before the merge
4. See, with an agent inside the running application, which code the attack reaches

A. IAST
B. SCA
C. SAST
D. DAST

- a) 1-C, 2-A, 3-D, 4-B
- b) 1-D, 2-B, 3-A, 4-C
- c) 1-A, 2-C, 3-B, 4-D
- d) 1-B, 2-D, 3-C, 4-A
basis: concept: §STE-9.1.1

### Q-ct-ste-39
type: not-stem
objective: STE-9.2.1 · chapter: 9 · level: K2
stem: Which statement about dynamic security testing tools is NOT correct?

- a) DAST simulates attacks against the running application from the outside
- b) IAST uses an agent installed where the application runs to find vulnerabilities
- c) DAST reliably covers every vulnerability class of the OWASP Top Ten, so other checks become unnecessary
- d) Automated DAST scans only a set of predefined attack vectors and so needs other checks beside it in the pipeline
basis: concept: §STE-9.2.1

### Q-ct-ste-40
type: mcq
objective: STE-9.2.2 · chapter: 9 · level: K2
stem: Which statement about static security testing tools is correct?

- a) They find mainly problems that appear at run time, such as memory leaks under load or race conditions
- b) They need a running production-like system, since they work by attacking the application from outside
- c) They can analyse closed-source software like open-source software, since the vendor supplies the code
- d) They can run on incomplete code, but often report false positives since they are not context-aware
basis: concept: §STE-9.2.2
