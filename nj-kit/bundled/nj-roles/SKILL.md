---
name: nj-roles
description: 'Runs a five-role planning panel (BA, QA, PO, architect, UX/Arabic) for gaps, risks, acceptance criteria and test scope. Use before a task, tickets or requirements. محلل أعمال، راجع كفريق، معايير القبول'
category: method
---

# nj-roles: five seats, one plan

Each role has its own prompt file in `roles/`. Read the files you need. Agents without the Skill tool
(for example the NJ-QA leader) read them by path. A role speaks only from its own seat, cites what it
read (file:line, ticket key, screen name), and writes "not confirmed" where it is guessing.

| Seat | File | Answers |
|---|---|---|
| Business Analyst | `roles/business-analyst.md` | What is the need, who are the actors, what are the rules, and what is missing or contradictory? |
| Senior QA Engineer | `roles/qa-engineer.md` | What are the risks, what is in scope, which technique fits, and what are the exit criteria? (backed by `nj-qa-engineer`) |
| Product Owner / PM | `roles/product-owner.md` | Why now, what is the priority, what must ship first, and what are the acceptance criteria and the done line? |
| Solution Architect | `roles/solution-architect.md` | Which systems, data and integrations are involved, and what constraints and failure points exist? |
| UX / Arabic content reviewer | `roles/ux-arabic-reviewer.md` | Can a real user finish the task, does the Arabic read well right to left, and are the labels consistent? |

## Running the panel

1. **One input** for every seat: the request, ticket set, requirement document or harvested screens.
2. **Pick the seats.** The default is all five. A pure test run uses BA, QA and UX. A design question uses BA, PO and Architect.
3. **Each seat writes its block** in `roles/_output-template.md` shape, under 25 lines. Run in parallel only when the
   input is large. Otherwise one model plays the seats in order: BA → PO → Architect → QA → UX.
4. **Merge:** conflicts between seats go in a table (point | seat A says | seat B says | evidence). Open questions for
   the owner go through AskUserQuestion, not prose.
5. **Checkpoint file:** save the panel as `roles-panel.md` next to the work. The plan reads it, so a later
   revision re-runs one seat instead of all five.

## Hook: NJ-QA planning phase

In an NJ-QA run, the **director** (scoping a batch) and each **leader** (organising one service's notes into routes)
run the panel before routes are cut:

- **BA:** groups notes by business rule and flags notes that contradict the Flowable or the card.
- **QA:** sets the risk order of routes and the technique per note.
- **PO:** says which notes block acceptance (test first) and which are cosmetic.
- **Architect:** names the desks, integrations and data each route touches, and the shared accounts that must not collide.
- **UX/Arabic:** lists wording and RTL checks that the testers and the scavenger should add.

The leader writes `roles-panel.md` into the service's run folder. Routes cite it. The panel never tests and never writes to Jira.

Rules that still hold: evidence beats memory, the owner decides, one fact per finding.
