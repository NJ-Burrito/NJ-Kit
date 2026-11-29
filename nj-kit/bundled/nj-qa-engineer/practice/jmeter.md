# JMeter practice bank

Ten original multiple-choice questions for the JMeter page (`knowledge/05-tools/jmeter.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 2 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/jmeter.key.md`.

### Q-jmeter-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 must fail the sample unless the server answers with status 200. Which Response Assertion setting does that?
a) Response Code, rule Matches, pattern 2\d\d b) Response Body, rule Contains, pattern "status":"ok" c) Response Code, rule Equals, pattern 200 d) Response Headers, rule Contains, pattern application/json
basis: KB#2089

### Q-jmeter-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 uses a Thread Group of 5 threads with a loop count of 2, and one HTTP Request in it. How many users does the Thread Group simulate?
a) 5 users, set by the Number of Threads field b) 10 users, from 5 threads x 2 loops c) 2 users, set by the loop count d) 1 user, since there is one HTTP Request
basis: KB#174

### Q-jmeter-03
objective: TASK-3 · chapter: 10 · level: K2
stem: In Task 3 the Response Assertion expects the code 404 but the server answers 200. With the Thread Group action after a sampler error set to Continue, how does JMeter record this?
a) The thread stops, when the action after a sampler error is Stop Thread b) The sample stays passed, when the assertion is disabled c) The test stops, when the action after a sampler error is Stop Test d) The sample is marked failed, counted in the error percentage, and the run goes on
basis: KB#2090

### Q-jmeter-04
objective: JM-SETUP · chapter: 2 · level: K1
stem: Which Java versions can run the JMeter version of this page?
a) Java 17 or higher, as for the ZAP desktop app b) Java 8 or higher, as for this JMeter version c) Java 11 or higher, as for the Selenium Grid d) Java 21 or higher, as for the newest Gradle builds
basis: KB#169

### Q-jmeter-05
objective: JM-RAMP · chapter: 3 · level: K3
stem: A Thread Group has 20 threads and a ramp-up period of 60 seconds. How far apart do the threads start?
a) 6 seconds apart, from 10 threads in 60 seconds b) 5 seconds apart, from 12 threads in 60 seconds c) 3 seconds apart, from 20 threads in 60 seconds d) 1 second apart, from 60 threads in 60 seconds
basis: KB#175

### Q-jmeter-06
objective: JM-CLI · chapter: 3 · level: K2
stem: Which way of running does the JMeter documentation name for the load test itself, as opposed to building the script?
a) GUI mode, for creating and debugging the script b) Recorder mode, for capturing a script from a browser c) HTML dashboard generation, for charting a results file d) CLI mode, for running the load test
basis: KB#190

### Q-jmeter-07
objective: JM-EXTRACT · chapter: 4 · level: K2
stem: Which of these placements does the Component Reference give for the JSON Extractor?
a) A Thread Group goes under the Test Plan b) A JSON Extractor goes under an HTTP sampler c) An HTTP Request goes under a Thread Group d) A Listener goes under the Test Plan, a Thread Group or a sampler
basis: KB#185

### Q-jmeter-08
objective: JM-CSV · chapter: 3 · level: K2
stem: Every thread must log in with a different user taken from a list kept in a file. Which element supplies those values?
a) CSV Data Set Config, which reads lines of a file into variables b) Counter, which gives each iteration a growing number c) Random Variable, which draws a random number into a variable d) User Defined Variables, which sets fixed values once for the plan
basis: KB#2074

### Q-jmeter-09
objective: JM-PLUGIN · chapter: 2 · level: K2
stem: Where does a plugin jar belong in the JMeter folder?
a) bin, which holds the start scripts and jmeter.properties b) lib, which holds the utility jars JMeter itself uses c) lib/junit, which holds the JUnit test jars d) lib/ext, which holds the plugin and component jars
basis: KB#200

### Q-jmeter-10
objective: JM-PROPS · chapter: 3 · level: K2
stem: What does the option -Jthreads=100 do on the command line?
a) It defines a local property, which the plan reads with the __P function b) It defines a property and sends it to every remote server, as -G does c) It sets a Java system property, as the -D option does d) It sets a plan variable, which the plan reads as ${threads}
basis: KB#198
