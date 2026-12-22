# Why text copies badly, and what fixes it

Contents:

- Measure the face before you defend it
- Where a copy fault actually shows, and which half of it is yours
- The lam-alef ligature is the whole copy-fidelity gap
- Cairo, measured

Three separate causes. Only two are yours to fix, and conflating them wastes
days.

**1. The wrong font is embedded.** Fix it as above. This is nearly always the
real problem, and it is the one that is objectively wrong rather than a matter
of degree.

**2. The font's own glyph mapping displaces letters.** Measured on the same
sentence in nine families, agreeing across two independent engines (MuPDF and
PDFium):

| family | words intact | what breaks |
|---|---|---|
| Amiri | **11/11** | nothing |
| Almarai, Readex Pro, Tajawal | 10/11 | the lam-alef ligature (`لا`) puts its alef one slot out |
| Noto Sans Arabic, Noto Naskh Arabic | 1/11 | spurious spaces *inside* words — the letters are right, the run is chopped |
| **Cairo, IBM Plex Sans Arabic** | **8/11** | three words per sentence come out scrambled — `يشرح` → `يرشح`, `إلى` → `إىل` |

No CSS lever changes any of it: `font-variant-ligatures:none`,
`font-feature-settings` on `liga`/`clig`/`calt`, `font-kerning:none` and
`text-rendering:geometricPrecision` all score identically. The typeface is the
lever. **Do not set Arabic body text in Cairo or IBM Plex Sans Arabic** — and
note that IBM Plex Sans Arabic is what the PROJ manuals have been using.

**3. Bidi order, which is the reader's job and not a defect.** A PDF stores a
mixed line in *visual* order: `رقم الطلب 1234567890 ضمن…` comes back as
`… ضمن مديرية1234567890 رقم الطلب`. Every real viewer — Acrobat, Chrome's
viewer, Word — runs the Unicode bidi algorithm on copy and recovers it. Crude
extractors do not. `<bdi dir="ltr">`, `dir` attributes and U+2066 isolates were
all tested and change nothing about extraction (they matter for *rendering*, so
keep them). The trailing full stop of an Arabic paragraph moving to the front of
the copied string is the same artefact, in every font including Segoe UI.

**4. Words arriving whole but split.** Vocalised Arabic — `تُحمَّل`, `وتُضمَّن` —
extracts with breaks around the marks, and two table cells with no gap between
them run together as `رقم المرجعTQN-PDF-001`. The letters are all there, in
order. `check-pdf.py` reports these as `~ intact but split by extraction` and
passes them, which is the right call: no viewer shows it and nothing in the
document causes it. Only *scrambled* fails the build.

**5. Chrome writes RTL text in visual order, and there is no flag for it.** This
is the big one, and worth stating plainly because it looks like a bug somebody
introduced and is not.

Every PDF headless Chrome produces stores an Arabic line as the glyphs appear
left to right on the page. A reader that runs the Unicode bidi algorithm on copy
recovers the sentence; one that does not hands back the line reversed. MuPDF
recovers it. **PDFium — which is what Chrome's and Edge's built-in viewers copy
with — does not**, so pasting from those gives «ةمدخلا ةقاطب».

Measured across every variable available:

| changed | result |
|---|---|
| font (Amman / Almarai / Amiri / Segoe) | reversed in all four |
| tagged true / false | reversed in both |
| bdi isolation on / off | reversed in both |
| documents produced months before any of this work | **also reversed** |

The last row is the important one: it is not a regression. And no CSS or
page.pdf() option changes it, because the order is decided by HarfBuzz when the
run is shaped and Skia writes the glyphs in the order it is handed.

What would fix it is a different producer — one that writes the string in
logical order and positions the glyphs, which is what Word and LibreOffice do.
That is a rewrite of the renderer, not a setting. Until then: say so, and check
copy with MuPDF (check-pdf.py) rather than with a PDFium viewer — MuPDF measures
the document, PDFium measures the reader.

## Measure the face before you defend it

«It pastes gibberish» is three faults wearing one costume, and only a
measurement separates them. Copy fidelity is **a property of the typeface**, and
the vault holds families that differ by a factor of two on the same sentence.

Measure with **three engines**, because they disagree and the disagreement is
the finding:

| engine | what it is | behaviour |
|---|---|---|
| poppler (`pdftotext`) | the strongest | applies bidi, emits embedding controls; closest to Acrobat and Word |
| MuPDF (PyMuPDF) | what most scripts see | reverses RTL runs |
| PDFium | Chrome's and Edge's viewers, and most lightweight PDF editors | reverses |

`tools/…/copy-fidelity.mjs` in the project does this on the document's own
sentences, which is the only specimen worth measuring — a pangram exercises none
of the constructs that break.

Three residual faults are the **document's**, not the font's, and all three are
fixable in the text:

- **Vowel marks do not survive extraction.** «يُتاح» comes back «ُيتاح» and
  «مقدّم» comes back «مق ّدم»: the mark is a separate glyph positioned over its
  letter, and every engine returns it where it was drawn. Modern technical
  Arabic is unvocalised, so **strip U+064B–U+0652** from generated text and the
  problem is gone. Hamza and madda seats (أ إ آ ئ ؤ) are letters, not marks —
  never touch those.
