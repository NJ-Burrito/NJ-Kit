# Mattermost

Arabic, scanned in seconds. Mattermost reorders lines that mix Arabic with Latin text, so the order inside a line is fixed:

`- [KEY](link) :emoji: <status>`

1. **The ticket link first.** It holds the line in place.
2. **One emoji** for the state: the server's own custom emojis when there are any.
3. **Two to five Arabic words**, wrapped in invisible direction marks (RLI U+2067 before, PDI U+2069 after).

- One bold header per service, starting with RLM (U+200F). One closing line for what is next.
- No tables, no `|`, no arrows.
- Post to the person who needs it: `@username`. A post made through a webhook cannot be edited or deleted, so check it first.

Build the lines in code; invisible marks get lost when typed. On the owner's machine the helper is `~/.claude/scripts/mm_format.py`. Anywhere else:

```python
RLI, PDI, RLM = "⁧", "⁩", "‏"
head = lambda text: f"**{RLM}{text}**"
item = lambda key, url, emoji, status: f"- [{key}]({url}) {emoji} {RLI}{status}{PDI}"
```

## The three messages

- **New work for a developer:** `#### :emoji: عندك مهمة جديدة`, the linked ticket with the problem in a few words, then who assigned it.
- **Report back to whoever assigned the work:** one header per service, one line per ticket with its result, one line for what is next.
- **Good news or a release:** one header, up to four lines, each one fact.
