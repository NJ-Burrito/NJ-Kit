---
name: nj-linkedin-reach
description: "Evidence-tagged rules, cause-effect relations and a pre-publish checker for LinkedIn reach and real interaction: hooks, first line, endings, bait, comments from strangers, formats, Arabic posts. Use whenever the user asks how to get more reach, engagement or comments, why a post got no comments, what makes a post go viral, how to write a hook, whether to end on a question, how long a post should be, whether a post is safe to publish, or wants a draft reviewed before posting or a 48-hour result measured. Also use for small accounts and Arabic or mixed Arabic/English posts. Triggers: reach, engagement, viral, hook, why no comments, algorithm, comment bait, giveaway, pre-publish check, 48 h measure; Arabic: تفاعل، وصول، انتشار، هوك، ليش ما حدا علّق، خوارزمية لينكدإن، تعليقات، منشور، قبل النشر."
---

# nj-linkedin-reach

Rules for getting real comments from strangers on LinkedIn, each one tagged with how well it is known. Built from LinkedIn's own pages, large public studies, a 259-post own-corpus test and a read of Arabic creators' comment threads. Effects are small and observational; the point of the tags is to stop you treating a vendor claim like a law.

## When to use

- Reviewing a draft before posting, or deciding what to change in the next post.
- Someone asks "why did this get no comments?" or "how do I get more reach?".
- Choosing between an ending, a length, a format, a hook, a language.
- Measuring a post after 48 hours, or setting up a small test.

For drafting itself use `nj-linkedin-post-writer` (formulas) and `nj-linkedin-hook-extractor` (reverse-engineer a hook) if installed; this skill does not duplicate them. It tells you which of their devices the evidence supports and which it does not.

## Workflow

1. **Draft** the post (the writer skill, or by hand). Start from something you did or found, with a true number if one exists.
2. **Red flags.** Run `scripts/reach_check.py post.txt`. The verdict is PASS or FAIL and comes only from one red flag: G1 bait (comment, tag, save, repost or like request; LinkedIn official). An emoji-plus-label opener prints as advisory A2: it fired on 41 of 47 posts of the one account studied, its best ones included, so it is a prompt to rewrite line 1, not a verdict. Remove what fires. Then confirm by hand the lines marked CONFIRM: every number provable, no pod, and the mixed-script preview at 390 px.
3. **Advisories** (hygiene, no score, never change the verdict). The script prints a line when line 1 has no true digit (R1), the body has no countable detail (R2), the post ends on a question or a question followed by an options list (R4), line 1 runs past the fold, a link or more than 3 hashtags appear, filler phrases appear, or no first-hand signal is found. Each is a prompt to look, not an order: do not invent a number, and keep a closing question only when it completes the thought.
4. **Post.** No length target, no format rule yet (R3, R13). Reply to genuine comments the same day, in your own words (R6).
5. **Measure at 48 hours.** Count substantive stranger comments, not totals (see `references/experiments.md`). Log it, change the next post by the count, and run one test at a time (E1-E8).

## Principles

- The primary outcome is at least one substantive stranger comment by 48 hours. Totals include your replies, friends and bait.
- Treat tags literally: MEASURED (n stated) is the strongest thing here, LINKEDIN OFFICIAL gives direction without weights, CLAIMED is a hypothesis, UNTESTED is a test to run.
- No automation of comments is recommended or forbidden; LinkedIn says it is acting against comment automation, and that risk is stated in `references/rules.md` as a note for the account owner to weigh.
- Never state a platform multiplier as fact (R21). Say "LinkedIn currently rewards X".

## References

- `references/rules.md` every rule and anti-rule with ID, mechanism, evidence tag and scope. Read first when judging a post.
- `references/relations.md` cause-effect chains and the contradictions between sources. Read when two sources disagree or a rule seems to conflict.
- `references/arabic.md` Arabic findings: dialect, real against bait threads, replies in your own words. Read for any Arabic or mixed post.
- `references/experiments.md` eight small-account tests with a 48-hour check and the primary outcome definition. Read before changing a habit.
- `references/sources.md` the 37 sources with dates and reliability.

## Script

`scripts/reach_check.py FILE...` (UTF-8; `-` reads stdin; `--json`; `--selftest`). Exit 0 for PASS, 2 for FAIL. Several files print a summary table. It is deterministic and calls no model. Use `uv run` or plain `python`; it needs no packages.

## Not covered

Profile optimisation, DMs, scheduling and image design. It checks no length, line count or paragraph shape because none is supported at small size (R3, A5).
