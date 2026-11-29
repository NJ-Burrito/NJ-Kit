# CT-AuT practice bank

One mock exam of forty items. It follows the official exam table of the CT-AuT syllabus: 3 / 18 / 13 / 6 questions for chapters 1 to 4 and K1 14, K2 19, K3 7 (chapter counts and K totals are KB entries 1930 to 1934). Each item tests one objective. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam (link only) remains the readiness test. A score on this bank is not a score on the exam. The key and the reasons are in practice/ct-aut.key.md.


### Q-ct-aut-01
type: mcq
objective: AUT-1.2 · chapter: 1 · level: K1
stem: Which project aspects does the syllabus name as influenced by standards?

- a) Time, cost and scope, as in the project management triangle
- b) Time, cost, quality, project risks and product risks
- c) Quality, safety, security, privacy and sustainability
- d) Staff, tools, environments, suppliers and contracts
basis: KB#1428

### Q-ct-aut-02
type: mcq
objective: AUT-1.3 · chapter: 1 · level: K1
stem: In which of the six generic stages of the system lifecycle are typically no test activities performed?

- a) Support, the stage in which the product is kept reliable in the field
- b) Production, the stage in which the product is built in series
- c) Retirement, the stage in which the product is decommissioned
- d) Utilization, the stage in which the product is used by the customer
basis: concept: §AUT-1.3

### Q-ct-aut-03
type: mcq
objective: AUT-1.1 · chapter: 1 · level: K2
stem: Why do vehicle makers develop several models as variants of a common platform, and what does this cause?

- a) It spreads the high costs of small series, but controlling the variations is far more complex
- b) It lowers development cost, and variants need little extra test effort
- c) It lets suppliers reuse one set of quality requirements, as the platform is tested once
- d) It shortens development time, and project objectives no longer compete
basis: concept: §AUT-1.1

### Q-ct-aut-04
type: mcq
objective: AUT-2.1.1.1 · chapter: 2 · level: K1
stem: Which pair names the two dimensions of the ASPICE assessment model?

- a) The process dimension and the resource dimension
- b) The product dimension and the capability dimension
- c) The product dimension and the resource dimension
- d) The process dimension and the capability dimension
basis: concept: §AUT-2.1.1.1

### Q-ct-aut-05
type: matching
objective: AUT-2.1.2.1 · chapter: 2 · level: K1
stem: Match the ASPICE processes (1-4) with what they verify (A-D).

1. Software unit verification (SWE.4)
2. Software component verification and integration verification (SWE.5)
3. Software verification (SWE.6)
4. System verification (SYS.5)

A. The software units against the detailed design
B. The integrated software against the software architecture
C. The integrated software against the software requirements
D. The integrated system against the system requirements

- a) 1-A, 2-B, 3-C, 4-D
- b) 1-B, 2-A, 3-C, 4-D
- c) 1-A, 2-C, 3-B, 4-D
- d) 1-A, 2-B, 3-D, 4-C
basis: concept: §AUT-2.1.2.1

### Q-ct-aut-06
type: mcq
objective: AUT-2.2.1.2 · chapter: 2 · level: K1
stem: How do testers contribute to the safety culture?

- a) By signing off the safety case in place of the safety manager
- b) By testing the requirements with the highest ASIL and leaving the rest to developers
- c) By taking part responsibly in all lifecycle phases with a view of the whole product
- d) By leaving cross-border topics to suppliers and partners
basis: concept: §AUT-2.2.1.2

### Q-ct-aut-07
type: mcq
objective: AUT-2.2.4.1 · chapter: 2 · level: K1
stem: Which answer lists the ASIL levels from low to high and says what marks requirements below them?

- a) ASIL A to D; requirements below A are marked ASIL 0 in the standard
- b) ASIL A to D; requirements below A are often marked QM
- c) ASIL 1 to 4; requirements below 1 are often marked QM
- d) ASIL 1 to 4; requirements below 1 are marked ASIL 0 in the standard
basis: concept: §AUT-2.2.4.1

### Q-ct-aut-08
type: not-stem
objective: AUT-2.3.1 · chapter: 2 · level: K1
stem: Which of the following is NOT a project objective of AUTOSAR?

- a) Supporting the portability of software across ECUs and suppliers
- b) Replacing all international automotive standards by one proprietary format
- c) Supporting data exchange with systems that are not based on AUTOSAR
- d) Supporting the collaboration between the partners of the partnership
basis: concept: §AUT-2.3.1

