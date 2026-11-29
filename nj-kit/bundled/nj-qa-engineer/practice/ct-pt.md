# CT-PT practice bank

One mock of 40 items that follows the official exam table of the CT-PT syllabus: 6 / 4 / 7 / 20 / 3 questions for the chapters in order, with the K-level split of each chapter (chapter counts are KB entries 1905 to 1909; K1 2, K2 25, K3 4, K4 9 as their sum [calc]). Each item tests one objective. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam (link only) remains the readiness test. A score on this bank is not a score on the exam. The key and the reasons are in practice/ct-pt.key.md.

## Mock 1

### Q-ct-pt-01
type: mcq
objective: PTFL-1.3.1 · chapter: 1 · level: K1
stem: A team reviews the database schema and the stored queries of a new system for missing indexes before any code is executed. Which testing type in performance testing is this?

- a) Dynamic testing
- b) Endurance testing
- c) Concurrency testing
- d) Static testing
basis: concept: §PTFL-1.3.1

### Q-ct-pt-02
type: mcq
objective: PTFL-1.1.1 · chapter: 1 · level: K2
stem: A tester runs the same performance test twice on an unchanged system and gets clearly different response times. Which principle of performance testing is violated?

- a) Test conditions should be representative of the real use of the system in production
- b) Tests should be affordable in cost and time for the project
- c) Tests should meet the expectations of users, designers and operations staff
- d) Results should be reproducible within a tolerance on an unchanged system
basis: concept: §PTFL-1.1.1

### Q-ct-pt-03
type: matching
objective: PTFL-1.2.1 · chapter: 1 · level: K2
stem: Match the performance test types (1-4) with the question each answers (A-D).

1. Spike testing
2. Endurance testing
3. Scalability testing
4. Capacity testing

A. How many users can the system support while still meeting its stated objectives?
B. Can the system absorb a sudden burst and then return to a steady state?
C. Does the system stay stable over a long, realistic period without leaks?
D. Can the system grow with more users or data without breaking today's requirements?

- a) 1-B, 2-C, 3-D, 4-A
- b) 1-B, 2-D, 3-C, 4-A
- c) 1-C, 2-B, 3-D, 4-A
- d) 1-B, 2-C, 3-A, 4-D
basis: concept: §PTFL-1.2.1

### Q-ct-pt-04
type: mcq
objective: PTFL-1.2.1 · chapter: 1 · level: K2
stem: Tickets for a major concert go on sale at exactly noon and thousands of users arrive in the first second. The team wants to know whether the system copes and then returns to normal. Which type of performance testing fits?

- a) Load testing
- b) Endurance testing
- c) Capacity testing
- d) Spike testing
basis: concept: §PTFL-1.2.1

### Q-ct-pt-05
type: mcq
objective: PTFL-1.4.1 · chapter: 1 · level: K2
stem: A team must generate the load of a very large number of virtual users repeatably and reliably with a tool. Which load generation approach is the classic one?

- a) Driving the graphical user interface of many client instances at the same time
- b) Organising a crowd of real users who take part in one coordinated test
- c) Running the functional regression suite on many machines in parallel
- d) Capturing the communication protocol between client and server and replaying it
basis: concept: §PTFL-1.4.1

### Q-ct-pt-06
type: mcq
objective: PTFL-1.5.1 · chapter: 1 · level: K2
stem: Response time degrades gradually during a long test at constant load, and memory use keeps rising. Which cause is typical for this failure mode?

- a) Time-out values set too low for the transactions that wait for resources
- b) Memory that is allocated by the application and never released during the run
- c) Database design that makes queries slow at every load level
- d) Network links that saturate once the load becomes moderate or heavy
basis: concept: §PTFL-1.5.1

### Q-ct-pt-07
type: mcq
objective: PTFL-2.4.1 · chapter: 2 · level: K1
stem: All key servers show resource utilization well below the planned limit, yet the checkout transaction is ten times slower than required. What does this recall about typical performance results?

