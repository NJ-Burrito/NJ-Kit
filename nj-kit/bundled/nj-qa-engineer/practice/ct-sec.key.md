# CT-SEC practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.


Q-ct-sec-01: c -- risk drives the depth and order of the tests
why-not: a = that is the test report
why-not: b = tool choice is a later planning step
why-not: d = scores do not show that controls work

Q-ct-sec-02: a,c -- a named example; a named example
why-not: b = a configuration, not a policy
why-not: d = a record of results
why-not: e = not a security policy

Q-ct-sec-03: a -- intellectual property and physical assets are assets
why-not: b = the drawings and the prototype are valuable assets
why-not: c = physical assets belong on the list
why-not: d = the prototype is a physical asset and is in scope

Q-ct-sec-04: b -- the policy is fine; the API does not comply
why-not: a = the policy covers customer data in transit on every channel
why-not: c = it says customer data in transit, which includes the API
why-not: d = the policy is not limited to the web site

Q-ct-sec-05: d -- alignment gives authority and purpose
why-not: a = policies do not list tools
why-not: b = the risk assessment is still needed
why-not: c = the policy comes first and guides the tests

Q-ct-sec-06: b -- testing is one of the means of assurance
why-not: a = reversed
why-not: c = assurance is wider than testing
why-not: d = assurance covers information in every form

Q-ct-sec-07: c -- the objective derives from the injection vulnerability
why-not: a = derives from a disclosure risk
why-not: b = derives from an authentication risk
why-not: d = derives from a transport risk

Q-ct-sec-08: b -- effort follows the value and the confidentiality of the asset
why-not: a = reverses the order of the asset values
why-not: c = uniform effort ignores the different values
why-not: d = the confidential addresses also need tests

Q-ct-sec-09: b -- operations benefit from fewer incidents
why-not: a = evidence for the regulator is a benefit to the hospital, not to the developers
why-not: c = the regulator gains assurance, not savings
why-not: d = that benefits the developers; patients benefit from protected data

Q-ct-sec-10: a -- the server was missing from the asset list
why-not: b = does not explain a forgotten server
why-not: c = the policy is not the cause
why-not: d = the failed server was out of scope

Q-ct-sec-11: c -- tests the access-control risk named in the stem
why-not: a = a malware control, not the described risk
why-not: b = a confidentiality control at rest, not the described risk
why-not: d = a link-lifetime control, not the described risk

Q-ct-sec-12: d -- a wait just beyond the limit shows that the session ended
why-not: a = at fourteen minutes the session is still valid
why-not: b = the opposite of the policy
why-not: c = the session is not inactive, so it stays valid

Q-ct-sec-13: b -- i, ii and iii are true
why-not: a = ii is true and iv is false: a shared live server is not acceptable
why-not: c = iv and v are false
why-not: d = iv and v are false

Q-ct-sec-14: a -- results are not known in advance
why-not: b = needed
why-not: c = needed
why-not: d = needed

Q-ct-sec-15: b -- names the main weaknesses of the plan
why-not: a = adds scope without a basis
why-not: c = increases the risk of damage
why-not: d = more of the same without a basis

Q-ct-sec-16: a -- covers all four aspects
why-not: b = underrates the extent; hiding errors is not a remedy
why-not: c = a different nature and an underrated impact
why-not: d = a different nature and an underrated extent and impact

Q-ct-sec-17: c -- not a reason given
why-not: a = a reason given
why-not: b = a reason given
why-not: d = a reason given

Q-ct-sec-18: a -- a requirement must be testable
why-not: b = it gives no detail at all
why-not: c = security requirements belong in the requirements
why-not: d = the policy does not remove the need for a testable requirement

Q-ct-sec-19: b -- forwarding unvalidated text and a plain-file token
why-not: a = neither is described in the design
why-not: c = performance matters, not in this security assessment
why-not: d = the unvalidated forwarding is a deficiency too

Q-ct-sec-20: a,c -- found by structural testing and fuzzing; found by review and static analysis
why-not: b = a behaviour, not a code vulnerability
why-not: d = a human factor
why-not: e = a network configuration

Q-ct-sec-21: a -- tests rejection of invalid input
why-not: b = tests authorization, not input validation
why-not: c = tests transport encryption
why-not: d = tests rate limiting

Q-ct-sec-22: b -- 12 / 40 = 30%
why-not: a = absence of failures does not show adequacy
why-not: c = the shortfall is in coverage, not in the tool
why-not: d = 12 of 40 abuse cases do not show it
calc: 12 / 40 * 100

