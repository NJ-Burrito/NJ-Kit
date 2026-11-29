# CT-SEC practice bank

A 45-item mock exam, the official question count of the CT-SEC exam. The chapter counts follow the official exam table: 4 / 6 / 6 / 8 / 8 / 5 / 2 / 2 / 2 questions for chapters 1 to 9 (KB entries 1894 to 1902); those rows add up to 43, two short of the 45, and the table does not say where the other two sit, so this bank puts them in chapter 4 (one K4 item) and chapter 5 (one K2 item), which is our design and not confirmed. The K-levels per chapter follow the table's rows where they are printed (chapter 6 prints a count only; its levels are our reading). Each item tests one objective. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam A (link only) remains the readiness test. A score on this bank is not a score on the exam. Objectives with no item here (the objectives the 45 items cannot reach) are covered by tagged prompts on the page's Recall sheet. The key and the reasons are in practice/ct-sec.key.md.


### Q-ct-sec-01
type: mcq
objective: AS-1.1.1 · chapter: 1 · level: K2
stem: Which statement best describes the role of a security risk assessment in security testing?

- a) It lists the vulnerabilities that the tests found and ranks them by severity
- b) It selects the tools for each test and the staff who operate them
- c) It shows which assets are at risk and by how much, so the most rigorous tests go to the greatest exposure
- d) It confirms that the controls work for the assets that were scored
basis: concept: §AS-1.1.1

### Q-ct-sec-02
type: multi(select 2)
objective: AS-1.2.1 · chapter: 1 · level: K2
stem: Which TWO of the following are examples of security policies named in the syllabus?

- a) A minimum access policy
- b) A list of the firewall rules of one server
- c) A data classification policy
- d) Last year's security test report
- e) The workflow of the defect tracker
basis: concept: §AS-1.2.1

### Q-ct-sec-03
type: mcq
objective: AS-1.1.2 · chapter: 1 · level: K4
stem: A manufacturer's asset list names forty servers. An audit finds design drawings on engineers' laptops and a prototype in an unlocked laboratory. Which conclusion about asset identification is correct?

- a) The list is incomplete; intellectual property and physical assets must be added
- b) The list is complete; the servers hold the data that matters
- c) The list is incomplete; only the laptops must be added as digital assets
- d) The list is incomplete; the drawings must be added, but the prototype is out of scope
basis: concept: §AS-1.1.2

### Q-ct-sec-04
type: mcq
objective: AS-1.2.2 · chapter: 1 · level: K4
stem: A policy requires encryption of customer data in transit. Test results show that the web site uses encryption but the mobile API accepts plain connections. What is the correct analysis?

- a) The policy is effective, because the web site complies and the mobile API is only a client interface
- b) The policy is clear and testable, and the implementation of the mobile API violates it
- c) The policy is ambiguous, because it does not say on which channels the customer data is in transit
- d) The policy is non-compliant by design, because it covers the web site and not the mobile API
basis: concept: §AS-1.2.2

### Q-ct-sec-05
type: mcq
objective: AS-2.4.1 · chapter: 2 · level: K2
stem: Why must security testing goals and objectives align with the organisation's security policy?

- a) The policy lists the tools and techniques that the testers must apply
- b) Aligned goals replace the risk assessment of the assets
- c) The test results are the basis on which the policy is written
- d) Tests outside the policy may be unauthorised or serve no purpose of the organisation
basis: concept: §AS-2.4.1

### Q-ct-sec-06
type: mcq
objective: AS-2.4.3 · chapter: 2 · level: K2
stem: How do information assurance and security testing relate?

- a) Security testing is the wider concept, and information assurance is one of its test types
- b) Information assurance is the wider concept, as quality assurance is wider than testing
- c) They are the same activity, as quality assurance and testing are the same activity
- d) They are separate disciplines, as information assurance covers only the physical security of buildings
basis: concept: §AS-2.4.3

### Q-ct-sec-07
type: mcq
objective: AS-2.4.2 · chapter: 2 · level: K3
stem: A customer web form is known to be exposed to injection attacks. Which security test objective derives from that known vulnerability?

