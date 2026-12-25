# Third-party credits

## Libraries

| Library | File | Licence |
|---|---|---|
| GSAP 3.15 | `nj-kit/bundled/nj-style-film/templates/vendor/gsap.min.js` | GreenSock Standard "No Charge" License — https://gsap.com/standard-license |
| GSAP 3.15 + ScrollTrigger (website only) | `site/vendor/gsap.min.js`, `site/vendor/ScrollTrigger.min.js` | GreenSock Standard "No Charge" License, https://gsap.com/standard-license |
| transitions.dev UI generation (website only) | `site/vendor/ui-generation.js`, `site/vendor/text-image-generation.js`, `site/vendor/ui-generation.css` | (c) 2026 Jakub Antalik / Transitions.dev, used on this website under https://transitions.dev/terms.html; not part of the kit and not offered as a library |

## Tools a skill drives (not shipped here)

| Tool | Used by | Licence |
|---|---|---|
| Flint by Microsoft Corporation (`flint-chart`, `flint-chart-mcp`) | `nj-plugin/skills/nj-chart` | MIT, https://github.com/microsoft/flint-chart |

The only font files distributed in this repository are NJ-Font, under the SIL Open Font License 1.1 (`OFL-NJ-Font.txt` beside each copy).

## Skills by other authors (in `nj-kit/bundled`)

nj-design-recipes (MengTo/Skills by Meng To, MIT), brandkit, nj-taste-frontend, nj-antialgorithm, nj-premium-design, nj-minimalist-ui, nj-redesign, nj-hyperframes-studio, nj-video, nj-rust (rust-anything by erKam Yaman, MIT) and graphify are the work of their original authors and are included with credit; `nj-kit/manifest.json` records each one's source. `install.py` re-fetches them from source so you get the current version. The graphify package itself (Apache-2.0 and MIT, PyPI `graphifyy` 0.9.66) is not stored in this repository: `nj-kit/bundled/graphify` keeps only its `skill.md`, and `python nj-kit/scripts/fetch_assets.py graphify-package` downloads the rest from PyPI and verifies its sha256. If you are an author and want yours removed, open an issue.

`nj-kit/bundled/nj-taste-frontend` is tasteskill 2.5.1 by Leonxlnx (MIT, `LICENSE-tasteskill` inside it) with its scripts and assets. Its photographs come from Wikimedia Commons under CC0, CC BY, CC BY-SA or the Public Domain Mark, credited per photograph in its `photos.json` and `credits.json`; the Unsplash-licensed demo photographs are left out, and its brand icons are CC0, MIT or ISC drawings of marks that stay their owners' trademarks. Details: `nj-kit/bundled/nj-taste-frontend/NOTICE.md`.
