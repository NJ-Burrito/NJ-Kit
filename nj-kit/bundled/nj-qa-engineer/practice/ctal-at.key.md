# CTAL-AT practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.


Q-ctal-at-01: b -- the syllabus places full non-functional testing and system-level regression after the iteration
why-not: a = ATDD tests are performed during the iteration
why-not: c = limited non-functional checks of new features happen during the iteration
why-not: d = time-boxed exploratory sessions are done during the iteration

Q-ctal-at-02: c -- risk, feedback time and pipeline maturity argue for few end-to-end tests complemented by contract tests
why-not: a = a twenty-five-minute run on every commit and every journey is too slow and costly to maintain
why-not: b = end-to-end tests of the critical journeys are still needed before the release, not only after it
why-not: d = a nightly suite of all journeys gives late feedback and ignores the mature pipeline

Q-ctal-at-03: a -- formal testing gives traceability; holistic testing gives several perspectives in continuous testing
why-not: b = ii is wrong: holistic testing is weak for regulated contexts
why-not: c = both are wrong: formal testing gives late feedback and holistic is not the regulatory choice
why-not: d = iv is wrong: formal testing gives late feedback

Q-ctal-at-04: a -- each description fits its approach
why-not: b = 1 and 2 are swapped, and so are 3 and 4
why-not: c = only incremental is right; risk-based is the workshop approach A
why-not: d = none of the pairs is right

Q-ctal-at-05: d -- bug bashes and whole-team walkthroughs are time-boxed and suit immature automation
why-not: a = incremental runs an automated subset on every commit
why-not: b = that woven into the pipeline with smoke tests as gates
why-not: c = risk-based is decided in risk workshops, not by walking the flows together

Q-ctal-at-06: c -- context decides: regulated domains lean toward specialists and lean start-ups toward generalists
why-not: a = the auditors expect specialised skills in the regulated company
why-not: b = a five-person start-up needs people who cover several roles
why-not: d = the pairing is the wrong way round

Q-ctal-at-07: b,d -- an example of involving them in testing; an example of making the value of testing visible to them
why-not: a = that is not a business-facing task
why-not: c = criteria should be defined early with them
why-not: e = recognition belongs in retrospectives and demos

Q-ctal-at-08: a -- early feedback lowers the cost of a defect
why-not: b = this assists the business, not the development team
why-not: c = this assists support, not the development team
why-not: d = this assists the product owner, not the development team

Q-ctal-at-09: c -- tissue testers give fresh-eyes feedback only once
why-not: a = explaining too much removes the fresh eyes
why-not: b = feedback varies by person
why-not: d = they never replace structured testing

Q-ctal-at-10: d -- generalists can lose deep skills; specialists stay needed
why-not: a = a true point about mob testing, but it does not explain the lost framework skill
why-not: b = a true point about T-shaped testers, but it does not explain the lost framework skill
why-not: c = a true benefit of generalists, but here nobody could repair the framework

Q-ctal-at-11: d -- release planning sets release-level objectives and strategy
why-not: a = that is done in iteration planning
why-not: b = that is an iteration planning task
why-not: c = that is done at iteration level

Q-ctal-at-12: b -- daily releases and CI favour automation of the technology-facing quadrants and exploratory testing for the business-facing one
why-not: a = traceability and a sign-off per release suit a regulated context
why-not: c = leaving quadrants 2 and 3 to the product owner removes the tester's coverage
why-not: d = a manual performance test before major releases is too slow for daily changes

Q-ctal-at-13: a -- the whole team monitors and controls at story level
why-not: b = control is exercised by the team, not by a distant manager
why-not: c = monitoring is continuous and visible
why-not: d = the whole team exercises control together

Q-ctal-at-14: c -- not a coverage type for test reporting
why-not: a = a coverage type of the syllabus
why-not: b = a coverage type of the syllabus
why-not: d = a coverage type of the syllabus

Q-ctal-at-15: b -- DDP = 36/(36+14) = 72%; with stable environments and unchanged automation, more escapes point to weaker exploratory testing, so improve charters and sessions
why-not: a = environments were stable, so virtualisation does not address the symptom
why-not: c = 28% is the share of defects that escaped (14 of 50), not the detection percentage
why-not: d = 28% is the escape rate, and the environments were already stable
calc: 36/50*100

Q-ctal-at-16: c -- the syllabus asks for hypotheses, small experiments and careful, visible metrics
why-not: a = a maturity model is a heavyweight route, not the Agile one
why-not: b = an audit applied in the next release is slow feedback
why-not: d = copying practices ignores the context of the team

Q-ctal-at-17: a -- the syllabus compares several coverage types and warns against code coverage as a proxy for quality
why-not: b = this still treats code coverage as the main measure
why-not: c = a fixed target turns coverage into a proxy for quality
why-not: d = dropping code coverage is not what the syllabus asks; it asks for selective use

Q-ctal-at-18: d -- BDD scenarios are testware that doubles as requirements
why-not: a = written afterwards and run once, they are not requirements
why-not: b = a matrix links requirements to tests; it does not specify behaviour
why-not: c = a plan sets scope and schedule; it does not specify behaviour

