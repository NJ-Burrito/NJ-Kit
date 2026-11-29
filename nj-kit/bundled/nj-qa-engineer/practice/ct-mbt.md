# CT-MBT practice bank

One mock exam of 40 items made to the official exam table of CT-MBT v1.1: 7 / 13 / 9 / 5 / 6 questions for chapters 1 to 5 (chapter counts are KB entries 1919 to 1923) and K1 13, K2 22, K3 5. Every objective has one or more items. The exam counts keywords as K1 material, so some K1 items test a keyword term (this is our reading of KB entry 355). The items are original, not copied from any ISTQB paper. Keys and the reason for every wrong option are in practice/ct-mbt.key.md; cover that file until you have answered.

## Mock 1

### Q-ct-mbt-01
type: mcq
objective: MBT-1.1.1 · chapter: 1 · level: K1
stem: Which term names an advanced test approach that uses models for testing and extends classic techniques such as equivalence partitioning and state transition testing?

- a) Model-based testing
- b) Model checking
- c) Model-driven development
- d) Model-in-the-loop testing
basis: concept: §MBT-1.1.1

### Q-ct-mbt-02
type: mcq
objective: MBT-1.1.1 · chapter: 1 · level: K2
stem: Which statement describes an efficiency benefit of MBT, as opposed to an effectiveness benefit?

- a) Stakeholders find misunderstandings of the requirements by discussing the model
- b) Reviewers see the expected behaviour in a notation that business people can read
- c) Defects in the requirements are found early, when the model is built
- d) Different test suites can be generated from the same model, which is one point of maintenance
basis: concept: §MBT-1.1.1

### Q-ct-mbt-03
type: mcq
objective: MBT-1.1.2 · chapter: 1 · level: K2
stem: A manager says: 'We buy the MBT tool first and define the objectives later.' Which misleading expectation or pitfall is this?

- a) MBT solves every testing problem, so that other test techniques are no longer needed
- b) MBT is only a matter of tooling, so that the tool is chosen before the objectives are defined
- c) Models are always correct, so that no review of the model is planned in the project
- d) Test case explosion is unavoidable, because a model always generates too many tests to run
basis: concept: §MBT-1.1.2

### Q-ct-mbt-04
type: mcq
objective: MBT-1.2.1 · chapter: 1 · level: K2
stem: Which activity is specific to MBT and not usually part of classic test analysis and design?

- a) Prioritizing the test conditions according to the risk level
- b) Generating testware from the model by applying test selection criteria
- c) Specifying the expected results of each test case from the test basis and the oracle
- d) Analyzing the test basis to identify the features to be tested and the test conditions
basis: concept: §MBT-1.2.1

### Q-ct-mbt-05
type: mcq
objective: MBT-1.2.2 · chapter: 1 · level: K1
stem: Which item is an essential input work product of MBT?

- a) The set of abstract tests generated from the model by the selection criteria
- b) The test adaptation layer that connects the abstract tests to the test object
- c) The test basis, such as requirements and existing design models
- d) The test execution log written when the generated tests have run
basis: concept: §MBT-1.2.2

### Q-ct-mbt-06
type: roman
objective: MBT-1.3.1 · chapter: 1 · level: K2
stem: Which statements about MBT in software development lifecycles are true?

i. In a sequential lifecycle, MBT modeling should start as soon as possible in the project.
ii. In an Agile lifecycle, MBT models are developed in an iterative and incremental way.
iii. In an Agile lifecycle, user stories are part of the test basis.
iv. MBT is mostly used at the component test level.
v. MBT is primarily used for non-functional testing.

- a) i, iii and iv only
- b) ii, iv and v only
- c) iii, iv and v only
- d) i, ii and iii only
basis: concept: §MBT-1.3.1

### Q-ct-mbt-07
type: mcq
objective: MBT-1.3.2 · chapter: 1 · level: K2
stem: How does linking requirements to the elements of an MBT model help requirements engineering?

