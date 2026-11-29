# CT-PT practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.

Q-ct-pt-01: d -- reviews of schemas and queries are static performance activities
why-not: a = dynamic testing runs the system, for example profiling during unit tests
why-not: b = a type of performance test that watches stability over time, not a testing type
why-not: c = a type of performance test about simultaneous actions, not a testing type

Q-ct-pt-02: d -- repeating on an unchanged system should give statistically identical results
why-not: a = representativeness is a separate principle; nothing in the stem concerns the conditions
why-not: b = cost and time are separate principles; the stem is about repeatability
why-not: c = expectations of the stakeholders are a separate principle; the stem is about repeatability

Q-ct-pt-03: a -- spike is the burst, endurance the long run, scalability the growth, capacity the supported amount
why-not: b = endurance is the long stable run (C); growth without breaking requirements is scalability (D)
why-not: c = the burst is spike (B) and the long run is endurance (C)
why-not: d = how many users are supported is capacity (A); growth is scalability (D)

Q-ct-pt-04: d -- a sudden burst of peak load followed by a check of the return to a steady state
why-not: a = increasing realistic loads from a controlled number of users, without the sudden burst
why-not: b = stability over a long operational time frame
why-not: c = the number of users supported while meeting the objectives

Q-ct-pt-05: d -- protocol capture and replay is the classic repeatable way to simulate very many users
why-not: a = possible, but each UI instance needs heavy resources and the scripts are fragile to UI changes
why-not: b = crowd load is not reproducible or precise and is hard to organise
why-not: c = a functional suite checks behaviour and does not model a load profile

Q-ct-pt-06: b -- degraded response over time with rising memory is typically caused by leaks, fragmentation or database growth
why-not: a = undersized time-outs cause graceless handling of errors at heavy load
why-not: c = bad database design causes slow response under all load levels, not a gradual drift
why-not: d = network saturation causes slow response under moderate-to-heavy load, not a drift at constant load

Q-ct-pt-07: c -- good utilization does not prove good response time
why-not: a = response time and throughput must be judged as well; utilization alone does not decide acceptance
why-not: b = nothing in the figures locates the cause in the network
why-not: d = performance testing often lacks a test oracle, so results need interpretation

Q-ct-pt-08: a -- grouped by environment, defined in context, aligned to goals with GQM
why-not: b = more metrics are not better, each needs consistent collection
why-not: c = the metrics depend on business context, operational context and objectives
why-not: d = the set of metrics varies with context, so v is false

Q-ct-pt-09: d -- aggregation turns detail into a big picture and trends that stakeholders can understand
why-not: a = aggregation is for understanding, not for saving storage
why-not: b = outliers are analysed, not removed to meet a target
why-not: c = the tool still collects the detailed metrics that are aggregated afterwards

Q-ct-pt-10: b -- compiles metrics from server logs
why-not: a = supervises the running system and alerts administrators
why-not: c = reports metrics for the load it generated
why-not: d = not a source of performance metrics

Q-ct-pt-11: a -- control measures such as adding load generation capacity are defined in monitoring and control
why-not: b = planning defines the approach and the schedule, not the response to a live deviation
why-not: c = analysis decides the load levels and the transactions to test
why-not: d = completion archives scripts and data and delivers the summary report

Q-ct-pt-12: a -- analysis picks levels and transactions, design builds modular cases, implementation builds procedures and data, completion archives
why-not: b = deciding load levels is analysis (B); modular cases are design (D)
why-not: c = procedures and data are implementation (A); archiving is completion (C)
why-not: d = modular cases are design (D); procedures and data are implementation (A)

Q-ct-pt-13: b -- that belongs to test completion
why-not: a = a typical implementation task
why-not: c = a typical implementation task
why-not: d = a typical implementation task

Q-ct-pt-14: b -- dynamic, location-dependent servers add the risk of critical flows through remote servers
why-not: a = that is a risk of virtualized architectures
why-not: c = that is a risk of mobile applications
why-not: d = that is a risk of single-machine set-ups, not of a dynamic system

Q-ct-pt-15: b,d -- a typical mobile risk; a typical mobile risk
why-not: a = a risk of dynamic or cloud-based systems
why-not: c = a mainframe risk
why-not: e = a distributed-system risk

Q-ct-pt-16: c -- performance risk analysis starts early and is repeated, since late discovery of defects from early decisions is costly
why-not: a = stakeholders beyond the developers must take part in the analysis
why-not: b = waiting for measured results is exactly the late discovery the process avoids
why-not: d = the risks change with the project, so the analysis must be repeated

Q-ct-pt-17: d -- build-level tests run on an on-demand environment and check that a change does not hurt performance
why-not: a = a full-scale test is too slow and costly for every build; it belongs to the system level
why-not: b = endurance runs are too long for a per-build check
why-not: c = manual sessions cannot give the fast, repeatable feedback a pipeline needs

Q-ct-pt-18: a -- a scaling and degradation question
why-not: b = a user-based objective about satisfaction
why-not: c = a business communication topic
why-not: d = a user-based objective about the business goal

Q-ct-pt-19: a -- criteria, data and the environment extrapolation are plan content
why-not: b = the application source code is not plan content
why-not: c = neither source code nor reviews belong in the plan
why-not: d = reviews of testers are not plan content, and test data is missing

