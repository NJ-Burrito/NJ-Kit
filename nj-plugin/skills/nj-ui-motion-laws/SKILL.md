---
name: nj-ui-motion-laws
description: 'Applies 55 UI motion and UX laws as build rules with numbers, plus a CSS motion linter. Use for UX or design review (Vercel guidelines: nj-ui-guidelines), why does this feel slow, forms and errors, micro-interactions. حركة الواجهة، تحسين التفاعل'
---

# UI motion laws

Fifty-five laws, each one a rule you can apply and check. For film or character animation use
`nj-animation-direction`; for spring physics and gestures, `nj-apple-motion`. Where the laws come from: [references/sources.md](references/sources.md), read when someone asks for a source.

## How to use

1. **Build or review** against the table below. Name the law in the code review
   comment (for example, "L9 snappy timing: 450ms on a toggle").
2. **Gate:** `python scripts/motion_lint.py <files or folders>`. It prints one
   line per finding, then PASS or FAIL. Fix and run again; it is the only check.
3. **What the lint cannot see** (staging, arcs, appeal, Hick, Miller, Jakob, origin, stagger, interruptible, peak-end, L27 to L55 (all review items),
   Doherty under real load) is a review item: walk the "Rule to check" column by hand
   for the screens you touched and say which laws you checked.

## The 55 laws

The full row for each law (before/after demo, reasons, sources of each number) is in a topic file. Read it when you need the example or the reason: [L1 to L26](references/laws-l01-l26.md), [L27 to L44](references/laws-l27-l44.md), [L45 to L55](references/laws-l45-l55.md). Settled conflicts between laws and rejected ideas: [references/tensions.md](references/tensions.md), read before changing or overriding a law.

A figure from WCAG, Material, Apple's HIG, NN/g or a cited study is named as such in its full row; a figure marked "own" is a creator's or our own and is a start, not a standard.

