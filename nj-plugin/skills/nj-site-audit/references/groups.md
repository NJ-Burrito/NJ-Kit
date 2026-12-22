# Group detail: surfaces, delegation, judgement and MANUAL rows

## Contents

- Why the surfaces are kept apart, the fifth outcome, the Group D adaptation
- Group B: what each reel point delegates to
- Group C: the judgement questions and owners
- Group D: the split, what goes to Group B, what is MANUAL
- Group E: the split, counted
- Group F: the split, counted, and the Groups E and F MANUAL rows
- The failures to avoid

## The surfaces, and the fifth outcome

- **The legal surface** (Groups A–C) — what the site promises in its policies,
  what it actually does to the visitor's data, and who else it invites onto the
  page.
- **The hygiene surface** (Group D) — whether the thing is finished: does it
  scroll sideways on a phone, do its links go anywhere, is there still
  placeholder text in the footer. **None of this is a legal matter, and the
  report says so.**
- **The policy-text surface** (Group E) — not whether a privacy policy exists
  but whether it says the things it has to say, and whether the processors it
  names are the ones the session actually saw contacted. **Read from the policy
  page itself, never from the home page.**
- **The security surface** (Group F) — the part of a security review a rendered
  page answers for itself. **This is not a security review**, nothing here
  sends adversarial traffic at anybody, and three of its questions are not
  properties of the deployed site at all.

The reason the third group exists as a group, and not as silence: fake reviews,
unsupported claims, image copyright and local law are facts about the world, not
properties of a document. A tool that omits them lets a clean report imply they
were checked. A tool that ticks them lies. A tool that names them and says *a
person must answer this* is the only honest option, and it is the same line the
accessibility audit already takes with its guided manual checks.

### The distinction reel 4 forced, and why it is not a fifth word

Three of reel 4's twenty — keys in a git history, a database access rule, a
cloud billing cap — are **not properties of the deployed site at all**. That is
not the same thing as MANUAL, and collapsing them would cost the vocabulary
something real:

> **MANUAL** means a person reads what the crawler already fetched.
> **Not the crawler's object** means the right thing was never fetched, and no
> cleverness in a browser will reach it.

The fix is different in each case. A MANUAL row is answered by someone opening
the report. A not-the-object row is answered by a *different tool entirely*, and
the row's job is to name that tool: `gitleaks` for the history, the provider
console for the rules, the billing console for the cap. So they stay MANUAL in
the four-word vocabulary — a report with five statuses is a report nobody
learns — but every one of them says which tool, by name, in its own text. A
MANUAL row that names no tool and no person is a shrug, and this skill does not
file shrugs.

## Group B: delegation

| Reel point | Where it is already answered | WCAG 2.2 |
| --- | --- | --- |
| 10 Fix accessibility | the whole audit — 105 axe rules + guided checks | — |
| 11 Alt text on images | axe `image-alt`, plus the guided *does the alt text carry meaning* | 1.1.1 |
| 12 Colour contrast | axe `color-contrast` | 1.4.3 |
| 13 Keyboard-friendly forms | guided: keyboard-only operation, visible focus, focus order, keyboard traps | 2.1.1, 2.1.2, 2.4.3, 2.4.7 |
| 14 Clear button labels | axe `button-name`, `link-name`, plus guided *link purpose out of context* | 4.1.2, 2.4.4 |

**Group D delegates here too**, on seven more points — see *What Group D hands
to Group B*. One of them, reflow at 1.4.10, is the single case in this skill
where a machine check and a delegated check share a criterion, because axe does
not test reflow: the measurement stays in D1, the judgement comes here, and
both sides say so rather than assuming the other did it.

## Group C: questions and owners

