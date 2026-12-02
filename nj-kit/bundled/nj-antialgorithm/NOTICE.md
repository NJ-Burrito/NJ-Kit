# Notice: antialgorithm

This folder is a copy of [mankidev/antialgorithm](https://github.com/mankidev/antialgorithm) at commit dd4c56a, MIT licence. The licence text is in `LICENSE-antialgorithm`. Local changes: the skill name `nj-antialgorithm` and a shorter `description`. The body and the scripts are the author's, unchanged.

Left out of this copy: the README translations, `images/` (the showcase and graph pictures) and the author's plugin files.

Scan before import: `skillspector scan --no-llm` on exactly these files. Its one HIGH finding was "artifact not completely inspected" on `scripts/rough.py`, whose regexes for SVG paths and CSS selectors the static layer reads as obfuscated text. A read by hand found no network, exec or eval calls and no subprocess; the script reads one SVG and writes one. `scripts/check.py` calls `rsvg-convert` and `fc-list` with fixed arguments. `scripts/history.py` keeps recent seeds and moves in `~/.local/state/antialgorithm/history.jsonl` (override: `ANTIALGORITHM_HISTORY`).

`check.py` needs numpy and Pillow (`uv pip install numpy pillow`), plus `rsvg-convert` or `cairosvg`.
