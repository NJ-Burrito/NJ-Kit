# Earlier notes of the plugin edition

Passages from the plugin's earlier text that the rebuilt skill words differently or does not carry. Where one disagrees with SKILL.md, SKILL.md wins.

Contents: The one failure that starts every other one · The vault · Choosing the face: ask once, then inherit · Starting from a Word document · Building a document · What actually makes text copy badly · A template's relative paths resolve against the template · Nothing on a printed page may carry alpha · Never fake a weight with a stroke · The sheet is painted by `@page`, and by nothing else · Measure the face before you defend it · Brackets: a pair is isolated together, or not at all · Typographic noise, and what a client means by it · The CSS mechanics and the two-print measurement pass · Latin inside Arabic: isolate the run, not the word · The face is a recorded decision. Never pick one at the keyboard. · Where a copy fault actually shows, and which half of it is yours · The lam-alef ligature is the whole copy-fidelity gap · A tinted block is a band of the page, not a card on it · A negative margin widens the page, and an RTL document slides left · One family in the vault is a design decision, not a tidy-up · Cairo, measured

## The one failure that starts every other one

`page.setContent(html)` gives the page no document origin. A `file:///` font URL
is then a cross-origin subresource, and Chrome **refuses it without a word** —
no console error, no thrown promise — and silently substitutes a system font.
Measured, not theorised:

It is also how the PROJ SRS shipped 31 pages set in **Segoe UI** while its
stylesheet asked for IBM Plex Sans Arabic — never the chosen typeface, and a
Microsoft font embedded in a file a Windows licence does not cover to redistribute.

So: **fonts are delivered as base64 `data:` URIs**, always — the only form that
survives `setContent`, and the only one that reaches Chrome's header/footer
templates (rendered as separate documents with no access to the page's
stylesheet; a `@font-face` inside the footer template's own `<style>` does work,
verified, as a `data:` URI). `page.goto('file:///…')` also loads every family
correctly and is the other safe option (reconfirmed on this machine 2026-09-19,
`report/research/pdf-toolchain.md`) — either form works, `setContent` + `file://`
is the one combination that silently doesn't.

## The vault

