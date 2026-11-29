# CT-AcT practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.


Q-ct-act-01: b -- the analyst first understands the overall goals, then describes the specific needs, and only then elicits the requirements
why-not: a = the needs come after the goals, not before
why-not: c = this reverses the order, from the detailed requirement back to the goal
why-not: d = the requirements are elicited last, after the needs

Q-ct-act-02: b -- the criterion says what is true or false, the test case says how to verify it
why-not: a = Y has steps and data; a charter has none
why-not: c = Y is a procedure, not a story
why-not: d = X is a true-or-false statement, not a story

Q-ct-act-03: c -- vague wording invites different readings
why-not: a = a likely consequence
why-not: b = a likely consequence
why-not: d = a likely consequence

Q-ct-act-04: a -- the analyst helps with late-stage test work
why-not: b = planning comes earlier; the described work is implementation
why-not: c = analysis and design come earlier; the described work is implementation
why-not: d = monitoring and control is a management task, not scripts and data

Q-ct-act-05: a -- joint risk analysis drives the order of the test cases
why-not: b = good practice, but it does not rank the test cases
why-not: c = builds understanding but does not set priorities
why-not: d = a later activity that does not decide the order of writing

Q-ct-act-06: a -- i, ii and iii are true
why-not: b = iv is false: BDD writes the tests during requirements work, before the code
why-not: c = iv and v are false: ATDD allows textual or graphic forms
why-not: d = iv and v are false, and ii and iii are true

Q-ct-act-07: a -- measurable, says what, and includes a non-functional criterion
why-not: b = prescribes the solution
why-not: c = vague, not true or false
why-not: d = vague about the conditions and the result; not measurable

Q-ct-act-08: b,d -- measurable, says what, and covers a security aspect; precise, measurable and concise
why-not: a = prescribes the solution
why-not: c = vague, not true or false
why-not: e = vague and not measurable

Q-ct-act-09: b -- all four pairs correct
why-not: a = 1 and 2 are swapped
why-not: c = 3 and 4 are swapped
why-not: d = 1 and 3 are swapped

Q-ct-act-10: c -- a unit-level technique that the syllabus does not name for acceptance
why-not: a = one of the named approaches
why-not: b = one of the named approaches
why-not: d = one of the named approaches

Q-ct-act-11: b -- a user action, independent of the screen
why-not: a = tied to a UI element and its position
why-not: c = tied to the form layout
why-not: d = names the technical solution

Q-ct-act-12: d -- a scenario outline with an examples table covers many data rows with one scenario
why-not: a = separate feature files repeat the scenario instead of using the examples table
why-not: b = a plain scenario holds one data case, not a table of rows
why-not: c = one examples row holding all the addresses is not one data row per address

Q-ct-act-13: b -- time box and charter, learning while testing
why-not: a = real users in their own environment, no charter
why-not: c = test cases derived from each criterion
why-not: d = tests follow the workflows of the business

Q-ct-act-14: d -- charter and time box
why-not: a = supports requirements-based testing
why-not: b = supports business process-based testing
why-not: c = scripted testing, not exploratory

Q-ct-act-15: d -- gives measurable coverage of the criteria
why-not: a = no measurable coverage of each criterion
why-not: b = covers workflows, not every criterion
why-not: c = more users do not give systematic coverage

Q-ct-act-16: a -- defects in varied real configurations
why-not: b = a benefit of requirements-based testing
why-not: c = a feature of alpha testing
why-not: d = the purpose of contract acceptance testing

Q-ct-act-17: b -- one gateway for stock, one for payment and one for the delivery address (3)
why-not: a = counts a place where paths rejoin as well
why-not: c = counts every decision and every rejoin
why-not: d = counts one rejoin as a decision
calc: 3

Q-ct-act-18: d -- two delivery types times three weight bands (2 * 3 = 6)
why-not: a = 2 to the power 3 instead of 2 times 3
why-not: b = 2 + 3: adds the values instead of multiplying them
why-not: c = doubles the product, counting each rule twice
calc: 2 * 3

Q-ct-act-19: a -- six tests for the rules (spread over the two paths) plus one for each remaining path (6 + 2)
why-not: b = runs every rule on every path (6 * 4)
why-not: c = forgets the two paths without the rule task
why-not: d = adds all four paths to the six rules (6 + 4)
calc: 6 + 2

