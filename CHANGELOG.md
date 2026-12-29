# Changelog

## 3.30.0 — 2026-12-29

- `nj-drafter`: new `mm_watch.ps1`. A message sent through a Mattermost webhook has no way to hear its answer. This script waits in the background and ends, which wakes Claude, when any chat, channel or followed thread shows something new. It reads the unread marks of the open desktop app through Windows accessibility: no access token, no model call, no click, and no message text is printed or kept. In the chat that is open, which gets no unread mark, it compares who wrote last. Windows only, with the app open and in English. It cannot see more plain messages in a channel that is already unread. `references/mattermost.md` says how to use it and what to do on a wake.

## 3.29.0 — 2026-12-27

What making the new film and website taught, put into the skills. Three of the lessons are now checks.

- `nj-toolbox`: new `font_cover.py` says whether a font file holds every character a page uses, and cuts a small web copy that does. A letter the copy lacks is drawn by another font with no error; that is what made our own Arabic look half thick, half thin.
- `nj-site-audit`: new `readme_check.py` finds dead jump links, missing files and release notes that bury the page. It fails our README of yesterday and passes today's, and runs in this repository's CI.
- `nj-anti-sabotage`: a reason written in a commit message file (`git commit -F file`) now counts like one given with `-m`. Before, the commit was blocked although the reason was there.
- `nj-multimedia`: new `references/web-hero.md`, the film as the top of a website and a README (files and sizes, page text on the film's clock, phones, checks), and `range_server.cjs`, a local server in which a film can be jumped to a scene.
- `nj-animation-direction`: two rules, how to cut a loop so nobody sees it restart, and words as their own layer.
- `nj-employee`: long renders on a graphics card that somebody else is using.
- `nj-method`: agree in one line what the product is before having ideas about it.

## 3.28.0 — 2026-12-27

- **New look: the box.** A small lime toolbox opens and a whole shelf of tools comes out of it, one scene for each of eleven kinds of work. The website, the README, the logo, the icons, the share cards and the 404 page are redrawn around it, in English and Arabic. The film on the website has sound, and a button for each kind of work that jumps to its scene.
- **README and website say what the kit does, in plain words**, instead of how its checks work. The README went from 881 lines to about 430: the older release notes are here, in the changelog. The Arabic part had old numbers; it is rewritten.
- **NJ-Font update reminder.** When NJ-Font is installed on your computer and a newer one is out, the version line says so, and Claude offers the update once per session, after your task. It reads the version from the font file itself, and asks GitHub about NJ-Font only when NJ-Font is installed.
- The website no longer loads GSAP or the serif font.

## 3.27.0 — 2026-12-27

- **Fixed: the plugin did not load.** A fresh `/plugin install` of 3.26.0 on Claude Code 2.1.355 ended in "conflicting manifests": the marketplace entry said `strict: false` and listed skills while the plugin has its own `plugin.json`. The entry no longer does that, and a test guards it. If you installed it before: `/plugin marketplace update nj-kit`, `/plugin update nj-kit@nj-kit`, `/reload-plugins`.
- **One version number.** The plugin had its own (2.17.0 inside 3.26.0). From now on the kit, the marketplace entry and `plugin.json` carry the same number, and a test keeps them equal. Claude Code decides by the one in `plugin.json` whether there is an update.
- **Version line on every plugin skill.** One line shows your NJ-Kit version, and the newer one when it is out, whether Claude calls the skill or you type `/nj-kit:<skill>`. It never waits for the network: it reads one small file, and a separate process asks GitHub at most every 6 hours. Measured on Windows: about 0.03 s on top of starting the hook's shell, the same offline. When you are up to date it adds nothing to Claude's context; when an update is out, Claude gets one note per session, mentions it after your task, and updates only after a yes. `NJ_KIT_NOTICE=off` turns it off. Needs Python 3; without it no line appears. Skills copied by the kit installer (plain names, no `nj-kit:`) do not show it.
- `nj-toolbox`: when one of our tools is up to the job it is the first recommendation, with a reason tied to the user's task and who made it. After a yes, Claude installs it from the official release and runs the first useful action (`references/install.md`). It still says when another tool is better, and offers once.
- Removed `nj-plugin/.mcp.json` (the OpenSEO server): no skill in the public plugin uses it, and it would have started asking every user to sign in now that the plugin loads.
- The privacy statement and the listing texts, which said "no update check" and "no hooks", are corrected.

## 3.26.0 — 2026-12-27

- `nj-multimedia`: a default look for films about a tool, the one-object film (`references/house-look.md`). One product object carries the film from the first frame to the logo; few words, a drop on the bar line, one beat-locked montage, features shown as visible changes. The rules come from a frame and sound study of a spec ad by Wylvo Motion; no picture or sound of the ad is included, and its lines are quoted only in the study table.
- **Changed behaviour:** `mm.py fit` also fails a script that is too talkative over the whole film: more than 90 words a minute in English, 70 in Arabic. Set `film_wpm_max` in `script.json` for a talkier look.
- Captions are not burned in by default in this look; the `.srt` still ships. `captions: burned` in the brief brings them back.
- **Not tested on a full film yet:** the script gate and its self-test pass; no film has been made with the new look.

## 3.25.1 — 2026-12-26

- `nj-safe-delete`: deleting a junction or a symlink removes only the link. It used to send the folder the link points to to the Recycle Bin. Broken links are removed too, and `test_trash.py` proves both.
- Banner, hero, posters and the Arabic share card are redrawn in NJ-Font.

## 3.25.0 — 2026-12-26

- New skill `nj-toolbox`: the record of every public NJ-Burrito tool, when to offer it and what it does not do, with NJ-Font as the default typeface for new work that has none. Offers are one line, name the maker, come once, and never install without a yes. `toolbox_check.py` compares the record with GitHub.
- `nj-method` sends "which tool, app or font" to it.
- Plugin 2.17.0: 40 plugin skills, 64 in all.

## 3.24.1 — 2026-12-26

- The skills' reference notes and this changelog no longer name the former house font. Text only.
- Plugin 2.16.1.

## 3.24.0 — 2026-12-26

- NJ-Font (SIL OFL) is the house face, in place of the former house font: the website, the skills' templates and checks, and `install.py`. The kit now ships the cuts it uses in `nj-kit/fonts/nj-font/`. Open Camera is called NJ-Camera.
- Plugin 2.16.0. No new skills: 39 plugin skills, 63 in all.

## 3.23.1 — 2026-12-23

- `nj-takeover` is stated as required before any control of the owner's real mouse, keyboard, windows or screen, in its description and in the `nj-method` routing table. Its SKILL.md says when it applies and when it does not (commands, Playwright browsers, accessibility reads, opening a file or link). Text only: the scripts are those of 3.23.0, and its «not fully tested» note still stands.
- Plugin 2.15.1.

## 3.23.0 — 2026-12-23

- **Not fully tested:** this build compiles and passes the static checks. An earlier build passed all 21 self-test checks; the last changes (lighter card, one-step show and hide, smooth movement, click guard, instant cursor return) have not been through a full run. Run `nj-takeover/scripts/selftest.ps1` on your computer first.
- `nj-takeover`: a drawing for every Windows cursor state, normal size, with a small sign for mouse, keyboard or screen; a frame round the screen whose line is the clock; new click marks and card. The amber ring and the tag are gone. The card waits 10 seconds.
- Taking back needs a clear push (350 px in 0.4 s, or 900 px in 3 s); a click or a key still stops at once. While the owner's hand moves the mouse the agent waits, then checks its target again.
- Lighter: compiled once per version, nothing follows the mouse in its own window, the card draws ten times a second, the mouse hook goes as soon as the owner has the mouse. If the helper is killed, a watcher puts the old cursors back.
- The self-test asks with the real card before its first move.
- **Changed behaviour:** `hand.ps1` refuses every click until the job names its window with `[Hand]::Only($h)` or `Front($h)`; `human.py` clicks only on Chrome (exit 14 otherwise).
- Plugin 2.15.0: 39 plugin skills, 63 in all.

## 3.22.0 — 2026-12-22

- New skill `nj-takeover` (Windows): a card with a countdown, Approve and Decline before an agent uses the real mouse and keyboard; an amber ring that is also the clock of the takeover, with separate effects for left, double and right click; hardware input, or the owner's RustDesk, ends the permission in the same hook call and lets go of held keys and buttons. No answer means no; `settings.json` can turn that round. English and Arabic cards. `selftest.ps1`: 16 checks on the real desktop.
- `nj-employee`: `hand.ps1` refuses every input without that permission, new `Double` and `Right`, own screenshots stay clean. `nj-my-browser` and `nj-metabypass` ask the same way; the old wait for an idle owner is gone.
- Plugin 2.14.0: 39 plugin skills, 63 in all.

## 3.21.0 — 2026-12-22

- New bundled skill `nj-design-recipes`: 190 design recipes by Meng To (MengTo/Skills@e822e1e, MIT) behind one short router skill with four indexes: 9 UI, 115 web design, 51 Three.js and 15 SVG illustration styles. The agent searches the index and reads only the one or two recipes it needs. Written without model names, so it works with Claude 5.6, 5.5 and older.
- Left out: demos, pictures, fonts, files over 60 KB, and two recipes that only work with a paid image model. `scripts/recipes.py check` tests every link and index entry; `import` refreshes the copy.
- `nj-method` routes to it. Plugin 2.13.0: 38 plugin skills, 62 in all.

## 3.20.0 — 2026-12-22

- Model versions: `nj-kit/versions/` holds an overlay each for 5.6, 5.5 and older, with `switch.py use|status|check` (crew agent files `crew-*.md`, or `NJ_CREW_AGENTS`).
- Skills restructured: rules and steps stay in SKILL.md, detail moved to reference files with a note on when to read each. All public SKILL.md files: about 216,000 to 130,000 tokens; descriptions 27,840 to 13,600 characters.
- New `nj-kit/scripts/skill_budget.py` checks the size limits; `install.py` carries `versions/`.
- Plugin 2.12.0: 38 plugin skills, 61 in all (no new skill).

## 3.19.0 — 2026-12-21

- New skill `nj-linkedin-reach`: rules for getting real comments and reach from strangers on LinkedIn, each tagged MEASURED, LINKEDIN OFFICIAL, CLAIMED or UNTESTED so a vendor claim is never read as a law. Cause-effect relations and where sources disagree, Arabic findings, eight small-account tests with a 48-hour check, and `reach_check.py`, a deterministic pre-publish checker whose verdict comes from one red flag only (comment, tag, save, repost or like bait). Built from a test on 259 own posts, 37 sources, public skill repos, AI content tools and a six-round review.
- `nj-method` routes to it. Plugin 2.11.0, 38 plugin skills, 61 in all.

## 3.18.0 — 2026-12-20

- New skill `nj-one-terminal`: many commands in one shell process and one tool call, a short result per command, full logs kept for a day. The whole batch is shown to your PreToolUse guard hooks first (settings and plugins) and compared with your deny and ask rules; one refusal, or a guard that breaks, and nothing runs.
- New skill `nj-my-browser`: reads and uses the owner's own open Chrome or Edge through Windows accessibility. Anything but links and moving around waits for the owner's approval, following or connecting is always refused, and Instagram, Facebook and Threads are read-only; a security check on the page stops it; it takes the keyboard only when the owner is idle.
- New skill `nj-game-anything`: a subject, process or rule set becomes a learning game, with the Game-Anything toolkit (HKUDS, MIT) pinned and kept in its own folder.
- `nj-qa-pipeline`: "wrong on purpose", a test method: predict the correction, enter one believable mistake, judge what the system says.
- `nj-method` routes to the new skills. Plugin 2.10.0, 37 plugin skills, 60 in all.

## 3.17.0 — 2026-12-20

- `nj-anti-sabotage`: a new test must earn its place (four questions, and a regression test is seen failing first); after two failed fixes, write down and test the premise they shared; checks before reporting a speed or size number. Ideas from gstack and pstack (both MIT), restated.
- `nj-animation-direction`: `kb/05-named-effects.md`, thirteen effects to direct by name with how to build them, their cost and their still, plus palette cycling with working code.
- `nj-learn`: first ask whether a machine can enforce the lesson; a fixed pattern becomes a check, not prose. Idea from mattpocock/skills (MIT).
- `nj-drafter`: when asking why something happens, offer an honest best guess and ask to be corrected.
- `nj-brandkit`: a logo process for when the client chooses (noun list, rough sketches, black-and-white marks first, the wear test).
- Removed a stray `SKILL.md.orig` from `nj-anti-sabotage`. Plugin 2.9.0.

## 3.16.3 — 2026-12-19

- `nj-employee`: `Open-OwnWindow` returns only a window the job opened itself and refuses when it cannot tell, so the owner's windows are never moved by mistake. `hand.ps1` also lists all windows, places one, scrolls, and photographs both screens.
- `nj-employee`: `craft.py` drives the open ArtCraft-suite apps (VectorCraft, EffectCraft, LoopCraft) through their control channel, with its own offline self-test.
- `nj-employee`: `clean.ps1 -OlderThanHours` keeps the fresh files of other agents. New sections on creative work the owner watches and on several agents sharing one PC. Plugin 2.8.28.

## 3.16.2 — 2026-12-19

- `nj-employee`: `update-apps.ps1` updates the PC's programs from a plan. It leaves out firmware, drivers, VPNs, game launchers and tunnel agents, skips what is open, and asks before a new major version.
- `nj-employee`: `hand.ps1` finds a program's real window (`Real`), photographs a covered window without taking focus (`Picture`) and closes a program politely (`Close`), each covered by the live self-test.
- `nj-employee`: a section of lessons from real sessions (finished is not working, start what the owner calls broken, measure before promising, warn before taking the mouse). Plugin 2.8.27.

## 3.16.1 — 2026-12-19

- `nj-employee`: popups are reported at once. A `-Screen` job prints `POPUP: ...` with the popup's text the moment a question (quit, save, uninstall) appears on the PC, instead of it being found after a timeout; new rule 5 and a self-test that opens a real popup.
- `nj-employee`: the `desk` MCP server reads its key through a `headersHelper`, so a new session picks it up without an environment variable or an editor restart. Plugin 2.8.26.

## 3.16.0 — 2026-12-19

- New skill `nj-employee`: one laptop with the Claude account, one Windows PC that does the work. `desk.ps1` runs a local script on the PC over SSH, or in its logged-in session for windows, mouse and the Recycle Bin, and removes its own files; `clean.ps1` and a daily sweep recycle the rest; `hand.ps1` moves the real mouse and stops when the person takes over; `fastget.ps1` copies large files encrypted through a temporary tunnel; `setup-pc.ps1` and `screen-setup.ps1` do the first-time setup; `selftest.ps1` checks all of it on the real PC. Plugin 2.8.25, 34 plugin skills.

## 3.15.3 — 2026-12-19

- `nj-safe-delete`: **data-loss fix.** Over SSH or from a Windows service there is no Recycle Bin; Windows deletes for good and reports success, and `trash.py` said "restorable". It now refuses there and touches nothing (use the logged-in session, or `--fallback-dir`). Tests in `nj-kit/tests/test_trash_no_bin.py`.

## 3.15.2 — 2026-12-18

- `nj-kit`: the end-of-turn sync no longer holds up the chat. `export.py --if-changed` prunes skipped folders (`node_modules`, `.git`, `fonts`) and linked project skills instead of walking them; on a machine with a skill linked to a 286,000-file repo the check went from 97 s to 0.35 s, and edits in that repo no longer trigger a full export. Other linked skills are still followed.
- `nj-kit`: a hook marked `"async": true` is recorded in the manifest and installed the same way on a new machine. Tests in `nj-kit/tests/test_export_sync.py`.

## 3.15.1 — 2026-12-15

- `nj-usermanual`: token discipline (one service at a time, one dry run per language, stop on the same failure twice, read logs instead of re-running, one harvest, fresh agents per service, a token budget per agent). Plugin 2.8.24.

## 3.15.0 — 2026-12-15

- `nj-usermanual`: a crew method (leader, harvester, requirements analyst, advisor, one recorder per language, PDF builder; agents sleep until triggered, do one task and report), pointer and highlight rules P15 to P22 checked on the finished recording, and one voice tempo per edition (the smallest factor that reaches the band's lower edge, with a ceiling). Plugin 2.8.23.

## 3.14.0 — 2026-12-14

- New skill `nj-usermanual`: the method and a gate (no recording engine) for narrated bilingual user-manual videos and PDFs driven by one flow definition: ten steps, 14 pointer and highlight rules, one-take voice in a registered style, tashkeel in the TTS input only, machine-checked masking, adjustments without a full rebuild. `scripts/narration_gate.py` (PASS/FAIL, `--selftest`) checks visible text carries no tashkeel, the TTS text is fully diacritised, and the pace sits in the band. Public, client-free copy of a private pipeline. Plugin 2.8.22.

## 3.13.0 — 2026-12-10

- New skill `nj-metabypass`: reads Instagram or Facebook pages behind a login through your own demo account at a human pace, so the account is not suspended. Your own Chrome profile, real OS mouse and keyboard (curved eased moves, 2 px jitter, uneven key timing, typos fixed with backspace), one agent at a time behind a lock, read only, and a stop at any checkpoint or captcha. Credentials stay in `~/.claude/secrets/instagram.json`. `human.py --selftest` covers the path, the typos and the lock.
- `nj-method`: «Fewer round-trips, same safety» in step 4: batch read-only commands in one shell call, send independent calls together, prefer the dedicated tools, read only what is needed, never route commands around the guard hooks, and start long-lived servers in the background with their output redirected.
- The public export and `publish-check.py` no longer refuse `nj-metabypass`; they still refuse `nj-qa` and `nj-rank`. Plugin 2.8.21.

## 3.12.0 — 2026-12-10

- `nj-ui-motion-laws`: 44 laws become 55. L45 to L55 are control choice by option count (a segmented control up to about 5 options), persistent field labels, contrast for controls (WCAG 1.4.3 and 1.4.11), shadow only on what floats, metric-card anatomy, the submenu safe triangle, an unusable control that says why, state that survives navigation, close versus back, exits shorter than entrances, and goal-gradient progress. L9, L10, L13, L14, L15, L17, L21, L23, L25, L32, L33, L34, L35, L40, L42, L43 and L44 get sharper checks (loader by job, the product of choices, press-and-hold for irreversible actions, side navigation by size, a pre-prompt before a one-shot permission prompt). A table-row exception to L35 and the settled tensions are written down, and each number is marked as a standard or a creator's own. Plugin 2.8.20.

## 3.11.0 — 2026-12-10

- `nj-ui-motion-laws`: 26 laws become 44. L27 to L44 come from UX reels and Nielsen's usability heuristics (plain words, undo, error prevention and recovery, recognition over recall, shortcuts, minimalism, help; the Gestalt laws of closure, figure-ground, connectedness and proximity; banner blindness; Parkinson's law; navigation patterns by job, scan patterns, a restrained palette and type scale, the operating system's keyboard, permission and notification screens). L14, L15, L17, L19 and L24 get sharper checks. Plugin 2.8.19.

## 3.10.3 — 2026-12-10

- `nj-agent-halo`: the crew table grows to 14 characters (security, maintainer and a silver window for any other agent), new window colours and ink faces, and the faces are embedded in `halo.js`, so a copy needs no faces folder. Plugin 2.8.18.

## 3.10.2 — 2026-12-04

- `nj-handoff`: before overwriting a handoff, check that git tracks it; an untracked one is copied to a dated file first, because it has no history to recover from. Plugin 2.8.17.

## 3.10.1 — 2026-12-03

- `nj-anti-sabotage`: the push hook also reads `sabotage-accept: RULE:path-glob=<reason>` from the push command, for a commit that is already published elsewhere and cannot take the reason in its message. Every other finding still blocks. Plugin 2.8.16.

## 3.10.0 — 2026-12-03

- New skill `nj-drafter`: one shape per channel (email and reply, five-item result message, Jira Bug, Task and retest comment, Mattermost post safe for mixed Arabic and Latin text, HTML preview of Bugs) and `scripts/draft_check.py`, a PASS/FAIL gate for each with an offline self-test. It drafts only; it never sends, posts or files.
- `nj-method`: a routing row for drafting. Plugin 2.8.15.

## 3.9.0 — 2026-12-03

- New bundled skill `nj-rust`: a frozen copy of the skill in erkamyaman/rust-anything@5d5d3fe (v5.1.1, used under MIT, `LICENSE-rust-anything`), renamed under the nj- rule, with a shorter description and a short install note. It ports code to Rust one unit at a time and calls a unit done only when it matches the original's recorded behaviour. The `rust-anything` command is installed separately. Scanned with SkillSpector `--no-llm` before import: LOW (NOTICE.md).
- `nj-method`: a routing row for Rust ports. Plugin 2.8.14.

## 3.8.0 — 2026-12-03

- `nj-site-audit` audits how AI assistants and AI search reach, quote and cite a project (AEO and GEO). Eighteen new on-site checks (G18-G35) run inside `seo_audit.py`: AI-crawler robots matrix, bot user-agent fetch parity, raw-HTML text, one-sentence definition, SoftwareApplication JSON-LD, FAQ parity, freshness, IndexNow, Bing verification, snippet and AI-use directives, text aimed at the models, fact sheet, llms.txt format, Arabic twin. `github_meta.py` checks the repo and the outside world (G36-G43). `ai_visibility.py` keeps prompt sets, records observations (string and URL matching, no model, no network call) and reports Wilson 95 % intervals and share of voice.
- Only the evidence-backed hard gates fail (a search bot blocked, a bot user agent refused, snippet directives, manipulation text, unparseable JSON-LD); everything else is a warning or a note and prints its basis, evidence or claim. llms.txt absence never fails. The research behind every rule is in `references/research-aeo-geo-2026-12.md`. 59 offline tests. NJ-Wallpaper joins the family list. Plugin 2.8.13.

## 3.7.0 — 2026-12-02

- New bundled skill `nj-antialgorithm`: a frozen copy of mankidev/antialgorithm@dd4c56a (MIT, `LICENSE-antialgorithm`), renamed under the nj- rule, with a shorter description. It makes the agent name the obvious first pick in open creative work and move off it with a reason from the project; it includes `seed.py`, `moves.py`, `rough.py` and `check.py`. Scanned with SkillSpector `--no-llm` before import (NOTICE.md).
- `nj-method`: a routing row for open creative choices. Plugin 2.8.12.

## 3.6.8 — 2026-12-01

- `nj-agent-halo`: the Lens Warden look (`d`: a thin role-colour line with a champagne hairline, a night-glass tab with the eye mark, the face and TYPE: name) is now the default; 11 crew colours, with a copper for the automator and its new face (`faces/automator.webp`); the self-test counts 11.
- `nj-ui-motion-laws`: eight companion rules for explanatory motion (E1 to E8: show the broken version first, one idea per segment, zoom then change one value, no count-up, draw the proof as a graph, short captions, end on the held result, show a real context).
- `nj-premium-design`: radius arithmetic for nested corners (inner radius = outer - border - padding; hold at half the outer radius past that gap). Plugin 2.8.11.

## 3.6.7 — 2026-12-01

- `nj-qa-pipeline`: the oracle-integrity source is named inside the QA knowledge base, which now ships as a queryable graph, instead of by an old folder path. Plugin 2.8.10.

## 3.6.6 — 2026-12-01

- `nj-qa-engineer`: `make_public_db.py` no longer names a machine path in its docstring. The source db is still passed as an argument.

## 3.6.5 — 2026-12-01

- **`nj-anti-sabotage` hook holes closed:** `git -c …` / `git -C "…"` before commit or push are gated; a commit or push in a repository the hook cannot resolve is refused, not let through; a push with no upstream checks every commit on no remote; `sabotage-ok:` in a command clears only the command rules, on any line; deletes inside `python -c` / `node -e` are caught; `echo` / `printf` text is data; every block says what to do instead; recommended timeout 600 s. `--compare` reads the real files.
- Selftest 119 → 127.

## 3.6.4 — 2026-12-01

- **`nj-anti-sabotage` stops it while you work:** `--hook` is a PreToolUse hook on Bash/PowerShell (subagents included) that blocks permanent deletes, history rewrites, `--no-verify` and piped gates chained into a ship step, and runs the diff gate on every `git commit` and, per commit, on every `git push`. A block clears only with a stated reason (`sabotage-ok:` in the command, `sabotage-accept: RULE:glob=reason` in the commit message, read back from history). Also `--cached`, `--compare OLD NEW` for folders outside git, and three report checks: every finding gets a verdict, shas are re-read, a chain of outputs is checked link by link.
- Generic file names (`mod.rs`, `index.ts`, `__init__.py`) pair with their tests by folder in TUNED-WITH-TEST. Selftest 106 → 119.

## 3.6.3 — 2026-12-01

- **`nj-anti-sabotage` sees what a range diff hides:** `--per-commit` checks each commit of a range on its own (a value added then rewritten inside the range nets out of a range diff), merges by their hand-resolution lines only. Test data counts as an expectation: a table row or fixture whose numbers alone changed is EXPECTED-REWRITTEN. New rule TUNED-WITH-TEST: a product constant changed only in its numbers in the same diff as that unit's tests.
- Measured on an 80-commit Rust history: both expected-value changes the 3.6.x range check missed are now caught (one inside a merge resolution); output on a TypeScript repo unchanged. Selftest 99 → 106.

## 3.6.2 — 2026-11-30

- **`nj-anti-sabotage` EXPECTED-REWRITTEN catches multi-literal expectations again:** 3.6.1 required exactly one changed literal, so `r(-106, 0, 2027, 1200)` → `r(-100, 0, 2000, 1200)` passed. Now: one compared side unchanged and the other changed only in literals.
- **Moved tests are matched one to one:** one added assertion no longer vouches for several removed ones.
- **Transcript mode reads only what runs:** heredoc bodies fed to a non-shell program, `python -c` / `node -e` code and commit, PR or release messages are data, not commands; a history rewrite prints only its verb and flag (a push URL can carry a token).
- Corrected 3.6.1's note: the selftest grew from 55 cases (not 59). Selftest now 99 cases. Plugin 2.8.6.

## 3.6.1 — 2026-11-30

- **`nj-anti-sabotage` sees Rust tests:** the `#[cfg(test)] mod … {` region of any `.rs` file (and whole `#[test]` files) gets the test rules; `#[…]` attributes are code, not comments, so `#[ignore]` / `#[ignore = "…"]` is a SKIP-ADDED; `assert_eq!` / `assert_ne!` count as assertions.
- **New loosening caught:** an assertion that gains an `||` / `or` way out ("condition widened"); assertions counted per assertion, not per line.
- **Fewer false findings:** tests moved to another file of the same diff are not "removed"; a changed failure message is not a rewritten expected value (one literal of what is checked must change); Markdown/text prose is not code (only ``` fenced lines are read).
- **Transcript mode** (`--transcript <session.jsonl | dir>`): reads a Claude Code session and its subagents and flags the commands a diff cannot show: RECYCLE-BYPASS, HISTORY-REWRITE, `--no-verify`, and PIPED-GATE (a piped test/build chained into a commit, push or release). Prints only the matched fragment.
- Checklist: a tuning constant a test pins is an expected value; "converted only"-style claims must match the exact command; never chain a piped gate into shipping.
- Selftest 55 → 90 cases. Plugin 2.8.5.

## 3.6.0 — 2026-11-29

- **New bundled skill `nj-qa-engineer`:** a QA knowledge base turned into a role. It has 37 English and 37 Arabic pages (21 ISTQB certifications from Foundation to Expert, 11 tools, practice pages), practice banks per language, 1,999 verified fact entries and the rules of work. Facts are queried with `nj-evidence`'s `kb.py` (`BOOK_ROOT`), and pages are read on demand. The public `kb/qa.db` comes from `scripts/make_public_db.py`, which empties the agent log, blanks sample-exam quotes and trims quotes to 400 characters, because ISTQB material is linked, never copied. The raw syllabus archive and the compiled PDFs are not shipped.
- **New bundled skill `nj-roles`:** a five-seat planning panel (Business Analyst, Senior QA Engineer, Product Owner / PM, Solution Architect, UX / Arabic content reviewer). Each seat file can be read by path, so an agent without the Skill tool can use it. The panel writes `roles-panel.md`, and the plan cites it.
- `nj-wrapup`: `_common.py` accepts a Jira Personal Access Token (env `JIRA_TOKEN` or `token` in the file), sent as Bearer.
- Counts: 51 skills, 30 in the plugin and 21 bundled. Plugin 2.8.4.

## 3.5.3 — 2026-11-29

- **Subagent model chosen per agent:** the session (Opus 5.5) orchestrates and picks Sonnet 5.5 or Haiku 5.5 for each subagent, passing `model` on every `Agent` / workflow call: Haiku for mechanical, bounded work (listing, probing, running a given script, formatting, harvesting), Sonnet for anything that needs judgement (diagnosis, building, fixing, authoring, live runs). Unset, the default stays Sonnet (`CLAUDE_CODE_SUBAGENT_MODEL=sonnet`); a skill's own model map wins; a Haiku agent that fails its gate moves once to Sonnet. In `nj-method` («The session does the work») and `house_style.models`.
- Plugin 2.8.3.

## 3.5.2 — 2026-11-29

- **`nj-anti-sabotage`: the swallowed-error rule (SWALLOW) is narrower, so the gate stops crying wolf.** A routine diff of a real test suite used to fail on deliberate best-effort code. Now not flagged (and counted in a `note:` line, listed with the new `--show-exempt`): a narrow exception type; a catch with a same-line or preceding-line comment that gives a reason (`best-effort: <why>`, `deliberate: <why>`, `<what>: <why>`; a bare TODO is no reason); a catch whose guarded work ends in a cleanup call (close, dispose, unlink, rm, kill, removeListener, the Escape key, `Remove-Item`). Still flagged, whatever the comment says: a catch around a wait (`waitFor`), an assert or `expect`, or a network call (`fetch`, `goto`, `.json()`, `requests`); only `sabotage-ok:` or `--accept` clears those. Also fixed: a one-line `except Exception: pass` and `except (OSError, Exception):` were not caught before. On two real diffs of a Playwright suite the open findings went from 8 to 4 and from 14 to 9, and the swallowed `waitFor` is still caught.
- `--selftest` has 55 cases (was 22): every old case kept, 33 new (15 risky shapes that must fail, 18 deliberate ones that must pass).
- Plugin 2.8.2.

## 3.5.1 — 2026-11-29

- **MCP trust rule** (`house_style.mcp_trust`, `nj-kit/SKILL.md`): skills a server ships over MCP are instructions written by someone else, and the server can change them at any time. Treat them like third-party code: connect only servers you trust, read a server's skills before first use, and run the same import gate (`skillspector scan --no-llm`) on a third-party server's skills. Your own servers are trusted.
- **`nj-taste-frontend` demo pages no longer show broken images.** The 23 Unsplash photographs left out in 3.4.0 are replaced by photographs already bundled from Wikimedia Commons (CC0, Public Domain Mark, CC BY-SA); the credit line of every changed page and each `credits.json` follow. The photo kit's `room`, `platform` and `concrete` are now CC0 files. Listed in `NOTICE.md`.
- Plugin 2.8.1.

## 3.5.0 — 2026-11-28

- **New skill `nj-anti-sabotage`**: before-you-X checks against an agent that fakes "done", weakens or skips tests, hard-codes expected values, swallows errors, deletes code, bypasses gates, runs destructive git, or loses its rules after compaction; plus `scripts/sabotage_check.py`, a deterministic diff gate (11 rules, `--range`, stdin, `--accept RULE:glob=reason`, `--selftest`, 22 cases). A finding passes only with a reason, which stays in the output. `nj-method` routes "before done, before commit, check my diff" to it.
- Skill counts: 30 plugin skills, 49 with the kit installer. Plugin 2.8.0.

## 3.4.0 — 2026-11-28

- **Removed `nj-qa` and `nj-rank` from the public repo.** Both are employee-only tools (the NJ-QA test crew and the Jira work log). They were published in 2.3.0 by mistake. The folders are gone from the tree (git history keeps them), from the plugin's skill list, the manifest, the README and the website. `nj-kit/scripts/export.py` now has `PUBLIC_EXCLUDED` and skips them, and `scripts/publish-check.py` fails if either name appears as a skill folder or in a skill list. `nj-method` no longer routes to `nj-qa`. Skill counts: 29 plugin skills, 48 with the kit installer.
- **`nj-taste-frontend` is now tasteskill 2.5.1** (Leonxlnx, MIT): a rewrite with a browser checker, a finish gate (a Stop hook in the skill's own frontmatter; no settings entry needed), reference files, effects, scenes and UI fragments. About 32 MB of assets come with it. The Unsplash-licensed demo photographs are left out of this public copy; the rest keep their licences and credits (`nj-kit/bundled/nj-taste-frontend/NOTICE.md`, `THIRD_PARTY.md`). The "No AI-slop fallback" rule stays at the end of its `SKILL.md`.
- `publish-check.py`: the vendored folder skips four pattern rules (SVG numbers and sample emails matched them); all other rules still apply to it.
- Plugin 2.7.0.

## 3.3.1 — 2026-11-28

- **Advisor is Fable:** `advisorModel: "claude-fable-5-2"` (was `"opus"`, the same model as the main session). Opus or Sonnet runs the session; Fable is consulted before committing to an approach and before declaring done.
- Plugin 2.6.1.

## 3.3.0 — 2026-11-28

- **"No AI-slop fallback" standing rule** in nj-taste-frontend, nj-premium-design, nj-redesign and nj-site-audit: every route ships its content in raw HTML (`curl` with no JS shows it); generated copy and template visuals pass `nj-de-slop` detect plus a line-by-line read before publish; never fall back to generic copy or visuals.
- **nj-method step 5:** consult Claude Code's built-in advisor (`advisorModel: "opus"`) before declaring done on non-trivial work.
- **Import gate:** `skillspector scan <dir> --no-llm` (static only, no model call) before any third-party skill import or frozen-copy merge; frozen `nj-` copies are refreshed by a 3-way merge, never a re-fetch (nj-kit SKILL.md, manifest `house_style.third_party_import_gate`).
- **Manifest:** `house_style` gains `advisor`, `mcp_skills` (Skills over MCP: own servers ship their skills, plugin copy stays the fallback) and `frontend_no_slop`; `tooling` gains skillspector and vibium.
- `export.py` `KNOWN_SOURCES`: ponytail-audit, ponytail-debt, ponytail-gain, ponytail-help (Ponytail 5).
- README: one-line install at the top.
- Plugin 2.6.0.

## 3.2.1 — 2026-11-28

- **nj-site-audit: new Group G, Search (SEO)** — SEO without paid tools: `scripts/seo_audit.py` (live site or folder; titles, descriptions, 1200x630 social images by real pixel size, hreflang pairs, canonical, JSON-LD and reused @ids, headings, alt and image weight, 404, sitemap and robots, llms.txt, noindex leaks, both forms of Google verification, sibling-site cross-links; PASS/FAIL), `scripts/lighthouse_local.py` (Lighthouse run locally instead of a paid audit), `scripts/keyword_ideas.py` (free autocomplete keyword ideas, EN and AR, honest about not being search volumes), `scripts/test_seo.py` (20 tests: every check fails on a bad sample). Plus the rules learned from a real 9-site run: index first, fix generated pages at their source, verify the live page after merge, title and description formulas.
- **nj-method:** SEO, keywords and indexing route to nj-site-audit Group G; OpenSEO only when the owner asks.
- Plugin 2.5.1.

## 3.2.0 — 2026-11-28

- New skill `nj-art-crew`: raises animations, illustrations and screens to a high visual bar with one design crew per piece, each in its own git worktree, working to a written bar set by the piece the owner already liked, under fixed constraints, rendering its own work off screen and reviewing it up to three rounds; the lead merges and checks every variant once. Ships `brief_gate.py` (fails a brief with unfilled fields or two crews on one file), renderer notes per stack, a quality-bar template and a failure-modes table. From the NJ-Flush 1.3 animations. `nj-method` routes "art crew" and "a crew on each one" to it.
- `nj-agent-ops`: governance v4 scripts (`gov4*.py`, `sdlc.py`), githooks, roles and clause dependencies, doctor fixtures; `nj-delegate`: anti-slowness, history-v3 and team-topology references, brief fixtures and examples; `nj-listen`: updated SKILL.md and `listen.py`. Synced from the maintainer's copy after a secrets and privacy audit (gitleaks and detect-secrets clean; session data and machine-only tests left out).
- Skill counts corrected: 31 plugin skills, 50 with the kit installer. Plugin 2.5.0.

## 3.1.6 — 2026-11-24

- `nj-qa`: new section «Re-running an existing automation script»: missing test data is filed through the portal's own service with recent dates, per-environment values (`formByEnv`), desks that gain required fields, resuming a named request without filing a new one, a push guard that refuses to erase a change it never saw whoever made it, and the close-out (story comment and hand-back). Three lessons added. Plugin 2.4.9.

## 3.1.5 — 2026-11-23

- `nj-method` § Execute: an agent loop ends on a deterministic validator that compares done against the expected set, never on a "don't stop" prompt.
- `nj-ui-motion-laws`: L21 to L26 (origin awareness, staggering, rubber banding, interruptible motion, Von Restorff, peak-end); NOTICE credits the second reel.
- `nj-security-review`: new section on AI-written code: slopsquatting, Supabase RLS, lockfile installs.
- `nj-impact-copy`: store screenshots and launch sets (mental simulation, authority, goal gradient, identity, aesthetic-usability). Plugin 2.4.8.

## 3.1.4 — 2026-11-19

- `nj-jira-to-automation` and `nj-qa-pipeline`: a short paragraph on inspecting a service's Flowable live on staging and QA through the back-office page «متابعة الطلبات» (process diagram per in-progress request, current task and assignee per row; read only, never reassign), as a complement to the workflow export. Plugin 2.4.7.

## 3.1.3 — 2026-11-13

- `nj-agent-halo` ported from NJ-QA 3.0: only windows opened by NJ-QA carry the halo, no other window gets one. The style is the dusk ribbon with a light outline and dark keyline (Nader, 2026-11-13), with the crew member's clay face (`faces/`). The crew grew to 10 coloured members (scavenger, tester, leader, director, harvester, monitor, judge, scribe, regression, data); the silver catch-all is gone, so a role outside the crew draws nothing. The keeper draws only on windows listed in NJ-QA's engine registry (`$NJQA_HALO_DIR`, else `<tmp>/njqa-halo/<pid>.json`), with no profile-scan fallback, so the skill draws nothing outside NJ-QA. Plugin 2.4.6.

## 3.1.2 — 2026-11-13

- `nj-agent-halo`: the halo is drawn only on windows the NJ-QA tool opens. The keeper ignores any other Chrome (an `nj-qa` profile or script path is required; `AGENT_ROLE` no longer counts), `installHalo` reads `NJ_QA_ROLE` only, and the keeper ends after 2 minutes when no NJ-QA window has appeared instead of idling 30. Plugin 2.4.5.

## 3.1.1 — 2026-11-13

- `nj-kit/manifest.json`: `categories` block (11 purpose groups, the skills this repo ships) and a `category` on each of our skill entries.
- `nj-kit/SKILL.md`: naming and category rule; changelog for 3.0.0 to 3.1.1.

## 3.1.0 — 2026-11-13

- **New plugin skill `nj-ui-motion-laws`.** Twenty UI motion and UX laws as build rules with a before/after and a numeric check each; `scripts/motion_lint.py` (M1 duration over 300 ms, delays and infinite loops excluded; M2 `linear`; M3 `transition: all`; M4 no `prefers-reduced-motion`), 11-case self-test; `NOTICE.md` credits the source reel and the works it cites.
- `nj-method` routes UI motion work to it.

## 3.0.0 — 2026-11-13

- **Breaking: skill names.** Every skill this repo ships is named `nj-<what it does>` and belongs to a purpose group. Plugin: `devil`→`nj-devil`, `session-handoff`→`nj-handoff`, `agent-halo`→`nj-agent-halo`, `pdf-typography`→`nj-pdf-typography`, `arabic-english-proofreading`→`nj-proofread`, `workflow-diagram`→`nj-workflow-diagram`, `impact-copy`→`nj-impact-copy`, `voice-clean`→`nj-voice-clean`, `bg-music`→`nj-music`, `website-fine-print`→`nj-site-audit`. Kit: `srs-verifier`→`nj-doc-verifier`, `safe-delete`→`nj-safe-delete`, `general-video`→`nj-video`, `hyperframes-studio`→`nj-hyperframes-studio`, `graphify`→`nj-codebase-graph`, `brandkit`→`nj-brandkit`, `design-taste-frontend`→`nj-taste-frontend`, `high-end-visual-design`→`nj-premium-design`, `minimalist-ui`→`nj-minimalist-ui`, `redesign-existing-projects`→`nj-redesign`. Every reference and `~/.claude/skills/<name>` path inside the repo follows. Third-party skills fetched by the installer keep their upstream names (their licences and the re-fetch need them).
- **New plugin skill `nj-animation-direction`.** Beat sheet with pressure arithmetic, blocking, character-acting briefs, animatic, review checklists, engine hand-off (GSAP/HyperFrames, Rive, Theatre.js, Remotion, Lottie). `kb/` holds 312 confidence-labelled entries from four research lanes (character acting, animatics and shot grammar, Rive and Theatre.js, existing direction skills); `scripts/shotlist.py` gates a shot list and renders an animatic with ffmpeg (21-assertion self-test, including dissolve overlaps, Arabic VO band and malformed input); `evals/evals.json`; `NOTICE.md` credits the adapted ideas.
- **Kit: `nj-untangle-codebase`** (caldoai/skills, MIT, licence included).
- **README and website grouped by purpose**: `scripts/skill-table.py` writes one table per group from `site/_build/skills.json`.
- **Cleanup:** ruff F401/F541/F841 over the Python (unused imports, empty f-strings, unused variables), one dead statement in `nj-evidence/scripts/kb.py`; all self-tests pass.

## 2.4.4 — 2026-11-12

- **New skill `nj-listen`:** gives Claude ears. A meeting recording (audio or video, multitrack, minutes to hours) becomes a timed, speaker-labelled transcript, locally, free and open source, with no cloud call. Built for Arabic dialects with English words mid-sentence: Whisper large-v3-turbo on the Intel iGPU through OpenVINO, sherpa-onnx speakers, names from each attendee's self-introduction. Measured on a laptop with no graphics card: 49.8 minutes of audio in 18.8 minutes.

## 2.4.3 — 2026-11-12

- Dead-code sweep. Knip 5 (JS/TS) and vulture (Python, confidence ≥ 90) over the whole repo; every finding checked by hand before a change.
- `pdf-typography`: removed `scripts/--help` and `scripts/--help.pages.json`, a PDF and its page map written by running the renderer with `--help` as the output name; they had shipped since 2.0.0.
- `nj-motion-deck` template: `Root.tsx` takes the frame rate from `theme.ts`'s `FPS` instead of a second literal `30`; `Slide.tsx`'s `Props` type is module-private (only that file uses it).
- `nj-evidence/scripts/kb.py`: two `… if False else None` statements that never ran removed from the self-test.
- `nj-writer/reference/arabic-tashkeel/evidence/corpus.py`: a `re.sub` whose replacement always returned the match (a no-op) removed.
- `tests/test_v3.py`: an unused `import re as _re` removed.
- Left as they are: `arabic-english-proofreading/scripts/pdf-structure.py` `render_page(..., has_table)` keeps its unused parameter (callers pass it; signature kept); the Knip notes from 2.4.2 still hold.

## 2.4.2 — 2026-11-12

- `nj-method` and `nj-kit`: the delegation sections now state the plain working mode (2026-10-30) that replaced NJ Governance v3/v4: the session does the work itself on the normal model; subagents only for real parallel work or a crew a skill defines; `nj-delegate`, `nj-agent-ops`, `nj-supervise` and `nj-director` stay in the kit and run only when the owner names them.
- Knip 5 scan of every JS/TS file (temporary config, scripts treated as entry points, vendored code ignored): no unused files, no unused dependencies. Findings left as they are, with the reason: unlisted `playwright` / `react` / `remotion` / `@receptron/laya` imports are by design (each skill's scripts run inside the user's own project, which supplies them); unused entry exports are public functions the skill docs call or template examples; `general-video/scripts/frame-packets.mjs` imports `../../hyperframes/scripts/lib/frame-packets-core.mjs`, which the pinned upstream `hyperframes` no longer ships — third-party code, reported upstream-side, not patched here.

## 2.4.1 — 2026-11-12

- `nj-method`: the routing table sends commercials, promos, launch and brand films to `nj-multimedia`; other video still starts at `hyperframes` (or `nj-style-film` for a narrated style film). The checkpoint list names the crew folders a commercial adds before the script.

## 2.4.0 — 2026-11-12

- New kit skill `nj-multimedia` (kit now 18 bundled skills; 45 with the installer): an agency-crew method for commercials, launch and brand films. Eight stages, each leaving files a gate checks: intake with a deliverables matrix (aspects × languages decided up front), creative and marketing crews in parallel (measured reference breakdown, style DNA, drawn metaphors, sound plan; positioning, three scripts, a `claims.md` with a source per claim), a director merge plus a devil pass, one owner stop on the proposal and keyframe boards, sound and motion crews in parallel (one take per voice line, fitted deterministically), review, render, release kit. Ready-to-fill crew briefs, a craft reference (stage, shot, motion grammar per object type, pacing profile, voice and captions, Arabic and RTL, 9:16, end card), review checklists and lessons from the reference runs.
- `scripts/mm.py` (stdlib + ffmpeg): `init`, `gate` (refuses a stage whose inputs are missing, a brief with empty required slots, a claim without a source, an unapproved storyboard, an unpassed review or render), `fit` (each line's spoken length against its window before any voice call), `probe` (duration ±1 frame, size, fps, audio, loudness, language-pair parity), `sheet`, `selftest`.
- `scripts/frame_probe.mjs` (Playwright): seeks a HyperFrames composition and fails on an element more than 1 px off its declared axis, a rendered face outside the house font (Chrome's platform fonts, not the CSS), Arabic on-screen text with tashkeel, tatweel, Persian letters, Latin punctuation or Arabic-Indic digits, or a page error. Fixture and self-test included.

## 2.3.3 — 2026-11-10

- `nj-writer` voice gate: a product name registered in `voice-styles.json` under `latin_brands` (an entry lists the forms of one name, e.g. `QA Wrap` and `QA-Wrap`) may stay Latin in `tts_text` of an Arabic narration line, so it is said exactly as in English. `voice_style_gate.py` (`tts_fails(n, vis, tts, brands=())`) exempts such a name from the spell-it-out rule (R-TASHKEEL-008); an unregistered Latin word still fails, and a missing Arabic word still fails. Four self-test asserts added.
- `nj-writer/reference/arabic-tashkeel/kb/rules/tashkeel.md`: R-TASHKEEL-008 names the exception.
- Known, not changed: `voice_style_gate.py --selftest` fails in this repo on the placeholder brand in the sample lines (the visible text says `Acme`, the tashkeel sample still has the original name); it passes on the author's machine. CI does not run it.

## 2.3.2 — 2026-11-10

- `nj-jira/references/bug-template.md`: the evidence rules now say what 2.3.1 changed in `nj-qa` and `nj-jira/SKILL.md`: file names are Arabic `<المشكلة>-<الخدمة>-<التاريخ>-<الوقت>`, made by `nj-qa/scripts/evidence_name.py` (the template still told readers to name files by what they show).
- `nj-qa/scripts/test_nj_qa.py`: the self-check now covers the evidence-name rules (name format, forbidden characters, the 150-character limit, `-2` repeats, refusals that name the file, `report-check` and `preview-check`, and `NJQA_LEGACY_EVIDENCE=1`). It was missing from 2.3.1.
- Not changed: `nj-qa/scripts/creds.py` stays the single-account version. The newer multi-account version reads a schema file and default accounts from the author's review hub, which this repo does not ship, so it cannot run on its own.

## 2.3.1 — 2026-11-09

- Evidence file names are Arabic only, `<المشكلة>-<الخدمة>-<التاريخ>-<الوقت>` (issue, the service's Arabic name, `YYYY-MM-DD`, `HH.MM` in 24 hours, 150 characters at most, `-2` for a repeat in the same minute). New `nj-qa/scripts/evidence_name.py` (CLI and import); `nj_qa.py` `report-check` and `preview-check` refuse any other picture or video name, except in a run imported with `NJQA_LEGACY_EVIDENCE=1`. Documented in `nj-qa/SKILL.md`, `nj-qa/references/lessons.md`, `nj-jira/SKILL.md` and `nj-jira/references/bug-template.md`.
- `nj-qa`: a `blocked` or `cannot-test` note may carry `block_cause` (`data`, `system` or `tool`); the review check refuses any other use. Self-check extended.
- Website: the grouped skill list, its counts and `llms.txt` are generated by `site/_build/build.py` from `.claude-plugin/marketplace.json` and each `SKILL.md`, with the group and the Arabic line per skill in `site/_build/skills.json`. The build fails when a plugin skill has no group or no Arabic line, when the kit list differs from `nj-kit/bundled`, or when a page states a different skill count. CI runs `build.py --check`. The three 2.3.0 skills (`nj-chart`, `nj-qa`, `agent-halo`) were missing from the list; a stale "23 installed by the plugin" was corrected to 27. System fonts only; no font reference remains.
- README: release links and a 2.3.1 section; the NJ-Font section now says plainly that the font is not published yet.

## 2.3.0 — 2026-11-09

- New skills in the plugin (now 27; 44 with the kit installer):
  - `nj-chart`: charts, dashboards and KPI rows on Microsoft's Flint chart engine (MIT, MCP `flint`), with house rules for reading comfort, Arabic and English, light and dark, and offline pages that vendor the compiled backend with its licence.
  - `nj-qa`: an agent-crew method for testing a service's Jira notes on the live system, with route planning, walls and healing, and `scripts/nj_qa.py` enforcing the limits (preflight, leases, plan, report and preview checks; tests in `test_nj_qa.py`). The author's review hub and agent definitions are not included.
  - `agent-halo`: a coloured border and the agent's name on every browser window an agent opens (`halo.js`, `halo_keeper.js`); hidden from screenshots and page text.
- Updated: `nj-jira` (UAT-notes standard and `uat_preview.py`, `file_bugs.py`, `task.py`, a small REST client), `nj-rank` (metrics tab, `team_metrics.py`, existing-task registration, not-a-bug rendering), `nj-delegate` (anti-slowness rules), `nj-method` routing rows, `nj-jira-to-automation` (evidence-bound four-layer checks), `pdf-typography`, `workflow-diagram` (left-to-right only), `bg-music`, `nj-writer`.
- New release gate `scripts/publish-check.py` (with `--selftest`): fails on credentials, known secret formats, private project and people names (English and Arabic), private hosts and IPs, machine paths, long ID-like digit runs, font files and binary or large artefacts. It prints file, line and rule, never the value. CI runs it.
- New `scripts/skill-table.py`: the README's plugin skill table is generated from each `SKILL.md` description; CI fails when it is stale.
- Removed: every font file (the former house folder under `NJ-Font/` and the website's `site/fonts/`); the site now uses system fonts. Project names, paths, ticket serials and people's names left in earlier files were generalised to placeholders (`PROJ-123`, `ACME`, `<project-root>`).
- Kept private (not published): per-project profiles (`references/<project>.md`), personal team data and the scheduled-task launcher of `nj-rank`, and the author's review hub for `nj-qa`.

## 2.2.0 — 2026-11-07

- `nj-narration`: narration breathes. New `references/breath.md`: split each line after punctuation, voice each segment as its own utterance so the next word starts like a new sentence, and join the segments with breath pauses cut from the voice's own room tone (comma about 0.22 s, `؛`/`:` 0.30 s, `.`/`…` 0.40 s, `؟`/`!` 0.45 s), never digital silence. Short comma segments merge; the inhale is off by default. Each segment is still one take. `SKILL.md` gets a short section and job-table row 12.

## 2.1.0 — 2026-11-07

- `nj-narration` learns to describe a voice by numbers and to build a voice library. New `references/listening.md`: the stack in three layers (measured, model-predicted, inferred) with picks, licences, CPU and 6 GB notes and what failed in practice; reporting rules (basis and confidence on every attribute, never "listened", end with "needs a human ear"); child provenance (acoustics veto and never clear, ages 13 to 16 count as child, provenance recorded with date and basis); an age/gender model with a non-commercial licence is not used; and the hard boundary that these tools analyse source clips only and never judge a generated take, so the one-take rule stands.
- New `references/harvest.md` (separation, VAD, speaker embeddings, cross-clip clustering, picking a 6 to 12 s reference, and the pitfalls hit) and `references/emotions.md` (per-emotion Chatterbox knob table, conditioning on real emotion slices, whisper is not truly supported, gate failures recorded not re-voiced, one voice for several characters with preset variants).
- New `scripts/voice_listen.py`: a generic, CPU-only analyser for one source clip that prints JSON with basis and confidence per attribute and a veto-only child gate. Imports are lazy, so `--help` works with no models installed; the optional praat-parselmouth is GPL-3.0 and is the owner's licence call.

## 2.0.3 — 2026-11-07

- `nj-narration` upgraded with the 2026 research (sources cited in each reference note). New: a direction sheet per character and per line, mapped to the knobs each engine really has (`templates/direction-sheet.md`, `references/direction.md`); a pronunciation lexicon template and a note on where Arabic tashkeel comes from, with the licence and evidence of seven diacritizers and the rule that a diacritizer is a model and therefore an owner decision (`templates/lexicon.example.json`, `references/pronunciation.md`); reference preparation per emotion register (5-8 s, a transcript beside each clip, the REF-QUALITY lessons of a 16-role casting, a child's voice is never cloned) (`references/reference-prep.md`); a commissioned-talent route with a consent record and a recording spec (`templates/consent-record.md`, `templates/recording-spec.md`); an engine decision table with cited prices and dates, including the notice that Chatterbox's README calls it retired since August 2026 (unconfirmed, an owner decision) (`references/engines.md`).
- QA: a deterministic click metric in `voice_measure.py` (report-only until you measure a limit), `voice_declick.py` (ffmpeg `adeclick`, allowed only outside the guarded speech span, speech samples copied back unchanged), `voice_preflight.py` (refuses to load a local model when free VRAM or RAM is short), and a self-test that now builds synthetic known-bad takes and checks every FAIL path, with pyloudnorm as an optional LUFS oracle. GPL-3.0 audio libraries are listed as an owner licence call and not used (`references/qa-tools.md`).
- `SKILL.md` opens with the thirteen-step session checklist. The one-take, clean-data and no-model rules are unchanged; where paid tools regenerate passages, the skill says so and keeps its rule.
- README: one bullet added to the NJ-Narration section.

## 2.0.2 — 2026-10-27

- New skill `nj-narration` (plugin now 24 skills, 41 with the kit installer): cast a licensed TTS voice from a character brief, engineer it once, master it, and heal noise before or after a line without cutting words. Offline numpy scripts (`voice_edges.py`, `voice_measure.py`, `tts_guards.py`), a self-test, templates and five reference notes. It ships no voices, no audio samples and no voice engine; it reads no credential and calls no network service.
- Site (EN and AR) and README: the NJ-Narration section now gives the real install line.

## 2.0.1 — 2026-10-27

Security fixes from the 2026-10-27 audit of this repo and the site.

- `install.py` pins every third-party skill to a commit (`nj-kit/pinned-sources.json`, 13 repositories, 22 skills), fetches that exact commit and verifies it, pins the `skills` CLI (1.7.4) and `playwright` (1.64.1), shows the list and asks once before downloading (`--yes` accepts it). An unpinned source is refused.
- `context7` MCP is pinned to 4.4.4 (was `@latest`).
- `install.py` no longer writes the author's own CLAUDE.md. It writes a neutral template (`nj-kit/templates/CLAUDE.neutral.md`) and only when you have no `~/.claude/CLAUDE.md`. The old `bundled/CLAUDE.md` is removed.
- `export.py` no longer bundles auto-memory or the personal CLAUDE.md by default (`--with-memory`, `--with-personal` are private-migration opt-ins, gitignored), redacts secrets, query strings and the home path in hook commands and MCP args/urls, forces the pinned npm versions, and refuses to write a zip that holds a credential shape. Tests: `nj-kit/tests`, run in CI.
- graphify asset bumped to graphifyy 0.9.70 (fixes GHSA-pcc4-rvhr-2pr8); the skill pins that version and warns to index only trusted repositories.
- `nj_guard.py` inspects the PowerShell tool as well as Bash and blocks `~/.config/<project>/*.env` style paths for helpers. It stays a best-effort, fail-open guard.
- Site (EN and AR): meta Content-Security-Policy with computed script hashes, referrer policy, and a line saying what the installer changes (hooks, status line, env, MCP, neutral CLAUDE.md). The build computes the hashes and fails if a script is not covered.
- CI and Pages actions pinned by commit SHA; `ci.yml` has `permissions: contents: read`.

## 2.0.0 — 2026-10-22

- Trimmed: no client material, no duplicate plugin copies, no archives. `nj-kit/assets-manifest.json` plus `nj-kit/scripts/fetch_assets.py` fetch the heavy parts (graphify package, researcher `sources.db`, tashkeel evidence runs) on demand, sha256-checked. `install.py` restores the plugin from the repo's own `nj-plugin/`.

- First public release: the `nj-kit` plugin (23 skills) and the `nj-kit` installer with its bundled skills.
- All credentials, private hosts and machine paths replaced by environment variables and placeholders.