- a) Generated tests are linked to requirements automatically, so that coverage can be measured
- b) Requirement changes are carried into the model automatically, so that no update is needed
- c) The generator ranks the requirements by risk, so that the riskiest are modeled first
- d) The requirements are rewritten automatically into the notation of the model
basis: KB#2006

### Q-ct-mbt-08
type: mcq
objective: MBT-2.1.1 · chapter: 2 · level: K3
stem: In a simple workflow model, the actions 'Pack the order' and 'Print the label' must run in parallel, and 'Ship the order' follows when both are done. Which elements model this?

- a) A fork bar before the two actions and a join bar after them
- b) A fork bar before the two actions and a merge diamond after them
- c) A decision diamond before the two actions and a join bar after them
- d) A decision diamond before the two actions and a merge diamond after them
basis: concept: §MBT-2.1.1

### Q-ct-mbt-09
type: mcq
objective: MBT-2.1.2 · chapter: 2 · level: K3
stem: A login rule: three wrong passwords in a row lock the account; a correct password at any time returns to the idle state; a locked account stays locked until an administrator unlocks it. What is the minimum set of states of a simple state transition model?

- a) Idle, Failed and Locked
- b) Idle, Failed once, Failed twice, Failed three times and Locked
- c) Idle, Failed once, Failed twice and Locked
- d) Idle, Failed once, Locked and Unlocked
basis: concept: §MBT-2.1.2

### Q-ct-mbt-10
type: mcq
objective: MBT-2.1.3 · chapter: 2 · level: K2
stem: A team models the intended behaviour of the order system as a state machine. The generated tests check whether the implementation conforms to this model. Which model subject is this?

- a) An environment or usage model
- b) A test model
- c) A data model, which is a third subject of the syllabus
- d) A system model
basis: concept: §MBT-2.1.3

### Q-ct-mbt-11
type: mcq
objective: MBT-2.1.4 · chapter: 2 · level: K2
stem: Which test objective fits a UML state machine as the MBT model?

- a) Verify that the system gives correct responses to requests in a specific state
- b) Verify that the business workflow is implemented correctly from start to end
- c) Verify the availability of an interface by describing its structure
- d) Gain confidence that the test object suits the expected usage by the users
basis: concept: §MBT-2.1.4

### Q-ct-mbt-12
type: not-stem
objective: MBT-2.2.1 · chapter: 2 · level: K1
stem: Which of the following is NOT a category of modeling languages for MBT named in the syllabus?

- a) Languages for structural models
- b) Languages for data models
- c) Languages for financial models
- d) Integrated languages
basis: concept: §MBT-2.2.1

### Q-ct-mbt-13
type: mcq
objective: MBT-2.2.2 · chapter: 2 · level: K1
stem: Which model is named as a fit for representing business rules for system testing?

- a) A class diagram of the data objects
- b) A component diagram of the interfaces
- c) A Markov chain of the expected usage
- d) A decision table
basis: concept: §MBT-2.2.2

### Q-ct-mbt-14
type: matching
objective: MBT-2.3.1 · chapter: 2 · level: K1
stem: Match the quality characteristics of an MBT model (1-3) with their descriptions (A-C).

1. Syntactic quality
2. Semantic quality
3. Pragmatic quality

A. The content is correct, so tests derived from it do not fail because a test is wrong.
B. The model suits the test objective and the test generator.
C. The model follows the rules of its language and of the guidelines.

- a) 1-C, 2-A, 3-B
- b) 1-A, 2-B, 3-C
- c) 1-B, 2-C, 3-A
- d) 1-C, 2-B, 3-A
basis: concept: §MBT-2.3.1

### Q-ct-mbt-15
type: mcq
objective: MBT-2.3.2 · chapter: 2 · level: K2
stem: A newcomer builds one huge model that tries to cover verification, validation and the data rules all at once. What does the syllabus recommend?

- a) Keep one model and add detail until it covers every aspect
- b) Write two models that each emphasize particular aspects
- c) Lower the abstraction until every GUI detail is in the one model
- d) Generate the tests first and correct the model where they fail
basis: concept: §MBT-2.3.2

