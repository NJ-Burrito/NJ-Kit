---
name: nj-style-film
description: 'Builds a narrated kinetic-typography film in a style taken from supplied references, rendered with HyperFrames. Use for make a video like this reel (selling films: nj-multimedia). فيديو بنفس الستايل'
---

# Style film: references in, film out, no wandering

A narration and a look go in. A rendered film comes out. The process is fixed,
every stage leaves one file, and the list of things this skill does NOT do is
longer than the list of things it does.

Read [reference/run-log.md](reference/run-log.md) before changing this skill. Report where this is still wrong.

## The contract with the person who asked

1. **Seven stages, in order, one output file each.** Before EVERY stage run the
   gate and obey it — exit 1 means do not start:
   `PYTHONUTF8=1 python <SKILL_DIR>/scripts/gate.py <project> <stage>`
   Copy the checklist below into your first reply and tick it as you go.
2. **One estimate, given once**, read off the budget table. Never re-estimate
   unless a stage has failed, and then say which stage and why.
3. **Two questions at most**: missing REQUIRED intake slots (stage 0), and
   storyboard approval (stage 3). Everything else has a fallback written into
   the form. Use the fallback, record it, keep moving.
4. **A message that is a different job goes in `PARKED.md`.** Answer it in one
   line ("parked, after delivery"), append it, continue. Do it after stage 6.
   Only the literal word **now** from the user interrupts the film.

```
Style film progress:
- [ ] 0 intake     PROJECT.md filled, scripts/intake_check.py exits 0
- [ ] 1 cues       CUES.md from scripts/cues.py
- [ ] 2 style      STYLE-DNA.md (template, strict)
- [ ] 3 storyboard STORYBOARD.md, approved or approve: auto
- [ ] 4 build      hf/index.html, `npx hyperframes check` passes
- [ ] 5 look       `python scripts/gate.py <project> 5` GO, one snapshot run, contact sheets read, faults fixed once
- [ ] 6 deliver    `python scripts/gate.py <project> 6` GO, the MP4 exists on disk, path + duration reported
```

No stage 6 GO without stage 5's contact sheets on disk (devil #2). Each `GO`
line carries elapsed-since-previous; delivery timings are a `grep`, never recalled.

## Budgets

The word comes from `budget:` in PROJECT.md (default `normal`). Tool calls are
a runaway cap, not a target. **At a ceiling: stop, report what is left, ask.**

`scripts/cues.py` scales the time estimate by scene
count and prints the sentence to say; you do not compose one. `cheap` and
`best` are still unmeasured ceilings, not promises. The gate writes
`STAGES.log`: the delivery note's timings are read from it, never recalled.

| | cheap (unmeasured) | normal (measured twice) | best (unmeasured) |
| --- | --- | --- | --- |
| reference images read | ≤ 3 | ≤ 6 | ≤ 10 |
| asset sourcing attempts | 0 — fallback at once | ≤ 2 queries | ≤ 6 queries |
| skills read beyond this one | `hyperframes-core` only | + `hyperframes-animation` | + `hyperframes-creative` |
| `check` runs | ≤ 3 | ≤ 4 | ≤ 6 |
| snapshot runs / sheets read | 1 / 2 | 1 / 2 | 2 / 4 |
| renders | 1 | 1 | 2 |
| workers | 0 | 0 | only if > 8 scenes, 2–3 scenes each, one wave |
| engine-tagged scenes | none | outside cap, per tag (`motion-engines.md`), own `GO engines` row | outside cap |
| total tool calls | 40 (unmeasured) | 116–132 measured | 120 (unmeasured — likely low, see left) |

