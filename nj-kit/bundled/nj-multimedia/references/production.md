# Stages 4 to 7 and script.json

### 4 · Production: two crews in parallel

- **Sound crew** writes `audio/`. Narration manifest, then the nj-writer gates
  (`narration_check.py`, `voice_style_gate.py`), then **one voice call per
  line** (house voice, see the defaults below). The takes are then fitted
  deterministically: pauses tightened, then atempo up to the cap, then a start
  allowed to slide up to 0.15 s; never voiced again. Then the music bed (CC0
  library first via `nj-kit:nj-music`, ffmpeg synthesis as the fallback, never
  a music model), SFX on the storyboard's hit points, the mix at about −14 LUFS
  with the bed about 12 dB under the voice. Outputs: `timing.json` (start and
  end of each line, each SFX hit), `mix.wav`, `LICENCES.md`.
- **Motion crew** writes `build/`, one HyperFrames composition for every
  aspect and language (load `hyperframes`, `hyperframes-core`,
  `hyperframes-animation`, `hyperframes-keyframes`, `hyperframes-creative`).
  Each text and logo element that must sit on an axis carries
  `data-axis="center"` (or `left:<px>` / `right:<px>`) so the frame check can
  measure it. Captions are the spoken words, timed from `audio/timing.json`.
  On-screen supers are separate short graphic words. Build first against the
  storyboard times; once `timing.json` exists, sync to it.

### 5 · Review (machine first, then eyes, one fix round)

1. `npx hyperframes check` clean.
2. `node <SKILL_DIR>/scripts/frame_probe.mjs <build>/index.html --times <every beat key time> --font "NJ (Sans|Serif|Mono)" --out review/frames`
   Output: per-time PNGs, then FAIL on any element more than 1 px off its
   axis, any rendered face that is not the house font (Chrome's real platform
   fonts, not the CSS), Arabic on-screen text with tashkeel, tatweel, Persian
   letters, Latin `, ; ?` next to Arabic or Arabic-Indic digits, and any page
   error. It catches the fonts the CSS hides: the shipped English captions
   rendered in a fallback face that nobody had checked.
3. Snapshot strip every 2 s per aspect, with the contact sheet from
   `mm.py sheet`. Look at the sheets against `references/review.md` §A–B
   (static seconds, crowding, two hero accents, caption ghosting, frame 0 and
   the last frame designed).
4. The director writes `review/REVIEW.md`: PASS/FAIL per check with the frame
   time, the rule and the fix. The builder fixes once, re-snapshotting only
   the failed frames. `verdict: PASS` opens the render.

When the film must match a reference cut (a rebuild or a re-language), compare
with **foreground-weighted SSIM and side-by-side pair sheets**, never global
SSIM alone. A dark ground scored 0.957 while sizes, timing and states differed.

### 6 · Render

One render per deliverable, then
`PYTHONUTF8=1 python <SKILL_DIR>/scripts/mm.py probe out/<file>.mp4 --duration <s> --size 1920x1080 --lufs -14 [--pair out/<other-language>.mp4]`
(duration ±1 frame, size, fps, audio present, loudness, and pair parity
between language versions). A later fix to one beat re-renders that beat's
frame range and re-encodes. It never triggers a full re-render. An
audio-only change is a re-mux.

### 7 · Release kit

`release/`: a designed poster frame per deliverable (also used as the banner
or thumbnail), an `.srt` per language from the captions, a post description
that carries the source of every on-screen claim, and the files copied where
the owner asked (site, desktop). Commit the source (`build/`, `proposal/`,
`script.json`, `timing.json`, licences). Append one row to the project's
`LESSONS.md`: what the owner changed, why, and the fix for next time.

## script.json

```json
{ "length": 40.0, "lang": "en", "wpm": 150,
  "silences": [[9.5, 10.0]],
  "lines": [ { "id": "L01", "start": 0.4, "end": 2.1, "text": "Cannot reproduce. Closed.", "style": "story" } ] }
```
`film_wpm_max` (optional) lifts the whole-film limit of 90 (EN) / 70 (AR) for a talkier look.
Arabic: `"lang": "ar", "wpm": 115`, with `text` plain (as shown on screen) and
`tts` with full tashkeel (voice input only). Brand names stay Latin in both
(`QA Wrap`), and are spoken as in English.
