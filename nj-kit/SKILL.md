---
name: nj-kit
description: 'The owner''s portable toolkit: installs their skills, MCP servers, hooks and house style into a new repo or machine. Triggers: set up my skills here, bootstrap this repo, make this project like my other one, a missing skill.'
---

# The toolkit, portable

One folder that reproduces this setup somewhere else. Drop it in, run one
command, get the same behaviour: the same skills, the same MCP servers, Thmanyah,
Arabic that survives extraction, and a typecheck that runs when a turn ends.

## Naming and groups (3.0.0)

Every skill this kit ships is named `nj-<what it does>` and belongs to one purpose group (method, QA, documents, writing, audio, film, design, research, business, code). The README table and the website are grouped the same way. Third-party skills that `install.py` fetches keep their upstream names: the re-fetch and their licences depend on them.

## Where it is

| | |
| --- | --- |
| **Real location** | `~/.claude/skills/nj-kit` |
| **Desktop copy** | `<NJ_KIT_ROOT>` — **an extracted copy of the zip**, refreshed after every export (client rule, 2026-09-10). It was a junction into `~/.claude/skills/nj-kit` until then; it is now a real folder, so editing in it edits *nothing live* |
| **Carryable copy** | `<NJ_KIT_ROOT>.zip` — ~210 KB, rebuilt automatically whenever anything changes |

Take the **zip** to another machine. **Edit the kit at its real location**,
`~/.claude/skills/nj-kit` — the Desktop folder is now output, not the thing
itself, and an edit made there is overwritten by the next export.

If the Desktop path is ever a junction again, remove **the link only** — in
PowerShell, `(Get-Item '<NJ_KIT_ROOT>').Delete()` on the reparse
point. Never delete through it: `Remove-Item -Recurse` on a junction walks into
`~/.claude/skills/nj-kit` and takes the real kit with it.

## It keeps itself current

A `Stop` hook in `~/.claude/settings.json` runs `export.py --if-changed --zip`
after every turn, so adding, editing or deleting a skill updates the manifest,
the bundled copies and the zip without anyone remembering to. It prints one line
when it did something and stays silent otherwise.

**The change test is a set comparison, not a timestamp scan**, and that
distinction cost a bug worth keeping in mind: `find -newer` sees additions and
edits but is blind to deletions — a removed skill leaves no file newer than
anything, so the manifest went on advertising a skill that was gone and
`bundled/` kept shipping it. Anything asking "did the toolkit change?" has to
compare what is there against what was recorded.

## The rule: when you create or change a skill, update this

The hook covers what a machine can derive. Three things it cannot, and they are
the parts that make the kit worth having:

| Re-syncs itself | Needs a person, every time |
| --- | --- |
| the skill roster | **`house_style`** — Thmanyah only, poppler-only extraction, the document rules |
| bundled copies + zip | **`tooling`** — a new binary a skill depends on |
| MCP servers, from `~/.claude.json` | **every `why` note** — a new entry arrives marked `TODO:` |
| Stop hooks, from user settings | **`KNOWN_SOURCES` in `export.py`** — see below |
| | **`project_skills`** — a skill that lives in a repo, which nothing here scans |

So, on creating or adjusting a skill, in the same turn:

1. **If it came from a public repo, add it to `KNOWN_SOURCES` in
   `scripts/export.py`.** Otherwise it is classified as ours and *bundled* —
   which still works, but it freezes a copy that never updates and bloats the
   zip. The classification is deliberately biased that way: a skill wrongly
   bundled works, one wrongly assumed public vanishes on the next machine.
2. **Replace any `TODO:` in the manifest.** A server or hook that appears
   without a reason is a line nobody can evaluate later — "why is Playwright
   pinned to real Chrome?" has an answer, and losing it means the next person
   removes the flag and rediscovers reCAPTCHA the hard way.
3. **If the change is a house decision — a font, an extractor, a document
   convention — put it in `house_style`.** That block is what makes the output
   match; the skill list alone does not.
4. **If it changed how something must be done, say so where the doing happens.**
   A note in the manifest that contradicts a skill's own SKILL.md loses to the
   skill, so fix the skill.
5. **If the skill belongs to a repository, record it under `project_skills` and
   link it — never copy it.** `export.py` scans one directory, the one the kit
   sits in, so a repo-resident skill is invisible to the roster and to the Stop
   hook's change test. That is not a gap to close by copying: a copy drifts from
   the tracked original the moment either side is edited, and the drift is
   silent — the agent reads the copy while the reviewer reads the commit. Add
   the name to `PROJECT_SKILLS` in `export.py` (which keeps it out of
   `bundled/`) and write its entry, with a real `why`, into the manifest by
   hand.

**Gate before any third-party import or frozen-copy merge (2026-11-28):**
`skillspector scan <upstream-dir> --no-llm` on the exact files about to land
(static + YARA only: no model call, no cost; its default LLM provider is not
Claude, so never drop `--no-llm`). Save the verdict beside the work; a HIGH
finding blocks the import until it is read and explained. Frozen `nj-` copies
are refreshed by a 3-way merge (base = the commit in their `SOURCE.md`, local,
upstream HEAD), never a re-fetch.

