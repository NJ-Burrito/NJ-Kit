# CT-QDO practice bank: key

One line per question: the key letter(s), then the reason. Under it, one why-not line per wrong option. Cover this file until you have answered.

Q-ct-qdo-01: b -- DevOps is a culture of collaboration, not a separate team, tool, role or goal
why-not: a = tools support the culture and are not a replacement for it
why-not: c = infrastructure as code is a practice that serves the culture
why-not: d = SRE is a related practice, not the heart of DevOps

Q-ct-qdo-02: c -- the separation between development and operations
why-not: a = the first empty version of a pipeline
why-not: b = the series of activities that deliver value
why-not: d = one storage location per information type

Q-ct-qdo-03: b -- 4 failed of 25 deployments = 16%
why-not: a = 4 is the count, not the percentage of 25
why-not: c = 21 is the number of deployments without a failure
why-not: d = 25 is the number of deployments
calc: 4/25*100

Q-ct-qdo-04: a -- automation is pipeline execution, lean is removing bottlenecks, measurement is metrics, sharing is information
why-not: b = pipeline execution is automation (C) and removing bottlenecks is lean (B)
why-not: c = metrics are measurement (A) and shared information is sharing (D)
why-not: d = lean is rethinking testing (B) and measurement is metrics (A)

Q-ct-qdo-05: b -- automation, standard environments and production monitoring give fast feedback
why-not: a = flow is about moving work quickly; the stem stresses information coming back
why-not: c = learning and experimentation is a different way
why-not: d = measurement is a CALMS element, not one of the three ways

Q-ct-qdo-06: d -- that is a benefit of DevOps
why-not: a = a typical pitfall
why-not: b = a typical pitfall
why-not: c = a typical pitfall

Q-ct-qdo-07: c -- all team members together are responsible for quality engineering
why-not: a = independence concerns who tests, not who owns quality
why-not: b = shift-left concerns when to test
why-not: d = quality gates are automatic checks in the pipeline

Q-ct-qdo-08: b -- i, ii and iv are true; iii and v are false
why-not: a = iii is false: an SLI is a measure, not an opinion; ii is missing
why-not: c = iii and v are false
why-not: d = v is false: an SLO is a target, not a cancellation measure; i is missing

Q-ct-qdo-09: d -- one activity group per aspect
why-not: a = repeats one activity for every aspect
why-not: b = contradicts built-in quality
why-not: c = not the practices of the syllabus

Q-ct-qdo-10: c -- DevOps automates all test levels and types
why-not: a = this is true of Agile, not of DevOps
why-not: b = this is true of sequential models, not of DevOps
why-not: d = this is true of sequential models, not of DevOps

Q-ct-qdo-11: a,d -- testing is not a separate phase; production is part of continuous testing
why-not: b = contradicts continuous testing
why-not: c = quality is everyone's responsibility
why-not: e = adaptive improvement refines the strategy

Q-ct-qdo-12: d -- a PR can start the automated run; it does not replace it
why-not: a = a way pull requests support quality
why-not: b = a way pull requests support quality
why-not: c = a way pull requests support quality

Q-ct-qdo-13: d -- examples and acceptance criteria before coding are the Understand activity
why-not: a = discover is about problems of users, not the examples of a story
why-not: b = plan slices and prioritises stories
why-not: c = release comes after the build and the tests

Q-ct-qdo-14: b -- a broken build is fixed at once, possibly by rolling back
why-not: a = the team did merge frequently
why-not: c = the stem does not say the tests were skipped
why-not: d = the stem does not say the code was split

Q-ct-qdo-15: c -- a manual decision on a deployable build is continuous delivery
why-not: a = continuous deployment has no human decision before production
why-not: b = in the stem the build is tested before the decision
why-not: d = continuous integration does not by itself make the software deployable

Q-ct-qdo-16: a -- hidden feature, environment swap, small subset, variant comparison
why-not: b = the swap of identical environments is blue-green (A)
why-not: c = the hidden feature is a dark launch (D)
why-not: d = comparing variants is A/B testing (B)

Q-ct-qdo-17: c -- the first step
why-not: a = the stages hold no content yet
why-not: b = no tests run yet
why-not: d = no release logic exists yet

Q-ct-qdo-18: d -- code and definitions live in version control
why-not: a = the artifact system stores built outputs, not the sources
why-not: b = observability collects runtime data
why-not: c = documents are not pipeline code

Q-ct-qdo-19: a -- traceability shows what is affected by the change
why-not: b = selection from history is statistical analysis
why-not: c = flaky detection is statistical analysis
why-not: d = coverage is measured from execution, not from links

