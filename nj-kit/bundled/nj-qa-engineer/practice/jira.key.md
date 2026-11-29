# Jira practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-jira-01: b -- the documentation shows priority = High, which filters work items by the priority field value High
  why-not: a = != excludes High; c = type holds work types such as Bug, not priorities; d = status holds workflow statuses, not priorities
Q-jira-02: d -- parentheses around the OR group make the bug type apply to both alternatives
  why-not: a = AND needs both conditions at once, so almost nothing matches; b = OR lets non-bugs through; c = OR lets non-bugs through, and AND needs both conditions at once
Q-jira-03: a -- attachments are posted as multipart/form-data, the part is named file, and the header must be no-check
  why-not: b = that is the request for editing a work item; c = that is the request for a search; d = that is the request for adding a comment
Q-jira-04: c -- a work type defines a type of task by capturing relevant information in its unique fields
  why-not: a = permissions are a separate scheme; b = access is set by permissions, not work types; d = that describes a permission scheme
Q-jira-05: b -- transitions are the actions that move a work item between statuses
  why-not: a = that is a move between projects; c = that is a condition or validator on a transition; d = that is a restriction on moving between projects
Q-jira-06: a -- the reference names /rest/api/3/search/jql for the enhanced JQL search
  why-not: b = that endpoint parses JQL and runs no search; c = that endpoint searches saved filters; d = that endpoint feeds the work item picker
Q-jira-07: c -- the token expires after 24 hours, so 24 minus 18 leaves 6 hours
  why-not: a = the lifetime is 24 hours; b = the lifetime is 24 hours; d = the lifetime is 24 hours
calc: 24-18
Q-jira-08: d -- 1,200 calls at 300 per window need 1,200 divided by 300, which is 4 windows
  why-not: a = the Standard licence allows 300, not 100; b = the Standard licence allows 300, not 400; c = the Standard licence allows 300, not 200
calc: 1200/300
Q-jira-09: a -- dynamic Test Plans require Xray Enterprise, and static plans take Tests added explicitly
  why-not: b = static plans work on every licence; c = dynamic plans need Enterprise; d = static plans list Tests by hand, but a filter-driven plan is dynamic
Q-jira-10: b -- the coverage status of a coverable issue depends on the status of its related Tests
  why-not: a = the story's own status does not set coverage; c = priority does not set coverage; d = priority does not set coverage
