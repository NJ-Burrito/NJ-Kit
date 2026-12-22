# Print hazards, painting the sheet, bidi text, pagination

Contents:

- A template's relative paths resolve against the template
- Nothing on a printed page may carry alpha
- Never fake a weight with a stroke
- The sheet is painted by `@page`, and by nothing else
- Brackets: a pair is isolated together, or not at all
- Typographic noise, and what a client means by it
- Pagination: a page break is a decision about meaning, not about space
- How that becomes CSS
- CSS cannot balance a page. Print it, measure it, print it again.
- Latin inside Arabic: isolate the run, not the word
- A tinted block is a band of the page, not a card on it
- A negative margin widens the page, and an RTL document slides left

## A template's relative paths resolve against the template

`url('fonts/AmmanV3Sans-300.ttf')` in a stylesheet at `templates/PROJ/x.html`
means `templates/PROJ/fonts/…` — not `templates/fonts/…`, where the fonts
actually live. That one level cost every manual built from that template its
typeface: the face never loaded, Chrome fell back, and nothing said so.

It hides well because a sibling template one directory up works perfectly with
the identical rule, so the path *looks* proven. **Check asset paths whenever a
template moves or a new one is added**, and confirm with the font list of the
PDF rather than by eye — a fallback that reads acceptably is the failure mode.

## Nothing on a printed page may carry alpha

`opacity` on text, `rgba()` on a rule, a PNG with an alpha channel — any of them
makes Chrome composite the page as a transparency group, and **every glyph on
that page is then written as a Type 3 outline**. The font list loses its names,
the text layer is written twice, and selection behaves like a picture.

It is easy to miss because the page looks perfect. Three lines of `opacity` on a
cover did it once; a single `rgba()` hairline did it again; a transparent logo
did it a third time.

Use solid colours mixed to the same value over their ground, and flatten images
onto the background they sit on. Keep the cut-out version beside the flattened
one for grounds that are not flat.

## Never fake a weight with a stroke

-webkit-text-stroke looks like the obvious way to thicken a Light face that has
no Regular. It destroys the PDF.

Chrome stops emitting glyphs from the embedded font and draws them as **Type 3
outlines**: unnamed fonts in the font list, the text layer written twice, and
selection that behaves like a picture. Measured on one document — extractable
text went from 26,986 characters to 51,359, and the audit lost every font name.

The same applies to text-shadow and anything else that forces Skia off the glyph
path. When a family has no Regular, the answers are size, colour and leading:
half a point larger, secondary text darkened. Not a fake stroke.

## The sheet is painted by `@page`, and by nothing else

A background on the root element or on `body` paints the page's **content
box**. On a document with a warm paper and a 16mm margin that is a cream panel
inside a pure-white frame, with a visible join on every sheet — the client's
words were «the padding is gold but the background is white, make it seamless».

Six candidates were printed and their corners sampled
(`ground-probe.mjs` pattern: paint a loud colour, read the four corners of the
raster). Only one reaches the margin:

| rule | corners |
|---|---|
| `html{background}` | white |
| `body{background}` | white |
| both | white |
| `position:fixed` box, `inset:0` | white |
| `position:fixed` box, negative insets | white |
| **`@page{background:…}`** | **painted** |

The propagation rule that would make the root's background cover the canvas
does not survive printing, and `printBackground: true` is not the missing
switch — it was already on for every row above.

Two things follow:

- **`@page` takes a literal, not a token.** There is no element in scope inside
  `@page`, so `var(--paper)` resolves to nothing and the declaration is dropped
  in silence. Read the colour from wherever the tokens come from and write it
  in.
- **Then take the background off `html` and `body`.** Painting it twice is
  invisible — same colour — but it draws two more full-height rectangles into
  every page, and anything measuring the page afterwards counts them as content.
  That is not hypothetical: it made a pagination check report a page holding
  four lines as 94% full, and the fix looked broken for an hour.

And where a coloured band is meant to reach the trim, **bleed it**. A box laid
out to the exact page width leaves a hairline of paper once the sheet is rounded
to points — 1.3mm of white down the edge of a navy spine, unmistakable against
the colour beside it. A box that overshoots cannot leave a gap, and the page
clips the overshoot, so the bleed costs nothing.

## Brackets: a pair is isolated together, or not at all

