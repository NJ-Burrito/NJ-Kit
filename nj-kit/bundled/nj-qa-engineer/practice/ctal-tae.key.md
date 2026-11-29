# CTAL-TAE practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.


Q-ctal-tae-01: c -- the syllabus lists cost and maintenance as the limits of automation
why-not: a = a benefit of automation, not an answer to a claim about cost
why-not: b = a benefit of automation, not an answer to a claim about cost
why-not: d = a benefit of automation, not an answer to a claim about cost

Q-ctal-tae-02: a -- the Agile model allows automation within the sprint across levels
why-not: b = deployment practice, not the placement of test automation
why-not: c = a development practice at the unit level only
why-not: d = a manual technique, not automation

Q-ctal-tae-03: d -- the team and the SUT language both count
why-not: a = cost and reports matter, but they do not fit the team to the SUT
why-not: b = browser coverage and speed do not address the skills gap
why-not: c = community and support help, but the skills and the SUT language come first

Q-ctal-tae-04: b -- interfaces to act on the SUT, such as UI elements, function calls or protocols
why-not: a = interfaces that show what the SUT does are present
why-not: c = that is the documentation of components and interfaces
why-not: d = a quality of the testware, not a testability aspect of the SUT

Q-ctal-tae-05: a -- each description fits its environment
why-not: b = build and integration are swapped
why-not: c = integration and pre-production are swapped
why-not: d = pre-production and production are swapped

Q-ctal-tae-06: b -- checks run while users interact, limiting the exposure
why-not: a = pre-production has no real users
why-not: c = the build environment is not used by real users
why-not: d = a local environment is not used by real users

Q-ctal-tae-07: c -- the analysis points to the API first and an emulation of the gateway
why-not: a = the UI is redesigned every quarter, and test environments cannot reach the gateway
why-not: b = the stable API covers most business rules, and the components are not the gap
why-not: d = a full UI regression on every commit is costly with a redesigned UI and two coders

Q-ctal-tae-08: c -- 4 x 4 + 5 x 5 + 2 x 3 = 47, 47/60 = 78%; the syllabus asks for the table and a demonstration
why-not: a = 11 is the unweighted sum of the scores (4 + 5 + 2), and prices are not what the findings add
why-not: b = prices are not what the findings add; the syllabus asks for a demonstration
why-not: d = 11 is the unweighted sum of the scores, not the weighted score
calc: 4*4+5*5+2*3

Q-ctal-tae-09: d -- adaptors connect the TAF to the SUT
why-not: a = optional, from a test model
why-not: b = defines the tests
why-not: c = runs the tests with logging and reporting

Q-ctal-tae-10: c -- not a part of the design of the automation
why-not: a = part of the design
why-not: b = part of the design
why-not: d = part of the design

Q-ctal-tae-11: a -- test scripts must call only the business logic layer
why-not: b = CartPage.py depends on the SUT, so it is business logic
why-not: c = the layering forbids the direct call
why-not: d = core libraries do not call scripts

Q-ctal-tae-12: a -- structured scripting fits this, at the price of skills and investment
why-not: b = ii is wrong: recordings are hard to maintain and scale
why-not: c = both are wrong
why-not: d = iv is wrong: linear scripting has no custom libraries

Q-ctal-tae-13: a -- the same script runs with many data rows
why-not: b = keywords suit reusable actions, not one flow with many data rows
why-not: c = capture/playback is a fit only for small scale; data rows would be duplicated
why-not: d = TDD is a development practice, not a way to run one flow with many data rows

Q-ctal-tae-14: d -- a UI change becomes a one-place edit
why-not: a = the singleton controls the number of driver instances, not locators
why-not: b = a facade simplifies calls, but locators stay in many places
why-not: c = the flow model organises sequences; it does not keep locators in one place

Q-ctal-tae-15: a -- clean-code ideas support maintainability
why-not: b = this supports speed, not maintainability
why-not: c = this supports failure analysis
why-not: d = this supports automation of the run

Q-ctal-tae-16: b,d -- they keep the code consistent and clean; patterns support maintainability
why-not: a = an agreed branching strategy is the supporting practice
why-not: c = logging supports maintenance
why-not: e = hardcoding affects maintainability negatively

Q-ctal-tae-17: d -- pilot guidelines
why-not: a = that is the rollout after the pilot
why-not: b = that belongs to tool selection
why-not: c = that is work after a successful pilot

Q-ctal-tae-18: d -- pinning versions stops the overnight updates, and a higher level for failing tests gives a useful message
why-not: a = a snapshot restores a device but does not stop the update, and a central server does not add detail
why-not: b = a central server collects logs but does not add detail to "FAILED"
why-not: c = a snapshot does not stop the update from breaking the tests

Q-ctal-tae-19: a -- they are central to CI
why-not: b = component tests come before the system tests, not after
why-not: c = they are fast and belong in each build, not only in a nightly run
why-not: d = production monitoring is not where component tests run

