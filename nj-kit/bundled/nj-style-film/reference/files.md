# Files in this skill

## Files

- `templates/PROJECT.md` — the intake form; copied into every project, filled per project
- `templates/STYLE-DNA.md` — the strict shape of stage 2
- `templates/STORYBOARD.md` — the strict shape of stage 3, nine fields including `Material`
- `reference/hyperframes-contract.md` — the rules that fail a first build
- `reference/run-log.md` — the first run, timed, with what it cost and why
- `scripts/gate.py` · `scripts/intake_check.py` · `scripts/cues.py` · `scripts/ref_sheets.py` — run, do not read
- `scripts/stage_hf.py` — run once, right after `hyperframes init`; stages gsap.min.js + mix/voice/words.py into the project
- `scripts/voice.py` · `scripts/words.py` — only for a new narration; copied into the project (by `stage_hf.py`), run once
- `scripts/bed.py` · `scripts/mix.py` — the generated bed, the mixer, six legacy generated house sounds (no licence to clear, `%NJ_LIBRARY%/sfx/` post-cutover); category-matched SFX now come from `%NJ_LIBRARY%/INDEX.json` (`library.py find --alias <old-id>` resolves an old seed id, CC0, per-file provenance), gated by `nj-music/scripts/sfx_check.py`
- `templates/film.html` · `templates/build.py` · `templates/bed.cues.json` — the two-aspect film, worked: copy, then replace the scenes
- `evals/scenarios.json` — four scenarios to run a FRESH agent through before trusting a change to this file
- `reference/motion-engines.md` · `templates/manim_scene.py` · `templates/theatre_scene.html` ·
  `templates/theatre_author.html` · `templates/remotion/` — the per-scene engine choice (GSAP + SVG,
  Manim, Theatre.js, Remotion + Tailwind), faults each one hit, and licence limits

Needs on PATH: `python`, `ffmpeg`, `ffprobe`, `node`/`npx`; `yt-dlp` only for a URL reference;
`manim` (`uv tool install manim`) only for `[engine: manim]`; `npx esbuild` (fetched on
demand) to bundle `@theatre/core`/`@theatre/studio` to browser ESM for `[engine: theatre]`;
one `npm install` inside `<project>/remotion/` for `[engine: remotion]`.