**Converting is itself a licence question.** CFF→TrueType is a modification of
the font program — if the licence says "no modification" (Thmanyah's
`fonts.css` header: *"free commercial use, NO redistribution, NO hosting, NO
modification. Bundled embed only"*), converting for embedding violates it. Get
a TrueType-outline variant, or confirmed sign-off, first
(`report/research/pdf-toolchain.md`, 2026-09-19).

**WeasyPrint is not a fallback on this machine** — `error 0x7e` loading
`libgobject-2.0-0.dll`, a broken GTK3 runtime, not a WeasyPrint bug (retried
with GTK's `bin` on `PATH`, same result). It would embed CFF/OTF natively with
a real ToUnicode; re-try it first if GTK3 is ever repaired
(`report/research/pdf-toolchain-v2.md`, 2026-09-19).

## Choosing the face: ask once, then inherit

**The first document in a project needs a decision. Every one after it inherits
that decision without asking.** Ask as a short choice — two or three candidates
from `reference/families.md`, each with its copy-fidelity number — and
recommend one. Then write it down:

That lands in `.pdf-typography.json` at the project root, and `render-pdf.mjs`
reads it on every build. The theme (colours, scale) inherits the same way —
from the last document's own template, not reinvented per build.

**Font or theme change requested: ask one question first — every document, or
only the new one?** Never guess; they're different amounts of work.

- *Every document* — rewrite with `--set`, then **re-render the existing
  documents too**. A house style changed for new work only leaves the set
  inconsistent, which is worse than either choice alone.
- *Only this one* — pass `fonts` to that single `renderPdf` call and leave
  `.pdf-typography.json` alone.

## Starting from a Word document

**Convert to HTML, then render through this skill — never `pandoc -o out.pdf`.**
Pandoc's PDF writer goes through LaTeX, which knows nothing about the vault,
picks its own fonts, and produces exactly the silent substitution this skill
exists to prevent. Pandoc is the *reader*; the renderer below is the writer.

## Building a document

Use the renderer — it applies every rule below, each once a bug here before it
was a line of code.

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
  not `check()` alone (archived `design-gate` skill, `nj-plugin/_archive/design-gate/SKILL.md` § gate bugs, 2026-09-18).
- **`tagged: true`** on `page.pdf()`. Writes a structure tree — what Acrobat,
  Word and screen readers use to recover reading order; the accessibility
  floor, costs nothing. Not a general fix for bad copy, but not a no-op
  either: measured 2026-09-19, it's what puts a `ToUnicode` CMap onto Type-3
  glyphs (a CFF font Chrome can't embed natively, see The vault) and that
  alone fixed **English** extraction from an all-Type3 PDF. Arabic still
  extracts blank regardless — see cause 6 below
  (`report/research/pdf-toolchain-v2.md`).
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

## What actually makes text copy badly

**3. Bidi order, which is the reader's job and not a defect.** A PDF stores a
mixed line in *visual* order: `رقم الطلب 1234567890 ضمن…` comes back as
`… ضمن مديرية1234567890 رقم الطلب`. Every real viewer — Acrobat, Chrome's
viewer, Word — runs the Unicode bidi algorithm on copy and recovers it; crude
extractors do not. `<bdi dir="ltr">`, `dir` attributes and U+2066 isolates
change nothing about extraction (tested) — they matter for *rendering*, so
keep them. A trailing full stop moving to the front of the copied string is
the same artefact, in every font including Segoe UI.

**4. Words arriving whole but split.** Vocalised Arabic — `تُحمَّل`, `وتُضمَّن` —
extracts with breaks around the marks, and two table cells with no gap run
together as `رقم المرجعTQN-PDF-001`. Letters all there, in order.
`check-pdf.py` reports these as `~ intact but split by extraction` and passes
them — right call, nothing in the document causes it. Only *scrambled* fails
the build.

**5. Chrome writes RTL text in visual order, and there is no flag for it.**
Worth stating plainly — it looks like a bug someone introduced and is not.

Every PDF headless Chrome produces stores an Arabic line as the glyphs appear
left to right on the page. A reader that runs bidi on copy recovers the
sentence; one that doesn't hands back the line reversed. MuPDF recovers it.
**PDFium — Chrome's and Edge's built-in viewers — does not**, so pasting from
those gives «ةمدخلا ةقاطب». Measured across every variable available:

The last row is the important one: it is not a regression. No CSS or
`page.pdf()` option changes it — the order is decided by HarfBuzz when the run
is shaped and Skia writes the glyphs in the order it's handed. A different
producer, one that writes logical order and positions glyphs (Word,
LibreOffice), would fix it — that's a rewrite, not a setting. Until then: say
so, and check copy with MuPDF (`check-pdf.py`) rather than a PDFium viewer —
MuPDF measures the document, PDFium measures the reader.

**6. Arabic extracts as blank, not reversed, when the font has no ToUnicode.**
Different from #5: a CFF font stuck as Type3 with `tagged: false` has no
character mapping at all, so Arabic comes back blank/dashes, not reversed.
English still extracts — Poppler recovers Latin glyphs 1:1 from the subsetted
font's retained `cmap`, which Arabic's shaped presentation-form glyphs are
absent from. `tagged: true` adds a ToUnicode and fixes English; Arabic stays
blank either way, unfixed by tagging (`report/research/pdf-toolchain-v2.md`,
2026-09-19). Hard requirement for exact Arabic copy-out: ship a plain-text/
Markdown companion file instead of chasing this further.

Do not chase 2, 3, 4, 5 or 6 into the ground. Fix 1, choose sensibly for 2, explain
the rest.

## A template's relative paths resolve against the template

`url('fonts/AmmanV3Sans-300.ttf')` in a stylesheet at `templates/PROJ/x.html`
means `templates/PROJ/fonts/…` — not `templates/fonts/…`, where the fonts
actually live. That one level cost every manual built from that template its
typeface, silently. It hides well: a sibling template one directory up works
with the identical rule, so the path *looks* proven. **Check asset paths
whenever a template moves or a new one is added**, and confirm with the font
list of the PDF, not by eye.

## Nothing on a printed page may carry alpha

`opacity` on text, `rgba()` on a rule, a PNG with an alpha channel — any of
them makes Chrome composite the page as a transparency group, and **every
glyph on that page is then written as a Type 3 outline**: font list loses its
names, text layer written twice, selection behaves like a picture. Easy to
miss because the page looks perfect — three lines of `opacity` on a cover did
it once, a single `rgba()` hairline again, a transparent logo a third time.
Use solid colours mixed to the same value over their ground, and flatten
images onto the background they sit on; keep the cut-out version beside the
flattened one for grounds that are not flat.

## Never fake a weight with a stroke

`-webkit-text-stroke` looks like the obvious way to thicken a Light face with
no Regular. It destroys the PDF: Chrome stops emitting glyphs from the
embedded font and draws **Type 3 outlines** instead — unnamed fonts, doubled
text layer, picture-like selection. Measured on one document: extractable
text went from 26,986 characters to 51,359, and the audit lost every font
name. Same for `text-shadow` and anything else that forces Skia off the glyph
path. No Regular available: use size, colour and leading instead — half a
point larger, secondary text darkened. Not a fake stroke.

## The sheet is painted by `@page`, and by nothing else

A background on the root element or on `body` paints the page's **content
box**, not the sheet — on a document with a warm paper and a 16mm margin that's
a cream panel inside a pure-white frame, with a visible join on every sheet.
Client's words: «the padding is gold but the background is white, make it
seamless».

Six candidates printed and corners sampled (`ground-probe.mjs` pattern: paint a
loud colour, read the four corners of the raster). Only one reaches the margin:

## Measure the face before you defend it

«It pastes gibberish» is three faults wearing one costume; only a measurement
separates them. Copy fidelity is **a property of the typeface**, and the vault
holds families that differ by a factor of two on the same sentence.

Measure with **three engines** — they disagree, and the disagreement is the
finding:

## Brackets: a pair is isolated together, or not at all

`bidi()` wraps Latin and numeric runs in `<bdi dir="ltr">` so they do not
reorder. An opening bracket immediately before such a run belongs **inside**
the isolate — «(SRS)» prints as «)SRS(» without it — but only when its partner
is in the isolate too. «سنوية (12 شهرًا)» put `(` inside the isolate around
`12` (drawn unmirrored) and left `)` outside in the Arabic run (bidi-neutral,
mirrors): both halves pointed the same way and the reader called it a typo.

Rule a proofreader would state: **a pair is set together or not at all.**
Closing bracket inside the run → pair is Latin, both halves in the isolate.
Pair straddling Arabic → both stay outside, mirror together, enclose the
phrase the way an Arabic paragraph encloses one.

## Typographic noise, and what a client means by it

«Remove the AI noise typemarks like long lines ــــ or any other type marks» is
specific and correct: the em dash is an **English** parenthetical device;
Arabic apposition takes a comma, and a dash on every second line reads as
machine-set. Convert a *spaced* dash only — «14–16» keeps its dash, a range
not an aside. Check the output, not the source: one SVG diagram's labels
escaped the tidy-up their own way and five em dashes survived on the page most
likely to be photographed. **Anything a reader sees goes through the same
function, whatever draws it.**

## The CSS mechanics and the two-print measurement pass

**Chromium honours almost none of the CSS you'd reach for first** — `orphans`,
`widows`, `break-after: avoid` moved **not one page break** on a thirty-page
document, measured by diffing every page before/after. What it does honour:
`break-inside: avoid` on a box that fits within a page. So pagination is
*grouping in the renderer*, not clever CSS:

```css
.keep { break-inside: avoid }           /* the only rule that does any work */
thead { display: table-header-group }   /* a long table repeats its header */
figure, .fig { break-inside: avoid }
body, p, li, td, dd { orphans: 3; widows: 3 }  /* costs nothing, other engines honour it */
```

Wrap a heading with the block beneath it in one `.keep`; wrap a lead-in with a
short table; for a *long* table (which can't be wrapped) use `<caption>` +
table instead — the caption travels with the table's first fragment. Only
group what actually fits a page — `break-inside: avoid` on a taller box is
silently ignored and reads as though it worked. Rule 4 (no stranded remnant)
can't be expressed declaratively at all; grouping fixes the faults anyone
reports and that's where it stops.

The full worked CSS, the print-measure-print loop (print, measure each sheet's
fill%, correct near-empty chapters and stub table tails, print once more and
stop), and the three measurement gotchas (exclude running head/folio, exclude
the `@page` background rectangle, count images) are in
`references/pagination.md` — open it when actually tuning breaks.

## Latin inside Arabic: isolate the run, not the word

In an RTL paragraph every neutral character — bracket, comma, full stop,
slash, apostrophe, quotation mark, digit sequence — takes its direction from
its neighbours. Get that wrong and it's **wrong**, not just ugly: «(SRS)»
prints as «)SRS(», «jpeg, jpg, png» prints as «jpg ,jpeg», «v1.2» reverses, a
date «4/8/2025» can come apart.

Fix: wrap each Latin/numeric **run** in `<bdi dir="ltr">`. Three details
decide whether it works:

## The face is a recorded decision. Never pick one at the keyboard.

**Never pass `fonts:` to a document build.** It is for one-off probes only — a
build that names a family inline has silently left the house style, exactly
how a set of documents ends up in three faces. To change the face, change the
record:

## Where a copy fault actually shows, and which half of it is yours

Two different faults arrive as one complaint and show up in different readers
— take the reader seriously: «the problem shines in a PDF editor like PDF Gear
or Acrobat, not so much on the Chrome or Edge webview» is diagnostic.

**Fault one: the letters are wrong.** «لاستكمال» comes back «الستكمال»,
«الوثيقة» comes back «ةقيثولا». Document's fault, caused by the typeface,
fixable — see the two sections below.

**Fault two: the words come back in reverse order along the line.** Every PDF
headless Chrome produces stores an RTL line in visual order. Chrome/Edge
viewers run bidi when they put the selection on the clipboard, so a paste out
of them reads correctly; a PDF *editor* shows the run as stored, reversed —
why an editor looks worse than the browser on the same file. This one is the
**producer's**, not the font's: no font, CSS or `page.pdf()` option changes
it — HarfBuzz decides the order when the run is shaped, Skia writes glyphs in
the order it's handed. Only a producer that writes logical order and positions
glyphs (Word, LibreOffice) fixes it. Say so plainly; the next font won't.

## The lam-alef ligature is the whole copy-fidelity gap

What does fix it is `scripts/repair-tounicode.py`, run on the finished PDF:
**map each lam-alef ligature glyph to the single Arabic Presentation Form
that means exactly that ligature** — U+FEFB, U+FEF7, U+FEF9, U+FEF5. One
glyph, one character, so reversal moves it as a unit and it lands in the
right slot. Renders as «لا» wherever pasted; NFKC folds it back to two
letters.

## A tinted block is a band of the page, not a card on it

A panel inset from the measure has four visible edges and reads as pasted on
afterwards. Client's words: «keep the light gold bg for the fields, but don't
make it like a sticker on the page — make it the page».

Carry the tint out to the trim and it reads as the sheet itself changing
colour for the length of a topic — a banded document:

## A negative margin widens the page, and an RTL document slides left

A full-bleed band needs `margin-inline: -16mm`. But a negative margin does not
merely move a box — it makes it **wider than its container**, and Chrome
widens the whole document's layout box in response. In an RTL document the
extra width is added at the reading edge, so every page slides away from it.

Measured on a 209.9mm page: the sheet's own ground came out **228.9mm** wide,
text block at 4.8..178.3mm instead of 16..194mm. Client saw it as «the pages
are shifted to the left». Two boxes were doing it — a cover's bleeding spine
and the bands in one chapter — contributing independently, so removing one
left the fault looking half-fixed. Clipping the overflow is not the fix: what
overflows *is* the bleed.

## One family in the vault is a design decision, not a tidy-up

A vault of twenty-six families is a menu, and a menu is how a document set
ends up in three faces. Where a client has settled on one, prune to it: one
roster entry, one index entry, and a build that reaches for anything else
fails at the last step instead of silently falling back. Two rules make the
pruning safe:

## Cairo, measured

**Every font size is -2 on this machine (owner, 2026-11-02), in every pipeline; diagram labels excepted.**
