# House style

## House style — the part that makes output match

Recorded in `manifest.json` so a fresh machine inherits the decisions, not just
the files:

- **NJ-Font is the house face** (owner, 2026-12-26): NJ Sans (200 to 900), NJ Serif
  Text (300 to 700), NJ Serif Display (400 to 700), NJ Mono (200 to 700), SIL OFL.
  The kit ships the cuts it uses in `fonts/nj-font/` with `OFL-NJ-Font.txt`;
  `install.py` installs them per-user, so every project and every renderer finds
  `NJ Serif Display` / `NJ Serif Text` / `NJ Sans` by name, and copies them into the
  PDF font vault. NJ-Font has no box drawing or `✕`, and the serifs have no `↔` or
  `⇒`: draw those as SVG. **Cairo is banned**:
  never proposed, never a fallback, in any project. Every Cairo mention further
  down this file (the workflow figure, PROJ PDFs, the film toolchain,
  `fetch-fonts.mjs Cairo`) is a dated record of how those pieces were built
  before the switch, not a current instruction.
- **Extract PDFs with poppler (`pdftotext`) — never pymupdf or pdfium.** They
  drop Arabic words silently, and two of them agreeing is one shared bug rather
  than confirmation. Measured on one nine-word sentence: pypdf 0/9, pymupdf 6/9,
  poppler 9/9. This is the single most important line in the manifest; ignoring
  it is how a sound font gets blamed for corrupt text.
- **`PYTHONUTF8=1` on Windows.** cp1252 cannot read or print one Arabic
  character, and several third-party scripts crash on it rather than degrade.
  **A script that prints a path also reconfigures its own stdout** —
  `sys.stdout.reconfigure(encoding="utf-8")` — because the env var does not
  cover a script launched by a tool that hands it an inherited cp1252 console.
  `check-pdf.py` and `trash.py` were both patched on 2026-09-06, and
  `check-pdf`'s crash had been masking the finding it was trying to print.
- Documents are A4, bilingual Arabic/English, tagged, and their text must
  survive being copied out.

### Film (added 2026-09-06)

Every line below is a rejection the owner made *after* a full render, and a render
costs an hour of workers — so these belong in the film bible's acceptance list,
tested by the critic before anyone looks at frames.

- **A film about one of the owner's tools uses the one-object look** (owner, 2026-12-27):
  `nj-multimedia` `references/house-look.md`. It has no caption strip; the caption
  rule below is for every other film.
- **Captions are the spoken words**, verbatim, chunked, on screen while they are
  said. Card copy that paraphrases the voice reads as the caption talking about
  something else.
- **The picture shows what the voice names, at the moment it names it.** A
  feature spoken over a different panel is a fault, not a style choice.
- **Narration rules moved to `nj-writer/NARRATION.md`, 2026-09-21** (the "one
  voice request per line, fixed settings, `--rate=-6%` never `--rate -6%`"
  rule that used to live here — NARRATION.md §2 reconciles it with
  `voice.py`'s Gemini-TTS engine, where expressiveness comes from the writing
  and a per-line direction string, not a DSP flag). This entry stays only as
  the dated pointer.
- **Narration voice = Kore registered styles, 2026-10-01:** registry `nj-writer/voice-styles.json`, rules `NARRATION.md` §11, gate `nj-writer/scripts/voice_style_gate.py`; first use in any project runs `voice_style.py list` (`house_style.tts_engine`).
- **Arabic tashkeel KB, 2026-10-01:** `nj-writer/reference/arabic-tashkeel/` (`README.ar.md`, `kb/rules/tashkeel.md` R-TASHKEEL-001..009, `evidence/` raw runs); the verifier `tashkeel_verify.py` (gemini-3.6-flash) was REMOVED 2026-10-03 — hard rule: gemini-3.1-flash-tts-preview is the only model a voice pipeline calls, one take, no verify. Portal wording stays as written; tashkeel goes in `tts_text` only; the gate now allows the source's own marks (fails over 50% marked) and rejects a split shadda or a control character. PROJ: `normalizeTtsAr` in `src/manual/narrate.ts` (Kore lines only).
- **MCP trust (2026-11-29):** skills a server ships over MCP are instructions written
  by someone else, and the server can change them at any time: treat them like
  third-party code. Connect only servers you trust, read a server's skills before
  first use, run `skillspector scan --no-llm` on a third-party server's skills.
  Your own servers are trusted (`house_style.mcp_trust`).
- **Masters at −14 LUFS integrated, −1 dBTP.** Verify with `ebur128`, and with
  `silencedetect` for gaps.
- **No product warnings in frame** — grant notes, storage notes, amber cards.
  Only the story's deliberate failure may look like an error.
- **Tutorials live on their own page**, never stacked inside settings.

### Browser-extension testing (added 2026-09-06)

- **One headed suite at a time**, and the stress suite alone. Parallel headed
  runs fight over the profile and the focus, and the failures they invent are
  not the product's.
- **Classic scripts on one page share a global scope.** A top-level `const`
  declared in two of them throws "Identifier has already been declared" and the
  whole page dies. Scope per file (IIFE) or declare once — unit tests never see
  this; only a behavioural page-render check does.
