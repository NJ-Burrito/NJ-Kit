# Experiments for a small account

Why: the rules are mostly observational and from larger accounts. These tests settle the open questions on your own account. Each has a 48-hour check. Run them one at a time, alternate order, and write the counts down.

## Primary outcome (all tests)

**At least one substantive stranger comment by 48 hours, counted per post (binary).** Counting totals is wrong: totals include your own replies, friends, praise, emoji and bait.

- **Substantive** = a non-author comment with a sentence of opinion, experience or a specific question. Praise, emoji, one word and "great post" do not count.
- **Stranger** = not someone you asked to comment and not a close colleague who comments on everything. When unsure, leave it out.
- Secondary (keep, do not decide on them alone): impressions at 48 hours, number of substantive comments, profile views.

## How to read the result

- 8 posts per arm is a direction, not proof. With one-sided Fisher exact: 5 of 8 against 1 of 8 gives p 0.059 (two-sided 0.119); 4 of 8 against 0 of 8 gives 0.038 (two-sided 0.077). Say "direction" until you have more.
- Outside judges (people or models) give criticisms, not numbers: an LLM's scores ran about 2 points high in this research and are not calibrated.
- The checker (`scripts/reach_check.py`) is hygiene. Its advisories (closing question, no digit in line 1) define the arms of E1 and E3, so use it to build the arms, not to predict the winner.

## Tests

| ID | Question | Design | 48 h check | Bar |
|---|---|---|---|---|
| E1 | Closing question against a plain ending (R4, A1, X7) | 8 posts per arm, same quality, alternate order; the question must be specific and complete the thought | Posts with 1+ substantive stranger comment | Question arm wins by 3+ posts to keep the question; otherwise keep plain |
| E2 | Emoji-plus-label opener against a plain sentence with a person or stake (A2) | 6 pairs on the same idea, alternate order | Impressions and substantive comments | Plain wins 4 of 6 to confirm A2 |
| E3 | Number in line 1 against none (R1) | 6 pairs where a true number exists but is placed in line 1 or only in the body | Substantive comments, impressions | Number-in-line-1 wins 4 of 6 |
| E4 | Format: animated image against document or carousel (R13) | 2 weeks, 3 posts a week, formats alternated on ideas of similar strength, 3 posts per arm; add a plain-text arm later if you have capacity | Substantive stranger comments first, impressions second | A direction after 2 weeks, judged by hand; no threshold, no proof at n=3 |
| E5 | Local morning against late afternoon (X4) | 5 posts each | Impressions | A gap of 30% or more |
| E6 | 16 days of substantive niche commenting (R16) | 20-30 minutes a day on posts in your niche, compared with the 16 days before | Profile views, new followers, substantive comments on your posts | Any lift outside the normal range of the prior 16 days |
| E7 | Arabic against English on the same idea (R14) | Same idea in each language, order alternated | Substantive comments | A single twin pair is n=1; do 4 pairs or call it unknown |
| E8 | Reply the same day against no reply (R6) | 4 posts each, only genuine comments answered | Count of second-sentence replies in threads | Direction only |

Bars such as "3+ posts", "4 of 6" and "30%" are working conventions chosen for this skill so a test has an end, not research thresholds.

## Log format

One row per post: date, arm, format, language, first line, number in line 1 (y/n), plain ending (y/n), checker verdict, impressions at 48 h, substantive stranger comments, all comments. Keep it in a file; revise the next week by it.