`bidi()` wraps Latin and numeric runs in `<bdi dir="ltr">` so they do not
reorder. An opening bracket immediately before such a run belongs **inside** the
isolate — «(SRS)» prints as «)SRS(» without it.

But only when its partner is in the isolate too. «سنوية (12 شهرًا)» put `(`
inside the isolate around `12`, where it is drawn unmirrored, and left `)`
outside in the Arabic run, where it is bidi-neutral and mirrors. Both halves
came out pointing the same way and the reader called it a typo.

The rule is the one a proofreader would state: **a pair is set together or not
at all.** Closing bracket inside the run → the pair is Latin, both halves go in
the isolate. Pair straddling Arabic → both halves stay outside, mirror together,
and enclose the phrase the way an Arabic paragraph encloses one.

## Typographic noise, and what a client means by it

«Remove the AI noise typemarks like long lines ــــ or any other type marks» is
a specific and correct complaint. The em dash is an **English** parenthetical
device; Arabic apposition takes a comma, and a document with a dash on every
second line reads as machine-set.

Convert a *spaced* dash only — «14–16» keeps its dash, because there it is a
range and not an aside. Then check the output, not the source: the one place
text reached paper without passing through the tidy-up was an SVG diagram's
labels, which escaped their own way, so five em dashes survived on the one page
most likely to be photographed. **Anything a reader sees goes through the same
function, whatever draws it.**


## Pagination: a page break is a decision about meaning, not about space

The print engine breaks where the box runs out. Left alone it will split a
heading from its first sentence, carry a table's introduction on one page and
the table on the next, and leave a single line of a section stranded at the top
of a fresh sheet. Every one of those reads as carelessness, and the reader
blames the document rather than the renderer.

The client's rule, stated once and applying to every document this project
produces:

1. **A topic does not start at the foot of a page.** If what fits under a
   heading is less than about half the topic's own content, the whole thing
   moves to the next page. A topic that then runs over several pages is fine —
   it is only the *start* that must not be stranded.
2. **A table and the text that introduces it stay together.** Splitting them
   leaves a table nobody can read and a sentence pointing at nothing.
3. **Never split a chart, a drawing or a diagram.** It goes whole onto a page,
   or onto a fold-out of its own.
4. **A section does not end in one or two stranded lines.** Where a page is
   otherwise full of one topic and a couple of lines are left over, break
   earlier and carry roughly half of the remainder across.

### How that becomes CSS

**Chromium honours almost none of the CSS you would reach for first.** Measured,
not assumed: `orphans`, `widows` and `break-after: avoid` on headings were all
added to a thirty-page document and moved **not one page break** — verified by
diffing the first line of every page before and after. Do not spend time tuning
them.

What Chromium does honour is **`break-inside: avoid` on a box that fits within a
page**. So pagination is done by *grouping in the renderer*, not by asking CSS
to be clever:

```css
.keep { break-inside: avoid }           /* the only rule that does any work */
thead { display: table-header-group }   /* a long table repeats its header */
figure, .fig { break-inside: avoid }

/* Kept because other engines honour them and they cost nothing.
   Nothing here relies on them. */
body, p, li, td, dd { orphans: 3; widows: 3 }
```

and in the code that emits the HTML:

- **A heading is wrapped with the block beneath it** in one `.keep`.
  Concatenating them is not enough — they must sit inside one box the engine
  will not split.
- **A lead-in and a short table are wrapped together** in one `.keep`.
- **A lead-in and a *long* table become `<caption>` + table.** A long table
  cannot be wrapped, but a caption is part of the table box and travels with its
  first fragment — so the two can never be separated however far the table runs.
  This is the only mechanism that works for long tables.

**Only group what fits.** `break-inside: avoid` on a box taller than a page
cannot be honoured, so the engine ignores it and breaks anywhere — worse than
not asking, because the rule reads as though it is working. Gate grouping on a
size proxy the renderer can measure: row count for tables, paragraph count for
prose.

**`break-inside: avoid` on something taller than a page is a trap.** The engine
cannot honour it, so it silently ignores it and breaks anywhere — which is worse
than not asking, because the rule reads as though it is doing something. Group
only what genuinely fits: a heading with its first paragraph, a table with its
lead-in, a figure with its caption. Never a whole chapter.

**Rule 4 is the one nothing can express.** Chromium ignores `orphans`/`widows`,
so a two-line remnant cannot be prevented declaratively — it would need a
measuring pass that lays the document out and re-flows it. Grouping removes the
faults anyone actually reports: a lone heading, a divorced table, a split
figure. Stop there. If one section still lands badly, give it `break-before:
page` and say why in a comment.

**Grouping costs pages, and that is the trade.** Keeping topics whole grew this
project's documents by about one page in thirty. A page that ends early because
the next topic would not fit is the intended outcome, not a regression.

**Check it by looking.** Rasterise the built PDF and read the page boundaries —
`page N ends with …` / `page N+1 begins with …`. A pagination bug is invisible
in the HTML and obvious in the render, and it is the single most common reason a
document that passes every automated check still looks wrong to a client.

### CSS cannot balance a page. Print it, measure it, print it again.

Everything above holds a topic together. What it cannot do is notice that the
result wasted a sheet — «point 2.16 is in its own page, add the next point under
it, no need for a full page for one line». That fault only exists *after*
pagination, and the HTML has no pages in it.

So the document is printed **twice**: the first print is the measurement, not a
draft.

1. Print. Measure each sheet: how much of the text area it uses, its first line,
   whether it is a named landscape page.
2. Two corrections, both the client's own rules stated literally:
   - a chapter standing immediately behind a nearly-empty sheet (< 40% used)
     gives up its forced page break and carries on down that sheet;
   - a long table whose last page is a stub gets a break inserted earlier, so
     its last two pages come out roughly equal. A table is the case CSS cannot
     touch at all: `break-inside` on the whole thing is ignored because it does
     not fit, and Chromium's `orphans`/`widows` do not apply to rows. Two
     tables with `break-before:page` on the second is the mechanism —
     `break-before` on a `tbody` is ignored.
3. Print again, with those two changes. **Then stop.** A chapter moving up can
   strand a different page, and chasing that oscillates.

When the first print has nothing to correct, it *is* the deliverable and the
second print never happens.

Three things the measurement has to get right, each of which produced a
convincingly wrong answer first:

- **Exclude the running head and folio by position.** Chrome prints them into
  the page margin, so every page otherwise "ends" with its page number and
  "begins" with the document id — which makes every seam look like a one-line
  remnant and hides the real ones.
- **Exclude the sheet's own background rectangle.** With `@page{background}` and
  a background on the root, three full-page rects are painted on every sheet,
  and counting them reports a page holding four lines as 94% full.
- **Count images and vector art**, not just text. A page holding one screenshot
  is full.

## Latin inside Arabic: isolate the run, not the word

In an RTL paragraph every neutral character — bracket, comma, full stop, slash,
apostrophe, quotation mark, and any digit sequence — takes its direction from
its neighbours. Get that wrong and the text is not merely ugly, it is **wrong**:
«(SRS)» prints as «)SRS(», «jpeg, jpg, png» prints as «jpg ,jpeg», a version
«v1.2» reverses, and a date «4/8/2025» can come apart.

The fix is to wrap each Latin/numeric **run** in `<bdi dir="ltr">`, and three
details decide whether it works:

- **The whole run, not each word.** Wrapping token by token leaves the
  separators outside the isolates, where they are still neutral — which is
  exactly how «jpeg, jpg» ends up reversed.
- **The opening bracket belongs inside.** A lone `(` in an Arabic run is
  neutral and mirrors; matching it as part of the Latin run keeps the pair
  together.
- **Escape per segment, not up front.** Escaping first turns `&` into `&amp;`,
  whose letters the pattern then matches and splits down the middle.

Brackets around *Arabic* need no isolation — they mirror correctly on their own,
and «( نص )» is right as it stands. It is only neutrals adjacent to Latin or
digits that go wrong.

**Apply it to every string that reaches the page, not just the obvious ones.**
The metadata fields get isolated early because they are visibly identifiers; the
bug survives in titles, headings and body prose, which is where a service name
carrying a `/` or a fee carrying a currency actually lives.

## A tinted block is a band of the page, not a card on it

A panel inset from the measure has four visible edges and reads as something
pasted on afterwards. The client's words: «keep the light gold bg for the fields,
but don't make it like a sticker on the page — make it the page».

Carry the tint out to the trim and it reads as the sheet itself changing colour
for the length of a topic, which is what a banded document does:

```css
:root{ --page-side:16mm }                    /* the same number @page uses */
.band{
  margin-inline: calc(0mm - var(--page-side));
  padding-inline: var(--page-side);          /* text stays on the measure */
  border-top: 2px solid var(--accent);       /* not a leading-edge rule */
}
```

Two details that matter:

- **State the side margin once.** The bleed is that margin negated, and two
  numbers that must be equal should never be written twice — a change to the
  measure otherwise leaves bands stopping short of the trim or running past it.
- **Move any accent rule from the leading edge to the top.** On a full-bleed
  band a vertical rule sits in the trim, where a binder or a guillotine takes
  it.

The same rule applies inside figures: a label knocked out in white on a tinted
lane is a white sticker on a coloured page. Knock out in the colour the label is
standing on.

## A negative margin widens the page, and an RTL document slides left

A full-bleed band needs `margin-inline: -16mm`. But a negative margin does not
merely move a box — it makes it **wider than its container**, and Chrome answers
that by widening the whole document's layout box. In an RTL document the extra
width is added at the reading edge, so every page slides away from it.

Measured on a 209.9mm page: the sheet's own ground came out **228.9mm** wide and
the text block sat at 4.8..178.3mm instead of 16..194mm. The client saw it as
«the pages are shifted to the left». Two boxes were doing it — a cover's
bleeding spine, and the bands in one chapter — and each contributed
independently, so removing one left the fault looking half-fixed.

Clipping the overflow is not the fix: what overflows *is* the bleed.

**Put the measure on a wrapper and give the page no side margin at all.**

```css
@page { size: A4 portrait; margin: 18mm 0 16mm }   /* no side margin */
.wrap { padding-inline: var(--page-side) }          /* the measure lives here */
.band { margin-inline: calc(0mm - var(--page-side)); padding-inline: var(--page-side) }
```

A band then bleeds to the wrapper's own edge, which is the trim, and nothing is
ever wider than the sheet. The running head and footer are unaffected: Chrome
draws them in the page's margin box and they carry their own padding.

For a full-bleed element that is *not* in the flow — a cover's spine — give its
container `overflow: hidden`. The container is exactly page-sized, so the bleed
is clipped by the page rather than allowed to widen it.

**Check it with a number, not by eye.** Extract the page's own background
rectangle and compare its width to the page's: if they differ, something
overflows, and no amount of squinting at a raster will show you which page it
started on.