### Q-ct-mbt-16
type: multi(select 2)
objective: MBT-2.3.3 · chapter: 2 · level: K2
stem: Which TWO are advantages of linking requirements to the elements of an MBT model?

- a) The generator no longer needs any selection criteria
- b) Generated tests can be linked to requirements automatically
- c) The model does not have to be reviewed any more
- d) Requirements coverage by the generated tests can be measured
- e) Test adaptation becomes unnecessary
basis: concept: §MBT-2.3.3

### Q-ct-mbt-17
type: mcq
objective: MBT-2.3.4 · chapter: 2 · level: K2
stem: Two testers model the same login behaviour with different element names and different subsets of UML, and the generator rejects one model. Which missing practice caused this?

- a) A model simulator that executes paths through the model in order to validate it
- b) Documented modeling guidelines that fix notation and language subset
- c) A test adaptation layer that maps keywords to the system
- d) A traceability matrix that links requirements to model elements for test coverage
basis: concept: §MBT-2.3.4

### Q-ct-mbt-18
type: mcq
objective: MBT-2.3.5 · chapter: 2 · level: K2
stem: A team reuses the design model of the developers, unchanged, as its MBT model. Which statement is correct?

- a) Tests derived from it validate the requirements independently of the design
- b) Tests derived from it are valid when random selection criteria are used
- c) Tests derived from it only verify the design, and its errors propagate
- d) Tests derived from it need no review, as the design was reviewed
basis: concept: §MBT-2.3.5

### Q-ct-mbt-19
type: mcq
objective: MBT-2.3.6 · chapter: 2 · level: K1
stem: Which tool executes different paths through an MBT model in order to validate the model?

- a) A model editor that provides predefined model elements
- b) A test case generator that produces the test cases
- c) A test management tool that stores the generated tests
- d) A model simulator
basis: concept: §MBT-2.3.6

### Q-ct-mbt-20
type: mcq
objective: MBT-2.3.7 · chapter: 2 · level: K2
stem: Why does the syllabus recommend developing the MBT model iteratively and generating tests repeatedly?

- a) So that the selection criteria can stay the same for all versions
- b) So that errors and missing parts are found early, before execution
- c) So that the adaptation layer can be built after the final model
- d) So that all possible tests can be generated from the first version
basis: concept: §MBT-2.3.7

### Q-ct-mbt-21
type: mcq
objective: MBT-3.1.1 · chapter: 3 · level: K1
stem: Which keyword names an element of an MBT model, such as a state or a transition, that a coverage-based selection criterion aims to cover?

- a) Test oracle
- b) Test condition
- c) Coverage item
- d) Adaptation layer
basis: KB#2084

### Q-ct-mbt-22
type: mcq
objective: MBT-3.1.1 · chapter: 3 · level: K2
stem: A selection criterion keeps all test cases that require a specific piece of test equipment. Which family of selection criteria is this?

- a) Model coverage criteria, which select tests until elements of the model are covered
- b) Project-driven criteria, which select tests by project constraints such as equipment
- c) Data-related criteria, which select tests by the values of the input data, such as boundaries
- d) Random criteria, which select tests by chance, for example with a random generator
basis: concept: §MBT-3.1.3

### Q-ct-mbt-23
type: mcq
objective: MBT-3.1.2 · chapter: 3 · level: K3
stem: An order model has these transitions: T1 Cart to Payment, T2 Payment to Paid, T3 Payment to Cart (declined), T4 Payment to Cancelled, T5 Paid to Shipped, T6 Paid to Cancelled, T7 Shipped to Delivered. The objective is all-transitions coverage and every test starts in Cart. What is the smallest number of tests?

- a) Three tests
- b) Two tests
- c) Four tests
- d) Six tests
basis: concept: §MBT-3.1.2

### Q-ct-mbt-24
type: multi(select 2)
objective: MBT-3.1.3 · chapter: 3 · level: K2
stem: Which TWO are coverage criteria for state transition diagrams?

- a) Transition-pair coverage
- b) Statement coverage
- c) Equivalence-partition coverage
- d) State coverage
- e) Coverage of every action
basis: concept: §MBT-3.1.3