A `production/library` lookup is not a sourcing attempt — never counted (devil #1e).

## Before stage 0 — only when there is no narration yet

With no narration yet, read [reference/new-narration.md](reference/new-narration.md) before stage 0. `nj-writer/scripts/narration_check.py` must PASS before `voice.py` is called, and `voice.py` is run once.

## Pre-stage — engine installs (optional)

When PROJECT.md § 10 names `engines:`, run the installs in `reference/motion-engines.md` once, before stage 0.

## The house finish — every film, unless PROJECT.md § 7b says otherwise (owner, 20 Sept 2026)
**Read [reference/house-finish.md](reference/house-finish.md) before stage 1 of every film.** Its rules are defaults, not options.

## Stage 0 — intake (LOW freedom)

```bash
cp <SKILL_DIR>/templates/PROJECT.md <project>/PROJECT.md      # if absent
PYTHONUTF8=1 python <SKILL_DIR>/scripts/intake_check.py <project>/PROJECT.md
```

Fill every slot you can from the user's message **and nothing else** — do not
go looking through the repo for a better answer than the one you were given.
Exit 1 lists the REQUIRED slots still empty: ask for exactly those, in one
message, then stop. Exit 0: go on. The estimate comes from stage 1.
A slot marked `fallback:` that is empty is NOT a question. Use the fallback and
write one line under `## Fallbacks used`.

## Stage 1 — cues (LOW freedom)

```bash
PYTHONUTF8=1 python <SKILL_DIR>/scripts/cues.py <srt> > <project>/CUES.md
```

CUES.md ends with an `ESTIMATE` line and a `FILM ENDS` line (voice.py's
`END_TAIL`, so the two never disagree — devil #10). **The estimate: quote it
once, never give another.**
No SRT: `npx hyperframes transcribe <audio>` once, then the script. The voice
track is never re-timed, re-voiced or re-cut by this skill. Every time in every
later file is this clock. `gate.py <project> 2` fails past ±10% drift between
`FILM ENDS` and PROJECT.md's `length_seconds` — while changing a line is still
free, not at delivery (devil #3).

## Stage 2 — style DNA (MEDIUM freedom)

For a video reference, do not watch it frame by frame:

```bash
PYTHONUTF8=1 python <SKILL_DIR>/scripts/ref_sheets.py <video-or-url> <project>/ref
```

It prints which sheets to read. Read those and the stills, within the image
budget. Fill `templates/STYLE-DNA.md` **exactly** — six DNA sections, then the
word table. Extract rules, never copy a frame. The user's standing rules
(PROJECT.md § house rules) outrank the reference wherever they collide; say
where they did.

If PROJECT.md names `style: <name>`, read its rule in `reference/hyperframes-contract.md` before `ref_sheets.py`.

**Then judge whether this style can be built at all**, before a storyboard is
spent on it. The build is one HTML page of DOM, SVG and GSAP:

| verdict | the style is… | what happens |
| --- | --- | --- |
| `BUILDABLE` | flat, typographic, UI-led, geometric, cut-paper with drawn props | go on |
| `BUILDABLE WITH ASSETS` | photo collage, illustration-led, texture-led — the look lives in supplied images | go on only if slot 1 is filled; else say, in one line, that it will ship DRAWN and look flatter, and go on |
| `NOT IN HTML` | 3D, fluid or particle simulation, character animation, photoreal, footage-led | **stop.** Say what it would take instead. The gate refuses stage 3. |

Write the verdict as a line `FEASIBILITY: <verdict> — <reason>` in STYLE-DNA.md.

**Before the storyboard gate**, when `material_needs[]` is non-empty, follow the material steps in [reference/hyperframes-contract.md](reference/hyperframes-contract.md); run `python %NJ_LIBRARY%/scripts/library.py plan-check <project>/ASSET-PLAN.md --lang ar|en` and refuse to proceed on FAIL. No candidate goes to `PARKED.md`, never a silent DRAWN.

## Stage 3 — storyboard (MEDIUM freedom)

One block per scene, `templates/STORYBOARD.md`'s nine fields (`Material`:
manifest ids or `DRAWN: <reason>`), times from CUES.md, window start-to-next-
start. `gate.py <project> 3` prints the PACE line; copy it. Then, unless
`approve: auto`:

> Storyboard at `<path>`. Notes before I build? "go" builds it as written.

**The engine is chosen at stage 3, per scene, and nowhere else.** No tag means HTML + GSAP. Before tagging a scene `[engine: svg|manim|theatre|remotion]`, read [reference/motion-engines.md](reference/motion-engines.md).

## Stage 4 — build (LOW freedom on structure, HIGH on drawing)

Read `hyperframes-core` (SKILL.md body only) and `reference/hyperframes-contract.md`
— the second is the list of failures the first run actually hit. Then:

```bash
npx hyperframes init hf --non-interactive --example=blank --skill=general-video
```

**Straight after `init`, write `hf/BRIEF.md`** with `workflow: nj-video`,
`flow: automation`, `storyboard: no`, and the message, aspect, language and
length from PROJECT.md.
Do not invoke `/hyperframes` or `/nj-video`; you are already
past everything they would ask.

- ONE `index.html`, scenes as `<section class="clip scene">`. Sub-compositions
  only under `budget: best`. The lint warnings about file size are accepted.
- Straight after `init`, run `python scripts/stage_hf.py --project <project>`
  (idempotent, re-runs safely) — it copies `templates/vendor/gsap.min.js` to
  `hf/assets/gsap.min.js` and `scripts/mix.py`/`voice.py`/`words.py` into the
  project root, and logs a `STAGE assets` line in `STAGES.log`. Never hot-link,
  never fetch at render; GSAP loads from `hf/assets/gsap.min.js`, never a CDN
  URL. Gate: `check_no_hotlinks` in `gate.py` fails a built page with an
  `http(s)://` URL outside a comment.
- Every clip and picture carries an `id`.
- `npx hyperframes check` until it passes. Fix what it names; do not redesign.

## Stage 5 — look, once

One `npx hyperframes snapshot --at <one time per scene>`; read the contact
sheets it writes, not the frames. List the faults, fix them in one edit pass,
run `check` once more. Do not take a second look under `cheap` or `normal`.
Also write each scene's `data-hero` box to `snapshots/hero-boxes.json`
(id/x/y/w/h) via `scripts/hero_boxes.mjs` (Playwright, headless, seeks the
master timeline to each scene's hero-hold time per
`reference/hyperframes-contract.md`) and run `scripts/hero_check.py` per scene
(choreography.md #2); `gate.py`'s `check_hero_gate` fails a scene with no
`data-hero` element, a missing `hero-boxes.json`, or a scene absent from it —
run before stage 6, not merely documented (hole 4, rehearsal-0921).

### Stage 5b — score the stills against the brief (one gate, same single run)

The contact sheets above are scored, not just read: write
`snapshots/score.md` with one row per scene, a 1-10 score against each line of
the director's brief (skeleton in `reference/hyperframes-contract.md`), and the three worst faults of the sheet. Any score
under 8 is fixed in the same one edit pass, before the full render. This is a
model gate on stills inside the single run, never a second human look and never
a second snapshot pass: score once, fix once, render. Faults still under 8 after
the fix go in PARKED.md and the report.

## Stage 6 — deliver

```bash
npx hyperframes render --output ../<name>.mp4
```

Foreground. **A render is judged by the file, never by the log**: `ls` the MP4
and `ffprobe` its duration and streams. If you ran it in the background and the
log is empty, look for the file in `hf/renders/` before you do anything else.
Report: path, size, duration, what was NOT checked (sound, sync by ear), which
fallbacks were used. Then `PARKED.md`, if it has anything in it.

## Not in this process

Each of these happened on the first run or nearly did. None is allowed without
the user asking for it by name:

- hunting for a better source file than the one named in PROJECT.md
- more asset-sourcing attempts than the budget row allows
- reading a skill, doc or web page not named in the budget row
- fixing, refactoring or committing anything outside `<project>/`
- a second estimate, a progress essay, or a cost lecture — one line if asked
- a second render "to be safe"; a second snapshot pass under `normal`
- inventing on-screen words the narration does not say (unless PROJECT.md allows)
- spawning workers under `cheap` or `normal`
- installing anything after stage 0; signing in to anything; if a sign-in is missing, use the fallback
- `git checkout -- .`, `git stash`, or any repo-wide git command while a film is in flight

## Files

Read [reference/files.md](reference/files.md) for what each template and script is for and which tools must be on PATH.