Q-ct-act-20: b -- the criterion "all paths" needs one test per path, so four paths need four tests
why-not: a = two tests leave two paths unexercised
why-not: c = a test follows one path, so doubling the paths is not needed
why-not: d = one test cannot exercise four different paths

Q-ct-act-21: c -- diagrams should stay simple, with sub-processes
why-not: a = a good practice
why-not: b = a good practice
why-not: d = a good practice

Q-ct-act-22: d -- i, ii and iii are true
why-not: a = iv is false
why-not: b = v is false
why-not: c = v is false and iii is also true

Q-ct-act-23: c -- the model serves as shared test design
why-not: a = models complement criteria, they do not replace them
why-not: b = not the purpose of the model in ATDD
why-not: d = ATDD works before the build, not afterwards

Q-ct-act-24: c -- models help to decide regression tests when requirements change
why-not: a = the model does not find defects; tests do
why-not: b = models do not update tests by themselves
why-not: d = the review remains necessary

Q-ct-act-25: b -- the three belong under performance efficiency
why-not: a = reliability covers maturity, availability, fault tolerance and recoverability
why-not: c = portability covers adaptability, installability and replaceability
why-not: d = maintainability covers analyzability, modifiability and testability

Q-ct-act-26: b,d -- a security sub-characteristic; a security sub-characteristic
why-not: a = belongs to performance efficiency
why-not: c = belongs to performance efficiency
why-not: e = belongs to performance efficiency

Q-ct-act-27: d -- effectiveness, efficiency, satisfaction, freedom from risk and context coverage are quality in use
why-not: a = a product quality characteristic
why-not: b = a product quality characteristic
why-not: c = a product quality characteristic

Q-ct-act-28: a -- environment, noise and gloves describe the context of use
why-not: b = it compares the product with competing products
why-not: c = it describes who the users are, not where and how they work
why-not: d = it describes what the users do, not the surroundings

Q-ct-act-29: c -- all four pairs correct
why-not: a = 1 and 2 are swapped
why-not: b = 3 and 4 are swapped
why-not: d = 2 and 3 are swapped

Q-ct-act-30: a -- the test simulates a workload with tools and compares measured response times with pre-defined requirements
why-not: b = a manual impression is not a measurement against a requirement
why-not: c = the test runs the system; it does not estimate from code
why-not: d = the target is pre-defined, not set after the results

Q-ct-act-31: b -- it states concurrent users, a scenario and an expected response time
why-not: a = it would state the perceived response time of a single user
why-not: c = it would state resources such as bandwidth, CPU and caching
why-not: d = it names no security aspect

Q-ct-act-32: a -- an unmeasurable requirement can be neither accepted nor rejected
why-not: b = acceptance still needs its own criteria and tests
why-not: c = installing a tool does not show that the requirement is met
why-not: d = they complement the functional criteria, they do not replace them

Q-ct-act-33: b -- principled negotiation: people, interests, objective criteria
why-not: a = positional bargaining
why-not: c = a vote ignores the objective criterion
why-not: d = authority replaces interests and criteria

Q-ct-act-34: c -- role playing builds mutual understanding
why-not: a = information without conversation
why-not: b = it blocks open talk and trust
why-not: d = it creates blame, not trust

Q-ct-act-35: a -- the analyst traces the model
why-not: b = the test follows the criterion, not the code
why-not: c = fixing code is a developer task
why-not: d = the criterion is unsatisfied, so it is a defect

Q-ct-act-36: a -- the syllabus split of the joint analysis
why-not: b = roles swapped
why-not: c = the developer does not judge business impact
why-not: d = the tester finds the failures; the analyst does not analyse code

Q-ct-act-37: c -- no critical defects, workarounds communicated
why-not: a = three known errors exist
why-not: b = no critical defects are open
why-not: d = support already has the workarounds

Q-ct-act-38: a -- what a stakeholder report needs
why-not: b = too detailed for the audience
why-not: c = no interpretation for the audience
why-not: d = a good report gives a recommendation

Q-ct-act-39: d -- traceability supports coverage analysis
why-not: a = a development measure, not acceptance QA
why-not: b = defect counts are not coverage
why-not: c = adjusting estimates afterwards is not QA

Q-ct-act-40: c -- named in the syllabus
why-not: a = a developer tool category, not named for acceptance testing
why-not: b = a tool category for performance testing, not named here
why-not: d = a tool category for component testing, not named here