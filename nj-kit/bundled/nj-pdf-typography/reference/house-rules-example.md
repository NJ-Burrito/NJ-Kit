# House rules from one client project

These are one client's, recorded here because every document the project
produces has to match and because a rule kept in someone's head lasts one
session. Another project sets its own; the *shape* of these is the reusable
part.

## The typeface is recorded, and there is only one

`.pdf-typography.json` → `fonts: ["Cairo"]`, no per-document override, and the
vault holds nothing else. A build that names a family inline has silently left
the house style, which is how a set of documents ends up in three faces — so
**never pass `fonts:` to a document build**. It is for specimens and
copy-fidelity probes only.

Wire two assertions and the rule holds itself up: `check-pdf.py` lists every
font in the PDF, and the project's acceptance check compares that list against
the record.

## The client's type scale, asserted on the printed file

A client who has a house style will give it to you as sizes, not as tokens:

| what | size | weight |
| --- | --- | --- |
| document title | 24 | Bold |
| Heading 1 | 18 | Bold |
| Heading 2 / 3 | 14–16 | Bold |
| body text | 14 | Regular |
| tables and screens | 12 or 14 | — |

Declare them once as custom properties and read them everywhere. Then **assert
them on the PDF, not on the stylesheet** — a token can say 14pt while a rule
three hundred lines down overrides it, and only the printed file knows which
won. Read the sizes off the spans and fail on any that is not in the set.

Allow, and name, the sizes that are deliberately below the standard: captions
and control-table labels at 10pt, running head and folio at 9pt. Everything a
reader reads as prose is on the list.

## A figure is proved clean, never eyeballed clean

Two gates, both hard:

1. **No collisions.** The generator declares the box it drew for every shape,
   label and connector, and every arrow declares its path and endpoints; a
   checker reads those back and reports overlaps, arrows through unrelated
   nodes, and anything outside the frame. Exit 1 on any fault.
2. **No illegible type.** Below **7pt** a printed flowchart stops being one. The
   build reports the size the labels will print at; do not ship past it.

Deriving the boxes by parsing the SVG back is a second implementation of the
same geometry, and the two disagree the first time either changes. The generator
is the only thing that knows where it put something, so it is the thing that
says so.

**Place labels last, against everything already drawn.** A label is the only
movable thing on a figure — a node's position states who does the work, a
connector's states where the flow resumes — so nudge it across its own edge,
nearest offset first. Tuning constants until nothing overlaps produced four
rounds of whack-a-mole here: six faults, then four, then nine.

**Grow a connector out of the line, do not lay it on top.** An arrow with a
circle painted over its end is two objects competing for one spot. One stroke
that runs to the ring, parts into two half-circles, and carries on cannot
collide with itself.

## Fixing the page size is a content decision, not a layout one

> **The the client reversed this on 2026-09-04**, and the reversal is as
> instructive as the rule: «one page, one continuous workflow, with every
> decision or button available at each stage, no shortcuts» won over the A4
> constraint, and the sheet became A2 or A1 again. The arithmetic below is what
> made the conflict visible in the first place — keep it.

«Limit it to A4 landscape» is a legitimate and common instruction, and it is not
a tuning parameter. **A4 landscape has a fifth of A2's drawing area, and type
size scales with the square root of area** — so a figure that reads at 8.3pt on
A2 reads at 3.7pt on A4, and no arrangement recovers that. Measured here across
thirty combinations of column count and column width: the best any of them
reached was 4.0pt.

The three real levers, in the order they should be tried:

1. **Carry less.** Take out of the figure what is already in the text beside it.
   A box listing a desk's whole action bar is eight lines tall; the same
   captions are in that desk's table, where a developer reads them anyway.
2. **Say less per stage.** One gateway carrying both its exits instead of two
   consecutive gateways halves the columns a desk costs.
3. **One band per sheet.** A banded pool is already a chart continued, with
   connectors joining the bands. Giving each band its own page is the same idea
   one level up and is how long pools have always been printed — and it is the
   lever that buys back the area the page size took away.

