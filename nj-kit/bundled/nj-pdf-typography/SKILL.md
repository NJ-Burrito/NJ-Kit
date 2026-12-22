---
name: nj-pdf-typography
description: 'Makes PDFs from HTML/CSS with real selectable text: embedded open fonts, headless Chrome, audit. Use when copied text is garbled, Arabic does not join, or fonts fall back to Arial.'
---

# Typography for generated PDFs

A PDF is not a picture of a document. It carries the glyphs, the font programs
they came from, and a table mapping each glyph back to Unicode. Get those three
right and the text selects, searches, copies and reflows like text. Get them
wrong and the page still *looks* fine — which is why this goes wrong quietly and
stays wrong for months.

The pipeline is: **fonts on disk → base64 `@font-face` → HTML/CSS → headless
Chrome `page.pdf()` → audit the result.** Never a screenshot, never a system
font, never an unverified build.

## The one failure that starts every other one

`page.setContent(html)` gives the page no document origin. A `file:///` font URL
is then a cross-origin subresource, and Chrome **refuses it without a word** —
no console error, no thrown promise. It substitutes a system font, prints a page
that looks nearly right, and embeds that substitute in the PDF.

So: **fonts are delivered as base64 `data:` URIs**, always. It is the only form
that survives `setContent`, and the only one that reaches Chrome's header and
footer templates, which are rendered as separate documents with no access to the
page's stylesheet. (A `@font-face` inside the footer template's own `<style>`
does work — verified — as long as it is a `data:` URI.)

## The vault

`fonts/` holds the faces. Read [reference/rendering-and-vault.md](reference/rendering-and-vault.md) before fetching, adding or pruning fonts, for the list of scripts, and when the source is a `.docx`.

**Drop-ins must be TrueType.** Handed a CFF/OpenType `.otf`, Chrome gives up on
embedding the font program and writes every glyph as a **Type 3** drawing
procedure — one unnamed font object per text run, no font name in the file,
rejected by strict validators. It says nothing, and the page looks right.
Proven by isolation: the same typeface converted to TrueType outlines comes out
as `Type0 AAAAAA+AmmanV3Sans-Bold`, and clearing the font's `fsType` embedding
flag changes nothing — it is the outline format, not the licence. So convert
first, and `font-css.mjs` refuses a bare `.otf` rather than let it ship:

```bash
python scripts/otf-to-ttf.py "fonts/licensed/AmmanV3 Sans-700.otf"
```

Every family is SIL OFL 1.1 or Apache 2.0. This is not pedantry: a PDF *embeds*
the glyphs it draws with, so shipping the document redistributes the typeface.
Anything commercial goes in `fonts/licensed/` by hand, after someone has read
the licence and confirmed it grants **document embedding** — a separate right
from installing the font, and one a webfont-only licence usually withholds.

```bash
node scripts/fetch-fonts.mjs              # refresh what is missing
node scripts/fetch-fonts.mjs --force      # re-download everything
node scripts/font-css.mjs                 # list the roster
```

`reference/families.md` says what to reach for and why, with the measurements
behind each recommendation.

## Choosing the face: ask once, then inherit

**The first document in a project needs a decision. Every one after it inherits
that decision without asking.**

Ask it as a short choice, not an open question: two or three candidates from
`reference/families.md`, what each looks like, and each one's copy-fidelity
number so the trade-off is visible. Recommend one.

Then write it down, because a rule kept in someone's head lasts one session:

```bash
node scripts/house-style.mjs --set "Amiri,Literata" --note "client chose the naskh look"
node scripts/house-style.mjs                      # what does this project use?
```

That lands in `.pdf-typography.json` at the project root, and `render-pdf.mjs`
reads it on every build. The theme — the document's own colours and scale — is
inherited the same way: from the template or stylesheet the last document used,
not reinvented per build.

**When the user asks to change the font or the theme, ask one question before
touching anything: does this apply to every document, or only the new one?**

- *Every document* — rewrite the record with `--set`, then **re-render the
  existing documents too**. Say so plainly: a house style changed for new work
  only leaves the set inconsistent, which is worse than either choice alone.
- *Only this one* — pass `fonts` to that single `renderPdf` call and leave
  `.pdf-typography.json` alone. The next document goes back to the house style.

Never guess between those two. They are different amounts of work and only the
user knows which they meant.

## Starting from a Word document

**Convert to HTML, then render through this skill — never `pandoc -o out.pdf`.**
Pandoc's own PDF writer goes through LaTeX, which knows nothing about the vault,
picks its own fonts, and produces exactly the silent substitution this whole
skill exists to prevent. Pandoc is the *reader*; the renderer below is the
writer.

## Building a document

**Read [reference/rendering-and-vault.md](reference/rendering-and-vault.md) before writing a renderer by hand, or when a face does not load:** it gives the rules the renderer applies (`font-display: block`, asserting every family, `tagged: true`, `outline: true`, one family per line, the arrows and maths signs Thmanyah lacks).

Use the renderer. It applies every rule below already, and each of them was a
bug in this project before it was a line of code.

