# CT-STE practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.


Q-ct-ste-01: b -- a high rating on a pillar calls for strong safeguards for that pillar
why-not: a = availability is the low-rated pillar of this asset
why-not: c = integrity was not rated high in the case
why-not: d = the highest-rated pillar drives the protection, not the lowest

Q-ct-ste-02: c -- low sensitivity may need little or no security testing
why-not: a = a must is the view for high sensitivity
why-not: b = more protection needs more security actions; the effort follows sensitivity
why-not: d = the depth follows the sensitivity of the asset, not the number of components

Q-ct-ste-03: a -- an audit is a type of static testing, not dynamic testing
why-not: b = true: audits can be internal or external, one-off or regular
why-not: c = true: these are the aspects an audit covers
why-not: d = true: auditing and testing work together

Q-ct-ste-04: b -- statements i, iii and iv describe zero trust
why-not: a = ii and v describe perimeter thinking
why-not: c = ii describes perimeter thinking
why-not: d = v describes perimeter thinking

Q-ct-ste-05: d -- it tests segmentation and the reach of a compromised account
why-not: a = a port scan from outside tests exposure, not lateral movement from inside
why-not: b = default credentials are an authentication test, not a segmentation test
why-not: c = comparing accounts with HR is reconciliation

Q-ct-ste-06: c -- open-source reuse has more attack vectors, so the consumer reviews and checks it
why-not: a = transparency helps but does not replace the consumer's own checks
why-not: b = a signature shows the origin, not the absence of flaws or backdoors
why-not: d = licences do not oblige users to publish test results

Q-ct-ste-07: a -- some but not full knowledge is grey-box
why-not: b = black-box means no knowledge; here an address and an account are known
why-not: c = white-box means full information such as source code and architecture
why-not: d = the tester runs the system, so this is dynamic testing

Q-ct-ste-08: b -- 1 = C; 2 = A; 3 = D; 4 = B
why-not: a = wrong pairs: 1-D (should be 1-C), 2-B (should be 2-A), 3-A (should be 3-D), 4-C (should be 4-B)
why-not: c = wrong pairs: 1-A (should be 1-C), 2-C (should be 2-A), 3-B (should be 3-D), 4-D (should be 4-B)
why-not: d = wrong pairs: 1-B (should be 1-C), 2-D (should be 2-A), 3-C (should be 3-D), 4-A (should be 4-B)

Q-ct-ste-09: a -- a write attempt with the over-privileged account tests the structural access right
why-not: b = that test addresses an ownership check, a functional control, not the database account
why-not: c = that is a flood test of a different risk
why-not: d = that checks hardening, not the rights of the reporting account

Q-ct-ste-10: d -- a regular review of whether rights are still required is recertification
why-not: a = reconciliation compares with a trusted identity source
why-not: b = provisioning grants rights to new staff; it is not a periodic review
why-not: c = authentication verifies an identity at login, it is not a quarterly review

Q-ct-ste-11: b,e -- default credentials and password brute force test authentication
why-not: a = forced browsing tests authorization
why-not: c = changing an id tests authorization (horizontal escalation)
why-not: d = comparing with a trusted source is reconciliation

Q-ct-ste-12: b -- a short key or outdated algorithm in the settings is a weakness by configuration
why-not: a = that is fuzzing: unexpected behaviour from malformed input
why-not: c = that is reconciliation
why-not: d = that tests a protective technology, not data protection settings

Q-ct-ste-13: b -- comparing accounts is a reconciliation test, not a firewall test
why-not: a = port scanning is a firewall technique
why-not: c = malformed packets and fragmentation are firewall techniques
why-not: d = evasion by encoding is a firewall technique

Q-ct-ste-14: c -- 1 = B; 2 = D; 3 = A; 4 = C
why-not: a = wrong pairs: 1-C (should be 1-B), 2-A (should be 2-D), 3-B (should be 3-A), 4-D (should be 4-C)
why-not: b = wrong pairs: 1-D (should be 1-B), 2-B (should be 2-D), 3-C (should be 3-A), 4-A (should be 4-C)
why-not: d = wrong pairs: 1-A (should be 1-B), 2-C (should be 2-D), 3-D (should be 3-A), 4-B (should be 4-C)

Q-ct-ste-15: c -- isolated, representative, productive and recoverable
why-not: a = it is not representative of the target, so its results do not carry over
why-not: b = destructive tests could harm production and its data
why-not: d = it is isolated but not productive: the tools are needed to find vulnerabilities in the time available

Q-ct-ste-16: b -- 18 / 24 = 75%
why-not: a = that is 6 / 18, the untested count divided by the tested count
why-not: c = that is 6 / 24, the untested share
why-not: d = that is 24 / 18, the wrong way round
calc: 18/24*100

Q-ct-ste-17: d -- the integrated API and its configuration are the object of the test
why-not: a = that is a component test of one field
why-not: b = that is system or acceptance level, not integration level
why-not: c = that is a component-level activity

Q-ct-ste-18: a -- it follows the business process across roles and checks the log
why-not: b = below the limit the requirement does not apply
why-not: c = a list view does not test who may approve
why-not: d = changing the limit is a configuration test, not the approval rule

Q-ct-ste-19: d -- a standard that a regulation refers to is mandatory; a community checklist is a voluntary best practice
why-not: a = it reverses the two
why-not: b = a freely published checklist is not made mandatory by the regulation
why-not: c = a standard from a recognised body is not a de facto standard, and a regulation does not impose a checklist

