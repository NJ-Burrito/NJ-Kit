# CTFL practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.


Q-ctfl-01: b,e -- a typical objective of testing; a typical objective of testing
why-not: a = that is debugging, a separate activity
why-not: c = a test completion task, not an objective of testing
why-not: d = a design activity, not an objective of testing

Q-ctfl-02: a -- process-oriented and preventive
why-not: b = product-oriented and corrective, for example testing
why-not: c = finding and removing the cause of a failure
why-not: d = testing after a change to a system in operation

Q-ctfl-03: d -- a root cause is a situation behind the error
why-not: a = that is the defect
why-not: b = that is the failure
why-not: c = that is the error

Q-ctfl-04: d -- repeating the same tests makes them less effective at finding new defects
why-not: a = the stem says nothing about defects concentrating in specific modules
why-not: b = the point here is the declining value of repeated tests, not the size of the input space
why-not: c = true in general, but it does not explain why this fixed suite stopped finding defects

Q-ctfl-05: a -- 1 = B; 2 = D; 3 = A; 4 = C
why-not: b = wrong pairs: 1-A (should be 1-B), 2-B (should be 2-D), 3-C (should be 3-A), 4-D (should be 4-C)
why-not: c = wrong pairs: 1-A (should be 1-B), 2-B (should be 2-D), 3-D (should be 3-A)
why-not: d = wrong pairs: 2-C (should be 2-D), 4-D (should be 4-C)

Q-ctfl-06: a -- logs are produced by test execution, not implementation
why-not: b = created in implementation
why-not: c = created in implementation
why-not: d = prepared in implementation

Q-ctfl-07: a -- the effect described in the story
why-not: b = a benefit, not what the story describes
why-not: c = a benefit, not what the story describes
why-not: d = a real drawback, but not the one described

Q-ctfl-08: d -- it finds the cause of the failure and removes it
why-not: a = it triggers the failure or finds the defect
why-not: b = it would be the tester re-running the failed test
why-not: c = it would look for side effects elsewhere

Q-ctfl-09: c -- testers should review work products as soon as drafts are available
why-not: a = a good practice in every lifecycle
why-not: b = a good practice in every lifecycle
why-not: d = a good practice in every lifecycle

Q-ctfl-10: c -- TDD drives the code with component tests written first
why-not: a = ATDD derives tests from the acceptance criteria
why-not: b = BDD expresses behaviour in natural-language examples
why-not: d = not a test-first approach to coding

Q-ctfl-11: d -- i, ii and v are true False: iii (frequent change makes regression automation more important); iv (testers join requirements reviews and test design early).
why-not: a = iii is false
why-not: b = iii and iv are false
why-not: c = iv is false

Q-ctfl-12: d -- it focuses on the interfaces and interaction between components
why-not: a = it tests a component in isolation, not the interaction of two
why-not: b = it addresses the behaviour of the whole system
why-not: c = it validates readiness for deployment from the stakeholders' view

Q-ctfl-13: a -- it checks that the original defect has been fixed
why-not: b = it would run other tests to find side effects of the fix
why-not: c = it is triggered by modifications, migrations or retirement
why-not: d = it designs and executes tests at the same time

Q-ctfl-14: b -- it happens before the system is in operation
why-not: a = a modification of the operational environment
why-not: c = a migration
why-not: d = a modification of a system in operation

Q-ctfl-15: d -- a work product that can be read and reviewed
why-not: a = observable only by running the software
why-not: b = observable only by running the software
why-not: c = observable only by running the software

Q-ctfl-16: c -- 1 = B; 2 = C; 3 = A; 4 = D
why-not: a = wrong pairs: 1-A (should be 1-B), 2-B (should be 2-C), 3-C (should be 3-A)
why-not: b = wrong pairs: 1-A (should be 1-B), 2-B (should be 2-C), 3-D (should be 3-A), 4-C (should be 4-D)
why-not: d = wrong pairs: 3-D (should be 3-A), 4-A (should be 4-D)