### Q-ct-mbt-25
type: mcq
objective: MBT-3.1.4 · chapter: 3 · level: K1
stem: Which pair of Foundation Level test techniques do data-related selection criteria relate to?

- a) State transition testing and decision table testing
- b) Equivalence partitioning and boundary value analysis
- c) Statement testing and branch testing
- d) Use case testing and checklist-based testing
basis: concept: §MBT-3.1.4

### Q-ct-mbt-26
type: mcq
objective: MBT-3.2.1 · chapter: 3 · level: K1
stem: Which degree of test generation automation uses a tool but needs manual steps in between or at the end?

- a) Semi-automated test generation
- b) Manual test generation from the model
- c) Automated test generation by a tool
- d) Online test generation on the fly
basis: concept: §MBT-3.2.1

### Q-ct-mbt-27
type: mcq
objective: MBT-3.2.2 · chapter: 3 · level: K3
stem: Five generated tests: A covers REQ-1 and ends in Delivered; B covers REQ-2 and ends in Cancelled; C covers REQ-1 and REQ-2 and ends in Delivered; D covers REQ-3 and ends in Cancelled; E covers REQ-2 and ends in Cancelled. Criterion X is 'covers REQ-2', criterion Y is 'ends in Cancelled'. Which result is correct?

- a) Composition selects B, C and E; addition selects B, C, D and E
- b) Composition selects B and E; addition selects A, B, C, D and E
- c) Composition selects B and E; addition selects B, C, D and E
- d) Composition selects B, C, D and E; addition selects B and E
basis: concept: §MBT-3.2.2

### Q-ct-mbt-28
type: roman
objective: MBT-3.2.3 · chapter: 3 · level: K2
stem: Which statements about good practices of test selection are true?

i. One criterion alone is often not sufficient, so several are combined.
ii. Composition keeps only the tests that fulfil all applied criteria.
iii. Addition keeps all tests that fulfil at least one criterion.
iv. The selection does not have to be reproducible if the model is correct.
v. Small changes in the model can never change the selected set of paths.

- a) i, ii and iv only
- b) i, iii and v only
- c) i, ii and iii only
- d) i, iv and v only
basis: concept: §MBT-3.2.2

### Q-ct-mbt-29
type: mcq
objective: MBT-3.2.3 · chapter: 3 · level: K2
stem: A project needs a family of criteria that is often mandatory because of regulation, but whose definition must be precise about covering one or all behaviours. Which family is this?

- a) Random selection
- b) Project-driven selection
- c) Requirements coverage
- d) Scenario-based selection
basis: concept: §MBT-3.2.3

### Q-ct-mbt-30
type: matching
objective: MBT-4.1.2 · chapter: 4 · level: K1
stem: Match the terms (1-3) with their descriptions (A-C).

1. Offline MBT
2. Online MBT
3. Test adaptation layer

A. A wrapper around the test object that separates test design from implementation details.
B. The scripts are generated first, with expected results, and executed afterwards.
C. Generation and execution are realized at the same time, step by step.

- a) 1-A, 2-B, 3-C
- b) 1-C, 2-A, 3-B
- c) 1-B, 2-A, 3-C
- d) 1-B, 2-C, 3-A
basis: concept: §MBT-4.1.2

### Q-ct-mbt-31
type: mcq
objective: MBT-4.1.1 · chapter: 4 · level: K2
stem: Which description matches a low-level test case in the MBT context?

- a) A test case with logical conditions for inputs and expected results, but no concrete values
- b) A test case with concrete input values, concrete expected results and detailed steps
- c) A test case that lists equivalence partitions as inputs and the expected behaviour in words
- d) A test case that names only the requirement that it covers and the state in which it ends
basis: concept: §MBT-4.1.1

### Q-ct-mbt-32
type: mcq
objective: MBT-4.1.2 · chapter: 4 · level: K2
stem: A tool produces the next test step only after it has seen the reaction of the system to the previous step. Which kind of execution is this?