Q-ct-ste-20: c -- a weakness found before release is classified in CWE and scored with CWSS
why-not: a = a CVE entry exists only for a publicly disclosed vulnerability, and CVSS scores deployed ones
why-not: b = CAPEC lists attack patterns and does not score
why-not: d = CVE is a database of disclosed vulnerabilities, not a scoring system

Q-ct-ste-21: c -- the list is an oracle; its limit is that it only knows past findings
why-not: a = an oracle gives the expected result; this list does
why-not: b = a list of known weaknesses is not a condition chosen per release
why-not: d = a list of vulnerabilities is not a coverage measure of the code

Q-ct-ste-22: b -- i, ii and iv are true
why-not: a = iii and v are false
why-not: c = iii and v are false
why-not: d = iii is false

Q-ct-ste-23: d -- it tests the people and the incident flow between departments
why-not: a = that tests the provider's technology and may be out of scope
why-not: b = useful, but it is a technical check, not an organisational one
why-not: c = that is a component-level technical test

Q-ct-ste-24: a -- the control is tested end to end with a test leaver
why-not: b = mailbox archiving is a different requirement with a different deadline
why-not: c = absence is not leaving; the requirement is about leavers
why-not: d = reading is not testing the control

Q-ct-ste-25: d -- all four attack steps appear, with a profit motive and late detection
why-not: a = persisting and clearing tracks are also visible, and the payment demand shows a profit motive
why-not: b = ransomware is mass-style and profit-driven; it does not prove a state, and detection did not happen in time
why-not: c = gathering and exploitation are visible too, and the case gives no sign of an insider

Q-ct-ste-26: b -- exploitation of a known flaw, a political motive and containment
why-not: a = there is no sign of persistence, and isolating the server is containment
why-not: c = a defacement shows no gain, and containment is not the post-incident step
why-not: d = a defacement shows exploitation, not clearing of tracks, and detection has happened

Q-ct-ste-27: a -- integration in all lifecycle processes makes the approach holistic and timely
why-not: b = late findings are costlier to fix
why-not: c = the models do not require a penetration test per phase
why-not: d = the phases differ by organisation and model

Q-ct-ste-28: d -- the model decides when and how security testing fits
why-not: a = it swaps the two models
why-not: b = a late block is the weakest option for both
why-not: c = X's large releases need regression testing most; rare releases do not remove the need

Q-ct-ste-29: c -- confirmation of the fix plus regression around the change
why-not: a = unit tests and a scan are not security confirmation or regression tests
why-not: b = a load test checks performance, not the neighbouring defences
why-not: d = a broad test does not prove that this flaw is closed

Q-ct-ste-30: a,c -- confidentiality is violated and an ordinary login is enough
why-not: b = nothing in the case reduces availability
why-not: d = the request is sent over the network
why-not: e = business impact is a separate judgement with stakeholders

Q-ct-ste-31: b -- criteria say in advance what the results must show
why-not: a = the report should reflect the criteria, not be shortened
why-not: c = techniques are selected to fit the criteria, not fixed
why-not: d = the criteria complement the requirements, they do not replace them

Q-ct-ste-32: c -- tests are evidence for the goal and for the next starting point
why-not: a = planning belongs to Plan
why-not: b = deployment belongs to Do
why-not: d = tests inform the risk view, they do not replace the assessment

Q-ct-ste-33: a -- admin tool and batch interface are new objects with new attack surface
why-not: b = that improves the frequency for the same object
why-not: c = that is an additional approach for the same object
why-not: d = that automates the same object and approach

Q-ct-ste-34: d -- 40 / 200 = 20% and 10 / 200 = 5%
why-not: a = 30 is the fall in clicks, not in percent
why-not: b = 40 and 10 are counts, not percentages of 200 employees
why-not: c = 25% and 6% would need 160 employees as the base
calc: 40/200*100

Q-ct-ste-35: b -- the developer is informed first
why-not: a = publishing to apply pressure is what a grey-hat hacker may do
why-not: c = spreading the details widens the circle before the owner can act
why-not: d = reports are shared on a need-to-know basis

Q-ct-ste-36: d -- demarcation, likelihood and impact adjustments come first
why-not: a = remediation comes after the three steps
why-not: b = management decides urgency after the adjustments
why-not: c = production controls can hide or block a flaw, so the staging result is adjusted

Q-ct-ste-37: a -- i, iii and iv are true
why-not: b = ii is false: a virtual patch hides the flaw and the later fix still needs testing
why-not: c = ii and v are false
why-not: d = v is false: avoiding means patching the system

Q-ct-ste-38: d -- 1 = B; 2 = D; 3 = C; 4 = A
why-not: a = wrong pairs: 1-C (should be 1-B), 2-A (should be 2-D), 3-D (should be 3-C), 4-B (should be 4-A)
why-not: b = wrong pairs: 1-D (should be 1-B), 2-B (should be 2-D), 3-A (should be 3-C), 4-C (should be 4-A)
why-not: c = wrong pairs: 1-A (should be 1-B), 2-C (should be 2-D), 3-B (should be 3-C), 4-D (should be 4-A)

Q-ct-ste-39: c -- DAST does not reliably cover all classes and other checks stay mandatory
why-not: a = correct
why-not: b = correct
why-not: d = correct

Q-ct-ste-40: d -- static tools work on incomplete code and are not context-aware
why-not: a = run-time problems are found by dynamic tools
why-not: b = static tools do not need the application to run
why-not: c = the code of closed-source software is not available to the user