- a) Verify that stored customer data is encrypted at the required strength, including the backup copies
- b) Verify that the password rule is enforced and the account is locked after repeated failures
- c) Verify that every input field rejects injected database commands
- d) Verify that the mobile client rejects an invalid server certificate and warns the user
basis: concept: §AS-2.4.2

### Q-ct-sec-08
type: mcq
objective: AS-2.5.1 · chapter: 2 · level: K3
stem: A company owns a public price list, employee addresses (confidential) and customer payment cards (highly confidential). Which allocation of security test scope follows the strength of integrity the assets need?

- a) Rigorous tests for the price list, access-control tests for the addresses, a light check for the cards
- b) Rigorous tests for the cards, access-control tests for the addresses, a light check for the price list
- c) Equal effort for all three assets, to keep the plan and the reports uniform
- d) Rigorous tests for the cards only; the addresses and the price list are out of scope
basis: concept: §AS-2.5.1

### Q-ct-sec-09
type: mcq
objective: AS-2.6.3 · chapter: 2 · level: K3
stem: A hospital tests its patient portal. Which pairing of stakeholder and benefit of security testing is correct?

- a) Developers: evidence for the regulator that the portal complies with the data protection law
- b) Operations: fewer security incidents to handle at night
- c) The regulator: lower cost of security testing for the hospital
- d) Patients: earlier detection of vulnerabilities in the code by the developers
basis: concept: §AS-2.6.3

### Q-ct-sec-10
type: mcq
objective: AS-2.6.2 · chapter: 2 · level: K4
stem: A penetration test found nothing, yet two months later the company was breached through a forgotten test server. Which cause of the approach's failure is best supported?

- a) Missing technical information: the forgotten test server was not on the asset list
- b) Lack of executive leadership: the executives gave no budget for the follow-up
- c) Misalignment with policy: the tests did not follow the security policy
- d) Tool limitation: the scanner could not detect vulnerabilities on the servers in scope
basis: concept: §AS-2.6.2

### Q-ct-sec-11
type: mcq
objective: AS-3.3.1 · chapter: 3 · level: K3
stem: A download feature carries the risk that users read other users' files by changing a file number in the request. Which abstract security test fits this risk?

- a) Verify that uploaded files are scanned for malware before others can download them
- b) Verify that stored files are encrypted at rest with the required strength
- c) Verify that changing the file number in a request gives no access to another user's file
- d) Verify that the download link expires after the agreed time
basis: concept: §AS-3.3.1

### Q-ct-sec-12
type: mcq
objective: AS-3.3.2 · chapter: 3 · level: K3
stem: A policy says that a session ends after fifteen minutes of inactivity. Which test case validates it?

- a) Log in, wait fourteen minutes without any action, then click; expect a request to log in again
- b) Log in, wait sixteen minutes without any action, then click; expect the page to open without a new login
- c) Log in, click a page every minute for sixteen minutes; expect a request to log in again
- d) Log in, wait sixteen minutes without any action, then click; expect a request to log in again
basis: concept: §AS-3.3.2

### Q-ct-sec-13
type: roman
objective: AS-3.4.1 · chapter: 3 · level: K2
stem: Which statements about an effective security test environment are true?

i. It is isolated, so that tests and malware do not reach other systems.
ii. It is complete, so that it includes the security controls of production.
iii. It is restorable, so that tests can be repeated and corruption recovered.
iv. A shared server used by other live projects is acceptable if the use is scheduled.
v. It need not contain the firewall, because the tests concern the application.

- a) i, iii and iv only
- b) i, ii and iii only
- c) ii, iv and v only
- d) i, iv and v only
basis: concept: §AS-3.4.1

### Q-ct-sec-14
type: not-stem
objective: AS-3.4.2 · chapter: 3 · level: K2
stem: Which of the following is NOT something to obtain before performing a security test?

- a) A list of the vulnerabilities that the test is expected to find
- b) Written authorisation for the scope and the environments
- c) The agreed time window and the limits on destructive actions
- d) The person to contact if something breaks during the test
basis: concept: §AS-3.4.2