- a) Online MBT
- b) Offline MBT
- c) Semi-automated test generation
- d) Manual test execution
basis: concept: §MBT-4.1.2

### Q-ct-mbt-33
type: mcq
objective: MBT-4.1.3 · chapter: 4 · level: K3
stem: The order model has a state Delivered. A new requirement says that a delivered order can be returned within 14 days. The adaptation layer maps each transition to a keyword. Which update is needed before the tests are regenerated?

- a) Add the state Returned and its transition to the model, check the criteria and add the keyword to the adaptation layer
- b) Add the state Returned and its transition to the model and regenerate, with no change to the adaptation layer
- c) Add the keyword to the adaptation layer and regenerate the tests from the unchanged model
- d) Edit the generated scripts for the return by hand and keep the model and the criteria
basis: concept: §MBT-4.1.3

### Q-ct-mbt-34
type: mcq
objective: MBT-4.2.1 · chapter: 4 · level: K2
stem: Which adaptation is needed for data-driven automated execution of tests generated from an abstract model?

- a) Implement the keywords of the model in the language of the execution tool
- b) Export the model in a format the tool can import and run it as it is
- c) Replace the abstract values by random values drawn at execution
- d) Provide concrete input data and expected results in a table linked to the model
basis: concept: §MBT-4.2.1

### Q-ct-mbt-35
type: not-stem
objective: MBT-5.1.1 · chapter: 5 · level: K2
stem: Which of the following is NOT an ROI saving of MBT named in the syllabus?

- a) Early requirements validation, which avoids costly fixes later in the lifecycle
- b) Savings in the initial costs, since modeling and tool evaluation need no effort
- c) Reduced effort in test design through reuse of models and fewer redundancies
- d) A potential reduction in the number of test cases through the selection criteria
basis: concept: §MBT-5.1.1

### Q-ct-mbt-36
type: mcq
objective: MBT-5.1.2 · chapter: 5 · level: K2
stem: An organization wants better communication with business stakeholders and also less effort, and the two goals contradict each other. What does the syllabus suggest?

- a) Drop the goal of better communication with the business stakeholders
- b) Use one very detailed model for every stakeholder and every objective
- c) Postpone the decision until the tool is bought and its features are known
- d) Develop different MBT models for different test objectives
basis: concept: §MBT-5.1.2

### Q-ct-mbt-37
type: mcq
objective: MBT-5.1.3 · chapter: 5 · level: K1
stem: Which of the following is a KPI named for MBT deployments?

- a) The number of manual test cases executed per tester per day
- b) The number of defects found per thousand lines of code
- c) The number of generated test cases per person-day of modeling
- d) The number of automated scripts failing in the nightly run
basis: concept: §MBT-5.1.3

### Q-ct-mbt-38
type: mcq
objective: MBT-5.2.1 · chapter: 5 · level: K1
stem: Which practice is described as mandatory for MBT work products?

- a) Peer review of every model by two testers before any test is generated from it
- b) Daily regeneration of the whole test set from the current version of the model
- c) Configuration management of the test basis, models, criteria, tests and adapters
- d) One single modeling language across all projects of the organization
basis: concept: §MBT-5.2.1

### Q-ct-mbt-39
type: mcq
objective: MBT-5.2.2 · chapter: 5 · level: K2
stem: Which cost is a re-occurring cost of MBT and not an initial cost?

- a) Creating the initial MBT model for the project
- b) Creating general MBT modeling and process guidelines
- c) Evaluating MBT approaches and tools for the organization
- d) Refactoring MBT models
basis: concept: §MBT-5.2.2

### Q-ct-mbt-40
type: mcq
objective: MBT-5.2.3 · chapter: 5 · level: K1
stem: With which tools must the MBT tool be integrated, according to the syllabus?

- a) Configuration, requirements, test management and test automation tools
- b) Defect tracking, continuous integration, performance and static analysis tools
- c) Version control, code coverage, mutation and test data tools
- d) Project planning, time tracking, document sharing and chat tools
basis: concept: §MBT-5.2.3