| # | Law | Rule to check |
|---|---|---|
| L1 | Squash and stretch | press scale 0.95 to 0.97, never below 0.9 |
| L2 | Anticipation | wind-up is 10 to 20% of the move's length |
| L3 | Staging | at most one primary motion per moment |
| L4 | Pose to pose | keyframes (start, key pose, end), not JS per-frame updates |
| L5 | Follow-through | small overshoot and settle, only on low-frequency elements (L20) |
| L6 | Slow in and slow out | no `linear` except spinners and progress (lint M2) |
| L7 | Arcs | add-to-cart and fly-to targets use a curved path |
| L8 | Secondary action | a flourish is smaller and later than the main action |
| L9 | Snappy timing | UI animations under 300 ms (lint M1); menus and dropdowns open in 150 to 250 ms; hover about 200 ms, press about 120 ms with a 1 px sink, ease-out (own) |
| L10 | Exaggerated feedback | errors and successes get a visible reaction; copy or save confirms in place ("Copied ✓", reverts after about 1 s, own) |
| L11 | Solid drawing | set `perspective` when you rotate in 3D |
| L12 | Appeal | the review lists what was polished |
| L13 | Fitts's law | primary action is the largest target in its zone, never tiny, hidden or in a far corner |
| L14 | Bigger hit areas | tap targets at least 44×44 CSS px (padding or `::before`), 48×48 for primary navigation and touch-first; primary button 48 px tall with 24 px side padding (own); 8 px between targets (own); input at least 44 px tall (40 px rejected) |
| L15 | Hick's law | a menu shows 7 options or fewer, or groups them; about 6 products or plans up front, rest behind "more"; count the product of the choices (9 plans × 3 add-ons × 4 billing = 288) and cut combinations |
| L16 | Miller's law | numbers longer than 6 digits display in groups |
| L17 | Doherty threshold | feedback within 100 ms, progress (with count) beyond 400 ms; under 10 s an inline or button spinner, or a page-shaped skeleton; from 10 s and for uploads a progress bar with percent or count; full-screen blocker only if nothing is usable; near-certain success is optimistic with rollback message; never a blank screen; fetch the next feed page about one screen early (own) |
| L18 | Postel's law | inputs strip spaces, dashes and case before validating |
| L19 | Jakob's law | logo top-start, cart and account top-end; the same action looks and reads the same on every screen |
| L20 | Frequency of use | actions used many times a day, or from the keyboard, have no motion |
| L21 | Origin awareness | popovers and menus set `transform-origin` to the trigger's side and start at scale 0.95, never 0 (own); a card that opens a page morphs into it and back retraces (reduced-motion fallback, L20 wins) |
| L22 | Staggering | step 30 to 50 ms; group done under 300 ms + 1 step per item, cap 8 staggered items |
| L23 | Rubber banding | past a limit move about 0.3 to 0.5 of the finger and spring back; pull-to-refresh shows an indicator past the threshold |
| L24 | Interruptible motion | a second click reverses from the current state; CSS transitions or springs, not chained timeouts; scroll-linked motion follows scroll position both ways |
| L25 | Von Restorff effect | one emphasised item per group, never two; one hero metric about 2× the others (L49, own) |
| L26 | Peak-end rule | every flow ends on a visible confirmation (L10), and its peak moment gets the care |
| L27 | Closure | a horizontal scroller shows 15 to 35% of the next item, never an exact fit |
| L28 | Figure-ground | modal or sheet scrim about 70%, page text behind under 3:1 |
| L29 | Banner blindness | no must-read message in an ad-style strip (full-width, top, bright fill, dismiss cross); put it inline by its control |
| L30 | Parkinson's law | prefill every field that can be looked up, remembered or defaulted; count the main task's keystrokes and cut them |
| L31 | Connectedness | flow steps are joined by a line filled up to the current step |
| L32 | Match the real world | no internal term, code or acronym in a label; a button label is verb plus object in sentence case |
| L33 | User control and freedom | reversible action runs at once with an undo toast for 5 to 10 s; confirm dialogs only for irreversible; high-stakes may use press-and-hold (2 s default) with the hold stated and a keyboard path, undo first where possible |
| L34 | Error prevention | right input type and picker, suggest fixes for typos, validate on blur; numeric fields use `inputmode` and group digits as typed (L16) |
| L35 | Recognition over recall | show recents, suggestions and options; icons carry a text label (table row exception: up to 3 icon actions plus "…", each with tooltip and `aria-label`) |
| L36 | Flexibility and efficiency | the five most-used actions show a shortcut; nothing requires it |
| L37 | Minimalist design | one primary job per screen; keep promos, badges and rare tools out of the task path |
| L38 | Recover from errors | plain cause, fix, and a button for it, placed at the field; never a code alone |
| L39 | Help | contextual help one tap away, searchable, never in the way |
| L40 | Navigation fits the job | tab bar 3 to 5 items (active marked by more than colour, icons labelled); drawer for extras only, never main screens, overlay only below 600 dp; 3 to 7 wide-screen destinations use an 80 dp rail, more or two levels a two-level sidebar; top tabs flip views of one thing; a bottom sheet picks while the page stays visible; a hub for many equal tools; drill-down back at top-start; a gesture always has a visible control; bottom bar: Home start, Profile end, create middle, mirrored in RTL |
| L41 | Design for scanning | heading and first 2 words say what the section holds; primary action where the scan ends; in RTL the start edge is right |
| L42 | Restrained palette and type | colours and sizes from tokens (baseline 3 colours, 2 typefaces, 3 sizes; a longer fixed scale is fine); one dominant element (L25); one spacing scale (8/16/24), one page margin, equal card padding; no decorative gradient; colour marks meaning only |
| L43 | Proximity | gap between groups at least 2× the gap inside one (8 and 24 px); label nearer its own field; drop dividers spacing already does |
| L44 | System UI is part of the flow | keyboard open keeps field and primary action visible; ask a permission at the moment of use, after one line why; design the refused state; a notification opens its exact screen; every system sheet has a way back; a one-shot prompt gets our pre-prompt after value is delivered, "Not now" leaves the system prompt unspent |
| L45 | Control by option count | 2 to 5 exclusive options use segments or radios; independent on/off use switches or checkboxes; segment labels fit one line |
| L46 | Persistent labels | every input has a visible label (`<label for>`) that stays; a placeholder only shows an example |
| L47 | Contrast for controls | label 4.5:1 on its fill, control edge or fill and focus ring 3:1 on the page; no glass or gradient point under 4.5:1 |
| L48 | Elevation means floating | shadow only on menu, popover, modal, sticky bar, dragged item; in-flow cards use a fill or 1 px border; one light source, few layers |
| L49 | Metric cards | name, period and baseline; rate changes in percentage points; one hero about 2× (L25); direction by arrow or sign, not colour alone |
| L50 | Submenu safe triangle | hover submenus use pointer direction, not a close delay; leaving the triangle switches at once; keyboard and touch open without hover |
| L51 | An unusable control says why | prefer enabled submit that shows the error on press; a disabled control has its reason in words beside it (not tooltip only), exposed to assistive tech |
| L52 | State survives navigation | back restores scroll, filters and tab; tapping the active tab scrolls to top; drafts autosave |
| L53 | Close versus back | modal or sheet closes by X at top-end (sheet also swipe plus visible button); flows go back one step by arrow at top-start (mirrored in RTL), data kept; unsaved input follows L33 |
| L54 | Exits are shorter than entrances | exit shorter than its entrance (20 to 30%, own), both under 300 ms; keyboard exits may be instant |
| L55 | Goal gradient | "n of m" with a bar matching real remaining work; never fake, stall or move backward |

Always: honour `prefers-reduced-motion` (lint M4). Reduce motion to an opacity
fade or nothing; never remove the feedback itself (L10, L17).

## Explanatory motion (E1 to E8)

Before building or reviewing anything that teaches or shows state (intro, onboarding, a hub tour, a status explainer), read [references/explanatory-motion.md](references/explanatory-motion.md). They are review items, not lint rules, and none overrides a law.

## motion_lint.py rules

| Code | Fails when | Escape hatch |
|---|---|---|
| M1 | a `transition` or `animation` duration is over 300 ms (L9); delays and `infinite` loops are not counted | `/* motion-ok: <reason> */` on the line, for example page transitions |
| M2 | `linear` timing on a transition or a finite animation (L6) | `infinite` animations such as spinners are allowed |
| M3 | `transition: all` (animates layout and colour by accident) | none; name the properties |
| M4 | the scanned files animate but none has `prefers-reduced-motion` | none |

It reads `.css .scss .less .html .vue .svelte .jsx .tsx .js .ts`. It is a text
scan: values computed in JavaScript are not seen. `--selftest` runs its own
cases.
