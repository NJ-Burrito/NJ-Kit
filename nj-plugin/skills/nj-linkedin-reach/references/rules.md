# Rules (final wording, after the research and a six-round external review)

Every rule has one evidence tag, exactly one of:

- `[MEASURED n=..., source]` a dataset with n stated. Almost all are observational, so none is causal and effects are small.
- `[LINKEDIN OFFICIAL, source]` LinkedIn's own page or paper. It states a direction, never weights.
- `[CLAIMED by ...]` a vendor, a person or a model, with no method shown.
- `[UNTESTED at small size]` no study at the size of a small account (a few hundred followers).

Source ids (S1 ...) are in `sources.md`. "Own-corpus test" means the pooled test of 259 own posts from six creators (Arabic and English), top quarter against the same creator's bottom quarter, within-creator permutation test, 10 checks plus about 27 extras, so only the strongest survive correction. Figures quoted from van der Blom's reports are secondhand (S11, S12, S13) and therefore CLAIMED.

Scope: **any size** or **large accounts only**. Ordinary posts need none of these to be perfect; they are hygiene, not a forecast.

## Rules

| ID | Rule | Mechanism | Evidence | Scope |
|---|---|---|---|---|
| R1 | Put one true digit in line 1 when it is natural (a count, minutes, bugs found). | A specific line stops the scroll; skipped posts are scored down in proportion to predicted skip. | [MEASURED n=259, r +.145, p .022, up in 4 of 4 creators with data, own-corpus test] | Any size |
| R2 | Keep real countable detail in the body too. | Same mechanism; concrete detail also marks first-hand work. | [MEASURED n=259, r +.17, p .003; +.12, p .05 after length control; the only one of 10 checks to survive correction, own-corpus test] | Any size (positive for 5 of 5 creators with 10+ posts per quarter) |
| R3 | No length target and no line-count target. | Longer posts do a little better in two creators and are flat in two others, so the effect is not general; the mechanism (more concrete content) is untested. | [MEASURED n=259, chars r +.114 p .044, lines r +.144 p .011, driven by two creators, own-corpus test] | Any size; no band holds at small size |
| R4 | End on a plain last line by default. Keep one specific question only when it completes the thought. Never a generic closer ("what do you think"). | A closing ask adds no comments in this data; a generic one invites one-line replies. | [MEASURED n=193, 4 creators, closing question r -.16, p .008; direction differs by creator, read as "no help", own-corpus test]. Confound: the negative result is driven by one small account's own posts, whose median is 0 comments (top and bottom quarters differ by about one comment); without it the specific-question ending falls from r -.10 to about 0.00. | Any size; the sign flips for one creator and the effect rests on one account |
| R5 | Advisory: open with something you did or found, in first person. | Gives a stranger a person and a stake; LinkedIn says it favours authentic posts. | [MEASURED n=41, one creator: story openers median 167.5 reactions and 15.5 comments (n=8) against 82 and 9 (n=33)] | Principle any size; the data is one large account |
| R6 | Reply to genuine comments the same day; a reply in its own words beats a template. No timer, no quota. | A live thread keeps the post circulating; a custom reply invites a second sentence. | [MEASURED n=72k posts, 25k accounts, Buffer S17: about +30% engagement on that post, within account] | Any size |
| R7 | No comment, like, repost, save or tag bait; no pods. | LinkedIn downranks "comment to agree" and acts against pods. | [LINKEDIN OFFICIAL S1, S5, S6] | Any size |
| R8 | No generic polished-but-empty text. AI help is allowed if first-hand detail stays. | Such posts are "less likely to spread beyond the immediate network". | [LINKEDIN OFFICIAL S5, 2026-06-04] | Any size |
| R9 | Make the opening complete before the "see more" fold (about 140 characters on mobile). Not a hard cap. | The fold hides the rest. | [CLAIMED by AuthoredUp S10; no LinkedIn document; the Arabic fold is not measured] | Any size |
| R10 | Post 2-4 times a week if you can sustain it. No filler. | More posts raise weekly impressions; past about 4 each post loses. | [MEASURED n=2M posts, 94k accounts, Buffer S16] | Any size (same relative lift at a few hundred followers) |
| R11 | Links only where they serve the reader; the first comment or none is the safe default. | Sources conflict (see relations X1). | [MEASURED n=2M posts, Buffer S16: link posts had the lowest engagement rate; Metricool S20 finds the opposite on company pages] | Personal profiles |
| R12 | 0-3 relevant hashtags, no blocks. Tag a person only when they are in the story. | 2-3 hashtags and tags raised reactions in one study; another sees no effect and harm past 6. | [MEASURED n=991, peer-reviewed, S22] | Any size |
| R13 | No format rule. Use a document or carousel only for sequential or reference material. Animated image against document against plain text is an open test (experiments E4). | Documents lead in large engagement studies; no source measures animated images or stranger comments by format. | [UNTESTED at small size] | Open test |
| R14 | Write the Arabic you speak, naturally for the audience. Keep Latin technical terms and gloss one once. Never switch language for reach. | No dialect gap between top and bottom posts in the data; no Arabic-against-English reach study exists. | [MEASURED n=88, two creators, dialect share .90 against .95 and .18 against .25] | Any size |
| R15 | Check every mixed Arabic/English post in the live preview at 390 px. | Digits, hashtags and Latin terms can reorder in bidirectional text. | [CLAIMED by the W3C Internationalization wiki, "Bidi in social media"] | Any size |
| R16 | Substantive commenting on niche posts is a test, not a rule (experiments E6). No minute quota. | Retrieval can surface unconnected authors. | [UNTESTED at small size] | Open test |
| R17 | Keep the essential meaning in selectable post text, not only inside an image or GIF. | A picture hides text from the caption reader and from search. | [CLAIMED by an LLM reviewer (ChatGPT), no source] | Any size |
| R18 | One post, one central claim; give a source for every non-obvious claim. | Posts with several claims dilute and invite doubt. | [CLAIMED by an LLM reviewer (ChatGPT), no source] | Any size |
| R19 | The visual explains; it does not repeat the caption. | Redundant media adds nothing to dwell. | [CLAIMED by an LLM reviewer (ChatGPT), no source] | Any size |
| R20 | Only numbers you can prove. | A number that cannot be defended costs trust, and the first reply will test it. | [CLAIMED by a creator's published pre-publish checklist] | Any size |
| R21 | Never state a platform multiplier as fact; write "LinkedIn currently rewards X". | Vendor multipliers disagree between sources and age fast. | [CLAIMED by an open-source skill repo, sowadalmughni/linkedin-viral-hooks] | Any size |

## Anti-rules

| ID | Do not | Mechanism | Evidence | Scope |
|---|---|---|---|---|
| A1 | End every post on a question. | Question endings correlate with fewer comments; the sign differs by creator, so the safe reading is "no help". | [MEASURED n=193, 4 creators, r -.16, p .008, own-corpus test]. Confound as in R4: one small account with median 0 comments drives it. | Any size |
| A2 | Default to emoji plus a feature label as the opener. | A label tells the reader what the thing is, not why to stop. In the one account studied the pattern also appeared among its best posts, and it is confounded by format, language and topic. | [MEASURED n=47 posts, one account, confounded] | Any size; safer: put a person or a stake in line 1. The checker prints it as advisory A2 (demoted from a red flag 2026-12-21: it fired on 41 of 47 posts, the best ones included) |
| A3 | Write "comment YES", "tag a friend", "save this", "repost if". | LinkedIn downranks bait. One creator's "save the post" endings: median 60 reactions against 91 (n=11). | [LINKEDIN OFFICIAL S1, S5] | Any size |
| A4 | Fill the feed with promotion. | In one creator's posts, 8 of the 13 bottom-quarter posts were course sales. A relevant, honest promo is allowed. | [MEASURED n=52, one creator] | Any size |
| A5 | Enforce 1-2 line paragraphs or a quota of "quotable lines". | Neither is linked to comments. | [MEASURED n=259, paragraph rule r +.005, quotable line r +.10 p .06, own-corpus test] | Any size |
| A6 | Run giveaway or keyword-comment bait ("comment this word and I send it"). | The count rises, the ranker downranks it, and the threads are one- to three-word replies with a template answer. A giveaway's comment count proves no reach. | [LINKEDIN OFFICIAL S1, S5] | Any size |

## Risk note (not a rule): comment automation

LinkedIn states it is acting against pods, comment automation and unauthorised third-party tools [LINKEDIN OFFICIAL S1, S6]. Whether a scripted reply by the author on their own post counts as "automation" in its definition is unknown to us. A quoted March 2026 definition of "automated comments" came from an external LLM reviewer and was not verified [CLAIMED by an LLM reviewer (ChatGPT)]: do not rely on its wording. This skill does not force manual replies. It records the risk and leaves the choice to the account owner. If you automate, watch for any restriction notice.

## Not rules (read before inventing one)

- **Closing question gets comments.** Not shown. One creator's checklist advises it; her own question-ending posts show no lift (n=4).
- **First hour decides.** Vendor blogs say so, LinkedIn gives no window. One report says early engagement is a gate (8% chance of beating usual reach without it) while about 85% of reach arrives after 120 minutes [CLAIMED by van der Blom, S12]. Treat "be there in the first two hours" as habit, not as a measured rule.
- **360Brew / "Depth Score" is the feed algorithm.** The paper is withdrawn and does not say it ranks the feed; the other is uncited. Unverified.
- **Time of day.** Buffer says weekday afternoons [MEASURED n=4.8M, S18]; van der Blom sees no hour that matters [CLAIMED by van der Blom via S12]. Low value.