- a) Utilization targets are the acceptance criteria that matter most for a release
- b) Slow transactions of this kind point to a defect in the network, not in the servers
- c) Good utilization figures can hide a failing response time, so results need interpretation
- d) Performance results have an expected value that is taken from the specification
basis: concept: §PTFL-2.4.1

### Q-ct-pt-08
type: roman
objective: PTFL-2.1.1 · chapter: 2 · level: K2
stem: Which statements about performance metrics are correct?

i. Metrics are commonly grouped by technical, business and operational environment.
ii. Collecting as many metrics as possible always improves the analysis.
iii. Response time is a measure that must be defined in context, for example time of day and concurrent users.
iv. Goal-Question-Metric helps to align metrics with performance goals.
v. The same set of metrics suits every system.

- a) i, iii and iv only
- b) i, ii and iii only
- c) ii, iv and v only
- d) i, iii, iv and v only
basis: concept: §PTFL-2.1.1

### Q-ct-pt-09
type: mcq
objective: PTFL-2.2.1 · chapter: 2 · level: K2
stem: Business stakeholders are overwhelmed by thousands of detailed measurements. Why does the syllabus aggregate performance results?

- a) To reduce the storage cost of the raw measurements after every single test run
- b) To remove outliers so that the response time target is met more easily
- c) To limit the number of metrics that the monitoring tool must collect
- d) To give stakeholders an understandable overview of trends, not raw data
basis: concept: §PTFL-2.2.1

### Q-ct-pt-10
type: mcq
objective: PTFL-2.3.1 · chapter: 2 · level: K2
stem: A team needs to scan server logs for SQL time-outs, deadlocks and memory exhaustion and to turn them into charts. Which source of performance metrics is this?

- a) A performance monitoring tool
- b) A log analysis tool
- c) A performance test tool
- d) A functional test tool
basis: concept: §PTFL-2.3.1

### Q-ct-pt-11
type: mcq
objective: PTFL-3.1.1 · chapter: 3 · level: K2
stem: Midway through a test the load generators saturate and the load no longer reaches the target. During which activity are control measures such as adding load generation capacity defined?

- a) Test monitoring and control
- b) Test planning and estimation of the effort
- c) Test analysis of the test basis
- d) Test completion and final reporting
basis: concept: §PTFL-3.1.1

### Q-ct-pt-12
type: matching
objective: PTFL-3.1.1 · chapter: 3 · level: K2
stem: Match the performance testing activities (1-4) with their typical tasks (A-D).

1. Test analysis
2. Test design
3. Test implementation
4. Test completion

A. Order test cases into procedures and prepare production-like data
B. Decide load levels, timing conditions and the transactions to test
C. Archive scripts and data and deliver the summary report
D. Create modular test cases that can be combined into larger tests

- a) 1-B, 2-D, 3-A, 4-C
- b) 1-D, 2-B, 3-A, 4-C
- c) 1-B, 2-D, 3-C, 4-A
- d) 1-B, 2-A, 3-D, 4-C
basis: concept: §PTFL-3.1.1

### Q-ct-pt-13
type: not-stem
objective: PTFL-3.1.1 · chapter: 3 · level: K2
stem: Which of the following is NOT a typical task of performance test implementation?

- a) Resetting the test environment before each execution
- b) Reporting results to the stakeholders in a test summary report
- c) Establishing test data representative of production in volume and type
- d) Ordering performance test cases into performance test procedures
basis: concept: §PTFL-3.1.1

### Q-ct-pt-14
type: mcq
objective: PTFL-3.2.1 · chapter: 3 · level: K2
stem: An e-commerce system reaches inventory databases that change dynamically depending on the location of the person ordering. Which additional performance risk applies compared with a multi-tier system?

- a) Hardware overload because virtual machines share the same physical host
- b) Critical flows depend on remote servers that may be unreliable or unpredictable
- c) Interaction with other applications running on the same mobile device
- d) Interference from background security software on one single machine
basis: concept: §PTFL-3.2.1

### Q-ct-pt-15
type: multi(select 2)
objective: PTFL-3.2.1 · chapter: 3 · level: K2
stem: Which TWO risks are typical for mobile applications, in addition to the risks of client-server and web applications?

