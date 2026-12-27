---
name: nj-multimedia
description: 'Produces commercials, launch and promo films agency-style: crews, one storyboard, owner approval, motion and sound. Use for any video made to sell; not for manuals or task tutorials (nj-usermanual, nj-style-film). إعلان، فيديو ترويجي، كوميرشال'
---

# NJ-MULTIMEDIA: a crew that makes commercials

This skill turns a product into a 30–60 s commercial that looks like it came
from a motion-design studio. It is the method behind the QA Wrap commercial
«Cannot Reproduce → Proof Attached» (2026-10-23), which the owner accepted
after he had rejected a screenshot film as "unacceptable". This version keeps
what made that film good and adds the fixes for what went wrong, both then and
in the 2026-11-10 rebuild (`references/lessons.md`).

**What made it good** (keep all five):
1. **Separate minds, one owner for each.** A creative crew and a marketing crew
   work in parallel, each with real research. A director then merges them and
   settles every conflict in writing. No single agent invents both the look and
   the message.
2. **A story, not a feature list.** The film shows one pain the viewer already
   knows. Every feature then appears as a step in one rescue, and the ending
   answers the opening (a bookend).
3. **Drawn, not captured.** There are no screenshots or screen recordings.
   The value is shown through graphic metaphors on one continuous stage that
   is always moving.
4. **Measured craft.** Each technique comes from a reference with a timestamp.
   The music has a set tempo and a drop on a beat. Grid alignment is checked to
   1 px by script.
5. **Every file is a checkpoint.** Each stage leaves files the next stage
   reads, so a revision re-runs one stage, not the film.

**The default look (owner, 2026-12-27): the one-object film.** Read
[references/house-look.md](references/house-look.md) before stage 0 of any film about one of the owner's tools, reels
included: one product object carries the film from frame 0 to the logo, few words, a drop on the bar line, one beat-locked
montage, features shown as visible changes. Where it and `craft.md` differ, it wins.

## Stages (each one leaves files, and a gate checks them before the next)

Run the gate before every stage. Exit 1 means do not start:
`PYTHONUTF8=1 python <SKILL_DIR>/scripts/mm.py gate <project> <stage>`

```
NJ-MULTIMEDIA progress:
- [ ] 0 intake      BRIEF.md complete                       (mm.py init, then fill it)
- [ ] 1 research    creative/ + marketing/ (parallel crews)  claims.md has a source per claim
- [ ] 2 direction   proposal/ PROPOSAL, storyboard, script.json, DEVIL.md; mm.py fit PASS
- [ ] 3 boards      boards/ one keyframe per beat per aspect + APPROVAL.md "approved:"  ← the one owner stop
- [ ] 4 production  audio/ (sound crew) ∥ build/ (motion crew); timing.json drives the build
- [ ] 5 review      frame_probe.mjs PASS, contact sheets read, review/REVIEW.md "verdict: PASS"
- [ ] 6 render      out/*.mp4, mm.py probe PASS for each, pairs match
- [ ] 7 release     release/ poster, SRT, description with sources; source kept; LESSONS.md row
```

`mm.py init <project>` creates the layout and copies `templates/BRIEF.md`.
The project folder lives **inside the product's repo** (e.g.
`<repo>/film/<film-id>/`), not in a git-ignored scratch folder. The
2026-10-23 HyperFrames source was lost that way and had to be rebuilt by
eye a month later. Keep the source; ignore only the heavy outputs
(`out/`, `audio/*.wav`, renders).

### 0 · Intake

