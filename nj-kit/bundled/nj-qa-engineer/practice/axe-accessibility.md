# axe-core and Lighthouse practice bank

Ten original multiple-choice questions for the accessibility testing page (`knowledge/05-tools/axe-accessibility.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 1 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/axe-accessibility.key.md`.

### Q-axe-accessibility-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 scans the login page and the test passes with no violations, yet the log prints incomplete: color-contrast. What should the tester do with that incomplete result?
a) Fix the markup of the element, since the rule failed on it b) Leave the element alone, since no rule applied to it c) Review the element manually, since axe could not decide the outcome d) Keep the result as evidence, since the rule passed on the element
basis: KB#845

### Q-axe-accessibility-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 scans a page whose only defect is an img with no alt text. Which result entry identifies that defect?
a) image-alt in the incomplete array b) button-name in the violations array c) button-name in the incomplete array d) image-alt in the violations array
basis: KB#2085

### Q-axe-accessibility-03
objective: TASK-3 · chapter: 10 · level: K3
stem: Task 3 sets the includedImpacts array of cypress-axe to ['critical', 'serious']. Which violations does the check then include?
a) Only the violations whose impact is critical or serious b) Every violation, with the critical and serious ones listed first c) Only the violations whose impact is moderate or minor d) Every violation except those whose impact is critical or serious
basis: KB#2086

### Q-axe-accessibility-04
objective: AXE-RESULT · chapter: 4 · level: K1
stem: Which four arrays does the axe-core result object group its results into?
a) passes, failures, incomplete and inapplicable b) passes, violations, incomplete and inapplicable c) passes, violations, review and inapplicable d) passes, failures, review and inapplicable
basis: KB#847

### Q-axe-accessibility-05
objective: AXE-TAGS · chapter: 4 · level: K2
stem: A team must meet WCAG 2.2 AA and also wants extra advice that is not a success criterion. Which tag set fits, going by the tags table of axe-core?
a) wcag2a, wcag2aa, wcag21aa and wcag22aa b) wcag2a, wcag2aa, wcag21aa and best-practice c) wcag2a, wcag2aa, wcag21aa, wcag22aa and best-practice d) wcag2a, wcag2aa and wcag21aa
basis: KB#853

### Q-axe-accessibility-06
objective: AXE-STATE · chapter: 3 · level: K2
stem: A tester opens a modal dialog by a click and calls analyze() on the next line. The results miss the dialog. What is the most likely cause and the fix?
a) The scan ran before the dialog opened; wait for the dialog, then analyze b) A rule was disabled in the options; switch it on again under rules c) The scan used too narrow a standard; add the missing tag to runOnly d) The dialog was left out of the context; remove it from the exclude list
basis: KB#861

### Q-axe-accessibility-07
objective: AXE-AUTO · chapter: 1 · level: K2
stem: The axe-core README says that on average 57% of WCAG issues can be found automatically. A team's axe test is green. What share did such a run reach, and what follows?
a) About 73%, so the rest needs a human pass b) About 41%, so the rest needs a human pass c) About 89%, so the rest needs a human pass d) About 57%, so the rest needs a human pass
basis: KB#843

### Q-axe-accessibility-08
objective: AXE-CYPRESS · chapter: 2 · level: K2
stem: A Cypress test calls cy.injectAxe() and then cy.visit(...) and fails because axe is not defined. What is the fix, going by the cypress-axe README?
a) Call cy.configureAxe() after cy.injectAxe(), so the rules are set before the scan b) Call cy.injectAxe() after cy.visit(), so axe goes into the loaded page c) Add cypress-axe to the support file, so the commands exist in every spec d) Call cy.checkA11y() after cy.injectAxe(), so the scan runs on the loaded page
basis: KB#867

### Q-axe-accessibility-09
objective: LH-SCORE · chapter: 4 · level: K2
stem: How does Lighthouse compute its accessibility score?
a) A weighted average of pass/fail audits, so no audit earns partial points b) A weighted average of metric scores, as the performance score is computed c) A count of the success criteria met, as in a WCAG conformance report d) A percentage of axe-core rules that passed, with every rule counted equally
basis: KB#871

### Q-axe-accessibility-10
objective: WCAG-22 · chapter: 4 · level: K1
stem: Which of these WCAG 2.2 criteria is Level A, so a test for the Level A target must include it?
a) 2.5.8 Target Size (Minimum) b) 3.3.7 Redundant Entry c) 2.4.13 Focus Appearance d) 3.3.9 Accessible Authentication (Enhanced)
basis: KB#877