- a) Self-scaling features that were not configured correctly
- b) Limited and variable device resources such as battery and memory
- c) New API access to a decades-old batch system causing unexpected load
- d) Slow data flows from sensors or radios on the device
- e) Servers changing dynamically by user location
basis: concept: §PTFL-3.2.1

### Q-ct-pt-16
type: mcq
objective: PTFL-3.3.1 · chapter: 3 · level: K4
stem: A project team plans performance risk analysis once, during system test, because "that is when the data is large enough". Based on the syllabus process, what is the best criticism?

- a) Risk analysis should be repeated each sprint by the developers alone, who know the design best
- b) Risk analysis should rely on the measured results of the system test to be reliable and complete
- c) Risk analysis should start early and be repeated, since late fixes of early decisions are costly
- d) Risk analysis should be done once at the start and then kept as a fixed baseline
basis: concept: §PTFL-3.3.1

### Q-ct-pt-17
type: mcq
objective: PTFL-3.4.1 · chapter: 3 · level: K4
stem: An Agile project with a CI pipeline wants performance tests on every build. Which kind of performance test suits the build level?

- a) A full production-scale load test of the whole release on a dedicated, separate environment
- b) A single long endurance run started once per release in a lab
- c) Manual exploratory sessions by performance experts after each deployment
- d) Small, fast tests on an on-demand environment that detect regressions of a change
basis: concept: §PTFL-3.4.1

### Q-ct-pt-18
type: mcq
objective: PTFL-4.1.1 · chapter: 4 · level: K4
stem: The product owner says "customers must not wait", operations say "keep CPU under three quarters", and the finance director wants the cost of tests known. Which objective is a technical objective?

- a) Find the load at which the CPU of the application server exceeds the agreed limit
- b) Keep 90% of checkout page loads at or below the agreed time for users
- c) Show the cost of the planned tests against how representative the results will be for the board
- d) Check that no customer sees an error during the sale
basis: concept: §PTFL-4.1.1

### Q-ct-pt-19
type: roman
objective: PTFL-4.1.2 · chapter: 4 · level: K4
stem: Which items belong in a performance test plan?

i. Acceptance criteria related to objectives, SLAs and baseline values
ii. Test data, including how production data is masked
iii. The detailed source code of the application under test
iv. A statement of how results from a smaller test environment are extrapolated
v. The personal performance reviews of the testers

- a) i, ii and iv only
- b) i, ii and iii only
- c) ii, iii and v only
- d) i, iv and v only
basis: concept: §PTFL-4.1.2

### Q-ct-pt-20
type: mcq
objective: PTFL-4.2.1 · chapter: 4 · level: K2
stem: A tester wants to emulate a web browser user end to end while bypassing the graphical interface. Which protocol is typically used?

- a) HTTP or HTTPS, the protocol for the traffic of a web browser
- b) SMTP, the protocol for the traffic of an e-mail server
- c) JDBC, the protocol for the queries sent to a database
- d) LDAP, the protocol for the lookups that a client sends to a directory service
basis: concept: §PTFL-4.2.1

### Q-ct-pt-21
type: not-stem
objective: PTFL-4.2.1 · chapter: 4 · level: K2
stem: Which of the following is NOT a protocol typically encountered in performance testing?

- a) JDBC
- b) SOAP
- c) UML
- d) LDAP
basis: concept: §PTFL-4.2.1

### Q-ct-pt-22
type: mcq
objective: PTFL-4.2.2 · chapter: 4 · level: K2
stem: A transaction has a response time of 3 seconds, followed by a think time of 7 seconds. What is the elapsed time for that transaction?

- a) 3 seconds
- b) 4 seconds
- c) 10 seconds
- d) 21 seconds
basis: concept: §PTFL-4.2.2

### Q-ct-pt-23
type: mcq
objective: PTFL-4.2.2 · chapter: 4 · level: K2
stem: A tester wants one test to report the time of "search item", "add to cart", "pay" and "confirm" and also the time of the whole order. Which concept allows this?