Q-ctfl-17: c -- visible by reading or analysing the code, without running it
why-not: a = needs the software to run
why-not: b = needs the software to run
why-not: d = needs the software to run

Q-ctfl-18: b -- i and iv are true False: ii (an informal review has no defined process or formal output); iii (the author must not act as leader, reader or scribe in an inspection); v (individual preparation is required in an inspection).
why-not: a = ii and v are false: an informal review has no defined process, and preparation is required in an inspection
why-not: c = ii and iii are false
why-not: d = iii and v are false

Q-ctfl-19: b -- it is based on the internal structure of the code
why-not: a = it would be based on requirements and behaviour
why-not: c = it would rely on the knowledge of the tester
why-not: d = it would examine the code without running tests

Q-ctfl-20: a -- line 6 is not executed (7 of 8 statements); the true outcome of line 5 is not taken (3 of 4 branches)
why-not: b = only the second test was counted
why-not: c = every line was assumed to run
why-not: d = the two metrics were swapped
calc: 7/8*100

Q-ctfl-21: c -- a defect of omission leaves no code to cover
why-not: a = a strength of white-box testing
why-not: b = a strength of white-box testing
why-not: d = a strength of white-box testing

Q-ctfl-22: a -- tests are designed to provoke listed errors, defects and failures (a fault attack)
why-not: b = it has no pre-designed list of attacks and is guided by a charter
why-not: c = a checklist lists conditions to verify, not errors to provoke
why-not: d = it divides data into partitions and does not use defect history

Q-ctfl-23: b -- tests follow a maintained high-level list of conditions
why-not: a = it designs tests to attack a list of likely errors
why-not: c = it designs and runs tests together in a session with a charter
why-not: d = it divides data into partitions

Q-ctfl-24: d -- a verification list of rules
why-not: a = scenario-oriented (Given/When/Then)
why-not: b = a user story, not acceptance criteria
why-not: c = a free-form criterion in a custom format

Q-ctfl-25: c -- the tests cover 4 of the 5 partitions; the partition above 1000 is not covered
why-not: a = 3 of 5 partitions would be right if one of the four tests were counted twice or lost
why-not: b = 4 of 6: one partition too many was assumed
why-not: d = the invalid partition above 1000 was forgotten
calc: 4/5*100

Q-ctfl-26: b -- 19, 20, 21, 79, 80, 81
why-not: a = that is the 2-value set (19, 20, 80, 81)
why-not: c = each boundary was counted with four values
why-not: d = all four edges of the three partitions were taken with three values each

Q-ctfl-27: b -- columns 5 and 6 (coupon entered by a non-member) are infeasible, leaving 6
why-not: a = that is a minimised table, not the full table of feasible columns
why-not: c = only one infeasible column was removed
why-not: d = the infeasible columns were not removed

Q-ctfl-28: c -- pay and ship; cancel from Cart; pay and cancel from Paid
why-not: a = one test cannot reach both Shipped and Cancelled, because both are end states
why-not: b = that is the number of end states; the Paid to Cancelled transition would be missed
why-not: d = that is the number of valid transitions, but one test can cover two of them

Q-ctfl-29: d -- derived from AC2: invalid situation, expected refusal
why-not: a = a positive test derived from AC1
why-not: b = a non-functional test derived from AC3
why-not: c = not derived from any of the three criteria

Q-ctfl-30: c -- 4 x 3 = 12
why-not: a = that is the likelihood alone
why-not: b = the two values were added instead of multiplied
why-not: d = the scale maximum 5 was used for the likelihood: 5 x 3 = 15
calc: 4*3

Q-ctfl-31: b -- defects are results of execution, reported in defect reports and progress reports
why-not: a = part of a test plan
why-not: c = part of a test plan
why-not: d = part of a test plan