### Q-ct-sec-15
type: mcq
objective: AS-3.2.1 · chapter: 3 · level: K4
stem: A security test plan states: scan all servers in the last two days with any tool the team knows; environment: the shared QA server; exit criterion: the scan completes; approvals: none. Which feedback is most important?

- a) Add the remaining servers of the asset register, a tool list and a report template
- b) Add a risk basis, an isolated environment, an exit criterion based on results and an approval
- c) Add a production run, a rollback plan and a notice to the users
- d) Add a second scan with another tool, a schedule and a review meeting
basis: concept: §AS-3.2.1

### Q-ct-sec-16
type: mcq
objective: AS-3.5.1 · chapter: 3 · level: K4
stem: A tester finds that a search field returns the customer table when given a database command; three other pages use the same function. Which analysis of the result is correct?

- a) Nature: injection. Extent: all pages using the function. Impact: disclosure of records. Remediation: parameterised queries
- b) Nature: injection. Extent: the search page only. Impact: disclosure of customer records. Remediation: hide the error messages
- c) Nature: broken access control. Extent: all pages using the function. Impact: a display error. Remediation: hide the error messages
- d) Nature: broken access control. Extent: the search page only. Impact: a display error. Remediation: parameterised queries
basis: concept: §AS-3.5.1

### Q-ct-sec-17
type: not-stem
objective: AS-4.1.1 · chapter: 4 · level: K2
stem: Which of the following is NOT a reason for integrating security testing into the software lifecycle?

- a) To provide a prescribed time for security-related activities
- b) To provide checkpoints for review and for testing
- c) To replace the final penetration test by earlier functional tests
- d) To provide entry and exit criteria throughout the project
basis: concept: §AS-4.1.1

### Q-ct-sec-18
type: mcq
objective: AS-4.2.1 · chapter: 4 · level: K4
stem: A requirement reads: "The application shall use strong authentication." Which deficiency matters most from the security perspective?

- a) It is vague and untestable: it defines no strength, no factors and no lock-out rule
- b) It is too detailed: it prescribes the design of the authentication
- c) It is misplaced: authentication belongs in the architecture document
- d) It is redundant: the security policy already defines authentication
basis: concept: §AS-4.2.1

### Q-ct-sec-19
type: mcq
objective: AS-4.3.1 · chapter: 4 · level: K4
stem: A design states that the web tier forwards the user's search text directly to the database layer and that the mobile app stores the login token in a plain file. Which assessment from the security perspective is correct?

- a) Two deficiencies: the search text is not logged and the token has no expiry
- b) Two deficiencies: the search text is not validated and the token is stored unprotected
- c) Two deficiencies: the web tier has no load balancer and the app has no cache
- d) One deficiency: the token is stored unprotected; the database validates the search text
basis: concept: §AS-4.3.1

### Q-ct-sec-20
type: multi(select 2)
objective: AS-4.4.1 · chapter: 4 · level: K2
stem: Which TWO vulnerabilities can be identified and fixed during structural (white-box) security testing at component level?

- a) A memory buffer overflow
- b) A weak password chosen by a user
- c) Malicious code inserted by an insider
- d) A phishing e-mail opened by a clerk
- e) A firewall rule that is too permissive
basis: concept: §AS-4.4.1

### Q-ct-sec-21
type: mcq
objective: AS-4.4.2 · chapter: 4 · level: K3
stem: A specification says that a function accepts an account number of exactly ten digits and must reject anything else. Which abstract component test follows the secure coding practice "validate input"?

- a) Submit nine digits, eleven digits, letters and an injected command; expect rejection
- b) Submit the ten-digit number of another customer's account; expect access denied
- c) Submit a valid ten-digit number over an unencrypted connection; expect the request to be refused
- d) Submit a thousand valid numbers in a row; expect the account to be locked
basis: concept: §AS-4.4.2

### Q-ct-sec-22
type: mcq
objective: AS-4.4.3 · chapter: 4 · level: K4
stem: Component results: statement coverage 90%, branch coverage 40%, 12 of 40 specified abuse cases tested, and no failure found. What is the best analysis of adequacy?