### Q-ct-aut-09
type: mcq
objective: AUT-2.4.1 · chapter: 2 · level: K1
stem: Which statement about the objectives of ASPICE and ISO 26262 is correct?

- a) ASPICE determines process capability independent of the ASIL, while ISO 26262 avoids risk from failures with ASIL-dependent requirements
- b) ASPICE avoids risk from failures with ASIL-dependent requirements, while ISO 26262 determines process capability
- c) Both standards avoid risk from failures with ASIL-dependent requirements, and differ in the lifecycle phases they cover
- d) Both standards determine process capability independent of the ASIL, and differ in the process areas they cover
basis: concept: §AUT-2.4.1

### Q-ct-aut-10
type: roman
objective: AUT-2.1.1.3 · chapter: 2 · level: K2
stem: Which statements about the ASPICE capability levels are correct?

i. At level one the process achieves its purpose but may be executed inconsistently.
ii. At level two the project plans and supervises the test process, and work products are reviewed and approved.
iii. At level three each project defines its own process and no standard process exists.
iv. Levels four and five are the current focus of the automotive industry.

- a) i and ii only
- b) i, ii and iii only
- c) ii and iv only
- d) iii and iv only
basis: concept: §AUT-2.1.1.3

### Q-ct-aut-11
type: mcq
objective: AUT-2.1.2.2 · chapter: 2 · level: K2
stem: An assessor finds that a base practice of a test process is fulfilled to about 70 percent. Which rating applies, and does it allow the process to reach the capability level?

- a) Partly (P); yes
- b) Fully (F); no
- c) Largely (L); yes
- d) Not achieved (N); no
basis: concept: §AUT-2.1.2.2

### Q-ct-aut-12
type: mcq
objective: AUT-2.1.2.3 · chapter: 2 · level: K2
stem: Which statement about the test strategy that ASPICE requires is correct?

- a) It is required from capability level one and replaces the test plan
- b) It is optional at every level and describes the test environments
- c) It is required for each test process from capability level two and holds the regression criteria
- d) It is required from capability level three and holds the release criteria
basis: concept: §AUT-2.1.2.3

### Q-ct-aut-13
type: mcq
objective: AUT-2.1.2.6 · chapter: 2 · level: K2
stem: A requirements tool links the test specifications and test results to the corresponding development results. Which traceability does this describe?

- a) Vertical traceability, from stakeholder requirements across all levels down to the software units
- b) Horizontal traceability, between development results and test specifications and results
- c) Unidirectional traceability, which is enough for impact analysis of a change request
- d) Change traceability, which links only change requests to defect reports in the tracker
basis: concept: §AUT-2.1.2.6

### Q-ct-aut-14
type: not-stem
objective: AUT-2.2.1.1 · chapter: 2 · level: K2
stem: Which of the following is NOT part of the objective of functional safety for E/E systems?

- a) Ensuring that systems operate without unreasonable risk from malfunctioning behavior
- b) Analyzing risks to life and limb and choosing measures that bring them to an acceptable level
- c) Replacing the analysis of risks by testing alone, because tests reveal every hazard
- d) Being distinguished from information security, product safety and occupational safety
basis: concept: §AUT-2.2.1.1

### Q-ct-aut-15
type: mcq
objective: AUT-2.2.2 · chapter: 2 · level: K2
stem: In the safety lifecycle, where does test planning normally take place and where is test execution mostly done?

- a) Planning at every transition between sub-phases; execution in the concept phase
- b) Planning in the production phase; execution after the release for production
- c) Planning in product development; execution in the decommissioning phase
- d) Planning in the concept phase; execution at the transitions between sub-phases of development
basis: concept: §AUT-2.2.2

### Q-ct-aut-16
type: mcq
objective: AUT-2.2.4.2 · chapter: 2 · level: K2
stem: One product has a safety requirement at ASIL A and another at ASIL D. What follows for the test effort?

- a) Both use the ASIL D effort, because a product takes the highest ASIL of its goals
- b) The effort can differ significantly, because the ASIL belongs to a safety goal and its requirements
- c) Both use the ASIL A effort, because the lowest level protects the other requirements
- d) The effort is identical, because the test environment decides the scope
basis: concept: §AUT-2.2.4.2