Q-ctal-tae-20: a -- the deployment phase allows rollback; a separate pipeline is flexible but not a gate
why-not: b = ii is wrong: a rerun needs a redeploy
why-not: c = both are wrong
why-not: d = iv is wrong: a rollback needs a manual step

Q-ctal-tae-21: c -- releasing testware with the SUT version by tags or branches
why-not: a = that is the other way to match testware and releases
why-not: b = not a configuration management purpose
why-not: d = not its purpose

Q-ctal-tae-22: a -- the SUT's code is not testware
why-not: b = configured testware item
why-not: c = configured testware item
why-not: d = configured testware item

Q-ctal-tae-23: b -- the consumer states what it expects
why-not: a = in the provider-driven form the provider publishes the contract
why-not: c = schema validation does not capture what the consumer expects
why-not: d = a stub tests the consumer; it does not make the provider verify

Q-ctal-tae-24: c -- the stated benefit of contract testing
why-not: a = contract testing exists to make changes visible to the consumers
why-not: b = contract tests run without deploying all consumers
why-not: d = documentation is not generated by contract tests

Q-ctal-tae-25: a -- evidence for the SUT defect and a way to follow the request
why-not: b = it shows the UI side only; the services behind it are not linked
why-not: c = it shows the call but not the UI step or a link between the services
why-not: d = it shows the UI but not the services behind it

Q-ctal-tae-26: d -- log content from the syllabus
why-not: a = this belongs to run information, not the log of each test
why-not: b = this is data for the test run
why-not: c = this belongs to a report

Q-ctal-tae-27: b -- many seemingly real failures at once point to the environment
why-not: a = the same text in unrelated features points to a connection, not to a code change
why-not: c = a refused connection is not a data fault
why-not: d = a refused connection is not a timing fault

Q-ctal-tae-28: c -- reports are published to all stakeholders with a view for each
why-not: a = the views are swapped and access is limited
why-not: b = the views are swapped
why-not: d = one figure does not serve both audiences

Q-ctal-tae-29: a -- the verification list of the syllabus
why-not: b = a regression run does not verify the tool setup
why-not: c = a manual install and a SUT check leave the environment unverified
why-not: d = a smoke test of the SUT does not verify the automation environment

Q-ctal-tae-30: d -- non-functional checks of the TAF
why-not: a = this checks the product, not the framework
why-not: b = reviews do not cover the non-functional aspects of the framework
why-not: c = a demonstration does not verify the framework

Q-ctal-tae-31: b -- repeatability matters for the active suite
why-not: a = marking a known failure keeps the noise in the suite
why-not: c = reruns hide the problem
why-not: d = a separate job keeps the test in the active suite

Q-ctal-tae-32: a -- a tightly coupled TAS can change the behaviour it observes
why-not: b = that concerns non-deterministic tests
why-not: c = that concerns the SUT's design for testing
why-not: d = that links tests to requirements

Q-ctal-tae-33: c -- missing assertions give inconclusive results
why-not: a = the test ran against the broken SUT, so a later breakage is not the finding
why-not: b = a wrong expected value would normally fail on a correct SUT, so it is not the most likely finding
why-not: d = a deployment error is possible but is not the most likely finding

Q-ctal-tae-34: a -- the syllabus example of what the scan catches
why-not: b = the automation code is software and can be scanned too
why-not: c = static analysis finds it without running the script
why-not: d = an environment test does not read the script

Q-ctal-tae-35: d -- the test histogram identifies fragile test cases, which are then refactored
why-not: a = an intermittent failure rate of 40% is not stable
why-not: b = a performance trend is a different pattern (a test that passes but takes longer each run)
why-not: c = alternating results point to a fragile test, not to a defect in the SUT

Q-ctal-tae-36: d -- the failure rate is 4 / 10 and scattered failures point to fragility
why-not: a = 60% is the pass rate and scattered failures are a sign of fragility
why-not: b = 60% is the pass rate, not the failure rate
why-not: c = scattered failures call for action
calc: 4/10*100

Q-ctal-tae-37: b -- recommendations on waits, setup and execution
why-not: a = UI logins and a serial run keep the cost the suite already has
why-not: c = longer fixed pauses and a serial run add to the run time
why-not: d = longer pauses and UI logins add to the run time

Q-ctal-tae-38: c -- pilot and impact analysis before a core-library upgrade
why-not: a = the vendor's examples do not exercise the team's scripts
why-not: b = a production team would carry the risk; a pilot with samples is cheaper
why-not: d = a full run for every team is slow and does not give an impact analysis

Q-ctal-tae-39: a -- incremental change, limited run, then full regression
why-not: b = running everything at once and revising every caller wastes effort
why-not: c = two versions double the maintenance
why-not: d = failing scripts should be revised, not retired

Q-ctal-tae-40: b -- uses of tools named by the syllabus
why-not: a = not a tool use in the syllabus
why-not: c = not a use
why-not: d = not a use