Q-ctfl-32: a -- a postcondition that says an activity is done
why-not: b = a precondition for starting an activity
why-not: c = a reason for testing, not a stopping rule
why-not: d = something to be tested, derived in test analysis

Q-ctfl-33: c -- a high risk level justifies more thorough testing and an early start
why-not: a = too little for a high risk level
why-not: b = risk level sets the order: high risks first
why-not: d = it adds nothing for the new risk

Q-ctfl-34: a,d -- mitigation: testers with the right experience for the risk type; mitigation: appropriate techniques and coverage levels
why-not: b = risk identification, not mitigation by testing
why-not: c = risk monitoring, not mitigation by testing
why-not: e = risk transfer, not mitigation by testing

Q-ctfl-35: a -- it summarises the testing at the end, with residual risks and deviations
why-not: b = it reports during the work, on progress against the plan
why-not: c = it describes one failure so that it can be reproduced
why-not: d = it records the execution of tests and their outcomes

Q-ctfl-36: b -- (3 + 4 x 9 + 27) / 6 = 11
why-not: a = that is the most likely value alone
why-not: c = that is the plain average of the three values
why-not: d = that is the midpoint of the optimistic and pessimistic values
calc: (3+4*9+27)/6

Q-ctfl-37: b -- T1 (12) and T3 (6) are executable first; then T4 (15) and T3; then T3 unlocks T2
why-not: a = risk order only, ignoring the dependencies
why-not: c = T2 is pulled forward although T1 is executable and has a higher risk than T3
why-not: d = the lowest-risk executable test was run first

Q-ctfl-38: d -- the report says what happened but not what should have happened
why-not: a = not needed at reporting time; debugging finds it later
why-not: b = present in the report
why-not: c = present in the report

Q-ctfl-39: c -- the risk named in the story
why-not: a = a real risk, not the one in the story
why-not: b = a real risk, not the one in the story
why-not: d = a real risk, not the one in the story

Q-ctfl-40: b -- it generates load and measures response times
why-not: a = it manages tests, results and their links to requirements
why-not: c = it analyses code and models without running them
why-not: d = it measures how much of the code the tests exercise

Q-ctfl-41: a -- an advantage named in the syllabus
why-not: b = that is an advantage of independence of testing
why-not: c = that is an advantage of DevOps
why-not: d = that is shift left

Q-ctfl-42: a -- that is debugging, a separate activity
why-not: b = a typical test objective
why-not: c = a typical test objective
why-not: d = a typical test objective

Q-ctfl-43: d -- the reason shown in the story
why-not: a = a valid reason, but not the one shown
why-not: b = a valid reason, but not the one shown
why-not: c = a valid reason, but not the one shown

Q-ctfl-44: a -- fixing defects does not make a product useful
why-not: b = the stem says nothing about where defects were found
why-not: c = the stem is about fitness for use, not about when defects were found
why-not: d = true in general, but it does not explain this rejection

Q-ctfl-45: a -- regulated domains ask for evidence of testing
why-not: b = a context factor, but it does not explain the documentation gap
why-not: c = a context factor, but it does not explain the documentation gap
why-not: d = a context factor, but it does not explain the documentation gap

Q-ctfl-46: c,e -- a benefit: a changed requirement points to the affected tests; a benefit: untested requirements become visible
why-not: a = a benefit of test automation
why-not: b = a benefit of independent testing
why-not: d = a benefit of static analysis

Q-ctfl-47: d -- management covers planning, monitoring, control and completion; testing covers analysis, design, implementation and execution
why-not: a = the roles are swapped
why-not: b = Maya's tasks are testing tasks
why-not: c = Dana's tasks are test management tasks

Q-ctfl-48: a -- constructive communication
why-not: b = the sentence does not show a lack of domain knowledge
why-not: c = the sentence does not show a lack of technical knowledge
why-not: d = the sentence does not show a lack of curiosity

