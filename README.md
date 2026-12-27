<div align="center">

<a href="https://nj-burrito.github.io/NJ-Kit/"><img src="docs/assets/nj-kit.webp" alt="A small lime toolbox opens on a yellow desk. A whole shelf of tools comes out of it, one scene for each of eleven kinds of work, and the box closes into the NJ-Kit logo." width="100%"></a>

<p align="center"><a href="https://nj-burrito.github.io/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/signature/nj-signature-dark.gif">
  <img src="docs/assets/signature/nj-signature-light.gif" alt="Nader Alzghoul's signature" width="360">
</picture></a></p>

# NJ-Kit: skills for Claude Code

### One small kit. Eleven kinds of work. On any computer.

64 free skills that Claude Code can use for you, in Arabic and English.

By [Nader Alzghoul](https://nj-burrito.github.io/) (NJ-Burrito). [Website](https://nj-burrito.github.io/NJ-Kit/) · [بالعربية](https://nj-burrito.github.io/NJ-Kit/ar/)

[![Skills](https://img.shields.io/badge/skills-64-b4dc34?labelColor=1f0f45)](#whats-inside)
[![CI](https://github.com/NJ-Burrito/NJ-Kit/actions/workflows/ci.yml/badge.svg)](https://github.com/NJ-Burrito/NJ-Kit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-b4dc34?labelColor=1f0f45)](LICENSE)
[![Stars](https://img.shields.io/github/stars/NJ-Burrito/NJ-Kit?style=social)](https://github.com/NJ-Burrito/NJ-Kit/stargazers)

</div>

Claude Code runs commands and works on the files on your computer, so it can do more than write code. NJ-Kit teaches it how: plan a job, test an app, make a PDF, proofread a letter, check a source, direct a film, clean a recording. Ask in plain words, or name the skill you want.

```
/plugin marketplace add NJ-Burrito/NJ-Kit
/plugin install nj-kit@nj-kit
```

Paste the two lines into Claude Code and you have the plugin: 40 skills. For all 64, use the [kit installer](#kit) instead.

🧭 [What it does](#does) · [Install](#plugin) · [How it works](#how) · [All skills](#whats-inside) · [What's new](#new) · [Safety](#safe) · [Questions](#faq) · [العربية](#ar)

---

<a id="does"></a>

## 🧰 What comes out of the box

| Work | What it does | Say something like | Start with |
|---|---|---|---|
| 📋 **Planning** | Plans the job, finds the skill for it, and writes a handoff for the next session. | “use nj-method for this” | [nj-method](nj-plugin/skills/nj-method) · [nj-handoff](nj-plugin/skills/nj-handoff) · [nj-devil](nj-plugin/skills/nj-devil) |
| 🐞 **Testing** | Turns tickets into Playwright tests, and files Jira bugs with evidence. | “turn this ticket into a test” | [nj-jira](nj-plugin/skills/nj-jira) · [nj-jira-to-automation](nj-plugin/skills/nj-jira-to-automation) · [nj-automation-suite](nj-plugin/skills/nj-automation-suite) |
| 📊 **Reports** | PDFs with text you can select, charts and workflow diagrams. | “make this a PDF with real text” | [nj-pdf-typography](nj-plugin/skills/nj-pdf-typography) · [nj-chart](nj-plugin/skills/nj-chart) · [nj-workflow-diagram](nj-plugin/skills/nj-workflow-diagram) |
| ✍️ **Writing** | Drafts emails, writes scripts, proofreads Arabic and English. | “proofread this Arabic letter” | [nj-drafter](nj-plugin/skills/nj-drafter) · [nj-proofread](nj-plugin/skills/nj-proofread) · [nj-writer](nj-plugin/skills/nj-writer) |
| 💻 **Code** | Restructures a messy codebase, catches faked or weakened tests, ports code to Rust. | “check this diff for sabotage” | [nj-anti-sabotage](nj-plugin/skills/nj-anti-sabotage) · [nj-untangle-codebase](nj-kit/bundled/nj-untangle-codebase) 🧰 · [nj-rust](nj-kit/bundled/nj-rust) 🧰 |
| 🖱️ **Your PC** | Uses your own browser, mouse and second PC. A card asks before it takes the mouse. | “do it in my own browser” | [nj-takeover](nj-plugin/skills/nj-takeover) · [nj-my-browser](nj-plugin/skills/nj-my-browser) · [nj-employee](nj-plugin/skills/nj-employee) |
| 🔎 **Research** | Finds sources, traces a number to where it came from, reviews a plugin before you install it. | “where does this number come from?” | [nj-researcher](nj-kit/bundled/nj-researcher) 🧰 · [nj-evidence](nj-kit/bundled/nj-evidence) 🧰 · [nj-security-review](nj-plugin/skills/nj-security-review) |
| 🎨 **Design** | Brand boards, screens and websites, and a check of a site before it ships. | “make this page less generic” | [nj-antialgorithm](nj-kit/bundled/nj-antialgorithm) 🧰 · [nj-brandkit](nj-kit/bundled/nj-brandkit) 🧰 · [nj-site-audit](nj-plugin/skills/nj-site-audit) |
| 🎬 **Films** | Storyboards and shot lists, commercials, and learning games. | “direct a 60-second launch film” | [nj-director](nj-plugin/skills/nj-director) · [nj-multimedia](nj-kit/bundled/nj-multimedia) 🧰 · [nj-game-anything](nj-plugin/skills/nj-game-anything) |
| 🎙️ **Voice** | Transcribes meetings, cleans a voice recording, casts a narrator. | “transcribe this meeting” | [nj-listen](nj-plugin/skills/nj-listen) · [nj-voice-clean](nj-plugin/skills/nj-voice-clean) · [nj-narration](nj-plugin/skills/nj-narration) |
| 📣 **Social** | Drafts and checks LinkedIn posts before you publish. | “check this LinkedIn post before I publish” | [nj-linkedin-reach](nj-plugin/skills/nj-linkedin-reach) · [nj-impact-copy](nj-plugin/skills/nj-impact-copy) |

🧰 = only with the [kit installer](#kit). The rest are in the plugin too.

---

<a id="plugin"></a>

## 🧩 Plugin · ⏱️ 1 minute

**1.** In Claude Code, paste:

```
/plugin marketplace add NJ-Burrito/NJ-Kit
/plugin install nj-kit@nj-kit
```

**2.** Say: **"use nj-method"** ✅ Done. You have 40 skills.

---

<a id="kit"></a>

## 🧰 Kit installer · ⏱️ 5 minutes

Needs: 🐍 Python 3.10+

```bash
git clone https://github.com/NJ-Burrito/NJ-Kit
cd NJ-Kit
python nj-kit/scripts/install.py --check       # 👀 preview, changes nothing
python nj-kit/scripts/install.py               # ✅ install
python nj-kit/scripts/fetch_assets.py --all    # 📦 download NJ-Kit assets v1
```

<details>
<summary>📖 More: where skills go, the assets, options</summary>

- 📍 Skills land in `~/.claude/skills/` (every repo on this machine).
- 🎯 `--scope project` puts them in one repo instead.
- 📦 **NJ-Kit assets v1** is a GitHub release (tag `assets-v1`).
- It holds the heavy parts kept out of git:
  - the graphify package (used by `nj-codebase-graph`)
  - the nj-researcher source registry
  - the tashkeel evidence runs
- 🔐 `fetch_assets.py` checks each file's sha256 before writing it.
- 📋 `--list` shows them.
- ⚡ [uv](https://docs.astral.sh/uv/) is recommended for Python.
- 📖 Full guide: [nj-kit/README.md](nj-kit/README.md)

</details>

---

<a id="how"></a>

## 🔁 How it works

1. 💬 **You ask**, as usual. “Make this report a PDF.”
2. 🧰 **Claude picks the skill** that fits, or you name it: “use nj-pdf-typography”.
3. 🛠️ **It does the work** by that skill's steps, on your computer.
4. 🔍 **It checks the result** with a script where one exists, and tells you what it could not check.

Not sure where to start? Say **“use nj-method”**: it plans the job, finds the right skill, and reviews the result against what you asked.

---

<a id="whats-inside"></a>

## 📦 All 64 skills

<details>
<summary>🧩 <b>In the plugin</b> · 40 skills</summary>

<!-- skills:start -->

**Method and agents**

| Skill | What it does |
|---|---|
| [nj-method](nj-plugin/skills/nj-method) | The owner's default method for every request: analyse, look up skills, plan with checkpoint files, execute, review |
| [nj-toolbox](nj-plugin/skills/nj-toolbox) | The record of every NJ-Burrito tool, and when to offer one: fonts, webcam, bug reports, SRS documents, LinkedIn posts, RAM, desktop icons, wallpaper, Arabic reels |
| [nj-delegate](nj-plugin/skills/nj-delegate) | NJ Governance v4 delegation: an Opus Lead decides, Sonnet leads build in worktrees, Haiku helpers do bounded work, under brief and telemetry rules |
| [nj-agent-ops](nj-plugin/skills/nj-agent-ops) | NJ Governance v4 transport under nj-delegate (which owns roles and briefs): relay.py telemetry, single-writer path claims, KPI verify, file results, batch wakes |
| [nj-supervise](nj-plugin/skills/nj-supervise) | Briefs delegated workers and detects parked, drifting or undercounting ones |
| [nj-employee](nj-plugin/skills/nj-employee) | Works on the owner's other Windows PC like a remote employee: Claude stays signed in on the laptop only, the PC does the work over SSH and Tailscale, with real mouse, keyboard and screenshots |
| [nj-one-terminal](nj-plugin/skills/nj-one-terminal) | Runs shell commands that do not depend on each other in one call with a short result each, hooks still applied |
| [nj-takeover](nj-plugin/skills/nj-takeover) | Required before Claude controls the owner's real mouse, keyboard, windows or screen (click, type, drag, move or focus a window, SendKeys, pyautogui): a timed card asks first and a push of the mouse stops it |
| [nj-my-browser](nj-plugin/skills/nj-my-browser) | Works in the owner's own open Chrome or Edge, signed in as them, not a robot browser |
| [nj-handoff](nj-plugin/skills/nj-handoff) | Writes handoff.md to close a session so the next one reads it first, instead of /compact |
| [nj-learn](nj-plugin/skills/nj-learn) | Records a lesson where it will be read: the owning skill, CLAUDE.md, memory or the nj-kit manifest |
| [nj-wrapup](nj-plugin/skills/nj-wrapup) | Closes a session or tested service: files Bugs and Tasks with evidence, reconciles counts, registers in nj-rank, writes the boss email and QA-team message |
| [nj-devil](nj-plugin/skills/nj-devil) | Critiques a plan, design, architecture or vendor choice before action: ranked objections, assumptions, cheapest tests |
| [nj-security-review](nj-plugin/skills/nj-security-review) | Reviews third-party skills, plugins and MCP servers for injection, hidden hooks, credential access, exfiltration |
| [nj-anti-sabotage](nj-plugin/skills/nj-anti-sabotage) | Catches coding-agent damage: faked done, weakened or skipped tests, swallowed errors, deletions, destructive git, via checks and a diff gate |
| [nj-agent-halo](nj-plugin/skills/nj-agent-halo) | Marks NJ-QA browser windows, and no others, with a coloured halo and the crew member's type |

**QA and Jira**

| Skill | What it does |
|---|---|
| [nj-jira](nj-plugin/skills/nj-jira) | Works the owner's Jira: analyses tickets into reports, files Bugs with evidence, QA re-checks them, keeps the tracker |
| [nj-jira-to-automation](nj-plugin/skills/nj-jira-to-automation) | Turns a Jira ticket or a service's open Bugs into runnable per-note Playwright checks (jiraCheck, blocked notes, resume) |
| [nj-qa-pipeline](nj-plugin/skills/nj-qa-pipeline) | Runs a full plain-mode QA round: Jira notes, staging check, acceptance report, automation, route walks, Bugs, re-check, Docker share |
| [nj-automation-suite](nj-plugin/skills/nj-automation-suite) | Scaffolds a portable, self-contained Playwright automation-tests folder: paths, HTML and PDF reports, launchers, Docker share |

**Documents, charts and writing**

| Skill | What it does |
|---|---|
| [nj-pdf-typography](nj-plugin/skills/nj-pdf-typography) | Makes PDFs from HTML/CSS with real selectable text: embedded open fonts, headless Chrome, audit |
| [nj-proofread](nj-plugin/skills/nj-proofread) | Proofread Arabic, English or bilingual text (SRS, ministry submissions, manuals, UI strings) |
| [nj-workflow-diagram](nj-plugin/skills/nj-workflow-diagram) | Draw or fix an SRS workflow figure «مخطط سير العمل» from evidence: one box per element the model walks, left-to-right, an «إجراء» decision after any multi-exit task |
| [nj-writer](nj-plugin/skills/nj-writer) | Writes narration and script words: commercials, e-learning, walkthroughs, podcasts, event/recruitment/investor pieces, Arabic or English |
| [nj-impact-copy](nj-plugin/skills/nj-impact-copy) | Writes impact-first, metric-driven copy: bold anchor, separator, outcome with one true number |
| [nj-drafter](nj-plugin/skills/nj-drafter) | Drafts messages the way the owner writes them: emails, test-result messages, Jira Bugs, Tasks and comments, Mattermost posts, HTML Bug preview |
| [nj-linkedin-reach](nj-plugin/skills/nj-linkedin-reach) | Gives evidence-tagged LinkedIn reach rules and a pre-publish checker: hooks, endings, formats, Arabic posts |
| [nj-site-audit](nj-plugin/skills/nj-site-audit) | Audits a site before shipping: privacy, exposed keys, headers, broken links, SEO and AI-search visibility |
| [nj-chart](nj-plugin/skills/nj-chart) | Builds charts, KPI rows and dashboards on the Flint engine (MCP flint), Arabic or English, light or dark, offline too |
| [nj-metabypass](nj-plugin/skills/nj-metabypass) | Reads Instagram or Facebook read-only through the owner's demo account in real Chrome at human pace, one agent at a time |

**Audio, video and animation**

| Skill | What it does |
|---|---|
| [nj-listen](nj-plugin/skills/nj-listen) | Transcribes meeting recordings locally into who said what and when, built for Jordanian and Levantine Arabic mixed with English |
| [nj-voice-clean](nj-plugin/skills/nj-voice-clean) | Clean and master spoken voice (voiceover, narration, podcast, reel) to broadcast loudness with ffmpeg only: the Premiere chain EQ, DeEsser, DeNoise, Compressor, Amplify, Limiter in one command |
| [nj-narration](nj-plugin/skills/nj-narration) | Casts and engineers a TTS voice: casting brief, licensed sources, lexicon, direction sheet, mastering, gates |
| [nj-music](nj-plugin/skills/nj-music) | Supplies licence-cleared music beds and CC0 SFX with cue presets and credit lines |
| [nj-director](nj-plugin/skills/nj-director) | Directs the picture of a 30-90 s film: timed beat sheet, speech or silence per beat, camera plan, end card |
| [nj-animation-direction](nj-plugin/skills/nj-animation-direction) | Directs an animation before it is animated: beat sheet, blocking, shot list, acting briefs, animatic, hand-off to GSAP, Rive or Remotion |
| [nj-game-anything](nj-plugin/skills/nj-game-anything) | Turns a subject, procedure or rules into a playable browser learning game (Game-Anything toolkit) |
| [nj-art-crew](nj-plugin/skills/nj-art-crew) | Raises animations, illustrations and screens to a high visual bar with one design crew per piece in its own worktree |
| [nj-ui-motion-laws](nj-plugin/skills/nj-ui-motion-laws) | Applies 55 UI motion and UX laws as build rules with numbers, plus a CSS motion linter |
| [nj-usermanual](nj-plugin/skills/nj-usermanual) | Gives the client-free method and gate for narrated Arabic/English user or staff manual videos and PDFs from one flow driving a web app |

<!-- skills:end -->

</details>

<details>
<summary>🧰 <b>From the kit installer</b> · 24 more</summary>

| Group | Skills |
|---|---|
| 🔬 By NJ · 12 | nj-evidence · nj-knowledge-book · nj-qa-engineer · nj-roles · nj-researcher · nj-style-film · nj-multimedia · nj-motion-deck · nj-laya · nj-pinterest · nj-doc-verifier · nj-safe-delete |
| 🎨 Third-party design · 9 | nj-design-recipes · nj-brandkit · nj-taste-frontend · nj-antialgorithm · nj-premium-design · nj-minimalist-ui · nj-redesign · nj-hyperframes-studio · nj-video |
| 🕸️ Third-party code · 3 | nj-codebase-graph (graphify) · nj-untangle-codebase · nj-rust (rust-anything) |

- 🧰 The kit installer puts them in place.
- 📦 Heavy parts come from **NJ-Kit assets v1**: `python nj-kit/scripts/fetch_assets.py --all`
- 📁 Folder: [`nj-kit/bundled`](nj-kit/bundled) · 🙏 Credits: [THIRD_PARTY.md](THIRD_PARTY.md)

</details>

---

<a id="new"></a>

## 🆕 What's new in 3.29.0

Release: [v3.29.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.29.0).

- 🔤 **Font check** in `nj-toolbox`: does the font file hold every letter your page uses? It can cut a small web copy too.
- 📄 **README check** in `nj-site-audit`: dead links, missing files, buried release notes.
- 🎬 **A film on top of a website**: a tested recipe in `nj-multimedia`, and rules for a loop nobody sees restart.

Every earlier version: [CHANGELOG.md](CHANGELOG.md).

---

<a id="safe"></a>

## 🔒 Is it safe?

| | |
|---|---|
| 👀 **Open** | Free, MIT, every line here to read before you install |
| 🔑 **No secrets inside** | Keys and URLs come from your environment or `~/.claude/secrets/` |
| 🙋 **Asks first** | Before it takes your mouse, keyboard or screen, a card asks you |
| 🗑️ **Safe deletes** | Its delete skill uses the recycle bin, never `rm -rf` |
| 🛡️ **Guard hook** | Sub-agents can't read secret paths |

---

<a id="compare"></a>

## 🆚 NJ-Kit and other Claude Code skill collections

You can combine them. NJ-Kit skills are plain `SKILL.md` folders, so they work next to skills from any of these.

| Project | What it is | Reach for it when |
|---|---|---|
| ✅ **NJ-Kit** | 64 skills for eleven kinds of work, not only code. Arabic and English | You want Claude Code to do the whole job, not just the code |
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's public repository for Agent Skills | You want the skills Anthropic publishes itself |
| [obra/superpowers](https://github.com/obra/superpowers) | An agentic skills framework and software development methodology | You want a software development methodology built from skills |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | A hand-picked list of Claude Code resources: skills, agents, plugins, tools | You want to browse what exists |

Descriptions from each project's own GitHub page, 24 Oct 2026.

---

<a id="narration"></a>

## 🎙️ NJ-Narration · the right voice, no noise around it

> **In the plugin since 2.0.2.** A skill that picks and cleans a narrator's voice, and prints PASS or FAIL for every step.

- 🎯 **Scout a voice that fits the character.** Describe age, origin, accent and mood; the skill turns it into numbers and measures licensed voices against them.
- 🛠️ **Engineer it once, at the source.** The reference clip is cleaned once and every line is voiced once. No re-voicing until one sounds right.
- 🩹 **Heal noise without cutting words.** Hiss before or after a sentence is removed, and a gate checks the speech itself is untouched.
- 🎬 **Direct it before it speaks.** A direction sheet per character, a pronunciation lexicon, and consent and recording templates for hired voice actors. A child's voice is never cloned.
- 🔎 **Describe a source voice by numbers.** A CPU-only script reports pitch, formants, dialect and quality with a basis and a confidence on every line, never claims to have listened, and can block a clip that sounds like a child. It never judges a finished take.

**One example** (made-up data, to show the shape of the output; not a real measurement, not a real person):

```text
BRIEF    narrator, woman, 40 to 55, calm, British English, dry room
TARGET   pitch 165 to 210 Hz, 130 to 150 words a minute, little echo
SOURCES  public domain or written consent only, one clip per speaker

REFERENCE CLIP (the one you will clone)
REF-QUALITY       FAIL  0.6 s of room tone at the start
                  # cleaned once, word-safe, then measured again
REF-QUALITY       PASS

EACH GENERATED LINE (one take)
TAKE-QUALITY      PASS
VOICE-EDGE-NOISE  FAIL  1.9 s of hiss after the last word
                  # cleaned without touching the speech
VOICE-EDGE-NOISE  PASS  speech samples identical

NEXT     the top 3 voices go to your ear. You decide.
```

**Install:** the same two lines as NJ-Kit ([Plugin ↑](#plugin)). `nj-narration` is one of the 30 plugin skills; after installing, say **"use nj-narration"**.

Plugin only: `/plugin install nj-kit@nj-kit`. Any other agent that reads `SKILL.md`: copy the folder [`nj-plugin/skills/nj-narration`](nj-plugin/skills/nj-narration).

**Honest note:** NJ-Narration ships no voices and no audio samples. It includes no voice engine and picks none for you: you bring a licensed voice and an engine you are allowed to use. The numbers decide what reaches your ear; your ear decides last.

---

<a id="nj-font"></a>

## 🔤 NJ-Font

Four free font families for Arabic and Latin, built from open fonts: Sans, Serif Text, Serif Display and Mono. NJ-Font has [its own site](https://nj-burrito.github.io/NJ-Font/) and [its own repository](https://github.com/NJ-Burrito/NJ-Font).

- 🪟 **Windows:** [download the zip](https://github.com/NJ-Burrito/NJ-Font/releases/latest), open `ttf`, select the files, right-click, **Install**.
- 🍎 **macOS:** open the files in `ttf` with Font Book.
- 🌐 **Web:** use the variable WOFF2 files from the zip.
- ⚖️ **Licence:** SIL Open Font License 1.1.

---

<a id="faq"></a>

## ❓ Questions · tap to open

<details><summary>🧠 What is NJ-Kit?</summary>

A free, open-source kit of 64 skills for Claude Code, for eleven kinds of work, from planning a job to checking a post. MIT licence, by Nader Alzghoul.
</details>

<details><summary>📂 What are Claude Code skills?</summary>

A skill is a folder with a `SKILL.md` file of instructions, plus any scripts it needs. Claude Code reads each skill's description and loads the skill when a task matches it.
</details>

<details><summary>💻 Do I have to be a developer?</summary>

You need Claude Code installed. After that you ask in plain words, and most of the kit is not about code.
</details>

<details><summary>🤖 Does it work with agents other than Claude Code?</summary>

Any agent that reads `SKILL.md` files can use the skill folders directly, with no installer. The plugin route is for Claude Code.
</details>

<details><summary>📂 Do I need all of it?</summary>

No. Copy one skill folder into `~/.claude/skills/` and it works on its own.
</details>

<details><summary>🌍 Does it work in Arabic?</summary>

Yes. You can ask in Arabic, documents come out right to left, and there is a proofreader for Arabic text.
</details>

<details><summary>🗺️ Will it work on my machine?</summary>

Windows, macOS and Linux run Claude Code, and most skills are not tied to one of them. The ones that move the mouse or drive your own browser are for Windows. Skills that need a path or an address read it from variables such as `JIRA_BASE_URL`.
</details>

<details><summary>🏢 Is NJ-Kit made by Anthropic?</summary>

No. An independent project by Nader Alzghoul, not affiliated with or endorsed by Anthropic.
</details>

---

<a id="credits"></a>

## 🙏 Credits and licences

- 📜 NJ-Kit is [MIT](LICENSE).
- 📊 `nj-chart` drives [Flint](https://github.com/microsoft/flint-chart) by Microsoft Corporation (MIT). It adds rules and wiring and does not copy Flint's code.
- 🎨 Bundled third-party skills and vendored libraries keep their own licences: [THIRD_PARTY.md](THIRD_PARTY.md).
- 🔤 The only font files here are [NJ-Font](#nj-font) (SIL OFL), each copy with its licence.

---

<a id="contribute"></a>

## 🤝 Contribute

1. 📁 One skill per folder, with a `SKILL.md` (`name` and `description` in the frontmatter).
2. 🔍 End it in a script that checks the result: it prints PASS or FAIL last, and the exit code matches.
3. 🔐 No secrets, no client or project data, no absolute paths: read them from environment variables or `~/.claude/secrets/`.
4. 🧪 Run `python scripts/publish-check.py` and `python scripts/skill-table.py` before you open a pull request.

Details: [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 🔗 More from NJ

| | |
|---|---|
| 👤 [**Portfolio**](https://nj-burrito.github.io/) | Nader's work |
| 🧪 [**QA Wrap**](https://nj-burrito.github.io/QA-Wrap/) | Test the page, get the bug report. [Source](https://github.com/NJ-Burrito/QA-Wrap) |
| 📄 [**Business-Wrap**](https://nj-burrito.github.io/Business-Wrap/) | Evidence in, one document in two languages. [Source](https://github.com/NJ-Burrito/Business-Wrap) |
| 🧾 [**Profile-Wrap**](https://nj-burrito.github.io/Profile-Wrap/) | Your LinkedIn on autopilot, you stay the boss. [Source](https://github.com/NJ-Burrito/Profile-Wrap) |
| ⚡ [**NJ-Whip**](https://nj-burrito.github.io/NJ-Whip/) | An on-screen whip for Windows. [Source](https://github.com/NJ-Burrito/NJ-Whip) |
| 🧹 [**NJ-Flush**](https://nj-burrito.github.io/NJ-Flush/) | A free Windows RAM cleaner. [Source](https://github.com/NJ-Burrito/NJ-Flush) |
| 🗂️ [**NJ-Sort**](https://nj-burrito.github.io/NJ-Sort/) | Keeps Windows desktop icons where you put them, even after File Explorer restarts. [Source](https://github.com/NJ-Burrito/NJ-Sort) |
| 🖼️ [**NJ-Wallpaper**](https://nj-burrito.github.io/NJ-Wallpaper/) | A light live wallpaper for Windows: your video or picture behind the icons, with a seasonal pet that only pretends. [Source](https://github.com/NJ-Burrito/NJ-Wallpaper) |
| 🎩 [**NJ-Camera**](https://nj-burrito.github.io/NJ-Camera/) | Webcam effects for Windows: 253 hats, glasses, rooms and looks, several at once, for calls, streams and recordings. [Source](https://github.com/NJ-Burrito/NJ-Camera) |
| 🔤 [**NJ-Font**](https://nj-burrito.github.io/NJ-Font/) | Four free font families for Arabic and Latin, built from open fonts. [Source](https://github.com/NJ-Burrito/NJ-Font) |
| 🎬 [**Story-Wrap**](https://nj-burrito.github.io/story-wrap/) | Arabic animated story reels. [Source](https://github.com/NJ-Burrito/Story-Wrap) · [Instagram](https://www.instagram.com/nj.story.ar/) |
| 🐙 [**GitHub**](https://github.com/NJ-Burrito) · 💼 [**LinkedIn**](https://www.linkedin.com/in/nader-alzghoul) · ✉️ [**Contact**](https://nj-burrito.github.io/#contact) | |
| 🌐 **This kit's website** | [English](https://nj-burrito.github.io/NJ-Kit/) · [Arabic](https://nj-burrito.github.io/NJ-Kit/ar/) |

---

<a id="ar"></a>

## 🌍 بالعربية

<div dir="rtl" lang="ar">

**64 مهارة مجانية لبرنامج Claude Code، لأحد عشر نوعًا من العمل:** التخطيط والاختبار والتقارير والكتابة والبرمجة والعمل على حاسوبك والبحث والتصميم والأفلام والصوت ومنشورات التواصل.

- 🚀 **ابدأ هنا:** الصق السطرين في Claude Code لتحصل على الإضافة، وفيها 40 مهارة. [السطران ↑](#plugin)
- 🧰 **المهارات الـ64 كلها:** استخدم المثبّت بدلًا من الإضافة. [المثبّت ↑](#kit)
- 💬 **اطلب بكلماتك:** يبحث Claude عن المهارة المناسبة، ويمكنك أن تسمّيها أنت.
- 🌍 **بالعربية والإنجليزية:** مع دعم الكتابة من اليمين إلى اليسار، ومدقق لغوي للنصوص العربية.
- 📂 **تستخدم وكيلًا آخر يقرأ ملفات `SKILL.md`؟** انسخ مجلد المهارة مباشرة، دون الحاجة إلى المثبّت.
- 💸 **مجانية ومفتوحة المصدر** برخصة MIT، وغير تابعة لشركة Anthropic ولا معتمدة منها.
- 🌐 **الموقع بالعربية:** [nj-burrito.github.io/NJ-Kit/ar](https://nj-burrito.github.io/NJ-Kit/ar/)

</div>

---

## 👋 Creator and contributors

| | Who | Contact |
|---|---|---|
| 🛠️ **Creator** | **Nader Alzghoul** ([@NJ-Burrito](https://github.com/NJ-Burrito)) | naderalzghoulbusiness@gmail.com · [Portfolio](https://nj-burrito.github.io/) · [LinkedIn](https://www.linkedin.com/in/nader-alzghoul) |

Want to be listed here? See [CONTRIBUTING.md](CONTRIBUTING.md).

<br>

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [Third-party credits](THIRD_PARTY.md)

Free and open source under the [MIT licence](LICENSE). Not affiliated with or endorsed by Anthropic.
