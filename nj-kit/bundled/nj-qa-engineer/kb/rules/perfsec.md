# Rule pack: perfsec (performance, security and accessibility)

### R-PERFSEC-001 · Define load as an operational profile
**Rule:** Build the load profile from realistic operational profiles (virtual users performing defined activities over a period) and drive throughput targets with arrival-rate executors, not a bare count of users.
**When:** Designing a load test in JMeter or k6.
**Because:** #1048, #2073
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** performance-testing, load-profile, k6, ct-pt

### R-PERFSEC-002 · Report percentiles, not only averages
**Rule:** Report response time as percentiles such as the 90th or 95th and set percentile thresholds, because averages are skewed by outliers.
**When:** Reporting or setting pass criteria for response time.
**Because:** #1049, #336
**Strength:** binding
**Decay:** evergreen
**Tags:** performance-testing, percentiles, thresholds, k6

### R-PERFSEC-003 · Take a baseline first
**Rule:** Record a baseline set of metrics before changing anything, so later measurements can show improvement or confirm acceptance criteria.
**When:** Starting a performance test cycle or tuning a system.
**Because:** #1050
**Strength:** binding
**Decay:** evergreen
**Tags:** performance-testing, baseline, ct-pt

### R-PERFSEC-004 · Add think time
**Rule:** Add think time between simulated actions so the script behaves like a real user pausing, using a timer in JMeter.
**When:** Writing a load script that fires requests back to back.
**Because:** #1051, #183
**Strength:** advisory
**Decay:** evergreen
**Tags:** performance-testing, think-time, jmeter, ct-pt

### R-PERFSEC-005 · Watch the load generator
**Rule:** Monitor the load generator machines and add generators or heap before blaming the system under test, because one slow generator can stop the load being maintained.
**When:** Throughput stays flat while the server looks idle, or JMeter runs many threads.
**Because:** #1052, #171
**Strength:** advisory
**Decay:** volatile, recheck 2027-01-15
**Tags:** performance-testing, load-generator, jmeter

### R-PERFSEC-006 · Start performance testing early
**Rule:** Put static and dynamic performance testing into early iterations of Agile projects instead of waiting for the final iterations.
**When:** Planning a sprint backlog or a release test plan.
**Because:** #1053
**Strength:** advisory
**Decay:** evergreen
**Tags:** performance-testing, agile, shift-left, ct-pt

### R-PERFSEC-007 · Run JMeter load tests in CLI mode
**Rule:** Create JMeter scripts in the GUI but run load tests in CLI mode (jmeter -n -t test.jmx -l test.jtl) and avoid View Results Tree and View Results in Table listeners during the run.
**When:** Executing a JMeter test that is meant to measure performance.
**Because:** #190, #191
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** jmeter, performance-testing, cli

### R-PERFSEC-008 · Add thresholds so k6 can fail
**Rule:** Add thresholds, including a threshold on the checks metric, to every k6 script that gates a pipeline, because failed checks alone do not fail the run.
**When:** Using k6 in CI to pass or fail a build.
**Because:** #338, #342, #331
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** k6, thresholds, ci, performance-testing

### R-PERFSEC-009 · Get authorisation first, scan production passively
**Rule:** Get written permission before any active security scan, and run only the baseline scan (spider plus passive checks, no attacks) against production.
**When:** Planning an OWASP ZAP or other security scan.
**Because:** #567, #556, #560
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** security-testing, zap, authorisation, production

### R-PERFSEC-010 · A clean scan is not proof of security
**Rule:** State what was tested and do not claim full OWASP Top Ten coverage or freedom from vulnerabilities from a clean automated scan.
**When:** Writing a security test result or answering an audit question.
**Because:** #1058, #588
**Strength:** binding
**Decay:** evergreen
**Tags:** security-testing, reporting, zap, ct-ste

### R-PERFSEC-011 · Add manual accessibility checks to automated scans
**Rule:** Combine an axe scan with a manual accessibility pass, review the incomplete results and test the new WCAG 2.2 criteria by hand, because on average only 57 percent of WCAG issues can be found automatically.
**When:** Testing a page or template for accessibility.
**Because:** #843, #845, #876, #877
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** accessibility, axe, wcag, manual-testing