```js
import { renderPdf } from '<skill>/scripts/render-pdf.mjs';

await renderPdf({
  html,                       // your document; it needs no @font-face of its own
  out: 'doc.pdf',
  // fonts omitted → the project's house style. Pass it only for a one-off.
  landscape: true,
  header: '<div style="width:100%;padding:0 16mm">معرّف الوثيقة</div>',
  footer: '<div style="width:100%;text-align:center">صفحة <span class="pageNumber"></span></div>',
});
```

```bash
node scripts/render-pdf.mjs page.html doc.pdf              # house style
node scripts/render-pdf.mjs page.html doc.pdf --fonts Amiri,Literata --landscape
```

## What actually makes text copy badly

Read [reference/copy-fidelity.md](reference/copy-fidelity.md) when copied or searched text comes out wrong, and before adopting a face for Arabic. Cause 1 is the wrong font embedded; 2 is the font's own glyph mapping.

Do not chase 2, 3, 4 or 5 into the ground. Fix 1, choose sensibly for 2, explain
the rest.

## Before writing the page CSS or the Arabic text

Read [reference/page-layout.md](reference/page-layout.md) before writing or changing print CSS, mixed Arabic and Latin text, or page breaks. The rules that fail silently:

- Nothing on a printed page may carry alpha (`opacity`, `rgba()`, a PNG with an alpha channel).
- Never fake a weight with a stroke or `text-shadow`.
- The sheet is painted by `@page`, and by nothing else.
- Check asset paths whenever a template moves or a new one is added.
- Wrap each Latin or numeric run in `<bdi dir="ltr">`.

A project with its own type scale keeps it in its own `references/<project>-house-rules.md` (not shipped); it is not a portable part of this skill. Read [reference/house-rules-example.md](reference/house-rules-example.md) when a client hands over a type scale, a page-size limit or figure rules: one anonymised example of each.

**When copied Arabic is blank or reversed, a page turns to Type 3 outlines, brackets flip, or a block will not stay together,** read [reference/second-edition-2026-09.md](reference/second-edition-2026-09.md) (causes and measurements) and [reference/pagination.md](reference/pagination.md) (keeping blocks together, the two-print pass).

## Prove the chain still works

```bash
node scripts/selftest.mjs          # renders the example, audits it, expects PASS
node scripts/selftest.mjs Cairo    # and this one must FAIL, on three words
```

Run it after touching anything here, and when a pipeline starts behaving oddly —
it separates "the skill is broken" from "this document is broken" in one step.
The second form is the point: a test that cannot fail proves nothing, and Cairo
is a font this vault knows to be bad.

## Verify every PDF, every time

```bash
python scripts/check-pdf.py doc.pdf --expect "يشرح هذا الدليل كيفية تسجيل الدخول"
```

It lists every font in the file and flags any that is a system font, is not in
the vault, or is not embedded; reports whether the file is tagged; counts
unmapped characters; and checks that the words of each `--expect` phrase survive
extraction. Exit status 1 on any failure, so it can gate a build. Pass phrases
that are genuinely in the document — a phrase that is not there fails for the
wrong reason.

Run it on the output of every build. It is the only thing standing between a
silent fallback and a delivered document, and it takes a second.

## Definition of done

- [ ] The face came from the project's recorded house style, or — if there was
      none yet — from asking. A change to it was confirmed as *all documents* or
      *this one only* before anything was rewritten.
- [ ] Every font in the PDF is from the vault, embedded, and open-licence — `check-pdf.py` passes.
- [ ] `document.fonts.check()` was asserted in the build, not just `fonts.ready`.
- [ ] `tagged: true` was passed to `page.pdf()`.
- [ ] Arabic body text is not set in Cairo or IBM Plex Sans Arabic.
- [ ] The face came from `.pdf-typography.json`; no build passed `fonts:` inline.
- [ ] `repair-tounicode.py` ran on the finished file, after any `saveIncr`.
- [ ] Vowel marks and tatweel are stripped from generated Arabic.
- [ ] A phrase from the document was copied out and read back — by eye, once, not only by script.
- [ ] No commercial font was embedded without someone having read its embedding grant.

## The face is a recorded decision. Never pick one at the keyboard.

`.pdf-typography.json` at the project root is the only place a typeface is
chosen. `documents.<kind>` overrides `fonts` for one kind of document, and
`render-pdf.mjs` and every project renderer read it on every build.

**Never pass `fonts:` to a document build.** It is for one-off probes —
specimens, copy-fidelity runs — and a build that names a family inline is a
build that has silently left the house style, which is exactly how a set of
documents ends up in three faces. If the face should change, change the record:

```bash
node scripts/house-style.mjs --set "Harmattan" --note "why"
```

…and then **re-render everything**, and say so. A house style changed for new
work only leaves the set inconsistent, which is worse than either choice alone.

A build that asserts the face it used is the safety net: `check-pdf.py` lists
every font in the PDF, and the project's own acceptance check compares that list
against the record. Wire both; a face that drifted is invisible by eye.