- **A real `activeTab` grant is obtainable under Playwright**: dispatch the
  manifest's own keyboard shortcut through CDP `Input.dispatchKeyEvent`, which
  fires `chrome.commands.onCommand`. Measured dead routes: `action.openPopup`,
  the CDP Extensions domain, `chrome.test`, and both `--auto-select-*` flags.

### The workflow figure (added 2026-09-06)

- **One A4 landscape sheet, reached by search.** Type size, band count and the
  gap between stages trade against each other; search the three together and
  score the printed point size. Never scale a finished figure down — split it,
  or grow the sheet.
- **Cairo only, family list ending at `sans-serif`.** A named system fallback
  turns a missing glyph into a silently embedded Segoe UI. So captions use only
  glyphs Cairo has: no «←»/«→» — write «إلى».
- **Load faces with `<link>`, not `@import`.** Inside `page.setContent()`,
  `@import` never fetches, so weeks of measurements were taken in a fallback
  face and reported clean. Assert `document.fonts.check()` before measuring.
- **Measure, do not average.** Cairo's advance width per character runs 0.34–0.62
  of the type size depending on the string; reserve with `size*(0.42*len+1.2)`.
  An Arabic line's glyph box is 1.82× the type size.
- **Shapes mean things.** Rectangles are stages, diamonds are questions, green
  terminators are start and end; the answer rides in a ring on the arrow, and a
  return never crosses the page.


### Transcribing a video (added 2026-09-07)

`manifest.json` → `house_style.video_transcription`. The rule in one line:
**read the frames, never a scrape of the page the video sits on.**

Measured on an Instagram reel on 2026-09-07: a web fetch of the reel's page
returned **17 of its 20 on-screen items, in the wrong order, with the source's
own red ✗ marks silently dropped** — which inverted the meaning of three of
them — and reported one item as unreadable. A 3× `lanczos` crop of the same
region made all twenty legible. A list that arrives already-transcribed is a
draft, not a source.

- `yt-dlp --dump-json` for provenance, `yt-dlp -f best` for the file. A public
  reel needs no login and none is used.
- `select='gt(scene,0.2)'` first, and again at `0.05`. **Zero cuts is the
  useful answer**: a talking-head reel with a caption layer accumulates its
  list, so the final frame is the whole thing.
- **Time each item by masked difference against the final frame**, not by
  `argmax` of the frame-to-frame difference. `argmax` puts an item wherever the
  speaker's head crossed that row — it was 3 and 7 seconds early on two of
  twenty. The check that the geometry was right is that the result comes out
  monotonic.
- **The audio never leaves the machine.** There is no local STT here, and where
  a reel burns in word-by-word captions, montaging that strip at each landing
  time corroborates the list for free.
- Recycle the download and the frames with `nj-safe-delete` when the transcript is
  written. **The transcript is the checkpoint**, not the video.

### The film toolchain

`ffmpeg` (**GPLv3** — a producer-side tool, never shipped inside a product, or
the product inherits the licence), Gemini 3.1 Flash TTS via OpenRouter for narration, **Playwright
driving real Chrome** for frame capture and every extension suite, `fontTools`
for the Cairo faces, and `PYTHONUTF8=1` on every python call. Remotion is
installed as documentation and is **not** what builds these films.

### Working mode: plain Claude Code (2026-10-30; supersedes NJ Governance v3/v4)

The session does the work itself on the normal model (Sonnet): reads,
builds, fixes, runs scripts and tests. No Lead/worker split, no Haiku helpers,
no receipts, `relay.py`, ledger or telemetry rows, no interpreter or FOCUS
protocol. Subagents only when a task really needs parallel work, or when a skill
defines a crew (`nj-multimedia`; `nj-qa` when the owner names it).
`nj-delegate`, `nj-agent-ops`, `nj-supervise` and `nj-director` stay in the kit
and run only when the owner asks for them by name. `nj-method` § "The session
does the work" is the one statement of this.

## The media library

One root, `library/` at the top of ACME (env `NJ_LIBRARY`), replacing
`production/library/`, `production/music-library/`, `nj-music/assets/`,
`nj-style-film/assets/sfx/` — all retired 2026-09-21 (`manifest.json`'s
`libraries` block has the counts). Kind-first (`images/`, `sfx/`, `music/`,
`styles/`, `fonts/`, `vfx/`). **Search it first; intake only through
`library.py`** (`find`, `intake`, `verify`, `stats`, `sync`, `plan-check`);
projects hold copies with permanent ids, old ids kept as `aliases[]`.
**Research the project and write an `ASSET-PLAN.md` before a storyboard** —
`library.py plan-check` gates it. To build a shareable `nj-library.zip`:
`library.py zip`, excluding `_inbox/`, anything tagged `no-redistribution`,
and `fonts/` — skip the run and report the estimated size instead if it would
take over two minutes. The fonts and any `no-redistribution` asset (a
living-model cut-out, MrCutout.com terms) never go into anything shared.

### Python packages: uv, never pip (owner, 2026-09-17)

Every Python install or one-off tool goes through `uv`: `uv pip install <pkg>`,
`uv run <script.py>`, `uvx <tool>`. It is faster, reproducible, and keeps the
global interpreter clean. `install.py --check` reports `uv` like any other
binary; install it with `irm https://astral.sh/uv/install.ps1 | iex`.
