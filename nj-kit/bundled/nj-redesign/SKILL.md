---
name: nj-redesign
description: Upgrades existing websites and apps to premium quality. Audits current design, identifies generic AI patterns, and applies high-end design standards without breaking functionality. Works with any CSS framework or vanilla CSS.
---

# Redesign Skill

## How This Works

When applied to an existing project, follow this sequence:

1. **Scan** — Read the codebase. Identify the framework, styling method (Tailwind, vanilla CSS, styled-components, etc.), and current design patterns.
2. **Diagnose** — Run through the audit below. List every generic pattern, weak point, and missing state you find.
3. **Fix** — Apply targeted upgrades working with the existing stack. Do not rewrite from scratch. Improve what's there.

## Design audit

At step 2, on every run, read [references/audit.md](references/audit.md) in full and check the project against it: typography, colour and surfaces, layout, interactivity and states, content, component patterns, iconography, code quality and strategic omissions.

At step 3, before replacing a generic pattern, read [references/upgrades.md](references/upgrades.md) for high-impact typography, layout, motion and surface techniques.

## Fix Priority

Apply changes in this order for maximum visual impact with minimum risk:

1. **Font swap** — biggest instant improvement, lowest risk
2. **Color palette cleanup** — remove clashing or oversaturated colors
3. **Hover and active states** — makes the interface feel alive
4. **Layout and spacing** — proper grid, max-width, consistent padding
5. **Replace generic components** — swap cliche patterns for modern alternatives
6. **Add loading, empty, and error states** — makes it feel finished
7. **Polish typography scale and spacing** — the premium final touch

## Rules

- Work with the existing tech stack. Do not migrate frameworks or styling libraries.
- Do not break existing functionality. Test after every change.
- Before importing any new library, check the project's dependency file first.
- If the project uses Tailwind, check the version (v3 vs v4) before modifying config.
- If the project has no framework, use vanilla CSS.
- Keep changes reviewable and focused. Small, targeted improvements over big rewrites.

## No AI-slop fallback (standing rule, 2026-11-28)

Binding on every page, site or screen this skill produces or reviews:

1. **Content ships in the raw HTML.** Every route carries its real text, headings and links in the server response (static or prerendered), not only after JavaScript runs. Check: `curl -s <url>` with no JS shows the headline, body copy and nav links; a route that returns an empty shell fails.
2. **Nothing generated ships unaudited.** Generated copy and template visuals pass `nj-de-slop` in detect mode, then a line-by-line read, before publish. Fix every hit (em-dash chains, filler triads, "elevate / seamless / unlock", stock gradients, placeholder icons, lorem, generic hero art).
3. **Never fall back to generic.** When real content, data or an asset is missing, leave a visible TODO and report it; do not fill the gap with plausible boilerplate copy or stock template visuals.
