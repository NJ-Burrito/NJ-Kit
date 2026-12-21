---
name: nj-method
description: 'Nader''s default method for every request: analyse the ask, look up installed skills before improvising, plan with named checkpoints, execute, review against what was asked. Its routing table answers which skill applies, Arabic or English. Checkpoints are files, not messages.'
---

# The method

**This is the default way of working, set in `~/.claude/CLAUDE.md`** — every
session, every message, not only large jobs.

Six steps. The value is not the sequence — it is that each step leaves something
on disk, so a change at step 5 does not cost steps 1–4 again.

## Proportionality is part of the method

Step 1 is allowed to conclude "this is trivial" and answer directly; that *is*
the method running. Two things are never skipped, whatever the size:

- **targeted routing** — use the known relevant skill/tool instead of
  improvising, and without loading the whole catalogue;
- **the review against what was asked**, before saying it is done.

A method performed rather than followed costs attention and buys nothing.

## The session does the work (plain mode, Nader 2026-10-30)

The main session analyses, routes, plans, builds, fixes, runs the scripts and
reviews, itself (Opus 5.5 orchestrates, the owner 2026-11-28). When a
subagent is used, the session picks its model per agent and passes `model` on
every `Agent` / workflow call (2026-11-29): `haiku` (Haiku 5.5) for mechanical,
bounded work (listing, probing, running a given script, formatting, harvesting),
`sonnet` (Sonnet 5.5) for anything that needs judgement (diagnosis, building,
fixing, authoring, live runs). Unset, it defaults to Sonnet
(`CLAUDE_CODE_SUBAGENT_MODEL=sonnet`); a skill's own model map wins; a Haiku
agent that fails its gate moves once to Sonnet. There is no Lead/worker split, no helper tier, no receipts, relay,
ledger or interpreter. `nj-delegate`, `nj-agent-ops`, `nj-supervise` and
`nj-director` run only when the owner names them.

Order of work:

1. **Deterministic first**: scripts, CLI, parsers, tests, static analysis and
   focused greps when no model judgement is needed.
2. **Reuse evidence**: existing handoffs, gate logs, diffs, prior artefacts.
3. **Do it in this context.** A subagent is used only when the task really
   needs parallel work (independent pieces, a broad search, or a crew a skill
   defines, such as `nj-multimedia`). Its brief carries
   exact paths, commands, constraints and the standing rules it needs;
   evidence already extracted is handed over by path; it leaves a checkpoint
   on disk; the session checks the smallest diff or gate line that settles a
   claim, never repeats the subagent's exploration.

Pick effort from the reasoning the stage needs (2026-09-16: lowest cost that
is good enough), and keep quality gates independent of whoever produced the
output.

## 1. Analyse before reaching for anything

Name the deliverable, its language(s), its audience, and what "done" means. A
ministry submission, a client manual and an internal note are three different
documents from the same facts. State the reading if it is ambiguous rather than
picking silently.

## 2. Use relevant skills and tools — do not load the catalogue

