<div align="center">

<a href="https://nj-burrito.github.io/NJ-Kit/"><img src="docs/assets/banner.gif" alt="NJ-Kit: Put it under water. An inner tube goes under in a test basin, bubbles show the hole and FAIL; it is patched, the water is still and it says PASS." width="100%"></a>

<p align="center"><a href="https://nj-burrito.github.io/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/signature/nj-signature-dark.gif">
  <img src="docs/assets/signature/nj-signature-light.gif" alt="Nader Alzghoul's signature" width="360">
</picture></a></p>

# NJ-Kit: Claude Code skills that end in PASS or FAIL

### ✅ One working method and 64 skills for Claude Code. Every skill ends in a script that checks the work.

**NJ-Kit by [Nader Alzghoul](https://nj-burrito.github.io/) (NJ-Burrito)**: free, open-source Claude Code skills and plugin, in Arabic and English. [Website](https://nj-burrito.github.io/NJ-Kit/) · [LinkedIn](https://www.linkedin.com/in/nader-alzghoul)

[![Website](https://img.shields.io/badge/website-nj--burrito.github.io%2FNJ--Kit-c2ea4e?labelColor=0e1311)](https://nj-burrito.github.io/NJ-Kit/)
[![CI](https://github.com/NJ-Burrito/NJ-Kit/actions/workflows/ci.yml/badge.svg)](https://github.com/NJ-Burrito/NJ-Kit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-c2ea4e?labelColor=0e1311)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-64-c2ea4e?labelColor=0e1311)](#whats-inside)

<details>
<summary>🏷️ More badges</summary>

[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-c2ea4e?labelColor=0e1311)](.claude-plugin/marketplace.json)
[![Arabic and English](https://img.shields.io/badge/Arabic%20%2B%20English-first--class-c2ea4e?labelColor=0e1311)](nj-plugin/skills/nj-proofread)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-c2ea4e?labelColor=0e1311)](nj-kit/scripts/install.py)
[![Stars](https://img.shields.io/github/stars/NJ-Burrito/NJ-Kit?style=social)](https://github.com/NJ-Burrito/NJ-Kit/stargazers)

</details>

</div>

> ### ⚡ In 10 seconds
> 🧠 **What:** a free method and 64 skills for Claude Code.\
> ✅ **Why:** a script prints **PASS** or **FAIL**. No "should work".\
> 🚀 **Start:** paste 2 lines into Claude Code. [Go ↓](#plugin)\
> 🌐 **Website:** [nj-burrito.github.io/NJ-Kit](https://nj-burrito.github.io/NJ-Kit/) · [بالعربية](https://nj-burrito.github.io/NJ-Kit/ar/)

> 📋 **Install in one line** (terminal): `claude plugin marketplace add NJ-Burrito/NJ-Kit && claude plugin install nj-kit@nj-kit`

🧭 **Jump to:** [Start here](#start-here) · [How it works](#how) · [What's new](#new) · [Skills](#whats-inside) · [PASS/FAIL](#gates) · [NJ-Narration](#narration) · [Compare](#compare) · [Safety](#safe) · [Questions](#faq) · [Credits](#credits) · [Contribute](#contribute) · [NJ-Font](#nj-font) · [العربية](#ar)

---

<a id="start-here"></a>

## 🚦 Start here · pick one row

| You want… | Take this | Time |
|---|---|---|
| 🧩 Claude Code, fastest | [Plugin ↓](#plugin) · 40 skills | ⏱️ 1 min |
| 🧰 All 64 on a new machine | [Kit installer ↓](#kit) | ⏱️ 5 min |
| 📂 Another agent that reads `SKILL.md` | [Copy one skill ↓](#whats-inside) | ⏱️ 1 folder |
| 🔤 The typeface | [NJ-Font ↓](#nj-font) | ⏱️ 1 min |

All free. 👆 Pick one and skip the rest.

---

<a id="how"></a>

## 🔁 How it works · 6 steps, 1 gate

<div align="center"><img src="docs/assets/hero.gif" alt="The gate as a bubble test: an inner tube under water leaks from one hole, FAIL; one patch, under again, no bubbles, PASS." width="720"></div>

| Step | What happens |
|---|---|
| 🔍 **1 Analyse** | Name the deliverable and what "done" means |
| 📖 **2 Find the skill** | Use a tested skill before improvising |
| 📋 **3 Plan** | Short steps, each leaving a checkpoint file |
| ⌨️ **4 Execute** | Do the work, checking as it goes |
| ✅ **5 Gate** | A script prints PASS or FAIL. FAIL: one fix, run again |
| 🔄 **6 Review** | Compare the result with the request, item by item |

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

<a id="new"></a>

## 🆕 What's new in 3.27.0

Release: [v3.27.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.27.0).

- 🔧 **Fixed: the plugin did not load** after a fresh install (Claude Code 2.1.355). If you installed it before, run `/plugin marketplace update nj-kit`, `/plugin update nj-kit@nj-kit` and `/reload-plugins` once.
- 🔔 Every time you use a plugin skill, one line shows your NJ-Kit version and tells you when a newer one is out. It never makes you wait: the check runs in the background, at most every 6 hours, and sends nothing about you. Claude can update it for you after your yes. To turn it off, set `NJ_KIT_NOTICE=off`.
- 🧰 When one of our own tools fits what you are doing, Claude recommends it first, says how it helps with that task and who made it, and after your yes installs it and gets it running. It also says when another tool is the better choice.

## 🆕 What's new in 3.26.0

Release: [v3.26.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.26.0).

- 🎬 `nj-multimedia` has a default look for films about a tool: the one-object film. One object from the product carries the film from the first frame to the logo, with few words, a drop on the beat and features you can see happen. The script check now stops a film that talks too much. No full film has been made with it yet.

## 🆕 What's new in 3.25.1

Release: [v3.25.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.25.1).

- 🗑️ `nj-safe-delete` now removes only the link when you delete a junction or a symlink. Before, it sent the folder behind the link to the Recycle Bin.
- 🔤 The banner, the hero and the share cards are redrawn in NJ-Font.

## 🆕 What's new in 3.25.0

Release: [v3.25.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.25.0).

- 🧰 New skill `nj-toolbox`: one record of all NJ-Burrito tools, [NJ-Font](https://github.com/NJ-Burrito/NJ-Font) included. When you need something one of them does, Claude offers it first, in one line, and says who made it. It also says what the tool does not do, and it never installs anything without your yes.

## 🆕 What's new in 3.24.1

Release: [v3.24.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.24.1). 3.24.1 is a text clean-up of 3.24.0.

- 🔤 [NJ-Font](https://github.com/NJ-Burrito/NJ-Font), an open typeface for Arabic and English (SIL OFL), is now the house face in the website, the skills' templates and their checks. The kit ships the files it needs, and `install.py` installs them.
- 📷 Open Camera is now called [NJ-Camera](https://github.com/NJ-Burrito/NJ-Camera).

## 🆕 What's new in 3.23.1

Release: [v3.23.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.23.1).

- 🖱️ Claude now knows that `nj-takeover` comes first: its description and the `nj-method` routing table say it is required before any control of your real mouse, keyboard, windows or screen, whatever tool does it.

## 🆕 What's new in 3.23.0

Release: [v3.23.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.23.0).

- 🖱️ `nj-takeover` has a new look: normal-size cursors with a small logo for every state, a frame round the screen that is also the clock, and folded-paper click marks.
- 🛡️ Click guard: before every press the scripts look at the window under the pointer, and refuse if it is not the right one.
- 🤝 When you touch the mouse, Claude waits. A clear push takes it back.
- ⚠️ **Not fully tested:** this build compiles and passes the static checks, but the last changes have not been through a full self-test on a real screen. Run `selftest.ps1` first.

## 🆕 What's new in 3.22.0

Release: [v3.22.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.22.0).

- 🖱️ New skill `nj-takeover`: before Claude uses your real mouse and keyboard, a card says what it will do and counts down, with Approve and Decline. A ring follows the pointer, with a different effect for click, double click and right click. Move the mouse and it stops at once.
- `nj-employee`, `nj-my-browser` and `nj-metabypass` now ask through it.

## 🆕 What's new in 3.21.0

Release: [v3.21.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.21.0).

- 🎨 New skill `nj-design-recipes`: 190 design recipes by [Meng To](https://github.com/MengTo/Skills) (MIT) for scroll scenes, WebGL and Three.js effects, page styles and SVG illustrations. Claude finds the one that fits and reads only that one.

## 🆕 What's new in 3.20.0

Release: [v3.20.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.20.0).

- 🔀 Works on Claude Opus and Sonnet 5.6, 5.5 and older. One command picks the generation: `python nj-kit/versions/switch.py use 5.6` (or `5.5`, `older`).
- 🪶 Most skills load far fewer tokens: all public SKILL.md files together went from about 216,000 to about 130,000 tokens, and all descriptions from 27,840 to 13,600 characters (measured with `nj-kit/scripts/skill_budget.py`). Detail moved to reference files that are read only when needed.

## 🆕 What's new in 3.19.0

Release: [v3.19.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.19.0).

- 📈 New skill `nj-linkedin-reach`: rules for real comments and reach on LinkedIn, each tagged by how strong its evidence is, plus a pre-publish check that flags only comment bait.

## 🆕 What's new in 3.18.0

Release: [v3.18.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.18.0).

- 🖥️ New skill `nj-one-terminal`: many commands in one terminal and one call, with a short result each. Your guard hooks still check the whole batch first.
- 🧭 New skill `nj-my-browser`: Claude works in your own open browser, signed in as you, and asks before it posts, sends or likes anything.
- 🎮 New skill `nj-game-anything`: turns a topic, a process or a set of rules into a game people learn from.
- 🧪 `nj-qa-pipeline` tests each rule by a believable mistake and judges how the system corrects it.

## 🆕 What's new in 3.17.0

Release: [v3.17.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.17.0).

- 🛡️ `nj-anti-sabotage` asks a new test to earn its place, attacks the premise after two failed fixes, and checks a speed number before you report it.
- 🎬 `nj-animation-direction` knows thirteen effects by name, and how to animate pixel art by cycling its palette.
- 🧠 `nj-learn` turns a repeated lesson into a check; `nj-brandkit` gains a logo process; `nj-drafter` asks with an honest guess.

## 🆕 What's new in 3.16.3

Release: [v3.16.3 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.16.3).

- 🪟 `nj-employee` works where you can watch: it drives open creative apps through their control channel, only touches windows it opened itself, and knows how several agents share one PC.

## 🆕 What's new in 3.16.2

Release: [v3.16.2 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.16.2).

- 🧰 `nj-employee` learned from its first long session: a safe updater that shows a plan first and leaves out what can break the PC, window helpers that work without taking the mouse, and the lessons written down.

## 🆕 What's new in 3.16.1

Release: [v3.16.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.16.1).

- 🔔 `nj-employee`: a popup on the PC (quit, save, uninstall) is reported the moment it appears, with its text, instead of being found after a timeout. Screen control now works in a new session without restarting the editor.

## 🆕 What's new in 3.16.0

Release: [v3.16.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.16.0).

- 🧑‍💼 New skill `nj-employee`: Claude stays signed in on your laptop and works on your other Windows PC like a remote employee. Commands, builds and renders run over SSH inside Tailscale; apps without scripting are driven with the real mouse and keyboard and checked in screenshots. Claude itself is never installed or signed in on the PC. Jobs delete their own files, `clean.ps1` recycles the rest after every task, and `selftest.ps1` proves the chain on the real PC (PASS/FAIL).

## 🆕 What's new in 3.15.3

Release: [v3.15.3 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.15.3).

- 🗑️ `nj-safe-delete`, data-loss fix: over SSH or from a Windows service there is no Recycle Bin, and Windows deletes for good while reporting success. `trash.py` now refuses there and touches nothing.

## 🆕 What's new in 3.15.2

Release: [v3.15.2 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.15.2).

- ⚡ `nj-kit`: the sync that runs after each reply no longer freezes the chat. The change check skips `node_modules` and linked project folders instead of walking them (97 s down to 0.35 s on the machine where it was found), and a hook set to run in the background stays in the background when the kit is installed on a new machine.

## 🆕 What's new in 3.15.1

Release: [v3.15.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.15.1).

- 🎬 `nj-usermanual`: token discipline (one service at a time, one dry run per language, stop on the same failure twice, read logs instead of re-running, one harvest, fresh agents per service, a token budget per agent).

## 🆕 What's new in 3.15.0

Release: [v3.15.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.15.0).

- 🎬 `nj-usermanual` gains a crew method: a leader, a harvester, a requirements analyst, an advisor, one recorder per language and a PDF builder, each with one job. Agents sleep until their leader wakes them, do one task, report and stop. Eight new pointer and highlight rules (P15 to P22: the ring holds exactly what the line talks about, section first then focus, a step number on every highlight, no teleporting cursor, choices visited one by one, prefilled sections, wait for a page to load, narrate in DOM order) are checked on the finished recording, not only on fixtures. The voice tempo is one factor per edition, the smallest that reaches the band's lower edge, with a ceiling.

## 🆕 What's new in 3.14.0

Release: [v3.14.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.14.0).

- 🎬 New skill `nj-usermanual`: the method and a gate for narrated bilingual (Arabic/English) user-manual videos and PDFs made from one flow definition that drives the real web app (no recording engine ships; you bring your own). Ten steps from route to delivery, 14 pointer and highlight rules (live DOM highlight, cursor synced to the measured narration line, right to left in Arabic), one-take TTS in a registered voice style, tashkeel in the TTS input only, and machine-checked masking. `narration_gate.py` checks a narration file before any voice is paid for (calibrated on 1,287 real Arabic lines: no false fails); `--selftest` proves each check fires.

## 🆕 What's new in 3.13.0

Release: [v3.13.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.13.0).

- 🕵️ New skill `nj-metabypass`: reads Instagram or Facebook pages behind a login through your own demo account without getting it suspended. It drives your own Chrome profile with the real OS mouse and keyboard at a human pace (curved moves, uneven key timing, fixed typos), one agent at a time behind a lock, read only, and stops at the first checkpoint. Credentials stay in your own `~/.claude/secrets/instagram.json`, never in a file. `human.py --selftest` gates it.
- 🧭 `nj-method` step 4 gains «Fewer round-trips, same safety»: batch read-only commands in one shell call, send independent calls together, prefer the dedicated tools, read only what is needed, never route commands around the guard hooks, start servers in the background with their output redirected.

## 🆕 What's new in 3.12.0

Release: [v3.12.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.12.0).

- 🎞️ `nj-ui-motion-laws`: 11 new laws (L45 to L55) from 37 more UX reels: control choice by option count, persistent field labels, contrast for controls, shadow only on what floats, metric-card anatomy, the submenu safe triangle, an unusable control that says why, state that survives navigation, close versus back, exits shorter than entrances, goal-gradient progress; 17 older laws get sharper checks, and each number says whether it is a standard or a creator's own.

## 🆕 What's new in 3.11.0

Release: [v3.11.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.11.0).

- 🎞️ `nj-ui-motion-laws`: 18 new laws (L27 to L44) from UX reels and Nielsen's usability heuristics (plain words, undo, error prevention and recovery, recognition over recall, shortcuts, minimalism, help; the Gestalt laws of closure, figure-ground, connectedness and proximity; banner blindness; Parkinson's law; navigation patterns, scan patterns, a restrained palette, the operating system's own screens), and sharper checks for L14, L15, L17, L19 and L24.

## 🆕 What's new in 3.10.3

Release: [v3.10.3 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.10.3).

- 🎨 `nj-agent-halo`: 14 crew characters with new window colours and ink faces; the faces live inside `halo.js`, so a copy needs no folder.

## 🆕 What's new in 3.10.2

Release: [v3.10.2 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.10.2).

- 📝 `nj-handoff`: an untracked handoff file is copied to a dated file before it is overwritten, so nothing is lost.

## 🆕 What's new in 3.10.1

Release: [v3.10.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.10.1).

- 🛡️ `nj-anti-sabotage`: when you push to a second remote, the gate accepts a stated reason in the push command for a commit that is already published.

## 🆕 What's new in 3.10.0

Release: [v3.10.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.10.0).

- ✍️ New skill `nj-drafter`. It drafts emails, test-result messages, Jira Bugs, Tasks and comments, Mattermost posts, and the HTML page that previews Bugs before filing. Each has one tested shape, and `draft_check.py` prints PASS or each broken rule.
- 🧭 `nj-method` sends drafting requests to it.

## 🆕 What's new in 3.9.0

Release: [v3.9.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.9.0).

- 🦀 New bundled skill `nj-rust` ([erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything), MIT). It rewrites code in Rust one piece at a time. A piece is done only when it gives the same results as the original, which the tool recorded first. Works with TypeScript, Python, Go, Ruby, Java, C and more. You install the `rust-anything` command yourself. Credits: `nj-kit/bundled/nj-rust/NOTICE.md`.
- 🧭 `nj-method` sends Rust questions to it, and measures first whether Rust would help.

## 🆕 What's new in 3.8.0

Release: [v3.8.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.8.0).

- 🔎 `nj-site-audit` now audits how AI assistants and AI search reach, quote and cite a project: crawler access, bot user agents, snippet directives, a plain definition, structured data, GitHub metadata, and a repeatable visibility measurement with confidence intervals. Evidence is kept apart from claims, and nothing is failed that Google or the engines do not actually require.

## 🆕 What's new in 3.7.0

Release: [v3.7.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.7.0).

- 🎲 New bundled skill `nj-antialgorithm` ([mankidev/antialgorithm](https://github.com/mankidev/antialgorithm), MIT). When a creative choice is left to the agent (a name, an idea, a slogan, a poster, a visual style, a layout), it first names the obvious pick, then moves away from it with a reason taken from the project. `seed.py` gives an outside starting point for a thin brief, and `moves.py` keeps the escapes from turning into new habits. Credits: `nj-kit/bundled/nj-antialgorithm/NOTICE.md`.
- 🧭 `nj-method` routes open creative choices, and "too generic / typical AI" complaints, to it.

## 🆕 What's new in 3.6.8

Release: [v3.6.8 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.8).

- 🟠 `nj-agent-halo`: the Lens Warden look is the default, with 11 crew colours (copper for the automator).
- 🎞️ `nj-ui-motion-laws`: eight companion rules (E1 to E8) for motion that explains.
- 🎨 `nj-premium-design`: the radius arithmetic for nested corners.

## 🆕 What's new in 3.6.7

Release: [v3.6.7 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.7).

- 🧭 `nj-qa-pipeline`: the oracle-integrity rules are named inside the QA knowledge base (now a queryable graph), not by an old folder path.

## 🆕 What's new in 3.6.6

Release: [v3.6.6 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.6).

- 🧹 `nj-qa-engineer`: `make_public_db.py` no longer names a machine path in its docstring. The source db is still passed as an argument.

## 🆕 What's new in 3.6.5

Release: [v3.6.5 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.5).

- 🛡️ **`nj-anti-sabotage` hook holes closed:** `git -c …` / `git -C "…"` before commit or push are gated; a commit or push in a repository the hook cannot resolve is refused, not let through; a push with no upstream checks every commit on no remote; `sabotage-ok:` in a command clears only the command rules, on any line; deletes inside `python -c` / `node -e` are caught; `echo` / `printf` text is data; every block says what to do instead; recommended timeout 600 s. `--compare` reads the real files.

## 🆕 What's new in 3.6.4

Release: [v3.6.4 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.4).

- 🛡️ **`nj-anti-sabotage` stops it while you work:** `--hook` is a PreToolUse hook on Bash/PowerShell (subagents included) that blocks permanent deletes, history rewrites, `--no-verify` and piped gates chained into a ship step, and runs the diff gate on every `git commit` and, per commit, on every `git push`. A block clears only with a stated reason (`sabotage-ok:` in the command, `sabotage-accept: RULE:glob=reason` in the commit message, read back from history). Also `--cached`, `--compare OLD NEW` for folders outside git, and three report checks: every finding gets a verdict, shas are re-read, a chain of outputs is checked link by link.

## 🆕 What's new in 3.6.3

Release: [v3.6.3 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.3).

- 🛡️ **`nj-anti-sabotage` sees what a range diff hides:** `--per-commit` checks each commit of a range on its own (a value added then rewritten inside the range nets out of a range diff), merges by their hand-resolution lines only. Test data counts as an expectation: a table row or fixture whose numbers alone changed is EXPECTED-REWRITTEN. New rule TUNED-WITH-TEST: a product constant changed only in its numbers in the same diff as that unit's tests.

## 🆕 What's new in 3.6.2

Release: [v3.6.2 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.2).

- 🛡️ **`nj-anti-sabotage` fixes:** an expected value with several literals rewritten is caught again; moved tests match one to one; `--transcript` skips data (heredocs, `python -c`, commit messages) and never prints a push URL.

## 🆕 What's new in 3.6.1

Release: [v3.6.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.1).

- 🛡️ **`nj-anti-sabotage` reads Rust tests and agent transcripts:** inline `#[cfg(test)]` tests, `#[ignore]` and `assert_eq!` are now checked; an assertion that gains an `||` way out is flagged; moved tests and changed failure messages no longer are. `--transcript` scans a session and its subagents for permanent deletes, history rewrites, `--no-verify` and piped gates chained into a release.

## 🆕 What's new in 3.6.0

Release: [v3.6.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.6.0).

- 🧪 **New skill `nj-qa-engineer`:** a senior, ISTQB-grounded QA engineer with its knowledge base inside: 21 ISTQB certifications, 11 tools, rules of work, pitfalls, a mentor path and practice banks, in English and Arabic. Every exam fact is a verified `kb.py` entry, cited `[KB#id]`, or the answer says "not confirmed".
- 🧑‍💼 **New skill `nj-roles`:** a five-seat planning panel (Business Analyst, Senior QA Engineer, Product Owner / PM, Solution Architect, UX / Arabic content reviewer) that writes a `roles-panel.md` checkpoint before work starts.
- 🔑 `nj-wrapup`: Jira Personal Access Token (Bearer) support.

## 🆕 What's new in 3.5.3

Release: [v3.5.3 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.5.3).

- 🧭 **Subagent model per agent:** Opus orchestrates and picks Haiku for mechanical, bounded work or Sonnet for anything that needs judgement, passing `model` on every call. Default stays Sonnet; a failed Haiku gate moves once to Sonnet.

## 🆕 What's new in 3.5.2

Release: [v3.5.2 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.5.2).

- 🛡️ **`nj-anti-sabotage` flags fewer false alarms:** an empty catch is no longer a finding when it is a narrow exception type, carries a reason comment (`best-effort: <why>`), or guards a cleanup call (close, unlink, kill). A swallowed `waitFor`, assert or network call is still flagged, comment or not. `--show-exempt` lists what was let through; `--selftest` now runs 55 cases.

## 🆕 What's new in 3.5.1

Release: [v3.5.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.5.1).

- 🔐 **MCP trust rule:** skills a server ships over MCP are someone else's instructions, and the server can change them at any time. Connect only servers you trust, read a server's skills before first use, and scan a third-party server's skills with `skillspector scan --no-llm`.
- 🖼️ **`nj-taste-frontend` demo pages show every image again:** the Unsplash photographs left out in 3.4.0 are replaced by bundled Wikimedia Commons photographs, credited on each page.

## 🆕 What's new in 3.5.0

Release: [v3.5.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.5.0).

- 🛡️ **New skill `nj-anti-sabotage`:** stops a coding agent from making a project look finished without it being finished: weakened or skipped tests, a rewritten expected value, a swallowed error, a deleted file, a bypassed gate, destructive git, rules lost after compaction. Fifteen checks tied to the moment they apply, and `scripts/sabotage_check.py`, a diff gate (11 rules, PASS or FAIL with file and line, stdlib only, no model call, 22-case self-test). A finding passes only with a written reason.

## 🆕 What's new in 3.4.0

Release: [v3.4.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.4.0).

- 🧹 **`nj-qa` and `nj-rank` are gone from this repo.** They are employee-only tools that 2.3.0 published by mistake. `publish-check.py` now fails if either comes back.
- 🎨 **`nj-taste-frontend` is tasteskill 2.5.1:** a browser checker and a finish gate (a Stop hook in the skill itself), plus its references and assets. Credits and what was left out: `nj-kit/bundled/nj-taste-frontend/NOTICE.md`.

## 🆕 What's new in 3.3.0

Release: [v3.3.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.3.0).

- 🧹 **"No AI-slop fallback"** in the design skills and `nj-site-audit`: content in raw HTML on every route, `nj-de-slop` + a line read before publish, never generic filler.
- 🧭 **`nj-method`:** ask Claude Code's built-in advisor before declaring done on non-trivial work.
- 🛡️ **Import gate:** `skillspector scan --no-llm` before any third-party skill lands.

## 🆕 What's new in 3.1.6

Release: [v3.1.6 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.6).

- 🔁 **`nj-qa`: re-running an existing automation script.** Missing test data is filed through the portal's own service with recent dates; values that differ per environment go in `formByEnv`; resuming a named request never files a new one; the push refuses to erase a change it never saw, whoever made it; the run closes with a comment on the story and a hand-back.

## 🆕 What's new in 3.1.4

Release: [v3.1.4 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.4).

- 🔎 **Live Flowable check:** `nj-jira-to-automation` and `nj-qa-pipeline` now say how to inspect a service's Flowable live on staging and QA through the back-office page «متابعة الطلبات» (process diagram per in-progress request, current task and assignee per row). Read only; it complements the workflow export and differences are recorded.

## 🆕 What's new in 3.1.3

Release: [v3.1.3 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.3).

- 🎀 **New halo:** `nj-agent-halo` carries NJ-QA 3.0's look: a dusk ribbon with a light outline and dark keyline, the crew member's face, one colour per crew member (10), and no silver. Only windows opened by NJ-QA carry it; no other window gets one.

## 🆕 What's new in 3.1.2

Release: [v3.1.2 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.2).

- 🟢 **Halo on NJ-QA windows only:** `nj-agent-halo` now draws its border only on browser windows the NJ-QA tool opens; every other window, agent or not, stays plain, and the keeper stops after 2 minutes when no NJ-QA window appears.

## 🆕 What's new in 3.1.1

Release: [v3.1.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.1).

- 🗂️ **The kit knows its categories:** `nj-kit/manifest.json` carries a `categories` block and a `category` on every skill entry, and `nj-kit/SKILL.md` states the naming rule: every new skill gets an `nj-<what it does>` name and a purpose category in the same change.

## 🆕 What's new in 3.1.0

Release: [v3.2.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.2.0). 31 plugin skills, 50 with the kit installer.

- 🎛️ **New skill `nj-ui-motion-laws`:** the 20 laws of UI motion and UX (Disney's principles applied to interfaces, plus Fitts, Hick, Miller, Doherty, Postel, Jakob and frequency of use), each with a rule, a before and after, and a check with a number. `scripts/motion_lint.py` is the gate: it fails durations over 300 ms, `linear` easing, `transition: all`, and motion with no `prefers-reduced-motion` rule (11-case self-test). Built from Charles Liu's reel "20 Principles of UX & Animation" and the works it credits; see `NOTICE.md`.

## 🆕 What's new in 3.0.0

Release: [v3.0.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.0.0). 29 plugin skills, 48 with the kit installer.

- 🏷️ **Every skill this repo ships is now named `nj-<what it does>`** and sits in a purpose group (the README table and the website are grouped). Renamed: `devil` → `nj-devil`, `session-handoff` → `nj-handoff`, `agent-halo` → `nj-agent-halo`, `pdf-typography` → `nj-pdf-typography`, `arabic-english-proofreading` → `nj-proofread`, `workflow-diagram` → `nj-workflow-diagram`, `impact-copy` → `nj-impact-copy`, `voice-clean` → `nj-voice-clean`, `bg-music` → `nj-music`, `website-fine-print` → `nj-site-audit`; in the kit: `srs-verifier` → `nj-doc-verifier`, `safe-delete` → `nj-safe-delete`, `general-video` → `nj-video`, `graphify` → `nj-codebase-graph`, and the design skills to `nj-taste-frontend`, `nj-premium-design`, `nj-minimalist-ui`, `nj-redesign`, `nj-brandkit`, `nj-hyperframes-studio`. **Breaking:** say the new names. Third-party skills the installer fetches keep their upstream names.
- 🎬 **New skill `nj-animation-direction`:** directs animation before anyone animates it: a beat sheet whose pressure adds up, blocking in numbers, character-acting briefs (objective, action, obstacle, the thought before, the end state), a gated animatic built from stills and scratch sound, review checklists, and hand-off rules for GSAP/HyperFrames, Rive state machines, Theatre.js and Remotion. Built on a 312-entry knowledge base researched in four parallel lanes; `shotlist.py` gate with a 21-assertion self-test.
- 🧶 **Kit gains `nj-untangle-codebase`** (from caldoai/skills, MIT): one-pass restructuring of a tangled codebase.
- 🧹 Cleanup: unused imports, empty f-strings, unused variables and one dead statement removed across the Python.

## What was new in 2.4.4

Release: [v2.4.4 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.4.4). 28 plugin skills.

- **New skill `nj-listen`:** gives Claude ears. A meeting recording (audio or video, multitrack, minutes to hours) becomes a timed, speaker-labelled transcript, locally, free and open source, with no cloud call. Built for Arabic dialects with English words mid-sentence: Whisper large-v3-turbo on the Intel iGPU through OpenVINO, sherpa-onnx speakers, names from each attendee's self-introduction. Measured on a laptop with no graphics card: 49.8 minutes of audio in 18.8 minutes.

## What was new in 2.4.3

Release: [v2.4.3 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.4.3). 27 plugin skills, 45 with the kit installer.

- 🧹 Dead-code sweep: Knip on the JS/TS, vulture on the Python; a stray PDF named `--help` removed from `nj-pdf-typography`; details in the changelog.

## 🆕 What's new in 2.4.2

Release: [v2.4.2 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.4.2). 27 plugin skills, 45 with the kit installer.

- 🧭 `nj-method` and `nj-kit` describe the plain working mode: the session does the work; subagents only for real parallel work.
- 🧹 Knip scan of all JS/TS: no unused files or dependencies; details in the changelog.

## 🆕 What's new in 2.4.1

Release: [v2.4.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.4.1). 27 plugin skills, 45 with the kit installer.

- 🧭 `nj-method` routes commercials, promos, launch and brand films to `nj-multimedia`.

## 🆕 What's new in 2.4.0

Release: [v2.4.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.4.0). 27 plugin skills, 45 with the kit installer.

- 🎬 New kit skill `nj-multimedia`: commercials made the way an agency makes them. A creative crew and a marketing crew work in parallel, a director merges them into one storyboard, a devil pass attacks it, the owner approves once on the proposal plus keyframe boards, then sound and motion crews build in parallel and machine gates check the result before one render per deliverable. Motion graphics only, story before features, every claim sourced. Scripts: `mm.py` (stage gates, a pre-voice fit check, a render probe with loudness and language-pair parity, contact sheets) and `frame_probe.mjs` (1 px axis alignment, the fonts Chrome really rendered, Arabic on-screen text rules); both self-tested.

## 🆕 What's new in 2.3.3

Release: [v2.3.3 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.3.3). Still 27 plugin skills, 44 with the kit installer.

- 🗣️ `nj-writer` voice gate: a product name listed under `latin_brands` in `voice-styles.json` stays Latin in the Arabic TTS text and is said exactly as in English; the gate no longer asks to spell it out. Unlisted Latin words still fail.

## What's new in 2.3.2

Release: [v2.3.2 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.3.2). Still 27 plugin skills, 44 with the kit installer.

- 🏷️ `nj-jira` bug template: the evidence rules now name the Arabic file-name rule from 2.3.1 and point to `nj-qa/scripts/evidence_name.py`.
- 🧪 `nj-qa` self-check: `test_nj_qa.py` now covers the evidence-name rules, including the refusals in `report-check` and `preview-check`.

## 🆕 What's new in 2.3.1

Release: [v2.3.1 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.3.1). Still 27 plugin skills, 44 with the kit installer.

- 🏷️ **Evidence names are Arabic** in `nj-qa` and `nj-jira`: `<المشكلة>-<الخدمة>-<التاريخ>-<الوقت>`, time as `HH.MM`. `nj-qa/scripts/evidence_name.py` makes the name, and `report-check` and `preview-check` refuse any other picture or video name. Existing runs keep their names (`NJQA_LEGACY_EVIDENCE=1`).
- 🧪 `nj-qa`: a blocked or untestable note can carry a `block_cause` (`data`, `system` or `tool`), and the checks refuse any other value.
- 🌐 **The website's skill list is generated** from the plugin's `SKILL.md` files, and CI fails when the committed site is stale.

## 🆕 What's new in 2.3.0

Release: [v2.3.0 on GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.3.0).

| Skill | What it adds |
|---|---|
| 📊 [nj-chart](nj-plugin/skills/nj-chart) | Charts, dashboards and KPI rows that read at a glance, in Arabic or English, light or dark. Built on [Flint](https://github.com/microsoft/flint-chart) by Microsoft (MIT) |
| 🟠 [nj-agent-halo](nj-plugin/skills/nj-agent-halo) | Every browser window an agent opens gets a coloured border and the agent's name, so you can tell windows apart. Screenshots and page text never see it |

Also: `scripts/publish-check.py`, the gate every release now passes before it is pushed (no credentials, no private project data, no machine paths, no font files). Full list: [CHANGELOG.md](CHANGELOG.md).

---

<a id="whats-inside"></a>

## 📦 40 Claude Code skills · tap a row to open

All 40 come with the plugin. The kit installer adds 24 more (64 in all). Every one ends in a PASS or FAIL gate.

<details open>
<summary>🧩 <b>In the plugin</b> · 40 skills · generated from each <code>SKILL.md</code></summary>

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
<summary>🧰 <b>Bundled with the kit</b> · 24 more · research, design, decks, code</summary>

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

<a id="compare"></a>

## 🆚 NJ-Kit and other Claude Code skill collections

You can combine them. NJ-Kit skills are plain `SKILL.md` folders, so they work next to skills from any of these.

| Project | What it is | Reach for it when |
|---|---|---|
| ✅ **NJ-Kit** | A working method and 64 skills. Every skill ends in a PASS or FAIL script. Arabic and English | You want the agent to prove a task is done |
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's public repository for Agent Skills | You want the skills Anthropic publishes itself |
| [obra/superpowers](https://github.com/obra/superpowers) | An agentic skills framework and software development methodology | You want a software development methodology built from skills |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | A hand-picked list of Claude Code resources: skills, agents, plugins, tools | You want to browse what exists |

Descriptions from each project's own GitHub page, 24 Oct 2026.

---

<a id="nj-font"></a>

## 🔤 NJ-Font

Four free font families for Arabic and Latin, built from open fonts: Sans, Serif Text, Serif Display and Mono. NJ-Font has [its own site](https://nj-burrito.github.io/NJ-Font/) and [its own repository](https://github.com/NJ-Burrito/NJ-Font).

- 🪟 **Windows:** [download the zip](https://github.com/NJ-Burrito/NJ-Font/releases/latest), open `ttf`, select the files, right-click, **Install**.
- 🍎 **macOS:** open the files in `ttf` with Font Book.
- 🌐 **Web:** use the variable WOFF2 files from the zip.
- ⚖️ **Licence:** SIL Open Font License 1.1.

---

<a id="safe"></a>

## 🔒 Is it safe?

| | |
|---|---|
| 🔑 **No secrets** | Keys and URLs come from your environment or `~/.claude/secrets/` |
| 🗑️ **Safe deletes** | To the recycle bin, never `rm -rf` |
| 🧪 **Real gates** | A skill can't say PASS unless the check ran |
| 🛡️ **Guard hook** | Sub-agents can't read secret paths |

---

<a id="faq"></a>

## ❓ Questions about NJ-Kit and Claude Code skills · tap to open

<details><summary>🧠 What is NJ-Kit?</summary>

A free, open-source Claude Code plugin: one working method and 64 skills. Every skill ends in a script gate that prints PASS or FAIL. MIT licence, by Nader Alzghoul.
</details>

<details><summary>📂 What are Claude Code skills?</summary>

A skill is a folder with a `SKILL.md` file of instructions, plus any scripts it needs. Claude Code reads each skill's description and loads the skill when a task matches it.
</details>

<details><summary>✅ What is a gate?</summary>

A script at the end of a skill that checks the result and prints PASS or FAIL. On FAIL, the skill makes one fix and runs the gate again.
</details>

<details><summary>🆚 How is it different from Anthropic's skills repository?</summary>

Anthropic's repository is its public collection of Agent Skills. NJ-Kit is an independent kit built around one working method, and every one of its skills ends in a PASS or FAIL script. You can install both. [Compare ↑](#compare)
</details>

<details><summary>🤖 Does it work with agents other than Claude Code?</summary>

Any agent that reads `SKILL.md` files can use the skill folders directly, with no installer. The plugin route is for Claude Code.
</details>

<details><summary>🏢 Is NJ-Kit made by Anthropic?</summary>

No. An independent project by Nader Alzghoul, not affiliated with or endorsed by Anthropic.
</details>

<details><summary>💸 Is it free?</summary>

Yes. MIT licence.
</details>

<details><summary>📂 Do I need all of it?</summary>

No. Copy one skill folder into `~/.claude/skills/` and it works on its own.
</details>

<details><summary>🌍 Arabic?</summary>

Yes. Arabic and English are both first-class, RTL included.
</details>

<details><summary>🗺️ Will paths work on my machine?</summary>

Yes. Nothing is tied to one machine.

- ⚙️ Set the variables a skill names: `NJ_PLUGIN_ROOT`, `JIRA_BASE_URL`, `PORTAL_URL`…
- 🏠 Or keep the defaults under your home folder.
</details>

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

<a id="gates"></a>

## ✅ The PASS/FAIL convention

Every skill ends in a gate: a script that checks the result instead of trusting it.

- 🖨️ The last line it prints is **`PASS`** or **`FAIL`**, and the exit code matches (0 or 1).
- 📍 A FAIL names what failed: the file, the line, the rule. It never prints a secret it found.
- 🔁 On FAIL: one fix, then run the gate again. No "should work".
- 🧪 Most scripts carry a `--selftest` that proves each FAIL path still fires.

This repo follows it too: `python scripts/publish-check.py` before every push, `python scripts/skill-table.py --check` for this README. CI runs both.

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
2. ✅ End it in a gate that prints PASS or FAIL.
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
| 🧹 [**NJ-Flush**](https://nj-burrito.github.io/NJ-Flush/) | A free Windows RAM cleaner. |
| 🗂️ [**NJ-Sort**](https://nj-burrito.github.io/NJ-Sort/) | Keeps Windows desktop icons where you put them, even after File Explorer restarts. |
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

**NJ-Kit** منهج عمل مجاني و55 مهارة لـ Claude Code. تنتهي كل مهارة بسكربت يفحص النتيجة ويطبع PASS أو FAIL، فتعني «تم» أن فحصًا جرى فعلًا.

- 🚀 **ابدأ:** الصق السطرين في Claude Code، فتحصل على 32 مهارة في نحو دقيقة. [السطران ↑](#plugin)
- 🧰 **الحزمة كاملة:** يضيف مثبّت الحزمة الـ19 الباقية. [المثبّت ↑](#kit)
- 📂 **أي وكيل:** يقرأ ملفات `SKILL.md`؟ انسخ مجلد مهارة واحدة، بلا مثبّت.
- 🌍 **العربية والإنجليزية** بالمستوى نفسه، مع دعم الكتابة من اليمين إلى اليسار ومدقق لغوي للنص العربي.
- 🎙️ **NJ-Narration** (ضمن الإضافة، `nj-narration`): مهارة تختار صوت الراوي المناسب للشخصية، وتهندسه مرة واحدة من المصدر، وتعالج الضجيج قبل الجملة وبعدها دون قصّ الكلمات. لا تأتي بأي أصوات ولا بعينات صوتية. [مثال بالنص ↑](#narration)
- 🆕 **جديد في 3.1.6** ([الإصدار v3.1.6 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.6)): صار `nj-qa` يشرح إعادة تشغيل سكربت أتمتة موجود: بيانات الاختبار الناقصة تُنشأ عبر خدمة البوابة نفسها بتواريخ حديثة، والقيم التي تختلف بين البيئات في `formByEnv`، وإكمال طلب مسمّى لا يقدّم طلباً جديداً، والرفع يرفض محو تعديل لم تره النسخة أيّاً كان صاحبه، ثم تعليق على القصة وإعادتها.
- 🆕 **جديد في 3.1.4** ([الإصدار v3.1.4 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.4)): صارت مهارتا `nj-jira-to-automation` و`nj-qa-pipeline` تشرحان فحص مسار العمل (Flowable) مباشرةً على بيئتي staging وQA عبر صفحة «متابعة الطلبات» في الواجهة الخلفية، للقراءة فقط، مكمِّلًا لتصدير المسار.
- 🆕 **جديد في 3.1.3** ([الإصدار v3.1.3 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.3)): صار إطار `nj-agent-halo` شريطًا غسقيًا بحدّ فاتح وخط داكن مع وجه عضو الفريق ولونه (10 ألوان) بلا لون فضي، ولا تحمله إلا نوافذ NJ-QA.
- 🆕 **جديد في 3.1.2** ([الإصدار v3.1.2 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.2)): صار `nj-agent-halo` يرسم الإطار الملوّن على نوافذ أداة NJ-QA فقط، وتبقى كل نافذة أخرى بلا إطار، ويتوقف المراقب بعد دقيقتين إن لم تظهر نافذة من NJ-QA.
- 🆕 **جديد في 3.1.1** ([الإصدار v3.1.1 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.1)): يحمل ملف `nj-kit/manifest.json` فئات المهارات حسب الغرض، ويذكر `nj-kit/SKILL.md` قاعدة التسمية: كل مهارة جديدة تأخذ اسم `nj-<ما تفعله>` وفئة في التغيير نفسه.
- 🆕 **جديد في 3.1.0** ([الإصدار v3.1.0 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.1.0)): مهارة جديدة `nj-ui-motion-laws` تجمع عشرين قانونًا لحركة الواجهة وتجربة المستخدم، لكل قانون قاعدة ومثال قبل وبعد وفحص برقم، ويفحص `motion_lint.py` ملفات CSS فيُفشل المدة الأطول من 300 ملي ثانية والحركة الخطية و`transition: all` وغياب قاعدة تقليل الحركة.
- 🆕 **جديد في 3.0.0** ([الإصدار v3.0.0 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v3.0.0)): كل مهارة يحملها هذا المستودع صار اسمها `nj-<ما تفعله>` وتقع في مجموعة حسب الغرض، والجدول والموقع مجمّعان كذلك. **تغيير غير متوافق:** استعمل الأسماء الجديدة، مثل `devil` ← `nj-devil` و`session-handoff` ← `nj-handoff` و`pdf-typography` ← `nj-pdf-typography`. مهارة جديدة `nj-animation-direction` تُخرج الرسوم المتحركة قبل تحريكها: إيقاع المشاهد، والحركة على المسرح بالأرقام، وتمثيل الشخصيات، وأنيماتيك مضبوط ببوابة، ثم التسليم إلى GSAP أو Rive أو Theatre.js، على قاعدة معرفة من 312 مدخلًا. وتضيف الحزمة `nj-untangle-codebase` لإعادة هيكلة شيفرة متشابكة في تمريرة واحدة. تحتفظ مهارات الأطراف الخارجية التي يجلبها المثبّت بأسمائها الأصلية.
- 🆕 **جديد في 2.4.0** ([الإصدار v2.4.0 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.4.0)): مهارة جديدة في الحزمة `nj-multimedia` لصناعة الإعلانات كما تصنعها وكالة: فريق إبداعي وفريق تسويق بالتوازي، ومخرج يجمع عملهما في لوحة قصة واحدة، وموافقة واحدة من المالك على المقترح ولوحات اللقطات، ثم فريقا الصوت والحركة، وبوابات آلية قبل التصيير.
- 🆕 **جديد في 2.3.3** ([الإصدار v2.3.3 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.3.3)): بوابة الصوت في `nj-writer` تسمح لاسم منتج مسجّل في `latin_brands` أن يبقى بالأحرف اللاتينية في نص التعليق العربي فيُنطق كما هو بالإنجليزية. وفي 2.3.2 ([الإصدار v2.3.2 على GitHub](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.3.2)): قالب البلاغ في `nj-jira` يذكر الآن قاعدة أسماء ملفات الأدلة بالعربية، واختبار `nj-qa` الذاتي يغطي قواعد هذه الأسماء. وفي 2.3.1 ([الإصدار v2.3.1](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.3.1)): أسماء ملفات الأدلة بالعربية في `nj-qa` و`nj-jira`، وقائمة المهارات في الموقع تُولَّد من ملفات `SKILL.md`. وفي 2.3.0 ([الإصدار v2.3.0](https://github.com/NJ-Burrito/NJ-Kit/releases/tag/v2.3.0)): ‏`nj-chart` للرسوم البيانية ولوحات المؤشرات (على محرك Flint من Microsoft برخصة MIT)، و‏`nj-qa` لاختبار ملاحظات Jira بفريق من الوكلاء، و‏`agent-halo` لإطار ملوّن يميّز نافذة كل وكيل.
- 🔐 **لا بيانات خاصة:** يمرّ كل إصدار على `scripts/publish-check.py` قبل النشر، فلا كلمات مرور ولا بيانات مشاريع ولا مسارات أجهزة، ولا ملفات خطوط غير <bdi dir="ltr">NJ-Font</bdi>.
- 💸 **مجانية** ومفتوحة المصدر برخصة MIT، وغير تابعة لشركة Anthropic ولا معتمدة منها.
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