### Q-ct-aut-17
type: multi(select 2)
objective: AUT-2.2.4.2 · chapter: 2 · level: K2
stem: Which TWO statements about the recommendation levels of ISO 26262 are correct?

- a) A highly recommended method must be applied
- b) A recommended method may be left out without any reason
- c) A method with no recommendation never replaces a recommended or highly recommended method
- d) No recommendation means that the standard advises against the method
- e) The recommendation of a method is the same for all ASIL levels
basis: concept: §AUT-2.2.4.2

### Q-ct-aut-18
type: mcq
objective: AUT-2.4.2 · chapter: 2 · level: K2
stem: Which statement about the word "system" in ASPICE, ISO 26262 and CTFL is correct?

- a) In CTFL a system includes hardware, while ASPICE and ISO 26262 use it for software only
- b) In ISO 26262 a system means a single ECU, while ASPICE and CTFL mean the vehicle
- c) In ASPICE and ISO 26262 a system includes hardware and software, while CTFL uses it for software only
- d) In all three documents a system means software only
basis: concept: §AUT-2.4.2

### Q-ct-aut-19
type: matching
objective: AUT-2.4.2 · chapter: 2 · level: K2
stem: Match the CTFL test levels (1-4) with the ASPICE process that covers them (A-D).

1. Component testing
2. Component integration testing
3. System testing
4. System integration testing

A. Software unit verification (SWE.4)
B. Software component verification and integration verification (SWE.5)
C. Software verification (SWE.6)
D. System integration and integration verification (SYS.4)

- a) 1-A, 2-B, 3-C, 4-D
- b) 1-B, 2-A, 3-C, 4-D
- c) 1-A, 2-C, 3-B, 4-D
- d) 1-A, 2-B, 3-D, 4-C
basis: concept: §AUT-2.4.2

### Q-ct-aut-20
type: mcq
objective: AUT-2.1.2.5 · chapter: 2 · level: K3
stem: A developer changes a threshold in a software unit that has verification measures defined. Which set of activities does the verification of this change need?

- a) Verify the changed lines, run confirmation testing and skip the unchanged parts
- b) Verify the changed code, run confirmation testing and repeat verification of the unchanged parts
- c) Repeat the static analysis, skip the dynamic tests and skip the unchanged parts
- d) Run the system tests, skip the unit measures and skip confirmation testing
basis: concept: §AUT-2.1.2.5

### Q-ct-aut-21
type: mcq
objective: AUT-2.2.5 · chapter: 2 · level: K3
stem: A method table has these rows (A to D are ASIL levels).

Row 1, method m: A +, B ++, C ++, D ++
Row 2a, method n1: A o, B +, C ++, D ++
Row 2b, method n2: A o, B ++, C +, D +

A requirement is rated ASIL B. Which action is correct?

- a) Apply m or justify leaving it out, and choose n1
- b) Apply n1 and n2 only and treat row 1 as optional
- c) Apply m and choose at least n2, with a justification of the combination
- d) Apply m and n1, because the first alternative is preferred
basis: concept: §AUT-2.2.5

### Q-ct-aut-22
type: mcq
objective: AUT-3.1.1 · chapter: 3 · level: K1
stem: What is the motivation behind a test environment in automotive development?

- a) The tester can replace the tests in the vehicle, as situations are reproduced precisely
- b) The tester can reduce the planning, as the environment decides the tests
- c) The tester can avoid models, as a real ECU is available from day one
- d) The tester can test early and still realistically, before the finished ECU exists
basis: concept: §AUT-3.1.1

### Q-ct-aut-23
type: multi(select 2)
objective: AUT-3.1.2 · chapter: 3 · level: K1
stem: Which TWO are general parts of an automotive test environment?

- a) A laboratory, for example with protection from electromagnetic radiation and noise
- b) A fleet of vehicles delivered to customers
- c) Facilities of communication, for example network access and a data logger
- d) A customer support hotline for field returns
- e) A production line for the series ECUs
basis: concept: §AUT-3.1.2

### Q-ct-aut-24
type: not-stem
objective: AUT-3.2.2.2 · chapter: 3 · level: K1
stem: Which of the following is NOT a characteristic of a SiL test environment?

- a) The test object is compiled code, accessed through a wrapper on a computer
- b) The test object is real ECU hardware, and the simulation always runs in real time
- c) Functional suitability, interface and regression tests are very common types of test
- d) The tester can pause the test execution at any time for detailed analysis
basis: concept: §AUT-3.2.2.2