Q-ctfl-49: b -- tests (examples of behaviour) are written before the code
why-not: a = a practice of merging and building often, not test-first
why-not: c = tests are designed while they are executed
why-not: d = a way of prioritising tests, not a development approach

Q-ctfl-50: d -- a good practice in every lifecycle
why-not: a = too late to find problems early
why-not: b = too late to find problems early
why-not: c = too late to find problems early

Q-ctfl-51: c -- the effect named in the story
why-not: a = an effect of DevOps, not the one in the story
why-not: b = an effect of DevOps, not the one in the story
why-not: d = an effect of DevOps, not the one in the story

Q-ctfl-52: d -- testing earlier in the lifecycle, expected to save effort and cost later
why-not: a = testing moves to production
why-not: b = earlier tests are re-run to check for side effects of changes
why-not: c = the changes made after release are tested

Q-ctfl-53: b -- the benefit named in the story
why-not: a = a listed benefit, not the one in the story
why-not: c = a listed benefit, not the one in the story
why-not: d = a listed benefit, not the one in the story

Q-ctfl-54: b -- 1 = B; 2 = A; 3 = C; 4 = D
why-not: a = wrong pairs: 1-A (should be 1-B), 2-B (should be 2-A)
why-not: c = wrong pairs: 1-A (should be 1-B), 2-B (should be 2-A), 3-D (should be 3-C), 4-C (should be 4-D)
why-not: d = wrong pairs: 3-D (should be 3-C), 4-C (should be 4-D)

Q-ctfl-55: a -- avoids rework and missed deadlines
why-not: b = feedback does not reduce who must take part
why-not: c = feedback often leads to changes, which are then communicated early
why-not: d = feedback does not replace the reviews

Q-ctfl-56: d -- a success factor named in the syllabus
why-not: a = checklists should address the main risks of the work product
why-not: b = reviews are most useful on early drafts
why-not: c = a positive experience for the author is a success factor

Q-ctfl-57: a -- the value shown in the story
why-not: b = a value of static testing, but not the one shown
why-not: c = a value of static testing, but not the one shown
why-not: d = a value of static testing, but not the one shown

Q-ctfl-58: b -- reviewers examine the work product on their own and note potential defects, recommendations and questions
why-not: a = the work product, scope and roles are explained to the participants
why-not: c = the potential defects are discussed, analysed and prioritised
why-not: d = defect reports are created and the work product is corrected

Q-ctfl-59: c -- white-box techniques work on the internal structure
why-not: a = that characterises black-box techniques
why-not: b = that characterises experience-based techniques
why-not: d = that characterises black-box techniques

Q-ctfl-60: a -- executable statements exercised divided by all executable statements
why-not: b = decision outcomes exercised divided by all decision outcomes
why-not: c = requirements with at least one test divided by all requirements
why-not: d = defects found by testing divided by all known defects

Q-ctfl-61: b -- branch coverage subsumes statement coverage
why-not: a = every statement lies on some branch, so all are exercised
why-not: c = the value is known: all statements are exercised
why-not: d = they are related: one implies the other

Q-ctfl-62: c -- tests are designed, executed and evaluated together while the tester learns
why-not: a = it attacks a list of likely errors
why-not: b = it follows a maintained high-level list of conditions
why-not: d = it derives tests from combinations of conditions

Q-ctfl-63: d -- the acceptance criteria are how the story is confirmed
why-not: a = the written story itself
why-not: b = the discussion between the team and the business representatives
why-not: c = not one of the three Cs

Q-ctfl-64: b -- ii, iii and v are true False: i (checklist items are high-level, not step-by-step scripts); iv (a checklist guarantees nothing about complete coverage).
why-not: a = i is false
why-not: c = i and iv are false
why-not: d = iv is false