| Deliverable | Reach for |
| --- | --- |
| Document, SRS, manual | `nj-doc-coauthoring` → `nj-pdf-typography` → `nj-proofread` |
| Arabic anything | `nj-proofread` before delivery, always |
| Workflow figure | `nj-workflow-diagram` |
| Diagram from code (architecture, sequence, ER, state) | `nj-workflow-diagram` § Mermaid: write `.mmd` from the code, render with `mmdc` in Thmanyah and the brand palette |
| Verifying a document against the built system | `nj-doc-verifier` |
| Knowledge book, study guide, certification prep, handbook, mentor path (multi-page, sourced, PDF) | `nj-knowledge-book` (on `nj-evidence`; runs its own 5-POV devil council) |
| Commercial, promo, launch or brand film, ad, teaser, reel made to sell (إعلان، فيديو تسويقي، كوميرشال) | `nj-multimedia`: creative ∥ marketing crews → director + `nj-devil` → one owner stop (proposal + keyframe boards) → sound ∥ motion → `mm.py` / `frame_probe.mjs` gates → render; builds on `hyperframes`, `nj-writer`, `nj-music`, `nj-impact-copy` |
| Video, film, animation (not a commercial) | `nj-hyperframes` (entry point); a narrated style film from references: `nj-style-film` |
| Narration, voiceover | `nj-writer` § voice styles (`NARRATION.md` §11): Kore on Gemini 3.1 Flash TTS via OpenRouter, registered style from `voice-styles.json`, `voice_style_gate.py` before delivery; then `nj-voice-clean` (`nj-kit` `house_style.tts_engine`) |
| Cut recorded footage | faster-whisper transcript → Claude cut list → `auto-editor` / ffmpeg (`house_style.footage_cut`) |
| Scan a web app we own | ZAP baseline (zaproxy docker image), then Strix (Claude, `STRIX_TELEMETRY=0`, owned targets only) — `nj-security-review` § Scanning a live web app we own |
| Image to video | not available on this laptop; animate stills with HyperFrames / Remotion (`house_style.image_to_video`) |
| Music or SFX under a render | `nj-music` |
| QA automation | `nj-playwright-practices`, Playwright MCP, the project's own e2e skill |
| Jira: read / analyse a ticket, file Bugs, QA re-check, tracker | `nj-jira` |
| Jira ticket or open Bugs into runnable checks | `nj-jira-to-automation` |
| After testing a service / end of a work session: file Bugs + untestable Tasks + blocker, Done Tasks, outputs to QA, boss email AR+EN (سكّر الشغل، ارفع النتائج) | `nj-wrapup` |
| Create an automation-tests folder (portable, reports, PDF, Docker) | `nj-automation-suite` |
| Whole QA round: Jira -> notes -> walks -> Bugs -> re-check -> Docker | `nj-qa-pipeline` |
| An agent opens a browser window, in any project | `nj-agent-halo` |
| Any chart, dashboard, KPI row or report with charts | `nj-chart` |
| UI, design, theming | `frontend-design`, `ui-ux-pro-max`; check with the project's own deterministic gates (layout probe, contrast script, glyph coverage) and `nj-ui-guidelines` |
| UI with no set direction | name the defaults to avoid (e.g. cream background, italic accent words, "01/02/03" labels, monospace labels, pill buttons) and extend the list from the first result; never just "avoid a generic look" |
| Open creative choice left to the agent (name, idea, slogan, poster, visual style, layout), or "too generic / typical AI" | `nj-antialgorithm`: name the default first, move off it with a reason from the project; `seed.py` when the brief is thin, `moves.py` so the escape does not become the new habit. House rules win |
| Email, reply, "a message to send", Jira Bug / Task / comment text, Mattermost post, HTML preview of Bugs | `nj-drafter`: one tested shape per channel; its `draft_check.py` passes before the draft is shown |
| Captions, text cards, feature lists, pitch or summary copy | `nj-impact-copy` — bold anchor, separator, one true number |
| A website before it ships | `nj-site-audit` |
| SEO, keywords, indexing, search console, sitemap, hreflang, "audit a site for search" | `nj-site-audit` Group G (`scripts/seo_audit.py`, `lighthouse_local.py`, `keyword_ideas.py`); OpenSEO only when the owner explicitly asks |
| Social media (Instagram, X, YouTube, TikTok, Reddit…) | `agent-reach doctor`, then that channel; logged-out only, never its `transcribe`; Instagram = yt-dlp + local faster-whisper (`nj-kit` manifest `house_style.social_media`) |
| Work on the owner's other PC: control its desktop, mouse or apps from the laptop (اشتغل على الكمبيوتر، تحكم بجهازي) | `nj-employee`: commands over SSH first, screen control only when an app has no scripting; `clean.ps1` ends every task |
| Library docs | `context7` MCP — current, not remembered |
| Directing animation: shot brief, character acting, animatic, beat timing, Rive / Theatre.js direction | `nj-animation-direction` |
| Raise animations, illustrations or screens to a high bar, "art crew", "a crew on each one", "high-quality assets" | `nj-art-crew`: one crew per piece in its own worktree, the liked piece as the bar, off-screen self-review up to 3 rounds, a lead check of every variant |
| Before saying done, before a commit or merge, after a long or compacted session; a test that went green after the tests were touched; "did I break anything", "check my diff" (هل خرّبت شيئاً، افحص التعديلات) | `nj-anti-sabotage`: before-you-X checks, then `scripts/sabotage_check.py` on the diff (PASS/FAIL, file:line); paste its last line and every ACCEPTED line in the report |
| UI motion and UX laws: micro-interactions, hover/press feedback, timing, easing, hit areas, menus, reduced motion (حركة الواجهة) | `nj-ui-motion-laws` |
| Casting or engineering a TTS voice for a story or character | `nj-narration` (within the one-model voice rule) |
| Judging sound you cannot hear: pick SFX/music, check a mix or sync | `nj-sound-judge` |
| Untangle or restructure a whole codebase; dead code, needless links | `nj-untangle-codebase`, then `nj-refactor` for local cleanups |
| Work in the owner's own signed-in browser, "as me", not the test browser (استخدم متصفحي، لينكدإن بحسابي) | `nj-my-browser` (Instagram there is read-only); harvesting Instagram or Facebook stays with `nj-metabypass` |
| LinkedIn reach and real interaction: why a post got no comments, hook, ending, length, bait, Arabic posts, check a draft before posting, measure at 48 h (تفاعل، وصول، هوك، ليش ما حدا علّق، قبل النشر) | `nj-linkedin-reach` (evidence-tagged rules + `reach_check.py`); writing the post itself stays with the writer skills |
| Turn a topic, process or rules into a game people learn from (حوّل الفكرة إلى لعبة) | `nj-game-anything`: the swap test first, then its own folder |
| Port code or a whole app to Rust, or "would Rust help here?" | `nj-rust`: run `rust-anything analyze` first (it only reads); port a unit only when a profile shows the time is in our own code |
| Product launch: competitors, personas, pricing, go-to-market, landing copy | `nj-competitors`, `nj-personas`, `nj-pricing`, `nj-go-to-market`, `nj-landing-copy` |
| Which skill exists for a purpose | nj-kit `manifest.json` → `categories` (ten purpose groups) |
| Nothing fits | `skill-creator`, if the thing is worth keeping |