### Q-ct-aut-25
type: mcq
objective: AUT-3.2.3.1 · chapter: 3 · level: K1
stem: Which part of a HiL test environment simulates cable breaks and shorts?

- a) The fault insertion unit
- b) The breakout box
- c) The remaining bus
- d) The signal processing unit
basis: concept: §AUT-3.2.3.1

### Q-ct-aut-26
type: roman
objective: AUT-3.2.4.3 · chapter: 3 · level: K1
stem: Which statements about the XiL test environments in the V-model are correct?

i. MiL can test the technical system design on the left side of the V-model.
ii. SiL suits component and integration tests once units are compiled.
iii. HiL is used for system tests of fully developed functions.
iv. MiL requires the finished ECU hardware.

- a) i, ii and iii only
- b) i and iv only
- c) ii, iii and iv only
- d) i, iii and iv only
basis: concept: §AUT-3.2.4.3

### Q-ct-aut-27
type: mcq
objective: AUT-3.1.3 · chapter: 3 · level: K2
stem: Which test object is typically tested in an open-loop system?

- a) An anti-lock braking controller whose outputs influence its own inputs
- b) A vehicle dynamics control that reacts to its own effect on the vehicle
- c) A motor control that regulates speed using its own output as feedback
- d) A light control that reacts to switch inputs with state-machine-like behavior
basis: concept: §AUT-3.1.3

### Q-ct-aut-28
type: mcq
objective: AUT-3.1.3 · chapter: 3 · level: K2
stem: Which statement describes the difference between closed-loop and open-loop test systems?

- a) In open-loop the outputs return through an environment model to the inputs; in closed-loop the tester defines the inputs
- b) In closed-loop the outputs return through an environment model to the inputs; in open-loop the tester defines the inputs
- c) Closed-loop runs on real hardware in the vehicle; open-loop runs on a model on a computer
- d) Open-loop systems have a feedback loop through the driver; closed-loop systems have none
basis: concept: §AUT-3.1.3

### Q-ct-aut-29
type: mcq
objective: AUT-3.2.1.2 · chapter: 3 · level: K2
stem: Why does the effort of a MiL test environment stop being worthwhile from a certain development phase?

- a) The model can no longer be executed once it is compiled for the target
- b) The simulation can no longer be paused once the scope exceeds a component
- c) The model must be replaced by real hardware when a signal is added
- d) The environment model and the execution time grow disproportionately with the scope
basis: concept: §AUT-3.2.1.2

### Q-ct-aut-30
type: mcq
objective: AUT-3.2.3.2 · chapter: 3 · level: K2
stem: Why can a HiL simulation not be paused or stopped?

- a) The software runs on real hardware, so the simulation always runs in real time
- b) The environment model is too large to keep the state of the simulation in memory
- c) The fault insertion unit blocks the clock of the computer during a test run
- d) HiL can only be executed inside a vehicle on the road at normal driving speed
basis: concept: §AUT-3.2.3.2

### Q-ct-aut-31
type: matching
objective: AUT-3.2.4.1 · chapter: 3 · level: K2
stem: Match the environments (1-3) with the characteristic that fits best (A-C).

1. MiL
2. SiL
3. HiL

A. Defects are found in the compiled software; the environment needs a model and a wrapper
B. Defects are found in the model; all signals of the model can be observed and controlled
C. An integrated system is tested; only hardware and protocol signals are accessible

- a) 1-B, 2-A, 3-C
- b) 1-A, 2-B, 3-C
- c) 1-B, 2-C, 3-A
- d) 1-C, 2-A, 3-B
basis: concept: §AUT-3.2.4.1

### Q-ct-aut-32
type: mcq
objective: AUT-3.2.4.1 · chapter: 3 · level: K2
stem: Which criterion is an advantage of HiL over SiL and MiL?

- a) Its low effort for the implementation and the maintenance of the test environment
- b) Its access to all signals of the test object, as in a model, without special hardware
- c) Its closeness to reality, because the integrated system is tested with real hardware
- d) Its low effort in debugging, because defects are found at the level of the system
basis: concept: §AUT-3.2.4.1

### Q-ct-aut-33
type: mcq
objective: AUT-3.2.4.2 · chapter: 3 · level: K3
stem: A team plans three tests: T1 the control logic of a function that exists only as a model, T2 the equality of the outputs of generated code and the model, T3 the behavior when the supply voltage dips for a short time. Which assignment is best?