- a) Adequate: 90% statement coverage and no failure were found
- b) Not adequate: 30% of the abuse cases and 40% of the branches were tested
- c) Not adequate: no fuzzing tool was used to generate the inputs
- d) Adequate: 40% branch coverage is acceptable when the abuse cases pass
basis: concept: §AS-4.4.3

### Q-ct-sec-23
type: mcq
objective: AS-4.4.5 · chapter: 4 · level: K3
stem: An orders service calls a payment service. Which abstract component integration security test fits the interface?

- a) Verify that the payment page escapes script code typed into the card holder field
- b) Verify that the payment database encrypts the stored card numbers
- c) Verify that the payment service rejects an unauthenticated call and an amount that was changed in transit
- d) Verify that the account locks after five failed login attempts
basis: concept: §AS-4.4.5

### Q-ct-sec-24
type: mcq
objective: AS-4.5.1 · chapter: 4 · level: K3
stem: A requirement says that in the process of placing an order the system must not let a customer see another customer's order. Which end-to-end scenario verifies it?

- a) Customer A places an order; customer B requests A's order number; expect access denied and a log entry
- b) Customer A fails the login five times; expect the account to be locked
- c) Customer A types script code into the address field; expect it to be shown as plain text
- d) Customer A stays inactive until the session limit; expect a new login to be required
basis: concept: §AS-4.5.1

### Q-ct-sec-25
type: mcq
objective: AS-4.6.1 · chapter: 4 · level: K3
stem: The login page receives a usability change. Which security regression approach is best?

- a) Rerun the unit tests of the changed function
- b) Skip regression for a cosmetic change
- c) Rerun the previous scan of the login page
- d) Run end-to-end scenarios for login and roles, and test the new feature
basis: concept: §AS-4.6.1

### Q-ct-sec-26
type: not-stem
objective: AS-5.1.1 · chapter: 5 · level: K2
stem: Which of the following is NOT a typical system hardening measure?

- a) Removing unneeded accounts, services and open ports from the system
- b) Enabling every available service so that users can choose which to use
- c) Applying the available security patches to the operating system and libraries
- d) Configuring the logging of events to a remote system as well
basis: concept: §AS-5.1.1

### Q-ct-sec-27
type: mcq
objective: AS-5.1.2 · chapter: 5 · level: K3
stem: Which test checks the effectiveness of the hardening of a server?

- a) Run the unit tests of the business logic on the server after each build
- b) Scan the ports against the baseline, then try the vendor's default login
- c) Measure the page load time of the server under a typical load of simultaneous users
- d) Review the patch policy document of the server and compare it with the policy of the company
basis: concept: §AS-5.1.2

### Q-ct-sec-28
type: mcq
objective: AS-5.2.1 · chapter: 5 · level: K2
stem: Which statement about authentication and authorization is correct?

- a) Authentication verifies who the user is; authorization decides what that user may do
- b) Authentication decides what the user may do; authorization verifies who the user is
- c) Authentication verifies the user at every request; authorization is done once at login
- d) Authentication is the encryption of the credentials; authorization is the storage of the credentials
basis: concept: §AS-5.2.1

### Q-ct-sec-29
type: mcq
objective: AS-5.2.2 · chapter: 5 · level: K3
stem: Which test checks AUTHORIZATION in a human-resources web application?

- a) Try fifty common passwords on one account; expect the account to lock after the policy limit
- b) Log in as an ordinary employee and open the manager page by its address; expect access denied
- c) Enter a database command in the username field of the login page; expect rejection and no bypass
- d) Check that the password field masks the characters typed and that the page is not cached
basis: concept: §AS-5.2.2

### Q-ct-sec-30
type: matching
objective: AS-5.3.1 · chapter: 5 · level: K2
stem: Match the encryption terms (1-4) with their descriptions (A-D).

1. Symmetric encryption
2. Asymmetric encryption
3. Hashing
4. Salting