Then `python scripts/export.py --zip` if you want the change carried
immediately rather than at the end of the turn.

```bash
python scripts/install.py --check      # what is missing, changes nothing
python scripts/install.py              # private install (default)
python scripts/install.py --scope project --commit   # share with the repo
```

## Model versions: 5.6, 5.5 and older (2026-12-22)

The skills are one shared text that works on every generation; what differs per generation is a small overlay in `versions/`:

| Version | Models | Overlay |
| --- | --- | --- |
| **5.6** | Opus 5.6, Sonnet 5.6, Haiku 5.5, Fable 5.2 advisor | newest aliases, effort `medium`, `versions/5.6/guide.md` |
| **5.5** | Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 advisor | aliases pinned, Sonnet at `high`, `versions/5.5/guide.md` |
| **older** | Opus 5, Sonnet 5, Haiku 4.5 | aliases pinned, `high`, `versions/older/guide.md` |

```bash
python versions/switch.py use 5.6           # once, then reload the VS Code window
python versions/switch.py status            # which is active, and does everything match it
```

It never overwrites an effort level you chose. It sets `effort:` in the crew agents `~/.claude/agents/crew-*.md`; set
`NJ_CREW_AGENTS` to use another file pattern. A skill says "Opus", "Sonnet" or "Haiku", never a generation; a new
generation is a new folder in `versions/` plus its `profile.json` and `guide.md`. What exists of older texts: `versions/VERSIONS.md`.

**Size limits for every skill (2026-12-22):** SKILL.md at most 3,000 tokens (4,500 with a reason), because after a compaction
Claude Code keeps only the first 5,000 tokens of a skill. Detail goes to `references/`, each pointer saying when to read it.
Descriptions at most 230 characters, 330 with Arabic triggers or a sibling to be told apart from: the listing has a budget, and
over it Claude Code drops descriptions. `python scripts/skill_budget.py` checks both.

## Naming and categories (owner, 2026-11-12)

Every skill this repo ships is named `nj-<what it does>` and carries one purpose
category. `manifest.json` holds a `categories` block (Method & sessions; QA, Jira
& tests; Documents & SRS; Writing & copy; Voice & audio; Film & motion; Design &
UI; Research & evidence; Business & launch; Code & machine; Social, SEO &
career) and a `category` on each of our skill entries. **A new skill gets an nj-
name and a category in the same change.** Third-party skills the installer
re-fetches keep their upstream names: the re-fetch needs them, and some licences
forbid republishing a renamed copy. The README skill table and the website are
grouped by purpose (`scripts/skill-table.py`, `site/_build/skills.json`).

## Social media starts with Agent Reach (owner, 2026-10-01)

Binding rule, recorded in `manifest.json` `house_style.social_media` and the
`tooling.optional` entry: for any social-media read, run `agent-reach doctor`,
then use the channel it reports. Logged-out only; never `agent-reach transcribe`
(audio goes to Groq/OpenAI). Instagram is the exception: its channel needs a
logged-in Chrome, so use yt-dlp + ffmpeg + local faster-whisper
(`--with "av>=15,<16"`). Recipe: ACME `documentation/10-Instagram-Reels-Review/agent-reach-install.md`.
Not in `KNOWN_SOURCES` - that list is for skills, and Agent Reach is a `uv tool`.

## Installing on a machine or a repo

Run `python scripts/install.py --check` first (it changes nothing), then `python scripts/install.py`. The default is a private, user-scope install; `--scope project --commit` shares it with a repo on purpose. **Before the first install, a move to a new machine or account, or linking a repo's own skills, read [references/install-and-privacy.md](references/install-and-privacy.md).** It covers what install.py does, the privacy settings and their limit, what the zip does not carry (logins, keys, tokens), the restore commands, and why repo skills are linked and never copied.

## House style

`manifest.json` → `house_style` is the record a new machine inherits; the reasons and measurements are in [references/house-style.md](references/house-style.md). **Read its matching part before work on a film, a browser extension test, a workflow figure, a video transcript or the media library.** What always holds: Thmanyah only (Cairo is banned) and the kit ships no font files; PDF text is extracted with poppler's `pdftotext`, never pymupdf or pdfium; `PYTHONUTF8=1` on Windows; Python packages through `uv`.

## Keeping the kit current

```bash
python scripts/export.py            # re-snapshot from what is actually installed
python scripts/export.py --dry-run  # see the diff first
python scripts/export.py --zip      # ...and rebuild <NJ_KIT_ROOT>.zip
```

Manual zip and extract steps: [references/export-details.md](references/export-details.md), when refreshing the extracted copy by hand.

## Changelog

One dated line per change, newest first, in [references/changelog.md](references/changelog.md). Add to it; read it only to find when or why something changed.

