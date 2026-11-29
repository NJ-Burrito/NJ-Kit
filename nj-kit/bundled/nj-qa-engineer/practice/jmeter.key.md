# JMeter practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-jmeter-01: c -- a Response Assertion compares a pattern with a field of the response, and the response code field with Equals and 200 accepts that status and no other
  why-not: a = Matches 2\d\d also passes 201, 204 and every other 2xx code; b = this checks a body text, which can be present while the status is another; d = this checks the content type header, not the status
Q-jmeter-02: a -- the Number of Threads field sets the number of users simulated, so 5 threads are 5 users
  why-not: b = the loop count repeats the work of each user and adds no users; c = the loop count is not the number of users; d = the number of requests is not the number of users
Q-jmeter-03: d -- a failed assertion marks the sample as failed, the summary error percentage counts it, and the action Continue lets the run go on
  why-not: a = that happens only when the action is set to Stop Thread; b = a disabled assertion is not evaluated at all, and here it is active; c = that happens only when the action is set to Stop Test
Q-jmeter-04: b -- the Get Started page says JMeter is compatible with Java 8 or higher
  why-not: a = 17 is the ZAP minimum; c = 11 is the Selenium Grid minimum; d = 21 is not a JMeter requirement
Q-jmeter-05: c -- the ramp-up is how long JMeter takes to start all threads, so 60 s / 20 threads is 3 s apart
  why-not: a = that is the gap for 10 threads; b = that is the gap for 12 threads; d = that is the gap for 60 threads
calc: 60/20
Q-jmeter-06: d -- the docs say do not load test in GUI mode: CLI mode for the load, the GUI to create and debug the script
  why-not: a = the GUI is for creating and debugging, not for the load; b = the recorder captures requests, it does not run a load; c = the dashboard is a report made after the run
Q-jmeter-07: b -- the JSON Extractor must be a child of an HTTP sampler or another sampler with responses
  why-not: a, c and d = true placements, but of a Thread Group, an HTTP Request and a Listener, not of the JSON Extractor
Q-jmeter-08: a -- CSV Data Set Config reads lines from a file and splits them into variables
  why-not: b = Counter counts up from a start value; c = Random Variable makes random numbers, not a list from a file; d = User Defined Variables holds fixed values written in the plan
Q-jmeter-09: d -- plugin jars go in lib/ext; utility or dependency jars must not, so use plugin_dependency_paths or user.classpath
  why-not: a = bin holds the start scripts; b = lib holds utility jars, not plugins; c = lib/junit holds the JUnit jars
Q-jmeter-10: a -- -J defines a local JMeter property, which the plan reads with __P
  why-not: b = -G is the option that sends a property to the remote servers; c = -D sets a Java system property; d = a property is not a variable, so ${threads} does not read it