Q-ctfl-65: b -- quantity has 4 partitions (below 1, 1 to 10, 11 to 50, above 50) and coupon type has 3; one test can cover one partition of each input
why-not: a = that is the number of coupon partitions only
why-not: c = the partitions of the two inputs were added
why-not: d = all combinations were multiplied, which Each Choice coverage does not require

Q-ctfl-66: c -- 0, 1, 9, 10, 19, 20, 29 and 30
why-not: a = that counts the boundary values only, without their neighbours
why-not: b = the neighbour of one boundary was left out in each partition
why-not: d = that is the 3-value set

Q-ctfl-67: c -- the tests cover R1 (twice), R2 and R4; R3 is not covered, so 3 of 4 columns
why-not: a = only one column was counted
why-not: b = the tests that hit the same column twice were not merged correctly
why-not: d = four tests were taken to mean four columns covered
calc: 3/4*100

Q-ctfl-68: a -- 4 of 4 states; 4 of 5 valid transitions (Paused to Stopped is missing)
why-not: b = the transition from Paused to Stopped is not exercised
why-not: c = all four states are visited
why-not: d = the transition Running to Stopped was counted twice or lost
calc: 4/5*100

Q-ctfl-69: c -- the situation and the expected result of AC2
why-not: a = derived from AC1
why-not: b = derived from AC3
why-not: d = not derived from any of the three criteria

Q-ctfl-70: b -- it reports how far the execution of the tests has come
why-not: a = it counts defects, for example found, fixed or per size
why-not: c = it measures the product, for example mean time to failure
why-not: d = it reports risk levels, for example the residual risk

Q-ctfl-71: c -- i, iii and iv are true False: ii (quadrant 2 is business-facing and supports the team); v (quadrant 4 tests are usually automated).
why-not: a = ii is false
why-not: b = ii and v are false
why-not: d = v is false

Q-ctfl-72: d -- it concerns the quality of the product
why-not: a = it would concern how the project is managed and controlled
why-not: b = it would be the risk that remains after the risk response
why-not: c = not a classification used in the syllabus

Q-ctfl-73: c -- informal and frequent, suited to a self-organising team
why-not: a = too heavy for a team that meets daily
why-not: b = too slow and formal for this team
why-not: d = only when regulations require it

Q-ctfl-74: d -- configuration management controls items, it does not make them defect-free
why-not: a = ensured by configuration management
why-not: b = ensured by configuration management
why-not: c = ensured by configuration management

Q-ctfl-75: b,d -- a response: risk mitigation by testing; a response: risk transfer
why-not: a = risk identification, not a response
why-not: c = risk monitoring, not a response
why-not: e = planning, not a response to the risk

Q-ctfl-76: c -- 150 x 2 / 3 = 100
why-not: a = the development effort was divided by 3 only
why-not: b = the development effort was divided by 2 only
why-not: d = the ratio was applied the wrong way round
calc: 150*2/3

Q-ctfl-77: a -- T2 covers three requirements; T3 then adds R1 and R5
why-not: b = T1 covers only two requirements, so it does not come first
why-not: c = T1 adds only R1, while T3 adds R1 and R5
why-not: d = T3 covers two requirements, so it does not come first

Q-ctfl-78: b -- expected comes from the requirement, actual from the observation
why-not: a = the observed total is 80, not 70
why-not: c = rejecting the second coupon gives 90, not 80
why-not: d = expected and actual are swapped

Q-ctfl-79: c -- maintenance effort is a risk, often underestimated
why-not: a = a benefit
why-not: b = a benefit
why-not: d = a benefit

Q-ctfl-80: d -- 1 = C; 2 = B; 3 = A; 4 = D
why-not: a = wrong pairs: 1-A (should be 1-C), 3-C (should be 3-A)
why-not: b = wrong pairs: 1-A (should be 1-C), 3-D (should be 3-A), 4-C (should be 4-D)
why-not: c = wrong pairs: 3-D (should be 3-A), 4-A (should be 4-D)
