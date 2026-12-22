# Stages 1 and 2: research and direction

### 1 · Research: two crews in parallel

Launch both in one message. Use the briefs in `references/crew-briefs.md`:
fill the `{…}` slots and paste them as written. Each crew plays several roles
and writes one section per role.

- **Creative crew** (creative director, motion designer, graphic designer,
  sound designer) writes `creative/`. Before writing anything it breaks each
  reference video down **measured**: cuts per second, an ease per object type,
  colours sampled from frames, music BPM, and hit points with timestamps
  (`watch` skill or ffmpeg frames). It then studies the owner's own work
  (portfolio, sites, posts) for signature moves. Outputs: `style-dna.md`
  (8–12 named techniques, each with its reference timestamp), `palette-type.md`
  (tokens with contrast computed, the house type scale, the grid),
  `visual-metaphors.md` (10+ drawn metaphors, each with beats and how to build
  it) and `sound.md` (BPM, bar count, drop, resolve, SFX palette).
- **Marketing crew** (strategist, copywriter, brand marketer, audience
  researcher) writes `marketing/`: `positioning.md`, `story.md` (three acts),
  `scripts.md` (three distinct options with a recommendation) and `cta.md`.
  It also writes **`claims.md`**: every factual line that may be spoken or
  shown, with its source (a file:line in the product repo, or a URL with the
  date fetched). A claim with no source does not reach the script. The
  reference run's strongest beat ("ASKED FOR SINCE 2008") came from a sourced
  Jira ticket, and its weakest risks ("one press installs it", "always
  recording") were caught here.

### 2 · Direction, then the devil

The **director** crew merges the two folders into `proposal/`:
`PROPOSAL.md` (1–2 pages: concept name, why the old film failed if there was
one, tone, key techniques with their reference timestamps, the storyboard
table, a self-check against the brief), `storyboard.md` (per beat: elements,
lead move, ease, depth, palette tokens, grid positions, hit points; the times
sum exactly to the length) and `script.json` (format below). Every conflict
the crews flagged is settled in writing with the line that replaces it.

Then run **`nj-kit:nj-devil`** on the proposal (objections ranked by risk, each
with its cheapest test) and write `proposal/DEVIL.md` with the director's
answer to each objection. This replaces the owner's first round of notes. In
the reference run, every note the owner gave after the render (a misaligned
byline, "ree" instead of "free", a boxed logo, a stray mark in the logo) could
have been caught here or in stage 5.

**Fit gate, before any voice call:**
`PYTHONUTF8=1 python <SKILL_DIR>/scripts/mm.py fit <project>/proposal/script.json`
It checks every line's estimated spoken length against its window, using the
language's target wpm (EN 150, AR 115) plus 0.4 s per internal full stop,
and checks the whole film's pace. A FAIL is fixed in the words now, while that
is free. In the reference run, line 1 was voiced too short for its window and
had to be voiced again, which the one-take rule forbids.
