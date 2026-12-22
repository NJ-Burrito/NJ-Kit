---
name: nj-workflow-diagram
description: 'Draw or fix an SRS workflow figure «مخطط سير العمل» from evidence: one box per element the model walks, left-to-right, an «إجراء» decision after any multi-exit task. Triggers: flowchart, swimlane, diagram wrong, unreadable, cluttered, incomplete, missing branch, return loop.'
---

# The workflow figure

A workflow diagram in a requirements document is not decoration. It is the
claim the whole document is checked against: *this is who does what, in this
order, and these are the ways it can end.* If the figure and chapter 6 disagree,
the figure is what a reviewer believes, because it is the thing they can read in
one pass.

So it is **derived, never drawn**. The same evidence produces the same picture
every time, which is the only property that makes a diagram reviewable at all.
A hand-tuned figure is out of date the moment the service changes and nobody
can tell by looking.

**Project standard:** read [references/project-standard.md](references/project-standard.md) before drawing a figure for one of the PROJ services; other projects substitute their own standard.

## The three rules that outrank everything

Every diagram bug this project has shipped was one of these being broken.

1. **Every decision shows both answers.** A gateway with only the happy path is
   worse than no gateway: it asserts there is no other way out. If a desk offers
   «رفض», the figure shows where رفض goes.
2. **Every stage is named in the portal's own words.** Not a paraphrase, not a
   translation, not what the old SRS called it. The button says «إرسال لرئيس
   القسم»; the edge says «إرسال لرئيس القسم».
3. **Every return is independent and visible.** A return that curls back onto
   the line it came from, or that shares a corridor with the return beside it,
   has told the reader nothing. Each one gets its own lane, its own label and
   its own ending.
