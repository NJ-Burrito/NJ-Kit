# CT-MBT practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.

Q-ct-mbt-01: a -- model-based testing is the term for the advanced approach that uses models for testing
why-not: b = model checking verifies a model; it does not generate tests
why-not: c = that generates code, not tests
why-not: d = that runs a model of a controller against a simulated plant

Q-ct-mbt-02: d -- reuse, automation, several suites from one model and one point of maintenance are efficiency benefits
why-not: a = that is an effectiveness benefit
why-not: b = that is an effectiveness benefit
why-not: c = that is an effectiveness benefit

Q-ct-mbt-03: b -- buying the tool first is the 'just a matter of tooling' pitfall
why-not: a = that is a different misleading expectation
why-not: c = that is a different pitfall: the model is not reviewed
why-not: d = that is a different pitfall; selection criteria control the number of tests

Q-ct-mbt-04: b -- modeling and the generation of testware with selection criteria are the MBT-specific activities
why-not: a = prioritization is part of classic test analysis and design
why-not: c = specifying expected results is part of classic test design
why-not: d = test basis analysis is part of classic test analysis

Q-ct-mbt-05: c -- the test basis is a named input to MBT
why-not: a = generated tests are an output of MBT
why-not: b = the adaptation layer is built from the model, so it is an output
why-not: d = the log is an output of execution

Q-ct-mbt-06: d -- sequential: model early; Agile: iterative models and user stories in the test basis
why-not: a = iv is false: MBT is mostly used at higher test levels
why-not: b = iv and v are false
why-not: c = iv and v are false

Q-ct-mbt-07: a -- linking gives traceability and requirements coverage
why-not: b = the links show what is affected, but people update the model
why-not: c = the link does not rank requirements
why-not: d = the link does not rewrite requirements

Q-ct-mbt-08: a -- bars represent the start and the end of concurrent activities
why-not: b = a merge diamond does not wait for both branches
why-not: c = a decision diamond chooses one branch
why-not: d = a decision chooses one branch and a merge does not wait for both

Q-ct-mbt-09: c -- counting wrong passwords needs two failed states and the third failure leads to Locked
why-not: a = one failed state cannot count to three
why-not: b = the third failure leads straight to Locked
why-not: d = the second failure has no state

Q-ct-mbt-10: d -- a model of the system as intended is a system model
why-not: a = that describes the surroundings or the expected usage
why-not: b = that is a model of one or several test cases
why-not: c = the three subjects are system, environment or usage, and test

Q-ct-mbt-11: a -- state-dependent responses are modeled with a state machine
why-not: b = a workflow objective fits a business process model
why-not: c = an interface objective fits a description of the structure
why-not: d = a usage objective fits a usage model

Q-ct-mbt-12: c -- structural, data, behavioral and integrated are the named categories
why-not: a = this is a named category
why-not: b = this is a named category
why-not: d = this is a named category

Q-ct-mbt-13: d -- decision tables represent business rules
why-not: a = a class diagram shows structure and data
why-not: b = a component diagram shows structure
why-not: c = a Markov chain is a usage model

Q-ct-mbt-14: a -- syntactic = rule conformity; semantic = valid content; pragmatic = suitable for objective and generator
why-not: b = the descriptions are rotated by one
why-not: c = semantic and syntactic are swapped
why-not: d = semantic and pragmatic are swapped

Q-ct-mbt-15: b -- one model for everything is a classic mistake; two focused models are better
why-not: a = a model for everything becomes too large to review
why-not: c = more detail makes the one model harder to maintain
why-not: d = the model must be validated before tests are generated

Q-ct-mbt-16: b,d -- automatic links and measurable requirements coverage are named advantages
why-not: a = criteria still decide which tests are selected
why-not: c = review stays necessary
why-not: e = adaptation is a separate matter of execution

Q-ct-mbt-17: b -- guidelines foster a similar syntax and semantics of models from various authors
why-not: a = a simulator validates a model but does not fix the notation
why-not: c = the adaptation layer is needed for execution
why-not: d = traceability helps coverage, not notation

Q-ct-mbt-18: c -- unchanged reuse gives verification tests and a single-source problem
why-not: a = they are not independent of the design
why-not: b = the kind of criterion does not repair a shared error
why-not: d = a reused model has to be reviewed for the test objective

Q-ct-mbt-19: d -- tools that execute paths through the model are model simulators
why-not: a = an editor writes models
why-not: b = a generator produces tests from a model
why-not: c = a test management tool stores and tracks tests

Q-ct-mbt-20: b -- iterative development lets the tester catch and fix errors early
why-not: a = criteria are adjusted as the model grows
why-not: c = the adaptation layer is developed along with the model
why-not: d = early versions are incomplete and criteria limit the tests