If a search turns up nothing usable, say so instead of pretending a generic
approach is a considered one.

## 3. Plan, and make the plan inspectable

Short, concrete, ordered. Name the checkpoint each step produces. A plan whose
steps cannot fail separately is not a plan.

## 4. Execute

Follow the plan; deviate out loud when reality disagrees. Verify as you go — a
build that "should work" has not been tested.

**An agent loop ends on a validator, not on a promise** (2026-11-23). The model
is probabilistic; the loop around it is code. "Don't stop until it's done" in a
prompt is a wish. When work is countable (5 files, 144 notes, 12 services),
write the expected set down before starting, and before the loop or run is
allowed to exit, a deterministic check compares what was done with that set
(files changed, rows written, tickets filed). A shortfall sends it back into the
loop with the missing items named ("3 of 5 done, still missing: d.ts, e.ts");
it never ends as "done". Same for subagents and workflows: the caller checks the
count, not the summary.

**Fewer round-trips, same safety** (2026-12-10). Most "half the tokens" claims
from shell-acceleration tools come from batching, and batching needs no new
tool. Every call costs a model turn, a process start and the guard hooks.
- **Chain related read-only commands in one shell call.** Use `a && b && c`, or
  `echo ---` between parts whose failures don't matter. Run a gate (test, build,
  check) on its own line and read its exit code; never pipe it into a ship step.
- **Send independent calls together** in one message (Read, Grep, Glob, shell).
- **Prefer the dedicated tools** (Read, Grep, Glob) to shelling out for `cat`, `grep` or `find`.
- **Read only what's needed:** grep first, then a targeted read with offset and limit.
- **Three or more commands that do not depend on each other's output:** one batch through `nj-one-terminal`
  (`one.py`), which shows the guard hooks the whole batch first and prints a short result per command.
- **Never route commands around the guard hooks** to save time. An MCP shell
  (fastsh and the like) whose commands skip the PreToolUse sabotage gate is
  refused, whatever it saves.
- **Start long-lived servers in the background** with their output redirected to a
  file, so an orphaned pipe cannot stall the call.

## 5. Review against the request, not against the work

Re-read what was asked and check each item off. Say plainly what was not done
and why. Report failures with their output; never round a partial result up.

**Consult the advisor before declaring done on non-trivial work** (2026-11-28):
`advisorModel: "claude-fable-5-2"` in user settings gives the session Claude Code's built-in
`advisor` tool (same subscription, no new service). Call it once before
committing to an approach and once before "done" on multi-step work, after the
result is saved to a file. Skip it on one-liners; `/advisor off` when usage runs
high. It reviews the session's reasoning; it is not a second check of a
machine's output.

**Verification the client would otherwise do is a gate in the pipeline, not a
courtesy** (session review 2026-09-17: a day that shipped unverified output came
back as 96 redeliveries against 16 deliveries, all faults a machine gate could
have caught in seconds). "Run once, no self-verification" turns off a *person*
re-checking a machine's output by hand; it does not turn off the machine gates —
a leak assertion, a delivered-copy check, a build's own refusal on bad input —
that are part of the single run.

## 6. Checkpoints

**A checkpoint is a file, not a message.** Any stage that took real effort leaves
an artefact the next stage reads, so a correction re-runs one stage.

- Documents: source → `.md` → styled HTML → PDF. Fixing wording re-runs the
  render, not the research.
- Video: script → storyboard → composition → render. The render is the expensive
  step and must never be where edits are made. A commercial adds the crew
  folders before the script (`nj-multimedia`: `creative/`, `marketing/`,
  `proposal/`, `boards/`, then `audio/` and `build/`).
- Voiceover: script file → audio. Keep the script; regenerate audio freely.
- QA: page objects separate from specs, so a selector fix is one file.
- Anything long: write it down before building on it.

Name where each artefact is when handing work back, so a revision request can
point at a stage. Before any checkpoint that is expensive to redo (a recording, a
filing, a long render), rehearse at the cheapest fidelity first. Inside
Nader's deliverable pipelines the Owner exception in `~/.claude/CLAUDE.md` governs
instead: one run, and one private rehearsal only when the pipeline itself is new or
changed (2026-09-29); the machine gates still run.

## Language

Arabic and English are both first-class. Match the language of the deliverable,
not of the conversation — a request in English can be for an Arabic document. For
bilingual work the pair is the unit: a fix to one side that leaves the other
stale is worse than the original error.