Q-ct-qdo-20: b -- 45 / 50 x 100 = 90%
why-not: a = 10% is the failure rate
why-not: c = 45 is the count of successful builds
why-not: d = 80% does not follow from 45 of 50
calc: 45/50*100

Q-ct-qdo-21: a -- artificial data, high-volume copies, a representative slice, hidden personal data
why-not: b = copying existing data is cloning (C)
why-not: c = a representative slice is subsetting (A)
why-not: d = copying for volume is cloning (C)

Q-ct-qdo-22: c -- statistical analysis of past results reveals trends and patterns
why-not: a = prediction of defect-prone areas is a different use of the history
why-not: b = ordering optimises the feedback, it does not reveal trends or patterns
why-not: d = effort estimation is not what the stem describes

Q-ct-qdo-23: d -- i, ii and iii are true; iv and v are false
why-not: a = iv is false: controlled environments are created by code, not by hand
why-not: b = v is false: environments can be replicated in the cloud
why-not: c = iv and v are false

Q-ct-qdo-24: a -- several suites and a selection by risk, tags and features keep the pipeline fast and cheap
why-not: b = parallel runs still execute every test and use energy
why-not: c = data subsetting does not reduce the number of tests
why-not: d = self-healing concerns stability, not the amount of tests run

Q-ct-qdo-25: b -- define, write the tests, run them in the pipeline, version the contracts
why-not: a = versioning comes after the tests exist and run
why-not: c = tests cannot run before they are written
why-not: d = tests cannot be written before the contract is defined

Q-ct-qdo-26: b -- sequential models automate mostly late in the testing phase
why-not: a = that describes DevOps
why-not: c = that describes iterative or Agile work
why-not: d = monitoring does not replace automation in any model

Q-ct-qdo-27: c -- manual testing adds information such as usability that automation cannot give
why-not: a = dependency scanning is automated in the pipeline
why-not: b = contract tests are automated in the pipeline
why-not: d = rollback checks are automated in the pipeline

Q-ct-qdo-28: b,d -- the pipeline can trigger charters; manual and automated results are combined
why-not: a = they are executed manually
why-not: c = they should be registered in the pipeline
why-not: e = it may, controlled by feature toggles

Q-ct-qdo-29: a -- many configurations are covered quickly
why-not: b = an event aimed at a shared view of the quality level
why-not: c = checks an API agreement, not users
why-not: d = too narrow

Q-ct-qdo-30: d -- teams compete to give the most valuable assessment of quality
why-not: a = counting defects rewards the wrong result
why-not: b = a quality hunt is a competition between teams
why-not: c = it is a time-boxed event about quality, not about automation

Q-ct-qdo-31: a -- chaos engineering tools inject faults to validate resilience
why-not: b = monitoring watches production and does not inject faults
why-not: c = security scanning looks for vulnerabilities
why-not: d = performance tools apply load, not faults

Q-ct-qdo-32: a -- not a QA tool of the pipeline
why-not: b = a typical tool
why-not: c = a typical tool
why-not: d = a typical tool

Q-ct-qdo-33: a -- build artifact and dependency management is not testing
why-not: b = scanning is a security test
why-not: c = checking standards is static testing
why-not: d = watching production is testing in production

Q-ct-qdo-34: b -- progressive delivery combines canary releases and phased rollouts
why-not: a = a canary release is one of the two elements
why-not: c = a phased rollout is one of the two elements
why-not: d = ring deployment is not the combination named in the syllabus

Q-ct-qdo-35: c -- i, ii and iv are true; iii and v are false
why-not: a = iii and v are false
why-not: b = iii is false: declarative lists the target state
why-not: d = v is false: IaC does not change the environment by hand

Q-ct-qdo-36: d -- supports A/B testing
why-not: a = enables features in line with release on demand
why-not: b = gives real-time control over system behaviour
why-not: c = controls access for users or roles

Q-ct-qdo-37: d -- trunk-based development integrates every change into the main branch
why-not: a = feature branches delay the integration
why-not: b = release branches keep versions apart
why-not: c = gitflow uses an intermediate branch

Q-ct-qdo-38: c -- experimenting on a system to withstand turbulent conditions
why-not: a = validates an agreement between provider and consumers
why-not: b = swaps two identical environments
why-not: d = evaluates code without executing it

Q-ct-qdo-39: a -- telemetry collects the data, observability analyses it
why-not: b = that describes observability
why-not: c = that describes monitoring
why-not: d = that describes traffic replay

Q-ct-qdo-40: b -- a detected vulnerability stops the pipeline
why-not: a = a known vulnerability is not released with only a flag
why-not: c = the check is made on every run
why-not: d = the stem concerns a build that is not deployed yet

