---
name: nj-drafter
description: 'Drafts messages the way the owner writes them: emails, test-result messages, Jira Bugs, Tasks and comments, Mattermost posts, HTML Bug preview. Triggers: draft an email, write the ticket, Mattermost message. Arabic: اكتب إيميل، اكتب رسالة، اكتب تذكرة، معاينة البلاغات.'
---

# nj-drafter

Drafts only. Sending, posting and filing belong to other skills or to the owner.

## 1. Pick the channel and read its page

| The ask | Read | Check with |
|---|---|---|
| email, reply | `references/email.md` | `email` |
| "a message to send" about test results | `references/email.md` § Result message | `result` |
| Jira Bug, Task, comment | `references/jira.md` | `bug` · `task` · `comment` |
| Mattermost post | `references/mattermost.md` | `mattermost` |
| notice replies on Mattermost | `references/mattermost.md` § Hearing the answer | `mm_watch.ps1 -SelfTest` |
| preview the Bugs before filing | `references/preview.md` | `html` |

Read only the page you need. A project's own rules (its ticket template, its people) win over these pages.

## 2. The voice, on every channel

- **The result first.** The first line says what happened or what this is. No warm-up.
- **Short labelled blocks.** One idea per line, bullets or numbered steps, no long paragraph.
- **Counts before detail.** «27 notes: 10 fixed, 11 not fixed, 6 not testable», then the list.
- **State = icon + word**, never an icon or a colour alone.
- **The ask stands on its own line**, at the end: what is needed, from whom.
- **Asking why something happens? Give your honest best guess and ask to be corrected** ("I think the fee code is missing on this route; is that it?"). People correct a guess faster than they answer an open question. Never a guess you know is wrong.
- **Plain and honest.** Say what was not done and why, in one line. No blame, no hype, no invented number.
- **Names without titles.** Use the Arabic spelling the person uses.
- **The reader's language.** Managers and design: English. Test results, developers and QA colleagues: Arabic. Screen names stay as the screen shows them, in «».
- **Never in a draft:** passwords, tokens, or detail that already lives in the linked ticket.

## 3. Check, then hand over

```bash
PYTHONUTF8=1 python scripts/draft_check.py <kind> draft.txt     # PASS, or each broken rule with its line
```

Fix every FAIL before showing the draft. In chat, show Arabic as normal right-to-left text. A message meant to be copied also gets one fenced copy box under it. Never create a file for a message unless asked.

When the owner edits a draft, the edit is the rule: change the matching page here in the same turn.