Q-ct-mbt-21: c -- coverage items are the model elements that a coverage criterion counts
why-not: a = an oracle gives expected results and is not a model element
why-not: b = a test condition belongs to the test object
why-not: d = the adaptation layer is a tool part, not a model element

Q-ct-mbt-22: b -- equipment, risks and priorities are project-related information
why-not: a = those use the elements of the model
why-not: c = those use the input values
why-not: d = those do not use a constraint

Q-ct-mbt-23: a -- T1 T3 T1 T2 T5 T7; T1 T2 T6; T1 T4
why-not: b = two tests cannot cover seven transitions with the given branching
why-not: c = T1 T3 T1 T2 T5 T7, T1 T2 T6 and T1 T4 already cover all seven transitions
why-not: d = fewer tests are enough

Q-ct-mbt-24: a,d -- state, transition, transition-pair and path coverage apply to state transition diagrams
why-not: b = that is a criterion for textual models
why-not: c = that is a criterion for data domains
why-not: e = that is a criterion for decision tables

Q-ct-mbt-25: b -- data-related criteria relate to equivalence partitioning and boundary value analysis
why-not: a = those are not the techniques behind data-related criteria
why-not: c = those are white-box techniques of the code
why-not: d = those do not relate to input data values

Q-ct-mbt-26: a -- a tool plus manual steps is semi-automated generation
why-not: b = no tool is used there
why-not: c = the output is used as is there
why-not: d = online is a kind of execution, not a degree of generation

Q-ct-mbt-27: c -- X = B, C, E; Y = B, D, E; intersection B, E; union B, C, D, E
why-not: a = C ends in Delivered, so it does not meet both criteria
why-not: b = A meets neither criterion
why-not: d = composition and addition are swapped

Q-ct-mbt-28: c -- combine criteria; composition is the intersection; addition is the union
why-not: a = iv is false: the selection has to be reproducible
why-not: b = v is false: small changes in the model can change the selected paths
why-not: d = iv and v are false

Q-ct-mbt-29: c -- requirements coverage is often mandatory and needs a precise definition
why-not: a = it is not mandatory by regulation
why-not: b = it is not the family that regulation requires
why-not: d = it is not the family that regulation requires

Q-ct-mbt-30: d -- offline = scripts first; online = generate and execute together; adaptation layer = wrapper
why-not: a = the descriptions are rotated
why-not: b = online and offline are swapped
why-not: c = online MBT and the adaptation layer are swapped

Q-ct-mbt-31: b -- low-level cases have concrete values and detailed steps
why-not: a = that describes a high-level test case
why-not: c = that is a high-level test case
why-not: d = that lacks concrete values and steps

Q-ct-mbt-32: a -- online MBT generates each step after executing the previous one
why-not: b = offline generates the scripts before they run
why-not: c = that is a degree of generation, not a kind of execution
why-not: d = no tool generates steps in manual execution

Q-ct-mbt-33: a -- a requirement change affects the model, the criteria and the adaptation layer
why-not: b = the new transition needs a keyword
why-not: c = without a model change no test for the return is generated
why-not: d = hand edits are lost when the tests are regenerated

Q-ct-mbt-34: d -- data-driven adaptation supplies concrete data and links it to the model
why-not: a = that serves keyword-driven execution
why-not: b = an abstract model has no concrete values to run
why-not: c = random values give no expected results

Q-ct-mbt-35: b -- MBT has initial costs, so it does not save them
why-not: a = this is a named saving
why-not: c = this is a named saving
why-not: d = this is a named saving

Q-ct-mbt-36: d -- separate models resolve contradicting objectives
why-not: a = the syllabus does not drop an objective
why-not: b = one detailed model cannot serve contradicting goals
why-not: c = objectives come before the tool

Q-ct-mbt-37: c -- generated test cases per person-day is a named KPI
why-not: a = that measures execution, not MBT output
why-not: b = that is a code quality metric
why-not: d = that measures automation stability

Q-ct-mbt-38: c -- configuration management of MBT work products is mandatory
why-not: a = review is good practice but not the mandatory item
why-not: b = regeneration is not mandatory
why-not: d = a single language is not required

Q-ct-mbt-39: d -- refactoring models recurs in test analysis and design
why-not: a = that is an initial cost for the project
why-not: b = that is an initial cost for the organization
why-not: c = that is an initial cost for the organization

Q-ct-mbt-40: a -- the named tool chain is configuration, requirements, test management and automation
why-not: b = those do not make up the named tool chain
why-not: c = those do not make up the named tool chain
why-not: d = those are general tools