Q-ct-sec-23: c -- tests the security of the interface
why-not: a = an input test of a page, not of the interface
why-not: b = a storage test, not an interface test
why-not: d = an authentication test, not an interface test

Q-ct-sec-24: a -- tests the access control between customers
why-not: b = tests authentication
why-not: c = tests input handling
why-not: d = tests session handling

Q-ct-sec-25: d -- a change can break controls elsewhere
why-not: a = the change can affect other controls
why-not: b = even cosmetic changes can break controls
why-not: c = covers one page and not the end-to-end behaviour

Q-ct-sec-26: b -- increases the attack surface
why-not: a = a hardening measure
why-not: c = a hardening measure
why-not: d = a hardening measure

Q-ct-sec-27: b -- tests whether the hardening measures hold
why-not: a = tests the application, not the hardening
why-not: c = a performance test
why-not: d = a document review shows no effectiveness

Q-ct-sec-28: a -- the definition
why-not: b = reversed
why-not: c = authorization is checked for every request
why-not: d = neither definition is correct

Q-ct-sec-29: b -- tests what a user may do
why-not: a = tests authentication
why-not: c = tests input validation
why-not: d = tests the protection of the login page

Q-ct-sec-30: a -- 1 = B; 2 = D; 3 = A; 4 = C
why-not: b = wrong pairs: 1-D (should be 1-B), 2-B (should be 2-D)
why-not: c = wrong pairs: 3-C (should be 3-A), 4-A (should be 4-C)
why-not: d = wrong pairs: 2-A (should be 2-D), 3-D (should be 3-A)

Q-ct-sec-31: d -- the setting is a configuration matter
why-not: a = tests the certificate, not the protocol settings
why-not: b = a code matter
why-not: c = a design matter, not the server setting

Q-ct-sec-32: c -- i, ii and iii are true
why-not: a = iv is false: the rule set denies by default
why-not: b = iv is false
why-not: d = v is false: hosts still need hardening

Q-ct-sec-33: b -- tests evasion, the real measure of effectiveness
why-not: a = plain attacks are the easy case
why-not: c = a maintenance check, not effectiveness
why-not: d = a performance measurement

Q-ct-sec-34: d -- both methods are used
why-not: a = file names do not reveal malware
why-not: b = that is allow-listing, not scanning
why-not: c = blocking is not scanning

Q-ct-sec-35: c -- behaviour must be tested too
why-not: a = correct
why-not: b = correct
why-not: d = correct

Q-ct-sec-36: b -- each discovery gets its countermeasure
why-not: a = does not remove the exposure
why-not: c = leaves the discoveries in place
why-not: d = the host and the open port stay exposed

Q-ct-sec-37: a -- known flaw, standard tool, visible slogan
why-not: b = no theft or demand
why-not: c = nothing points to inside knowledge
why-not: d = espionage would be hidden

Q-ct-sec-38: b -- 1 = B; 2 = C; 3 = A; 4 = D
why-not: a = wrong pairs: 1-C (should be 1-B), 2-B (should be 2-C)
why-not: c = wrong pairs: 3-D (should be 3-A), 4-A (should be 4-D)
why-not: d = wrong pairs: 2-A (should be 2-C), 3-C (should be 3-A)

Q-ct-sec-39: a -- turns the result into learning
why-not: b = blame discourages reporting
why-not: c = generic and ignores the result
why-not: d = measures, but does not raise awareness

Q-ct-sec-40: c -- results go to those who need to know
why-not: a = wider than the need to know
why-not: b = wider than the need to know
why-not: d = wider than the need to know

Q-ct-sec-41: a,b -- correct; correct
why-not: c = they need more
why-not: d = it should be asked
why-not: e = data needs timely controls

Q-ct-sec-42: c -- the standard contrast
why-not: a = reversed
why-not: b = dynamic tools also find vulnerabilities
why-not: d = mixed up the targets

Q-ct-sec-43: a -- matches the API and the encryption policy
why-not: b = tools for web pages, but the system has no front end
why-not: c = performance tools, not security tools
why-not: d = security tools, but none fits an API with an encryption policy

Q-ct-sec-44: d -- i, ii and iii are true
why-not: a = v is false: imposed standards are binding
why-not: b = iv is false: deviations must be documented
why-not: c = iv is false

Q-ct-sec-45: b -- should marks an optional task
why-not: a = correct
why-not: c = correct
why-not: d = correct