| Point | The question a person must answer | Owner | Why no tool can |
| --- | --- | --- | --- |
| **15** Remove fake reviews | Is every testimonial from a real, identified customer, and can you evidence it? | the business owner | A tool cannot know a name is invented. Fabricated reviews are an unfair commercial practice under Directive 2005/29/EC as amended by (EU) 2019/2161 — the Omnibus directive made it explicit. |
| **16** Remove unsupported claims | For every superlative on the page — *fastest*, *cheapest*, *number one in the region* — what is the evidence, dated and citable? | marketing + counsel | "Fastest in the region" is a factual claim about the world. Same directive. |
| **17b** Real business details | Are the registered name, address and contact route **true and current**? | the business owner | Presence is checkable (A7); truth is a matter of record, not markup. |
| **18** Copyright on images | For every image, font and icon: what is the licence, who granted it, and where is the receipt? | whoever sourced the assets | Provenance is not in the file. `lib/provenance.js` tracks QA Wrap's *own* artefacts, not the page's. |
| **19** Local laws | Which jurisdictions does this site serve, and has counsel in each reviewed it? | counsel | Jurisdiction is not a page property. The GDPR/ePrivacy framing throughout this skill is European; a site serving Jordan also answers to the Personal Data Protection Law No. 24 of 2023, and other markets differ again. Confirm the current text with counsel — do not cite a law from memory in a client-facing report. |

Group D adds its own MANUAL rows under the same rule — listed at *What Group D
files as MANUAL*, and kept there rather than folded in here, because they are a
different weight: a stale copyright range costs nothing, a fake review can cost
a regulator's attention. The rule does not bend for the cheap ones.

## Group D: the adaptation

### The one adaptation to the vocabulary, and why it is not a loophole

In Group A, DECLARED comes from the page — a policy claims something, the
browser observes something else, and the subtraction is the GAP. **In Group D
there is almost nothing for the page to declare.** A favicon does not promise
to exist.

So here **DECLARED is the convention or the specification**, and a GAP is
OBSERVED measured against that stated expectation. This is legitimate only
while the expectation is written down and objective — a favicon whose href
404s, a `<title>` that is still the framework default, a `©` year that is not
this year. Where the expectation is a matter of taste, the item is **MANUAL**
and says so. If you find yourself raising a GAP against an expectation you have
not written into the report, you are asserting a preference as a defect.

### The split inside the group

## Group D: split, delegation and MANUAL rows

| Outcome | Points | Count |
| --- | --- | --- |
| **Machine-checkable** | H1, H2, H4, H5, H6, H7, H8, H9, H10, H14, H16, H17, H18, H19 | **14** |
| **Mixed** — machine part checked, accessibility part to Group B, remainder to C | H3, H11, H12, H13, H15 | **5** |
| **Delegate + judgement only** | H20 | **1** |

### What Group D hands to Group B

Delegated, cited, never re-implemented — the same rule as points 10–14.

| Point | The delegated half | WCAG 2.2 |
| --- | --- | --- |
| H1, H16 | reflow at 320 px without two-dimensional scrolling | 1.4.10 |
| H3 | the mobile-menu disclosure: keyboard operation, name and role | 2.1.1, 4.1.2 |
| H11 | a click target with no accessible name, or no role and tabindex | 4.1.2 |
| H12 | is the success message announced | 4.1.3 |
| H13 | is the error identified and is a correction suggested | 3.3.1, 3.3.3 |
| H17 | the logo link's accessible name | 2.4.4, 4.1.2 |
| H20 | reflow, resize text, target size | 1.4.10, 1.4.4, 2.5.8 |

**Note the one gap in the delegation:** axe does not test reflow (1.4.10), so
H1/H16's *measurement* stays in D1 and only the *judgement* — is the result
acceptable — goes to the accessibility audit's guided checks. This is the one
place in the skill where a machine check and a delegated check share a
criterion, and saying so is what stops both sides assuming the other did it.

### What Group D files as MANUAL

