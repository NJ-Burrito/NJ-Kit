# Source

[MengTo/Skills](https://github.com/MengTo/Skills) at commit `e822e1e038c94172ed35ecf986c81249795bb7a8` (2026-12-21), MIT, (c) 2026
Meng To; the licence text is `LICENSE`. Imported 2026-12-22. Frozen copy: refresh with `scripts/recipes.py import`.

**Taken:** the folders `ui`, `web-design`, `3d` and `illustration`, 190 recipes, their text and small code files.

**Changed:** each `SKILL.md` is named `RECIPE.md` so it does not load as a skill of its own; links to files left out point at the
author's repository at the commit above. `SKILL.md`, `index/` and `scripts/recipes.py` are written here. Recipe text is unchanged.

**Left out:**

- Demos, pictures, videos, fonts and files over 60 KB (their licences differ, or they are vendored libraries).
- `image-to-code` and `generate-ledger-logo-register`: they only work with a paid image model.
- Every other upstream folder: games, film, video editing, media, Codex and Mac workflows. They are not page or interface design.

**Scan before import:** `skillspector scan --no-llm` on exactly these files, in 16 parts, all completed: 12 LOW, 4 MEDIUM, highest
47/100, none HIGH overall.
The three single HIGH hits were read by hand and are false alarms: two are WebGL/GSAP state wording, one is a lint step ("pass with no warnings").