Fill `BRIEF.md` from the user's message, the product's README or changelog,
and its site. Required: the product, the audience, the length, the
**deliverables matrix** (aspects × languages, e.g. 16:9 + 9:16 × EN + AR),
references (videos, sites, the owner's past work), what to emphasise, the
call to action and the end-card lines. Missing required slots go in **one**
question. Everything else has a written fallback in the template.

Decide the deliverables matrix now, not after the master ships. In the
reference run, 9:16 and Arabic were added afterwards and cost a third
production round plus a month of parity fixes. One composition must serve
every aspect (layout variables, never a crop) and every language (RTL
mirroring, an Arabic line map in the script).

### 1 and 2 · Research, then direction

Read [references/planning.md](references/planning.md) before stage 1 or 2: the two parallel crews, `claims.md` (a claim with no source never reaches the script), the proposal, the `nj-devil` pass and the `mm.py fit` gate that must PASS before any voice call.

### 3 · Boards, the one owner stop

The motion crew builds **keyframe boards**: one still per beat at its key
time, in each aspect, with Arabic mirrored. They go in `boards/` (cheap
HyperFrames stills or `npx hyperframes snapshot` of a first-pass layout).
Show the owner `PROPOSAL.md` and the boards together in one message, with the
script in full. He approves once; record `approved: <date> <who>` in
`APPROVAL.md`. In the 2026-11-10 run, boards reviewed before rendering caught
layout faults that a text-only proposal could not show.

When the owner has delegated decisions ("you decide"), the director approves
and writes the reason in `APPROVAL.md`. The gate accepts either.

### 4 to 7 · Production, review, render, release

Read [references/production.md](references/production.md) before stage 4: the sound and motion crews (one voice take per line, never voiced again), the review gates and the single fix round, the render probe, the release kit and the `script.json` format.

## House defaults (Nader's machine; change them in BRIEF.md § overrides)

| Rule | Value |
|---|---|
| Voice | Kore, `google/gemini-3.1-flash-tts-preview` via OpenRouter, a style per line from nj-writer `voice-styles.json`, **one take per line**, no transcriber, judge or other model |
| Look | the one-object film (`references/house-look.md`) unless BRIEF.md § look says otherwise |
| Pace | EN 150 wpm; AR 110–120 wpm inside a line; over the whole film at most 90 (EN) / 70 (AR); atempo fitting with a cap of 1.7×, no re-voice |
| Type | NJ-Font only (Serif Display headlines, Sans/Serif Text body); Cairo banned; house sizes −2 |
| Ground | dark, never pure black; a light ground is allowed in the montage and interface beats; colour means a state (failure / user action / success) |
| Captions | one-object film: no caption strip, the type is the picture, `.srt` in the release kit. With `captions: burned` or another look: the spoken words exactly, at most two lines, ≥ 0.3 s per word, never straddling a beat change |
| Truth | no real client data; neutral tiles for third-party logos; every number sourced in `claims.md` |
| Crew model | the session's working model; the 2026-10-23 reference run used Opus 5.5 for every crew |
| Browsers | own throwaway profile, headless for checks, closed by whoever opened them |

## Files

- `references/crew-briefs.md`: the six crew briefs, ready to fill.
- `references/web-hero.md`: the film as the top of a website or README: files, page text on the film's clock, phone, checks;
  `scripts/range_server.cjs` serves the page locally so scenes can be jumped to.
- `references/house-look.md`: the default look, measured from the owner's chosen reel: rules, sound, time profile, pre-board test.
- `references/craft.md`: directing, motion grammar, pacing, sound and
  Arabic rules (shot sizes, eases per object type, the 40 s pacing profile).
- `references/review.md`: the animatic and render checklists.
- `references/lessons.md`: what the reference runs got right and wrong, and
  which stage fixes each.
- `templates/BRIEF.md`: the intake form with fallbacks.
- `scripts/mm.py`: `init`, `gate`, `fit`, `probe`, `sheet`, `selftest` (stdlib + ffmpeg).
- `scripts/frame_probe.mjs`: seeks the composition and checks frames, the
  1 px axis, rendered fonts and Arabic text (needs `playwright`).

## Not in this skill

Manuals, staff guides and single-task tutorials (a manual pipeline,
nj-style-film). Screen recordings of the product. Music-generation models.
More than one owner stop before the render, unless the owner asks.
