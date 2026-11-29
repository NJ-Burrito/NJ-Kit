# ZAP practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-owasp-zap-01: d -- the script exits 2 when there is at least one WARN and no FAIL
  why-not: a = 1 means at least one FAIL; b = 3 is any other failure; c = 0 is success without any WARN or FAIL
Q-owasp-zap-02: c -- a config file given with -c can change a rule to FAIL, and then the scan exits 1
  why-not: a = IGNORE hides the rule; b = INFO only lowers the weight of the alert; d = a rule that is not listed stays at its default, which is WARN
Q-owasp-zap-03: a -- -S (safe mode) skips the active scan and performs a baseline scan instead
  why-not: b = -f chooses the definition format; c = -a includes the alpha passive rules; d = -r writes the HTML report
Q-owasp-zap-04: c -- the Windows and Linux versions require Java 17 or higher; only the macOS version bundles Java
  why-not: a = Java 8 is the JMeter minimum; b = 11 is below the stated minimum; d = 21 is above the stated minimum
Q-owasp-zap-05: a -- the baseline scan runs the spider for 1 minute by default, waits for passive scanning, and performs no active attacks
  why-not: b = that describes the full scan; c = that describes the API scan; d = the spider default is 1 minute, 10 is not the baseline value
Q-owasp-zap-06: b -- by default the baseline script reports every alert as WARN
  why-not: a = the risk level does not choose FAIL, only a config entry does; c = INFO needs a config entry; d = IGNORE needs a config entry
Q-owasp-zap-07: a -- the baseline scan is documented as intended for CI/CD, even against production, since it performs no active attacks
  why-not: b = the full scan performs real attacks; c = the API scan runs an active scan unless -S is given; d = an Automation Framework plan runs whatever jobs it lists, including an active scan
Q-owasp-zap-08: d -- passive scanning looks at the messages and does not change them
  why-not: a = active scanning sends attack requests; b = fuzzing sends changed values to a parameter; c = forced browsing requests paths from a word list
Q-owasp-zap-09: b -- the regexes must match the whole URL, and the docs recommend one context per web application
  why-not: a = the host is part of what is matched; c = a prefix such as http://example.com does not cover the pages below it unless the regex ends with .*; d = the whole URL is matched, not the host only
Q-owasp-zap-10: c -- warnExitValue defaults to 2 (okExitValue 0, errorExitValue 1)
  why-not: a = 0 is the ok value; b = 1 is the error value; d = 3 belongs to zap-baseline.py, not to the exitStatus job
