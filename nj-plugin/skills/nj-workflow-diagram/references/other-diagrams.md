# Any other diagram, including Mermaid

## Any other diagram (architecture, sequence, org chart, timeline)

This skill builds one kind of figure. For every other kind there is no house
builder, and these four checks are the floor (2026-09-20, adapted from
cathrynlavery/diagram-design @ dc1ace4, MIT, `SKILL.md:143-160, 352-409, 445-475`;
its fonts and palette are not imported — the project's tokens apply):

- **Refuse the defaults by name**: dark background with cyan or purple glow,
  drop shadows, three equal-width summary cards, identical boxes that erase
  hierarchy.
- **One grid.** Node widths, gaps, padding and radii all come from a 4 px grid;
  a measurement off the grid is a fault, not a style.
- **Complexity budget: 9 nodes, 12 arrows.** Above 9 nodes it is two diagrams.
- **Remove test before shipping**: would a table or a paragraph do the job — then
  do not draw; can a node, an arrow or a label be removed or two nodes merged
  without losing meaning — then remove it; accent colour on at most 2 elements;
  the legend covers every type used and nothing else; the `<svg>` carries
  `role="img"` with a filled `<title>` (first child) and `<desc>`.

### Mermaid for the other diagrams (since 2026-10-01)

For an architecture, sequence, ER, state or timeline diagram **drawn from code**,
write Mermaid text from the code and render it with `mmdc` (@mermaid-js/mermaid-cli
12.0.0, MIT, global npm — run `mmdc --version` before briefing a build that needs it;
it was missing on this laptop on 2026-10-15 and a build agent silently shipped the
diagrams as code blocks; `npm i -g @mermaid-js/mermaid-cli@12.0.0` fixed it). The hand-built workflow figure in SKILL.md stays authoritative
for the workflow figure: Mermaid does not replace it, and the four checks above still apply.

(`$SKILL_DIR` = this skill's folder.)

```
mmdc -i d.mmd -o d.svg -c "$SKILL_DIR/mermaid/mermaid-config.json" -C "$SKILL_DIR/mermaid/mermaid.css" -b "#F3F8F9" -s 2
```

Config `mermaid/mermaid-config.json` carries the brand palette (from `brand/tokens.json`);
`mermaid/mermaid.css` loads Thmanyah Sans via `local()` (installed font) or from `mermaid/fonts/` (copy `thmanyah-sans-Regular.w400.woff2` and `thmanyah-sans-Bold.w700.woff2` there, e.g. from ACME `brand/fonts/thmanyah/`; not shipped, licence). With neither, text falls back to sans-serif.
Extension `.png` or `.pdf` gives those. The fonts are referenced, not embedded: do not
paste an SVG that embeds them into anything public (licence: no redistribution).
**Arabic caveat:** labels render joined and in Thmanyah, and an all-Arabic diagram
works with `flowchart LR`, the only allowed direction (the owner 2026-11-02: every diagram runs from the top left to the bottom right, in any language). Mixed Latin and Arabic in one label follows the bidi
algorithm, so check word order. Edge labels sit on the line, so `visual_gate`'s
overlap check flags them: run it on the SVG wrapped in minimal HTML, and read overlap
hits on edge labels as inherent, not a fault. Smoke outputs and notes:
ACME `documentation/10-Instagram-Reels-Review/mermaid/mermaid.md`.
