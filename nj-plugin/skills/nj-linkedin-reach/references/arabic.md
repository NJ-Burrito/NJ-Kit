# Arabic-specific findings

Tags as in `rules.md`. Read four Arabic-language creators' public feeds (about 70 posts scanned) and opened comment threads on five posts, plus two threads of a fifth creator, in a read-only browser session on 2026-12-21. Comment sets are the "Most relevant" subset LinkedIn loads, which favours replied-to comments. Commenters were anonymised. Post texts are paraphrased here on purpose; names are in `sources.md` only.

## What is not known

- **No public study compares Arabic and English reach, RTL formatting or mixed-script penalties.** Searches in English and Arabic found only vendor claims. [UNTESTED at small size]
- LinkedIn detects the post's language and offers "See Translation" to members whose language differs (2019). Ranking effect unverified. [LINKEDIN OFFICIAL S28, outdated]
- The "see more" fold counted in characters may differ for Arabic script. [UNTESTED at small size] Check it in the live preview; do not trust the 140 figure.
- Unicode "bold" converters cover Latin letters only, so they give no Arabic emphasis. [CLAIMED by this research's own check; verify on a test post]

## Dialect or standard Arabic

- Dialect share did not separate top from bottom posts in two creators who write differently (about .90 against .95 for one, .18 against .25 for the other). [MEASURED n=88, two creators] So: write the Arabic you actually speak. Do not switch register or language for reach (R14).
- Keep Latin technical terms Latin (test names, tools, error text) and gloss one once in Arabic. [CLAIMED by an LLM reviewer (ChatGPT)]
- Mixed-script lines can reorder digits, hashtags and Latin terms; check at 390 px (R15). [CLAIMED by the W3C Internationalization wiki]
- Under one Arabic post, about half the commenters wrote in English (n=2 posts). The audience of an Arabic post can be bilingual. [MEASURED n=2 posts]

## Real threads and bait threads

| Pattern | What the thread looks like | Evidence |
|---|---|---|
| A named workplace dilemma, answered in kind by the author | Nearly half of the top-level comments were a sentence of opinion or experience (23 of 48 over two posts) | [MEASURED n=2 posts, one creator] |
| Giveaway or keyword-comment post | 90 percent or more of comments were one to three words; 2 genuine takes in 53 and 1 in 43 | [MEASURED n=2 posts, two creators] |
| Gratitude or milestone story | Mostly praise (33 of 39 on one post, 18 of 24 on another); a substantive minority (6 each) | [MEASURED n=2 posts, one creator] |
| A direct question to the author about her own experience | The only comment type that earned a long author reply (1 of 24) | [MEASURED n=1 thread] |

- The comment count of a giveaway is not conversation: a post with 128 comments and one with 156 were keyword requests followed by template replies. Do not copy such a post for its count (A6).
- Threads stay one level deep: only one commenter reply-back to an author's reply was seen across 5 posts. [MEASURED n=5 posts]
- A closing question did not lift counts in the one creator who used it often (five question endings 37-56 comments against two plain endings 51-54). [MEASURED n=8 posts, too small to rule]

## Replying in your own words

- One creator answered 15 commenters, 14 of them substantive ones, with 4-26 words restating the commenter's point, and 24-39% of top-level comments got an answer. Another sent a template line to 43 of 52 entries, and nearly all under bait. Only the custom replies sat under comments that read as talk. [MEASURED n=2 creators] Combine with R6.
- Replies to praise are one-line thanks (17 of 20 on one thread). That is polite, not a thread. [MEASURED n=1 post]

## Hooks and structure seen in the Arabic feeds

- The strongest-engaged text-led feed opened with a short confession or a "what if" line, one idea per line, and nearly always carried an image whose content is unknown. No pure text-only Arabic writer with high interaction was confirmed (n=4). [MEASURED n=4 creators]
- Several creators pair a short Arabic line with a feature image or video; none could be separated from its text.

## Use it

1. Write in your natural register, keep Latin terms Latin, preview at 390 px.
2. Open with something you did or saw (R5), then a real number (R1, R2).
3. Do not run keyword giveaways for counts; they inflate the figure and produce template threads.
4. Answer substantive comments in your own sentence; treat praise as thanks.
5. Judge a post by substantive stranger comments at 48 hours, not by the total (see `experiments.md`).