A. A one-way function used to store a fingerprint of a password
B. One shared key both encrypts and decrypts the data
C. Random data added before hashing, so equal passwords give different hashes
D. A key pair, one public and one private

- a) 1-B, 2-D, 3-A, 4-C
- b) 1-D, 2-B, 3-A, 4-C
- c) 1-B, 2-D, 3-C, 4-A
- d) 1-B, 2-A, 3-D, 4-C
basis: concept: §AS-5.3.1

### Q-ct-sec-31
type: mcq
objective: AS-5.3.2 · chapter: 5 · level: K3
stem: Which test finds that a server still accepts an old protocol version and weak ciphers?

- a) A configuration test of the certificate chain and validity dates
- b) A construction test of the random number generator
- c) A design test of the key exchange algorithm
- d) A configuration test of the protocol versions and cipher suites
basis: concept: §AS-5.3.2

### Q-ct-sec-32
type: roman
objective: AS-5.4.1 · chapter: 5 · level: K2
stem: Which statements about firewalls and network zones are true?

i. The Internet zone is untrusted.
ii. A DMZ holds public-facing servers.
iii. Internal networks are the most trusted zone.
iv. A rule set should allow everything except known bad traffic.
v. Network zones remove the need for hardening the hosts.

- a) i, ii and iv only
- b) ii, iii and iv only
- c) i, ii and iii only
- d) i, iii and v only
basis: concept: §AS-5.4.1

### Q-ct-sec-33
type: mcq
objective: AS-5.5.2 · chapter: 5 · level: K3
stem: Which test evaluates the effectiveness of a signature-based intrusion detection tool?

- a) Send plain, unmodified known attacks and count the alerts that the tool raises
- b) Send a known attack in URL-encoded and fragmented forms and check for an alert
- c) Check that the licence of the tool has not expired and that the signatures are current
- d) Measure the processor use of the tool while it is idle and under a normal traffic load
basis: concept: §AS-5.5.2

### Q-ct-sec-34
type: mcq
objective: AS-5.6.1 · chapter: 5 · level: K2
stem: How do malware scanning tools detect malicious software?

- a) Signatures of known malware, and rules for the file names of unknown programs
- b) Heuristics of unknown programs, and a list of the executables approved by the network team
- c) Behaviour analysis of unknown programs, and a block of all downloads at the firewall
- d) Signatures of known malware, and heuristics or behaviour analysis of unknown programs
basis: concept: §AS-5.6.1

### Q-ct-sec-35
type: not-stem
objective: AS-6.1.1 · chapter: 6 · level: K2
stem: Which statement about human behaviour in security is NOT correct?

- a) Weak passwords and shared accounts create security risks
- b) Insiders can cause attacks on the systems they use
- c) Technical tests alone show that people will follow the policy
- d) A control that gets in the way may be switched off by users
basis: concept: §AS-6.1.1

### Q-ct-sec-36
type: mcq
objective: AS-6.1.2 · chapter: 6 · level: K3
stem: In an authorised test the tester finds the administrator's name in Whois data, an old test host in DNS and an open remote desktop port. Which measures protect against these discoveries?

- a) An additional administrator in Whois, the old host kept in DNS and a non-standard port number
- b) A role mailbox in Whois, removal of the old host from DNS and closing the port to the Internet
- c) The administrator name kept in Whois, the old host hidden from scans and a stronger password on the port
- d) A role mailbox in Whois, the old host kept in DNS and a stronger password for the remote desktop
basis: concept: §AS-6.1.2

### Q-ct-sec-37
type: mcq
objective: AS-6.1.4 · chapter: 6 · level: K4
stem: At night a company's public web site is defaced with a political slogan. No data was taken, the entry was a known flaw in an unpatched plug-in, and a standard exploit tool was used. What are the likely source and motivation?

- a) A low-skill external attacker (script kiddie) motivated by notoriety or politics
- b) An organised criminal group that wants to sell the stolen data, motivated by money
- c) A dismissed insider with administrator rights, motivated by revenge against the company
- d) A government group with advanced tools, motivated by long-term espionage
basis: concept: §AS-6.1.4