Shrinking the type is not on the list.

---

## A ring on a line owns clearance at both ends, measured on paper

A jump marker — the lettered circle that says «the flow resumes where this
letter appears again» — is usually drawn as a circle painted over the end of an
arrow. That is two objects competing for one spot: the circle covers the
arrowhead, the arrowhead pokes out of the circle, and every fix moves the
collision rather than removing it.

Draw it as **one stroke in the connector's own colour**: a leg in, the ring, a
leg out carrying the arrowhead. Then let the ordinary arrow attach at the *far
end of a leg*. If the leg is long enough, the ordinary arrow can never reach the
ring however the layout moves — the clearance is structural instead of tuned.

Three things make it hold:

- **Specify the leg in millimetres on the printed sheet, and check it there.** A
  leg long enough in the drawing and short on the page is a leg that failed. Have
  the generator record the leg it drew (`data-leg`, in viewBox units) and have
  the checker convert it through the sheet the figure actually prints on.
- **Solve the width, the legs and the gutters together.** A leg's length in
  drawing units depends on millimetres per unit, which depends on the figure's
  width, which depends on the gutters, which have to hold a leg. Two passes of
  the fixed point settle it; a third changes nothing. A gutter derived from what
  goes in it cannot be too small — one chosen by eye always eventually is.
- **The obstacle is the whole assembly, not the ring.** Clearance that labels may
  be placed on is not clearance.

And: **a marker belongs to the node it serves, not to the one it left.** In a
banded or paged figure, the receiving half of a jump belongs with its target. Get
that wrong and it draws on a part of the figure that does not contain it — which
a collision check catches and no eye does.

## When two client rules contradict, the newer one wins and you say so

«Limit it to A4 landscape» and «one page, one continuous workflow, with every
decision or button available at each stage, no shortcuts» cannot both hold: the
second puts eight lines of text in every box, and A4 landscape has a fifth of
A2's drawing area.

Take the newer rule, implement it fully, and **say plainly in the report which
older instruction it displaced and what that cost** — here, two of eight
documents now take an A1 fold-out. Do not quietly average the two into something
that satisfies neither, and do not ship the older rule with type nobody can read
in order to look obedient.

Keep the superseded rule visible in the skill, marked as superseded, with the
measurement that settled it. The next person needs to know it was considered,
not that it was never asked for.

---

## Two corrections worth carrying, both from the same afternoon

**A clearance is as long as it needs to be, not as long as it sounds.** «2cm»
was asked for and «2mm» was meant: the leg's job is to stop two strokes meeting
at a tangent, and two millimetres does that. Two centimetres did it too, and ate
a fifth of the figure's width — width the labels needed, on a page size that had
none to spare. When a client gives a number for a clearance, check what it costs
before implementing it, and say what it costs.

**A checker that silently stops checking is worse than no checker.** A collision
check keyed on `data-el="conn"` immediately followed by `data-box`. A connector
gained a `data-leg` attribute between them, the regex stopped matching
connectors, and the checker reported a figure with three rings drawn across three
nodes as clean — every gate green.

- **Match tolerantly**: allow any attributes between the ones you key on.
- **Print the counts** — boxes and edges found per figure. A count that drops
  when nothing was removed is the checker losing sight of something, and it is
  the only signal that a check has gone blind. Here it was 44 boxes where there
  should have been 58.
- **Never take a green check as proof on its own.** Rasterise the output and
  read it. The check that passed was blind to the connectors, and the *other*
  defect on the same page — text spilling out of every diamond — was something
  no collision check was ever going to catch.

## Size shapes from the column, not with a fixed inset

`BOX_W = COL_W - 52` is right for the 200-unit column it was written against and
nonsense for a 90-unit one: the diamond came out 28 units wide, its text wrapped
at the eight-character floor, and every label hung out of both sides of its
shape. Use proportions — and remember that **a diamond needs more width than a
rectangle for the same words**, because it tapers to a point above and below.
Its height is about 1.7 times its text block, not its text plus padding.
