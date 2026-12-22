# What the gates check

`ledger-check.mjs` also prints the ledger as a table — element | Flowable |
old SRS | walk | back office | disposition — which is the per-service audit to
hand a reviewer.

`flow-fidelity.mjs` gained a check for the **assignment step** on 2026-09-07.
Every `serviceTask` is a node and was always counted; the round-robin
assignment is not a node — the model states it as
`flowable:assignee = ${…getAssigneeRoundRobin(…)}` on a userTask — so there was
nothing for a node check to count, and the figure's synthetic `route-<task id>`
box was checked by nobody. It now requires that box **and** the same step in
chapter 3 and chapter 6, because a stage is not only a shape: «التوزيع الآلي»
was on the sheet the whole time it was missing from chapter 6.

The gate reads back the rectangle the generator declared for every shape and
caption (`data-el` / `data-box`) and every connector's own path
(`data-el="edge"` / `data-from` / `data-to` / `d`), and fails on:

- **overlap** — two solid things sharing space;
- **crossing** — a connector through a box, or through a caption that is not
  its own;
- **alongside** — two connectors **parallel within 6 px** for any distance worth
  seeing. This is the fault the eye reads as one thick line, and the reason a
  return stops being independent;
- **outside** — anything drawn beyond the frame.

It **counts, and does not fault, right-angle crossings**. A chart with skips and
returns cannot be planar; a reader has followed a right-angled crossing since
the first flowchart. What they cannot follow is two lines running together. If
the count runs away — past about two per connector — the layout has gone wrong
even though the gate is green, so read the number.

`scripts/check-flow.mjs` still lints a standalone `flow.json` for structure: a
branch pointing at a row that does not exist, a decision with no alternative
answer, a duplicate node id, an end node with no tone, a node with no lane, an
empty or `-` label, an untranslated action key, a label long enough to have been
truncated.

**An absent `onward` is an error; an empty one is a decision.** A flow derived
from an old SRS with no walk behind it deliberately sets `onward: ''` — no
screen has been seen, and captioning that edge «موافقة» would invent a button.
That is correct, and the linter warns rather than fails, on the condition that
an open question names the gap.