- a) Think time
- b) Nested transactions
- c) Synchronization points
- d) Ramp-up
basis: concept: §PTFL-4.2.2

### Q-ct-pt-24
type: mcq
objective: PTFL-4.2.3 · chapter: 4 · level: K4
stem: A tester must build operational profiles for a new web shop. Which approach follows the syllabus?

- a) Model every user role in full detail first, to avoid rework in later tests
- b) Start with simple, broad profiles and refine them only as far as the test objectives need
- c) Take the profiles of a similar system and use them unchanged
- d) Derive the profiles from the number of registered users and their roles
basis: concept: §PTFL-4.2.3

### Q-ct-pt-25
type: mcq
objective: PTFL-4.2.4 · chapter: 4 · level: K4
stem: A load profile adds one virtual user every 15 seconds until 240 virtual users are reached. How long does the ramp-up take?

- a) 16 minutes
- b) 90 minutes
- c) 60 minutes
- d) 45 minutes
basis: concept: §PTFL-4.2.4

### Q-ct-pt-26
type: mcq
objective: PTFL-4.2.5 · chapter: 4 · level: K4
stem: A test must produce 18,000 transactions per hour. The think time is 25 seconds and the processing time 5 seconds. How many virtual users are needed?

- a) 125
- b) 600
- c) 175
- d) 150
basis: concept: §PTFL-4.2.5

### Q-ct-pt-27
type: mcq
objective: PTFL-4.2.6 · chapter: 4 · level: K2
stem: Which structure does the syllabus describe for a performance test script?

- a) An initialisation section, main sections run many times, and a clean-up section
- b) A capture section, a replay section run once, and an analysis section
- c) A login section, a main section looped without end, and a logout section
- d) A set-up section run for every transaction and a final main section
basis: concept: §PTFL-4.2.6

### Q-ct-pt-28
type: not-stem
objective: PTFL-4.2.6 · chapter: 4 · level: K2
stem: Which of the following is NOT a recommended part of the logic of a performance test script?

- a) Timers around a meaningful unit of logical work such as a business transaction
- b) Checks of what the response actually contains
- c) Relying only on the default HTTP return code to judge success
- d) Synchronization points where users must act together
basis: concept: §PTFL-4.2.6

### Q-ct-pt-29
type: mcq
objective: PTFL-4.2.7 · chapter: 4 · level: K3
stem: After recording a protocol-level script, every playback fails with "session invalid". The session id from the login response was recorded as a fixed value. What must the tester do?

- a) Parameterise: read the session id from a data file with one value per user
- b) Correlate: take the session id from the login response into a variable and reuse it
- c) Add a synchronization point after the login so that all users log in together
- d) Add a check of the login response content before the next request
basis: concept: §PTFL-4.2.7

### Q-ct-pt-30
type: mcq
objective: PTFL-4.2.7 · chapter: 4 · level: K3
stem: A recorded script is played back by hundreds of virtual users with the same user name and the same data. Which step of implementing the script was missed, and why does it matter?

- a) Correlation of dynamic values; without it the server rejects the requests
- b) Adding synchronization points; without them the users do not act together
- c) Parameterisation of user data; without it caching and locking distort the results
- d) Adding think time; without it the load is higher than the profile
basis: concept: §PTFL-4.2.7

### Q-ct-pt-31
type: mcq
objective: PTFL-4.2.7 · chapter: 4 · level: K3
stem: A script runs 200 virtual users and the load profile requires 20 transactions per second. Processing time is 4 seconds. Which think time must the script use?

- a) 10 seconds
- b) 14 seconds
- c) 40 seconds
- d) 6 seconds
basis: concept: §PTFL-4.2.7

### Q-ct-pt-32
type: multi(select 2)
objective: PTFL-4.2.7 · chapter: 4 · level: K3
stem: Which TWO actions belong to implementing a protocol-level script from a recording?

- a) Replace recorded context identifiers with variables taken from responses
- b) Remove all think time so the script runs as fast as possible
- c) Parameterise user data so that each virtual user uses suitably different values
- d) Run all virtual users with one account to simplify the data
- e) Delete the result checks because the tool checks the content
basis: concept: §PTFL-4.2.7