Q-ctal-at-19: c -- a testboard is a per-feature overview of criteria and scenarios
why-not: a = that is a storyboard
why-not: b = that is example mapping
why-not: d = that is a task board, a general Agile tool

Q-ctal-at-20: a -- many red cards (questions) mean the story is not ready
why-not: b = nine open questions show the opposite
why-not: c = slicing would be signalled by many blue cards (rules), not red ones
why-not: d = open questions mean the examples are not yet complete

Q-ctal-at-21: c -- an early interpretation fixes the team on one view
why-not: a = that is writing only tests that confirm the expected behaviour
why-not: b = that is deferring to dominant voices
why-not: d = the team here is anchored on a view, not trusting a tool

Q-ctal-at-22: d -- a slice by constraint adds a condition on the first slice with criteria of its own
why-not: a = this is the first slice again
why-not: b = this is one big story, not a slice
why-not: c = this is a technical task without criteria of its own

Q-ctal-at-23: b -- the criteria of the slices together must cover the story
why-not: a = a good practice, but it does not close the gap in coverage
why-not: c = a good practice, but it does not close the gap in coverage
why-not: d = a good practice, but it does not close the gap in coverage

Q-ctal-at-24: d -- reviews, prototypes and models check the requirements
why-not: a = that is gathering needs by interviews and workshops
why-not: b = that is finding ambiguities, conflicts and dependencies
why-not: c = that is writing stories, epics and models

Q-ctal-at-25: c -- green cards hold examples, blue cards hold rules, many blue cards can mean a big story and an expired time box can signal an unready story
why-not: a = iv is also correct and ii is wrong: a red card holds a question
why-not: b = ii is wrong and iii is correct
why-not: d = i is also correct and ii is wrong: a red card holds a question

Q-ctal-at-26: b -- storyboarding shows the journey as scenes
why-not: a = a testboard shows criteria and scenarios per feature
why-not: c = that uses coloured cards, not scenes
why-not: d = it does not show flows

Q-ctal-at-27: c -- a rule of thumb that guides testing is a heuristic
why-not: a = that is an exit criterion
why-not: b = that is a coverage criterion
why-not: d = that is a test oracle based on the specification

Q-ctal-at-28: a -- SFDIPOT stands for Structure, Function, Data, Interfaces, Platform, Operations, Time
why-not: b = FEW HICCUPPS is a list of oracles
why-not: c = RCRCRC guides regression testing
why-not: d = I SLICED UP FUN is a mnemonic for mobile testing, not this list

Q-ctal-at-29: a -- negative testing, error guessing and fault attacks
why-not: b = that covers the core features
why-not: c = that covers legacy code and defect history
why-not: d = that covers features that novices use

Q-ctal-at-30: c -- a charter has a focused mission and scope drawn from the actor and the criteria, with positive and negative conditions
why-not: a = following the steps is a scripted test, not a charter
why-not: b = performance is not what the story's criteria describe
why-not: d = it leaves the story's own rules out of scope

Q-ctal-at-31: a -- a session runs from a charter, with notes, a debrief and a decision on what next
why-not: b = that is scripted execution
why-not: c = that is pair testing
why-not: d = that is mob testing

Q-ctal-at-32: d -- exploratory testing suits vague criteria and short time
why-not: a = a sound move, but it is not exploratory testing and may not fit two days
why-not: b = a technique that needs criteria clear enough to partition
why-not: c = pair testing, not exploratory testing from a charter

Q-ctal-at-33: c -- mob testing is a group working together at one screen with rotating roles
why-not: a = that is pair testing
why-not: b = that is session-based exploratory testing
why-not: d = that is a bug bash, not a mob

Q-ctal-at-34: b -- the syllabus names these costs
why-not: a = pair testing suits exploratory testing
why-not: c = nothing in pair testing prevents reproduction
why-not: d = a moderator is a mob role

Q-ctal-at-35: b -- vibe testing looks for what the prompt did not specify
why-not: a = a code review, not vibe testing of behaviour
why-not: c = a comparison of models, not a test of this page
why-not: d = this checks only what the prompt stated

Q-ctal-at-36: d -- one step does many things, it is vague and "OK" is no clear result
why-not: a = the case has no data issue or typo
why-not: b = these smells concern dependency and step granularity, not this wording
why-not: c = the case has no duplicated steps or hidden invalidation

Q-ctal-at-37: c -- a case needs one deterministic expected result
why-not: a = this is vague and gives no clear expected result
why-not: b = a flexible mark still leaves two outcomes in one case
why-not: d = this merges the case with another and mixes the outcomes

Q-ctal-at-38: a,c -- the primary tester who makes the final decisions; types the instructions of the mob
why-not: b = not a mob testing role
why-not: d = not a mob testing role
why-not: e = not a mob testing role

Q-ctal-at-39: a -- automation pays on repetitive deterministic checks of stable functionality
why-not: b = unstable checks break often and cost maintenance
why-not: c = recordings break with each change of the feature
why-not: d = one-off checks do not repay the scripting

Q-ctal-at-40: d -- exploratory testing is supported by charters, session sheets and recording tools
why-not: a = those support scripted execution
why-not: b = those support automated regression
why-not: c = those support defect handling