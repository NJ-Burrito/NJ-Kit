# axe-core and Lighthouse practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-axe-accessibility-01: c -- incomplete means axe could not be certain and manual review is needed
  why-not: a = that is the action for a violation; b = that is the case for an inapplicable entry; d = that is the case for a passes entry
Q-axe-accessibility-02: d -- the missing alt text is the image-alt rule [KB#2075], listed under violations, the array of definite failures; incomplete holds the needs-review ones [KB#849]
  why-not: a = a missing alt attribute is a definite failure, not a doubt; b = button-name is the rule for buttons without an accessible name; c = button-name is the rule for buttons, and the defect is an image
Q-axe-accessibility-03: a -- the includedImpacts array makes the check include only the violations whose impact matches one of the listed values
  why-not: b = the array filters, it does not reorder; c = moderate and minor are not in the list; d = the array includes the listed impacts, it does not exclude them
Q-axe-accessibility-04: b -- the four arrays of the axe-core result object
  why-not: a = the failing array is called violations; c = the array of uncertain results is called incomplete; d = the failing array is violations and the uncertain one is incomplete
Q-axe-accessibility-05: c -- the earlier A and AA tags, wcag22aa and best-practice together
  why-not: a = this leaves out the extra advice; b = this leaves out wcag22aa, the WCAG 2.2 AA tag; d = this leaves out both wcag22aa and the extra advice
Q-axe-accessibility-06: a -- analyze() scans the page in its current state, so the interaction must complete first
  why-not: b = that fits a rule that never reports anywhere on the page; c = that fits a criterion that is missing from every result; d = that fits a dialog that the scan was told to skip
Q-axe-accessibility-07: d -- about 57 percent leaves the rest to a human, and a green run does not prove accessibility
  why-not: a = the README figure is 57 percent; b = the README figure is 57 percent; c = the README figure is 57 percent
Q-axe-accessibility-08: b -- cy.injectAxe() must be called after cy.visit()
  why-not: a = that sets options once axe is already in the page; c = that fixes a missing command, not a missing axe; d = that runs the scan once axe is already in the page
Q-axe-accessibility-09: a -- a weighted average of pass/fail audits with no partial points
  why-not: b = that describes the performance category; c = that describes a conformance report; d = the audits carry different weights
Q-axe-accessibility-10: b -- 3.3.7 Redundant Entry is Level A
  why-not: a = 2.5.8 is Level AA; c = 2.4.13 is Level AAA; d = 3.3.9 is Level AAA