- **Tatweel** (U+0640) is a stretching character that arrives with pasted text.
  «الـخدمة» matches no search for «الخدمة». Strip it.
- **The lam-alef ligature** — its own section, below.

## Where a copy fault actually shows, and which half of it is yours

Two different faults arrive as one complaint, and they show up in different
readers. Take the reader seriously — the client's own observation was that «the
problem shines in a PDF editor like PDF Gear or Acrobat, not so much on the
Chrome or Edge webview», and that is diagnostic.

**Fault one: the letters are wrong.** «لاستكمال» comes back «الستكمال»,
«الوثيقة» comes back «ةقيثولا». This is the document's, it is caused by the
typeface, and it is fixable — see the two sections below.

**Fault two: the words come back in reverse order along the line.** Every PDF
headless Chrome produces stores an RTL line in visual order. Chrome's and Edge's
viewers run the bidi algorithm when they put the selection on the clipboard, so
a paste out of them reads correctly. A PDF *editor* shows the run as stored, so
it shows the line reversed — which is why an editor looks worse than the browser
on the same file.

That one is the **producer's**, not the font's, and no font, no CSS and no
`page.pdf()` option changes it: the order is decided by HarfBuzz when the run is
shaped and Skia writes the glyphs in the order it is handed. What would fix it
is a producer that writes the string in logical order and positions the glyphs,
which is what Word and LibreOffice do. Say so plainly rather than letting a
client believe the next font will fix it.

## The lam-alef ligature is the whole copy-fidelity gap

**One glyph carrying two characters cannot survive a reversed run.** An engine
that reverses an RTL run reverses the *glyphs* and keeps each glyph's ToUnicode
string intact, so a glyph mapped to «لا» lands with its own two characters the
wrong way round.

That single fact explains the whole table:

| family | poppler | mupdf | pdfium | why |
|---|---|---|---|---|
| Amiri | 30 | 30 | 30 | no ligature glyph at all — lam and alef stay separate |
| Harmattan | 31 | 24 | 24 | one glyph, two characters |
| Scheherazade New | 30 | 24 | 24 | one glyph, two characters; the hamza forms unmapped |
| Ruwudu / Lateef / Rubik / Readex Pro | 30-31 | 24 | 24 | one glyph, two characters |
| Simplified Arabic | 31 | 24 | 13 | one glyph → a presentation form, plus whole-line reversal |
| Noto Naskh Arabic | 19 | 2 | 1 | spurious spaces inside words |

Things that do **not** fix it, all measured rather than assumed:

- `font-feature-settings` with `rlig`, `liga`, `clig` and `dlig` off. Lam-alef
  is a *required* ligature; the shaper applies it whatever the CSS says.
  Verified on four families — the ToUnicode came out identical.
- Rewriting the pair in reverse order. It helps the reversing engines and breaks
  poppler by the same amount: 8/3/3 → 5/6/6.

What does fix it is `scripts/repair-tounicode.py`, run on the finished PDF:
**map each lam-alef ligature glyph to the single Arabic Presentation Form that
means exactly that ligature** — U+FEFB, U+FEF7, U+FEF9, U+FEF5. One glyph, one
character, so the reversal moves it as a unit and it lands in the right slot. It
renders as «لا» wherever it is pasted and NFKC folds it back to two letters.

    as printed          poppler 8/8   mupdf 3/8   pdfium 3/8
    the pair reversed   poppler 5/8   mupdf 6/8   pdfium 6/8
    presentation form   poppler 8/8   mupdf 6/8   pdfium 6/8   ← costs nothing anywhere

Two things about finding the glyphs, both of which cost an hour:

- **Not by name.** `lam_alef.isol`, `uniFEFB`, `afii57721` and `gid412` are all
  in the wild.
- **Not from the embedded font.** Chrome's subsetter drops GSUB entirely and
  renames every glyph to `glyph00123`. What it keeps is the original glyph
  **numbering**, so the ligature ids are read from the font on disk in `fonts/`
  and used against the PDF; the face is matched on its PostScript name with the
  subset prefix and separators stripped.

Run it after any incremental save (`saveIncr`), never before — an incremental
save appended afterwards leaves the old CMap in the file ahead of the new one.

## Cairo, measured

Recorded here because it is a face clients ask for by name, and because the
number is not what anyone expects of the most widely used Arabic UI sans in the
region:

| engine | Cairo | Harmattan (for scale) |
|---|---|---|
| poppler — Acrobat, Word | 10/11 | 10/11 |
| MuPDF | **3/11** | 8/11 |
| PDFium — Chrome, Edge, most PDF editors | **1/11** | 8/11 |

Cairo returns «على» as «عىل» and «تغيير» as «تغيري». It is **not repairable**:
the fault is the order Chrome writes the glyphs in for this face, not the
ToUnicode map, so `repair-tounicode.py` finds nothing to fix. Normalising its
presentation forms — it maps 55 glyphs to them — changes nothing either;
measured, both before and after.

So: copying out of Acrobat or Word is fine, and out of a PDFium-based viewer or
editor it is not. If a client chooses Cairo anyway, that is their call — record
the numbers beside the choice so nobody is surprised by it later, and say plainly
what the one command to revert is.