Q-ct-pt-20: a -- a browser user is emulated at protocol level with HTTP or HTTPS
why-not: b = SMTP carries mail, not browser traffic
why-not: c = JDBC carries database queries, not browser traffic
why-not: d = LDAP carries directory lookups, not browser traffic

Q-ct-pt-21: c -- a modelling language, not a communication protocol
why-not: a = a database protocol
why-not: b = a web service protocol
why-not: d = a network protocol

Q-ct-pt-22: c -- response time plus think time
why-not: a = that is only the response time
why-not: b = the difference, not the sum
why-not: d = the product, not the sum
calc: 3+7

Q-ct-pt-23: b -- individual and aggregate activities measured in one test
why-not: a = the delay between user actions
why-not: c = make users wait for an event
why-not: d = a steadily increasing load

Q-ct-pt-24: b -- profiles start simple and are refined only as the objectives require, with stakeholder review
why-not: a = excess detail is costly and the syllabus advises against it
why-not: c = profiles must be reviewed and adapted to the system under test
why-not: d = registered users alone do not describe the actions and frequencies

Q-ct-pt-25: c -- 240 users x 15 seconds = 3,600 seconds = 60 minutes
why-not: a = 240 divided by 15 is the wrong operation
why-not: b = no step of the calculation gives 90 minutes
why-not: d = 45 minutes would ramp up only 180 users
calc: 240*15/60

Q-ct-pt-26: d -- 18,000 / 3,600 = 5 transactions per second; 5 x (25 + 5) s = 150 virtual users
why-not: a = this ignores the processing time (5 x 25)
why-not: b = this skips the division by 3,600 / ignores the cycle time
why-not: c = 5 x 35 adds an extra 5 seconds that are not in the cycle
calc: 18000/3600*(25+5)

Q-ct-pt-27: a -- scripts have an initialisation, main sections that repeat, and a clean-up
why-not: b = capture and analysis are not the script sections the syllabus names
why-not: c = a login and logout pair is part of the logic, not the section structure
why-not: d = set-up runs once, not for every transaction

Q-ct-pt-28: c -- default error handling is minimal; add content checks
why-not: a = recommended for data collection
why-not: b = recommended result verification
why-not: d = a recommended way to invoke an action concurrently

Q-ct-pt-29: b -- dynamic values such as session ids are correlated
why-not: a = parameterisation supplies user data; a session id is created by the server at run time
why-not: c = synchronization points align users in time and do not supply the id
why-not: d = a content check detects the failure but does not remove it

Q-ct-pt-30: c -- identical data leads to cached or locked data and misleading results
why-not: a = correlation handles values created by the server, not the user data
why-not: b = synchronization points do not address repeated data
why-not: d = think time controls pacing, not the variety of data

Q-ct-pt-31: d -- 200 / 20 = 10 seconds per cycle; 10 - 4 = 6 seconds of think time
why-not: a = 10 seconds is the whole cycle; the processing time must be subtracted
why-not: b = 14 seconds adds the processing time instead of subtracting it
why-not: c = 40 seconds multiplies instead of subtracting
calc: 200/20-4

Q-ct-pt-32: a,c -- correlation; avoids caching and locking distortion
why-not: b = think time must match the profile
why-not: d = misleading results
why-not: e = default checks are minimal

Q-ct-pt-33: a -- adjusting memory parameters avoids paging on the smaller machine
why-not: b = smaller data makes the test less representative
why-not: c = performance is not a linear function of the environment, so scaling gives wrong results
why-not: d = running on production risks the live service and is not what the syllabus suggests

Q-ct-pt-34: b -- i, iii, iv and v are true; ii is false because load generators must be monitored
why-not: a = ii is false: load generators must be monitored
why-not: c = i is true and v is true, so leaving them out is wrong; ii is false
why-not: d = iv is true and ii is false

Q-ct-pt-35: c -- an isolated environment reduces noise so small effects become visible
why-not: a = shared and elastic resources add variation that hides small effects
why-not: b = neighbouring workloads add noise to the measurements
why-not: d = other users of the environment add noise to the measurements

Q-ct-pt-36: d -- in the steady state all users are active and behaviour is stable, so results are easier to analyse
why-not: a = transient states can be tested; they are only harder to analyse
why-not: b = caching may help, but it is not the reason for the focus
why-not: c = resource use is measured throughout the run

Q-ct-pt-37: b -- the 9th of 10 sorted values
why-not: a = the average, skewed by the outlier
why-not: c = the maximum
why-not: d = the median

Q-ct-pt-38: c -- controls the generators and shows reports
why-not: a = creates and executes the client instances
why-not: b = supervises the system under test
why-not: d = compiles metrics from server logs

Q-ct-pt-39: a -- load from several points of presence is more realistic than load from one network
why-not: b = robustness is not the reason for the distribution
why-not: c = clock differences remain and are not the reason
why-not: d = the network still matters and is part of the analysis

Q-ct-pt-40: b -- the testers' lack of skill makes understandability the factor to weigh
why-not: a = compatibility matters for every tool and is not what the scenario puts in doubt
why-not: c = scalability is not the issue for two testers
why-not: d = monitoring is a feature of both tools, not the decisive difference

