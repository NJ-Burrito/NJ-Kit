# New narration: word times and captures

The stages assume a voice track. When the user asks for a NEW narration, make
it first, in this order, and then start stage 0 as usual:

0. Fill `nj-writer/templates/NARRATION-BRIEF.md`, run
   `PYTHONUTF8=1 python nj-writer/scripts/narration_brief.py <brief.md>` for
   the tailored rule sheet, write the script, then
   `PYTHONUTF8=1 python nj-writer/scripts/narration_check.py <script> <brief.md>`
   — it must PASS before `voice.py` is called. Narration rules (wpm, pauses,
   pitch, delivery, the direction string `voice.py` reads) live in
   `nj-writer/NARRATION.md` — the only narration guide, not restated here
   (moved 2026-09-21).
1. Words: invoke `nj-writer`. It leaves `beats.json` (its density table must PASS) and `NARRATION.md`.
2. Voice and SRT: copy `scripts/voice.py` into the project and run it once. It reads `beats.json`,
   voices each line (Gemini TTS through OpenRouter, key read from `~/.config/qa-wrap/openrouter.env`,
   never written), and writes `narration.wav` and `narration.srt`. A long take pushes the next line; it never cuts one.

3. Word times: `scripts/words.py` writes `words.json` from the pauses in each take. It needs no
   speech recogniser (whisper is often absent). Word-by-word type is popped from these times
   ONLY when a scene's Typography Animation names it, not by default (devil #8); `gate.py`
   stage 5 warns if `words.json` exists unreferenced in the built page.
4. Captures the narration names and that do not exist: shoot them once, at 2x, in the theme the house
   rules name, BEFORE the storyboard, so the storyboard describes pictures that exist.
   A changed narration means re-shot captures: never dress old pictures in new words.