### Q-ct-pt-33
type: mcq
objective: PTFL-4.2.8 · chapter: 4 · level: K2
stem: Test machines have less physical memory than production. What does the syllabus suggest?

- a) Adjust software memory parameters, such as the heap size, to avoid paging
- b) Reduce the data volume so that the working set fits into the memory
- c) Scale the measured results by the ratio of the memory sizes
- d) Run the test on the production machines during off-peak hours
basis: concept: §PTFL-4.2.8

### Q-ct-pt-34
type: roman
objective: PTFL-4.2.8 · chapter: 4 · level: K2
stem: Which statements about preparing for performance test execution are correct?

i. A stub can replace an unavailable third-party component such as card processing.
ii. Load generators do not need to be monitored.
iii. The environment and set-up should be validated with a controlled set of tests.
iv. Data changed during a test may need to be restored before the next cycle.
v. For global systems, load generators may be placed where the users are.

- a) i, ii, iii and iv only
- b) i, iii, iv and v only
- c) ii, iii, iv and v only
- d) i, ii, iii and v only
basis: concept: §PTFL-4.2.8

### Q-ct-pt-35
type: mcq
objective: PTFL-4.2.8 · chapter: 4 · level: K2
stem: A team needs to see even small effects of a performance optimisation. Which environment is generally better suited?

- a) A shared cloud environment with elastic scaling
- b) A virtualized environment hosted next to other teams' systems
- c) A dedicated, isolated lab network with controlled hardware
- d) A staging environment that is shared with the functional testers
basis: concept: §PTFL-4.2.8

### Q-ct-pt-36
type: mcq
objective: PTFL-4.3.1 · chapter: 4 · level: K2
stem: Why do performance tests usually focus on the steady state?

- a) Because transient states are outside the scope of performance testing
- b) Because response times are lowest once caches are filled and the system is warm
- c) Because resource use can be measured only after the ramp-down has finished
- d) Because stable behaviour with all users active makes the results easier to analyse
basis: KB#2080

### Q-ct-pt-37
type: mcq
objective: PTFL-4.4.1 · chapter: 4 · level: K4
stem: Ten response times in seconds: 1.0, 1.2, 1.1, 1.4, 1.3, 1.0, 1.2, 1.5, 1.1, 7.0. What is the 90th percentile by nearest rank?

- a) 1.78 s
- b) 1.5 s
- c) 7.0 s
- d) 1.2 s
basis: concept: §PTFL-4.4.1

### Q-ct-pt-38
type: mcq
objective: PTFL-5.1.1 · chapter: 5 · level: K2
stem: Which tool starts and stops the load generators and aggregates metrics from the defined transactions?

- a) The load generator creating the client instances
- b) The monitoring tool watching the system under test
- c) The load management console
- d) The log analysis tool for the server logs
basis: concept: §PTFL-5.1.1

### Q-ct-pt-39
type: mcq
objective: PTFL-5.1.1 · chapter: 5 · level: K2
stem: Why do performance tests often use load generators with several points of presence?

- a) So that the load comes from different networks and locations, which adds realism
- b) So that a failing generator does not stop the whole test run
- c) So that response times from all generators can be summed without clock differences
- d) So that the network between generators and server can be ignored in the analysis
basis: concept: §PTFL-5.1.1

### Q-ct-pt-40
type: mcq
objective: PTFL-5.2.1 · chapter: 5 · level: K4
stem: A team of two testers with no scripting skill must run complex, highly programmable scenarios. Tool X is cheap but needs expert scripting; Tool Y has a record-and-replay GUI and limited programmability. Which factor needs the most attention?

- a) Compatibility, since the tool must work with the protocols of the system under test
- b) Understandability, since unskilled use of a complex tool gives inaccurate results
- c) Scalability, since the tool must generate the load of the planned virtual users
- d) Monitoring, since the tool must show the resource usage during the run
basis: concept: §PTFL-5.2.1