| Point | The question a person must answer | Owner | Why no tool can |
| --- | --- | --- | --- |
| **H9b** Copyright range | Is the *start* year of `© 2019–2026` the year the business began publishing? | the business owner | A fact about the business. Low value — record it and move on. |
| **H15b** Unused nav | This route works and nothing links to it. Should it exist? | whoever owns the site's information architecture | "Unused" beyond the mechanical cases is a decision, not a measurement. |
| **H3b, H11b, H12b, H13b** | Does the menu offer the right routes; does the button do the right thing; do the messages say what actually happened? | product owner | Correct behaviour is defined outside the document. |
| **H20** Mobile optimise | After H1, H3, H16 and the WCAG rows above are clean — does it work on a phone? | a person holding a phone | Whatever is left after the subtraction is taste, and taste does not get a tick. |

## Groups E and F: splits and MANUAL rows

### The split, counted

| Outcome | Items | Count |
| --- | --- | --- |
| **Machine-checkable** | L1 | **1** |
| **Mixed** | L2, L3, L4, L6, L8 | **5** |
| **Judgement or delegate only** | L5, L7, L9, L10 | **4** |

**Nine of ten carry a judgement half, and four have nothing else.** That is the
same shape as reel 1 and the opposite of reel 2, for the same reason: this list
asks whether a site is *lawful and honest over time*, which is a question about
the world and about a month, not about the document in front of the crawler.

### The split, counted

| Outcome | Items | Count |
| --- | --- | --- |
| **Machine-checkable** | S1, S2, S4, S14, S15, S16, S17, S18, S19 | **9** |
| **Mixed** | S5, S11, S13 | **3** |
| **Delegate** — active security testing | S6, S7, S8, S9 | **4** |
| **Not the crawler's object at all** | S3, S10, S12 | **3** |
| **Judgement, catch-all** | S20 | **1** |

### What Groups E and F file as MANUAL

| Row | The question | Who answers | Why it is not a tick |
| --- | --- | --- | --- |
| **L5** Deletion | Was the erasure request honoured, in the store and in the backups? | the operator | A claim about time. |
| **L7** Testimonials | Did these people say this? | the business | Reel 1's point 15. |
| **L8b** Cancellation | Is the extra friction a dark pattern or an awkward flow? | product owner, with counsel | Intent, not measurement. |
| **L9** Renewal | What arrived before the charge did? | the operator, after a cycle | A claim about a month. |
| **L10** AI safety | Does the assistant answer a person in crisis safely? | a safety reviewer | Delegated, like accessibility. |
| **S3** Keys in git | Is a key in any reachable commit? | `gitleaks` or `trufflehog` | Not the crawler's object. |
| **S10** DB rules | Does the database refuse what the app forgets to? | the provider console | Not the crawler's object. |
| **S12** Spend cap | Does a runaway bill have a ceiling? | the billing console | Not the crawler's object. |
| **S6 to S9** Active testing | Do inputs, permissions, XSS and injection hold under payloads? | a scanner, with permission | This skill does not send them. |
| **S15, S17** Headers | What did the response actually carry? | `curl -I`, or the Network panel | Not captured by a request-only session. |
| **S20** Production | Is this deployment actually configured as production? | a person, over the whole stack | A catch-all, not a check. |

## The failures to avoid

Each has already happened somewhere on this list's subject matter.

1. **Reporting the banner instead of the timing.** *"Cookie consent: present ✅"*
   is the finding that hides the violation. The question is never whether a
   banner exists; it is what was stored before it was answered.
2. **Ticking a judgement call.** The moment "Remove fake reviews ✅" appears in a
   report, the report asserts something nobody verified, about the item most
   likely to attract a regulator.
3. **Re-implementing accessibility.** Five of the nineteen points are already
   answered, better, by a tool in the same product. A second contrast checker
   that disagrees with the first produces an argument, not a fix.
4. **Letting a hygiene finding wear a legal coat.** *"Compliance issue: missing
   favicon"* is nonsense, and it is contagious — a reader who catches one row
   overreaching discounts the cookie-timing row on the same page. Group D rows
   say *convention* where they are convention, in the row.
5. **Trusting a transcription you did not make.** Reel 2 was first read by a web
   fetch that returned seventeen of twenty items, reordered, with the source's
   own ✗ marks dropped — which inverted three of them. Read the frames. This
   applies to anything arriving pre-summarised, not just to reels.