- a) T1 in SiL, T2 in MiL, T3 in HiL
- b) T1 in MiL, T2 in HiL, T3 in SiL
- c) T1 in MiL, T2 in SiL, T3 in HiL
- d) T1 in SiL, T2 in HiL, T3 in MiL
basis: concept: §AUT-3.2.4.2

### Q-ct-aut-34
type: mcq
objective: AUT-3.2.4.2 · chapter: 3 · level: K3
stem: A function exists only as an executable model, the specification is incomplete and the team wants to find design defects as early and cheaply as possible. Which environment fits these criteria best?

- a) SiL, since compiled code exists once the model is saved
- b) HiL, since only real hardware shows design defects
- c) MiL, since low maturity of the test object and an incomplete basis are enough there
- d) The vehicle, since only a road test shows whether the model is complete
basis: concept: §AUT-3.2.4.2

### Q-ct-aut-35
type: mcq
objective: AUT-4.2.4 · chapter: 4 · level: K1
stem: How is requirements coverage measured in requirements-based testing?

- a) Test cases traced to at least one atomic requirement, divided by all test cases
- b) Atomic requirements covered by at least one test case, divided by all atomic requirements
- c) Atomic requirements with at least one failed test case, divided by all atomic requirements
- d) Atomic requirements with a reviewed test specification, divided by all atomic requirements
basis: concept: §AUT-4.2.4

### Q-ct-aut-36
type: mcq
objective: AUT-4.2.2 · chapter: 4 · level: K2
stem: Which setup is an example of back-to-back testing?

- a) The inputs derived from the requirements go to the code, and its outputs are compared with the requirements
- b) The same inputs go to the code on the rig at low and at high load, and the response times are compared
- c) The inputs go to the code on the rig, and the engineer judges the plausibility of the outputs on the screen
- d) The same inputs go to the model and to the code generated from it, and the outputs are compared
basis: concept: §AUT-4.2.2

### Q-ct-aut-37
type: mcq
objective: AUT-4.2.3 · chapter: 4 · level: K2
stem: Which is an example of fault injection testing in a HiL environment?

- a) Measuring the response time of the ECU at a constant load for one full hour on the test rig in the laboratory
- b) Comparing the outputs of two versions of the same software for the same inputs over a long test run
- c) Simulating a short circuit on an interface line with a fault insertion unit and watching the reaction
- d) Reviewing the requirement text for ambiguous terms before the tests are designed
basis: concept: §AUT-4.2.3

### Q-ct-aut-38
type: mcq
objective: AUT-4.1.2 · chapter: 4 · level: K3
stem: A requirement says: "The brake light shall switch on promptly when the driver brakes and shall be well visible." Which finding is best supported by the ISO 29148 characteristics?

- a) It is verifiable and singular, but not complete, because the driver is not named
- b) It is unambiguous, because both terms are common words
- c) It is consistent, because it contradicts no other requirement
- d) It is not verifiable, because promptly has no measure, and not singular, because it holds two behaviors
basis: concept: §AUT-4.1.2

### Q-ct-aut-39
type: mcq
objective: AUT-4.2.1 · chapter: 4 · level: K3
stem: A decision is E = B1 AND B2. The candidate tests are TC 1 (B1 true, B2 false), TC 2 (B1 false, B2 true), TC 3 (both true) and TC 4 (both false). Which set gives 100% MC/DC without an unnecessary test?

- a) TC 1, TC 2 and TC 4
- b) TC 2, TC 3 and TC 4
- c) TC 1, TC 2, TC 3 and TC 4
- d) TC 1, TC 2 and TC 3
basis: concept: §AUT-4.2.1

### Q-ct-aut-40
type: mcq
objective: AUT-4.2.5 · chapter: 4 · level: K3
stem: A requirement at ASIL B says that a sensor value from 0 to 250 is mapped to a speed value, and the value range is linear. Which choice of test technique is best supported by the selection factors?

- a) Error guessing, because a linear range is a poor test basis
- b) Boundary value analysis, because it is highly recommended at ASIL B
- c) Statement coverage, because black-box techniques are not part of the tables
- d) Random testing, because a linear mapping behaves the same in the whole range
basis: concept: §AUT-4.2.5
