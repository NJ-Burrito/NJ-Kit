# ZAP practice bank

Ten original multiple-choice questions for the ZAP page (`knowledge/05-tools/owasp-zap.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 2 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/owasp-zap.key.md`.

### Q-owasp-zap-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 runs zap-baseline.py against a site. The scan reports a few WARN alerts and no FAIL. Which exit code does the script return?
a) 1, at least one FAIL alert was found b) 3, the scan stopped with another failure c) 0, every check passed with no alert d) 2, at least one WARN alert and no FAIL
basis: KB#558

### Q-owasp-zap-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 must make the baseline scan fail on rule 10021. Which change to the rule file, passed with -c, does it?
a) Set rule 10021 to IGNORE b) Set rule 10021 to INFO c) Set rule 10021 to FAIL d) Remove rule 10021 from the file
basis: KB#557

### Q-owasp-zap-03
objective: TASK-3 · chapter: 10 · level: K2
stem: Task 3 runs zap-api-scan.py with the option -S. What does that option change?
a) It skips the active scan and runs a baseline scan instead b) It selects the SOAP format for the API definition c) It includes the alpha scan rules in the run d) It writes the HTML report to the file that follows
basis: KB#562

### Q-owasp-zap-04
objective: ZAP-SETUP · chapter: 2 · level: K1
stem: Which Java version does the Windows desktop version of ZAP need?
a) Java 8 or higher b) Java 11 or higher c) Java 17 or higher d) Java 21 or higher
basis: KB#549

### Q-owasp-zap-05
objective: ZAP-BASELINE · chapter: 3 · level: K2
stem: What does the ZAP baseline scan do, in the default setting?
a) It runs the spider for 1 minute, waits for the passive scan, and sends no attacks b) It runs the spider with no time limit, then an active scan of every URL c) It imports an API definition, then actively scans the endpoints it lists d) It runs the spider for 10 minutes, waits for the passive scan, and sends no attacks
basis: KB#556

### Q-owasp-zap-06
objective: ZAP-BASELINE · chapter: 3 · level: K2
stem: A team runs the baseline script with no config file. How are its alerts reported?
a) As FAIL for high-risk alerts and WARN for the rest b) As WARN for every alert, whatever its risk c) As INFO for every alert, kept in the report file only d) As IGNORE for every alert, so none reach the console
basis: KB#557

### Q-owasp-zap-07
objective: ZAP-SCANS · chapter: 4 · level: K2
stem: Which scan does the documentation describe as intended for CI/CD, even against production sites, because it makes no active attacks?
a) The baseline scan, zap-baseline.py b) The full scan, zap-full-scan.py c) The API scan, zap-api-scan.py d) The Automation Framework plan, zap.sh -autorun
basis: KB#556

### Q-owasp-zap-08
objective: ZAP-PASSIVE · chapter: 4 · level: K2
stem: Which kind of ZAP scanning only looks at the messages that already pass through the proxy and never changes them?
a) Active scanning, rule by rule b) Fuzzing, payload by payload c) Forced browsing, path by path d) Passive scanning, message by message
basis: KB#565

### Q-owasp-zap-09
objective: ZAP-CONTEXT · chapter: 4 · level: K2
stem: How are the regular expressions of a ZAP context matched against the URLs of the Sites Tree?
a) Against the path only, so ZAP adds the host b) Against the whole URL, so the regex must cover all of it c) Against the start of the URL, so a prefix is enough d) Against the host name only, so the paths are ignored
basis: KB#568

### Q-owasp-zap-10
objective: ZAP-AF · chapter: 4 · level: K2
stem: In an Automation Framework plan, which exit code does the exitStatus job use for a warn-level result when its parameters keep the defaults?
a) 0, the okExitValue default b) 1, the errorExitValue default c) 2, the warnExitValue default d) 3, the code of the baseline script for another failure
basis: KB#575
