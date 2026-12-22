# Rendering internals, the vault and source documents

Contents:

- The silent fallback, measured
- Fetching the vault
- Reading a Word source
- What the renderer does, and writing one by hand
- What is in here
- One family in the vault is a design decision, not a tidy-up

## The silent fallback, measured

That is measured, not theorised:

```
setContent + file://   →  every family FALLBACK
setContent + data:     →  every family loaded
goto('file:///…')      →  every family loaded
```

It is also how the PROJ SRS came to ship 31 pages set in **Segoe UI** while its
stylesheet asked for IBM Plex Sans Arabic. Two consequences, both bad: the
document was never in the typeface anyone chose, and it embeds a Microsoft font
in a file handed to a ministry, which a Windows licence does not cover.

## Fetching the vault

`fonts/` holds every family as an original `.ttf`, downloaded from Google's CSS
API with the User-Agent `Mozilla/5.0` and nothing after it. That exact UA
matters: a modern UA gets woff2 split into a dozen `unicode-range` subsets — one
file for Arabic, one for maths, one for symbols — and a build that grabbed the
wrong one would embed a font with no Arabic in it. The bare UA gets one whole
font per weight. `fetch-fonts.mjs` refuses any answer containing a
`unicode-range` rather than save a quarter of a typeface under a full name.

## Reading a Word source

Much of the source material here is `.docx` — SRS documents, request forms,
ministry templates — and **pandoc is installed** (`pandoc 3.11`, on the user
PATH), so those are readable and convertible rather than opaque:

```bash
pandoc -f docx -t plain  "SRS - …docx"          # read one
pandoc -f docx -t markdown --wrap=none "…docx"  # structure, tables intact
pandoc -f docx -t html   "…docx" -o body.html   # entry point to the renderer
```

Arabic, RTL and table structure survive all three — verified on a real PROJ SRS.

## What the renderer does, and writing one by hand

It injects the faces as base64, binds them to the document, includes
`assets/print-base.css`, loads and **asserts** every family, gives the header
and footer templates their own copy of the face, and prints tagged. Playwright
is resolved from the project you run it in, since a global skill has no
`node_modules` of its own.

Writing the renderer by hand instead — because a pipeline already has one, say —
means carrying these four rules yourself, none of them optional:

- **`font-display: block`** on every face (`font-css.mjs` emits it). `swap` lets
  a print run race the fonts and snapshot a page set in the fallback.
- **`document.fonts.load()` each family, then `await document.fonts.ready`, then
  `document.fonts.check()` each family.** `ready` only promises that loading
  finished, not that it succeeded — and a face nothing on page 1 happens to use
  will not have started loading at all. Declaring a `@font-face` does not use
  it: bind it in CSS, or the vault sits unread in the document's head while
  Chrome prints in Arial. **`check()` itself can lie**: it answers for the
  whole fallback chain, not the declared family, so it read `true` for
  characters missing from that family's cmap. Confirm with the font list of
  the printed PDF, or a canvas pixel comparison against a nonexistent family —
  not `check()` alone (`design-gate` SKILL.md § gate bugs, 2026-09-18).
- **`tagged: true`** on `page.pdf()`. It writes a structure tree, which is what
  Acrobat, Word and screen readers use to recover reading order. It does not
  change what a crude extractor sees, so it is not a fix for bad copy — it is
  the accessibility floor, and it costs nothing.
- **`outline: true`** (`renderPdf({outline: true})`, added 2026-10-16) writes PDF
  bookmarks from the headings; needs `tagged`. Any document over ~100 pages
  takes it: the QA knowledge base shipped 384 pages with zero bookmarks because
  the renderer silently dropped the option. A toy PDF gave a 3-entry outline.
- **One family covering every character on the line**, or an explicit rule for
  the second script. When a font lacks a glyph Chrome splits the run and hands
  the pieces to another font, and split runs are where extraction order goes
  wrong. Families with both scripts in one file (Readex Pro; FF Amman if bought)
  remove the problem entirely.
- **Thmanyah has no arrows, maths signs or box drawing** (→ ≥ ≤ ≈ ² ₂ ─ │,
  measured 2026-10-15 on a 384-page English technical report). Chrome silently
  set them in Times New Roman and `check-pdf.py` failed on the system font.
  Substitute in the HTML before rendering (› or "to", >=, <=, ~, `<sup>`/`<sub>`,
  ASCII rules); never add a second family just for these.

## What is in here

| | |
|---|---|
| `fonts/` | 18 open-licence families, 67 faces, as original `.ttf`. `MANIFEST.json` indexes them. |
| `fonts/licensed/` | drop-in slot for anything bought, with the licence question spelled out. |
| `assets/print-base.css` | what a page laid out for a screen gets wrong on paper: measure, repeating table headers, keep-together, real lists, logical directions. No colours, no type scale — those are the document's. |
| `scripts/fetch-fonts.mjs` | fills the vault. |
| `scripts/font-css.mjs` | families → base64 `@font-face` CSS. `node font-css.mjs` lists the roster. |
| `scripts/house-style.mjs` | the face this project settled on, in `.pdf-typography.json`. |
| `scripts/render-pdf.mjs` | HTML → PDF with every rule applied. |
| `scripts/rtl.mjs` | `bidi(text)` — wraps Latin phrases in `<bdi dir="ltr">` so a mixed line renders right. |
| `scripts/repair-tounicode.py` | makes the lam-alef ligature copy as itself. Run on the finished PDF, after any incremental save. |
| `scripts/check-pdf.py` | audits a finished PDF. Exit 1 on failure. |
| `scripts/copy-fidelity.mjs` + `.py` | measures a font before you adopt it. |
| `scripts/selftest.mjs` | proves the whole chain in one command. |
| `reference/families.md` | what to reach for, and why. |
| `reference/example.html` | a document that exercises all of it. |

## One family in the vault is a design decision, not a tidy-up

A vault of twenty-six families is a menu, and a menu is how a document set ends
up in three faces. Where a client has settled on one, prune to it: the roster
becomes one entry, the index lists one family, and a build that reaches for
anything else fails at the last step instead of silently falling back.

Two rules make the pruning safe:

- **Recycle, never destroy.** The families come back from the bin, and the
  Google-served ones also come back with one command. A licensed drop-in that
  somebody bought does not — say where it went.
- **The index must drop what the vault dropped.** A merge that only ever adds
  leaves `font-css.mjs` offering a face that is no longer on disk, and the build
  fails with «not in the vault» about a family the index says it has. Keep a
  previous entry only if its files still exist.