### Q-ct-sec-38
type: matching
objective: AS-6.2.1 · chapter: 6 · level: K2
stem: Match the attacks (1-4) with their descriptions (A-D).

1. Phishing
2. Spear phishing
3. Pharming
4. Asking for a password by telephone

A. Redirecting users to a false site by tampering with name resolution
B. A mass e-mail that imitates a trusted sender
C. An e-mail individualised for one victim
D. A caller who persuades the user to say the password

- a) 1-C, 2-B, 3-A, 4-D
- b) 1-B, 2-C, 3-A, 4-D
- c) 1-B, 2-C, 3-D, 4-A
- d) 1-B, 2-A, 3-C, 4-D
basis: concept: §AS-6.2.1

### Q-ct-sec-39
type: mcq
objective: AS-6.3.2 · chapter: 6 · level: K3
stem: A controlled phishing test shows that 30% of the finance staff clicked the link. Which action best increases awareness?

- a) A session for the finance staff that uses the exercise as a real case
- b) A list of the names of the staff who clicked, shown to their managers
- c) A generic policy e-mail to all staff
- d) A repeat of the phishing test with a harder e-mail
basis: concept: §AS-6.3.2

### Q-ct-sec-40
type: mcq
objective: AS-7.2.1 · chapter: 7 · level: K2
stem: Who should receive the detailed results of a security test?

- a) Everyone in the project team
- b) The whole organisation
- c) The stakeholders who need to know them
- d) The client and the public after the fixes
basis: concept: §AS-7.2.1

### Q-ct-sec-41
type: multi(select 2)
objective: AS-7.2.2 · chapter: 7 · level: K2
stem: Which TWO statements about security test status reporting are correct?

- a) Security vulnerabilities are usually categorised with a higher severity than comparable functional defects
- b) Reports should be available in a well-defined and timely manner
- c) Security defects need less precision in reports than functional defects
- d) Management should not be asked how it wants access to the reports
- e) Status data should be gathered once, at the end of testing
basis: concept: §AS-7.2.2

### Q-ct-sec-42
type: mcq
objective: AS-8.1.1 · chapter: 8 · level: K2
stem: Which statement contrasts static and dynamic analysis tools in security testing?

- a) Static tools test the running system; dynamic tools examine code or configuration
- b) Static tools find vulnerabilities; dynamic tools measure performance
- c) Static tools examine code or configuration; dynamic tools test the running system
- d) Static tools scan the network; dynamic tools review the source code
basis: concept: §AS-8.1.1

### Q-ct-sec-43
type: mcq
objective: AS-8.2.1 · chapter: 8 · level: K4
stem: A company has only a REST API (no web front end) and a policy that requires encrypted traffic. Which tool set follows best from an analysis of the security testing needs?

- a) An API scanner or proxy, a static analysis tool and a TLS configuration checker
- b) A browser-compatibility tool, a visual regression tool and a page-load analyser
- c) A load generator, a performance monitor and a capacity planning tool
- d) A password-cracking tool, a wireless network scanner and a phishing simulator
basis: concept: §AS-8.2.1

### Q-ct-sec-44
type: roman
objective: AS-9.1.2 · chapter: 9 · level: K2
stem: Which statements about standards in regulatory and contractual situations are true?

i. In regulated activities all parties must comply with the imposed standards.
ii. Failing to comply may delay or prevent approval of the product.
iii. In contractual situations a standard can be a basis for negotiating requirements.
iv. If a contract is awarded on a claim to comply with a standard, deviations need not be documented.
v. In regulated sectors standards are optional.

- a) i, iii and v only
- b) ii, iii and iv only
- c) i, ii and iv only
- d) i, ii and iii only
basis: concept: §AS-9.1.2

### Q-ct-sec-45
type: not-stem
objective: AS-9.2.1 · chapter: 9 · level: K2
stem: Which statement about the language of a standard is NOT correct?

- a) The word shall marks a mandatory requirement
- b) The word should marks a mandatory requirement
- c) The word may marks an optional task
- d) Deviations from a standard must be justified and documented
basis: concept: §AS-9.2.1