4. **One chain, and nothing drawn with no way into it** — client (the owner),
   2026-09-15. «the main black arrow is not fully connected — it's like two
   loops instead of one.» The sheet must be walkable from the start terminator
   to every shape on it. `flowable-to-desks.ts` walks the model along the
   **order-1 exit of each gateway**, so a routing gateway's other arm never
   joins the spine: on `service-d` the whole
   «رئيس قسم الأنظمة والخدمات → فني قسم الأنظمة والخدمات» branch of
   `REQUIRED_SECTION` arrived `detached` and was drawn with no edge into it
   from anywhere a reader could start. Every legibility gate passed — an island
   collides with nothing. `figure-compact.ts` now walks back through the struck
   rows to the nearest **reachable** surviving row and gives it the branch (a
   gateway's condition key is not a button, so that edge takes no caption, the
   same as the start arrow), and `flow-fidelity.mjs` fails on any shape the
   sheet cannot reach from «إرسال الطلب». Test **reachability**, never
   in-degree: the island had an incoming edge on every shape in it, from its
   own rework bubble. A shape the *model* gives no inbound flow at all
   (`service-b`'s «اللجنة») is reported, never repaired — the
   figure may not invent a route.
5. **A rework bubble's way back carries the applicant's own word.** The
   «إعادة تقديم الطلب» bubble's return edge was pushed with an empty label, so
   every compact sheet in the set carried one unlabelled black arrow per bubble
   running into a desk — ten of them across seven services, and the client read
   the first he met as «a direct black arrow». The caption is «إعادة الإرسال» /
   «إتمام الطلب», read off the struck applicant row, never composed.

Nothing is dropped from the chart to make it fit. Read [references/layout-sizing.md](references/layout-sizing.md) when a figure does not fit or a row wrap is being decided.

## References

Open these on demand — each is verbatim content moved out of this file so the
spine stays short. None of it changed; only the location did.

- `references/design-rules.md` — the full D1–D27 symbol/colour/line/type rule
  catalogue with sources, and "what the figure does with them". Open before
  re-deriving or re-justifying any rendering choice.
- `references/house-standard.md` — every measured number: canvas, shape
  geometry, connector weights/dashes/heads, the palette, caption placement,
  the subtitle table. Open when implementing or checking exact geometry.
- `references/layout-sizing.md` — the one-page-by-proportion search, the
  row-wrap rule and its worked examples, and payment placement. Open when a
  figure will not fit or a wrap decision is being made.
- `references/evidence-ledger.md` — the ledger disposition table, the
  select-one-merge failure history, the reconciliation line, the per-element
  source table, the walk-as-source rule, the precondition/timer/caption-dictionary
  sections, and the old-SRS rule. Open when tracing where an element's wording
  or existence comes from.
- `references/measure-face.md` — the three numbers to measure in a real type
  face before trusting fit (advance width, glyph box, text-anchor direction).
  Open before assuming a new face behaves like Cairo did.
- `references/failures.md` — full failure catalogue: every symptom that has
  shipped, its cause, its fix, and what was tried and abandoned. Open when a
  symptom mid-build matches one of its rows.
- `references/palette.md` — the CIEDE2000 dichromacy measurement and the
  search that anchored the palette on Tol's `light` scheme. Open before
  re-measuring or re-justifying a role's colour.

## The layout, in ten lines

0. **The chart is the model, not a summary of it.** Every `userTask`, every
   `serviceTask`, every `endEvent` and every named flow the process model holds
   is on the sheet — the desks *and* what runs between them: the routing step
   that hands the request to a role, the notification, the bill, the draft, the
   ready-to-sign mark. Client instruction, 2026-09-07: «make sure the diagram
   matches Flowable and every decision option and route includes everything;
   you forgot a lot of steps such as التوزيع الآلي». A chart of the people only
   is a chart of half the service, and it passes every legibility check ever
   written — a missing stage collides with nothing. Prove it with a gate that
   counts the model's own elements against the sheet's shapes
   (`tools/srs/flow-fidelity.mjs` in the PROJ pipeline), not by eye.
1. Read the rows into a **chain**: one box per stage, plus a small «إجراء»
   diamond after any stage with more than one way out. A stage whose own name
   ends in «؟» *is* the diamond, and so is a decision the system makes for
   itself — a gateway no task owns, which carries no name a reader could use
   and is drawn as a bare «إجراء».
1b. **The chain starts when the request is sent** — client (the owner),
   2026-09-15. «مخطط سير العمل» begins «عند إرسال الطلب»: the start terminator
   **is** the submission event, labelled **«إرسال الطلب»**, and nothing the
   applicant does before pressing it is a box — not signing in, the service
   card, the undertaking, the lookup that pre-fills the form, a «تحقق» gate,
   filling the panels, attaching, a fee paid before submit, nor any
   «تقديم الطلب» applicant stage. The first drawn box after the terminator is
   the first post-submission element the model walks: the routing step where
   there is one, otherwise the first desk. Everything the applicant does
   **after** submitting is unchanged — the rework task, «إرجاع لمقدم الطلب»,
   «إعادة الإرسال», and a payment step that follows submission all stay, drawn
   exactly as before. Only the drawing changes: §2.11, chapter 3 and chapter 6
   keep every row, and the omitted pre-submission stage takes its own ledger
   disposition (`not-a-stage`, reason «مرحلة سابقة لإرسال الطلب») so that
   «decided against» is still told apart from «went missing».

Items 2–10 (grid rows, bands, channels, lane routing and label placement) are in [references/layout-algorithm.md](references/layout-algorithm.md): read it before changing the layout or routing code.

## Build order

1. **Collect.** Panels, per-desk action bars, fee rows, output name, route.
2. **Fold captions before matching.** The portal writes «إرسال» at one desk and
   «ارسال» at the next. Fold `أإآٱ→ا`, `ى→ي`, `ة→ه` before comparing. An
   allowlist missing a variant stops a walk; a never-press list missing one
   presses «ارجاع» and sends a live request backwards.
3. **Classify each action** into onward / refuse / return, by matching the
   folded caption. Keep the **original** string for the label.
4. **Build the rows** — applicant rows, then routing, then one row per desk.
5. **Place payment** by the observed route, not the desk ordering.
6. **Render**, then **gate** — `flow-collisions.mjs` (legible),
   `flow-fidelity.mjs` (complete, against the model **and the walk**),
   `caption-check.mjs` (in the site's own words), `spine-solid.mjs` (the
   forward chain solid black at full weight, and no desk reachable only by a
   dashed line) — then rasterise the sheet and
   look at it. `diagram-audit.mjs <service>` regenerates the three-source
   comparison table automatically, and its «اتفاق ثلاثي: N من M» line is the
   number to quote when someone asks whether the figure got better.

## Verify before you call it done

```bash
npx tsx src/srs/build.ts <service> --from 1     # --only 3 will not pick up a new walk
node tools/srs/ledger-check.mjs   <service>     # every element has a disposition, and the document carries it
node tools/srs/flow-collisions.mjs <service>    # legible
node tools/srs/flow-fidelity.mjs  <service>     # complete — model AND walk AND every automatic step
node tools/srs/caption-check.mjs  <service>     # the site's own words
node tools/srs/diagram-audit.mjs  <service>     # the three-source table, and the agreement count
python tools/srs/palette-check.py <service>    # every colour drawn is on a ramp
```

And **look at it**, because none of the above can:

```bash
npx tsx tools/srs/design-shot.ts  after <service…>   # the figure straight out of checkpoint 2
node  tools/srs/figure-shot.mjs   artifacts/srs/PROJ/audit/design/*-after.svg
npx tsx tools/srs/legend-sample.ts                   # the key on its own sheet
```

Read the PNGs and answer five questions. They are the design's acceptance test
and they are not things a gate can ask: **can a reader follow the main path
end to end; spot every return; tell a human task from a system one; tell a path
somebody has walked from one only the model claims; and read every label.**

Read [references/gates.md](references/gates.md) when a gate fails, before reading its crossing count (check it even when every gate is green), when you lint a standalone `flow.json`, or when a flow derived from an old SRS has an empty `onward`.

**`--from 1`, not `--only 3`**, whenever a walk, a control dump or the caption
dictionary has changed: the applicant rows, the verify gates and the desk
subtitles are all decided in stage 2, and re-rendering checkpoint 3 keeps the
old ones.

## Any other diagram (architecture, sequence, org chart, timeline)

Read [references/other-diagrams.md](references/other-diagrams.md) before drawing one. Every diagram runs left to right in any language (`flowchart LR` only).

## When someone says "the diagram is wrong"

Ask which of the three rules it breaks — a missing answer, a renamed stage, or a
return you cannot follow. It is almost always one of them, and each has a
different fix. Then check the failure catalogue above by symptom before reading
any code.
