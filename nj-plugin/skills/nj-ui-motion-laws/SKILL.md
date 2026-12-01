---
name: nj-ui-motion-laws
description: The 26 laws of UI motion and UX (Disney's animation principles applied to interfaces, plus Fitts, Hick, Miller, Doherty, Postel, Jakob, Von Restorff, peak-end, origin awareness, staggering, rubber banding, interruptible motion and frequency of use) as build rules with numbers, a before/after for each, and motion_lint.py that fails slow, linear or unguarded CSS motion. Use when building or reviewing UI animation, micro-interactions, hover/press feedback, loading states, hit areas, menus or forms; "make it feel better", "polish the motion", "why does this feel slow", حركة الواجهة, تحسين التفاعل.
---

# UI motion laws

Twenty-six laws, each one a rule you can apply and check. Source: Charles Liu's reel
"20 Principles of UX & Animation" (Instagram, 2026-11-12), read frame by frame;
L21 to L26 from a second reel's 19-term list (Instagram, 2026-11-23),
and the works it credits (NOTICE.md). For film or character animation use
`nj-animation-direction`; for spring physics and gestures, `nj-apple-motion`.

## How to use

1. **Build or review** against the table below. Name the law in the code review
   comment (for example, "L9 snappy timing: 450ms on a toggle").
2. **Gate:** `python scripts/motion_lint.py <files or folders>`. It prints one
   line per finding, then PASS or FAIL. Fix and run again; it is the only check.
3. **What the lint cannot see** (staging, arcs, appeal, Hick, Miller, Jakob, origin, stagger, interruptible, peak-end,
   Doherty under real load) is a review item: walk the "check" column by hand
   for the screens you touched and say which laws you checked.

## The 26 laws

| # | Law | Rule | Before → after (the reel's demo) | Check |
|---|---|---|---|---|
| L1 | Squash and stretch | Things squish on impact and stretch in motion, which gives them weight | rigid icon → icon squashes slightly on press | press scale 0.95 to 0.97, never below 0.9 |
| L2 | Anticipation | A small pull-back before the big move | paper plane flies off → it dips back first | wind-up is 10 to 20% of the move's length |
| L3 | Staging | Direct the eye to one thing at a time | everything animates → one element moves | at most one primary motion per moment |
| L4 | Pose to pose | Set the key poses; let the browser fill the frames between | hand-stepped frames → start, key pose, end keyframes | keyframes, not JS per-frame updates |
| L5 | Follow-through | Parts keep moving after the main body stops, then settle | hard stop → small overshoot and settle | overshoot only on low-frequency elements (L20) |
| L6 | Slow in and slow out | Speed up and slow down; never move at constant speed | `linear` → ease-in-out | no `linear` except spinners and progress (lint M2) |
| L7 | Arcs | Move along curves, not straight lines | item flies straight to cart → along an arc | add-to-cart and fly-to targets use a curved path |
| L8 | Secondary action | A small flourish that backs up the main action | check only → check plus sparkle | the flourish is smaller and later than the main action |
| L9 | Snappy timing | Duration sets the feel; UI animations stay under 300 ms | 600 ms toggle → 200 ms | lint M1: over 300 ms fails unless marked |
| L10 | Exaggerated feedback | Push past real so the moment lands | wrong password: nothing → field shakes | errors and successes get a visible reaction |
| L11 | Solid drawing | Give flat things depth and volume | flat card → card with perspective | `perspective` set when you rotate in 3D |
| L12 | Appeal | The sum of every detail, done with care | "Downloading..." text → a button that morphs into progress | the review lists what was polished |
| L13 | Fitts's law | Bigger, closer targets are faster to hit | small icon far away → large and near the cursor's path | primary action is the largest target in its zone |
| L14 | Bigger hit areas | The clickable area can be bigger than it looks | 24×24 hit area → 44×44 | every tap target is at least 44×44 CSS px (padding or `::before`) |
| L15 | Hick's law | More choices mean slower decisions | ten equal options → few, with one default | each menu shows 7 options or fewer, or groups them |
| L16 | Miller's law | People hold about 7 things in mind; chunk information | a 16-digit card number in one run → four groups of four | numbers longer than 6 digits display in groups |
| L17 | Doherty threshold | Respond within 400 ms or it feels slow | 983 ms until "Saved" → 100 ms (optimistic) | feedback within 100 ms; anything longer than 400 ms shows progress |
| L18 | Postel's law | Accept messy input, give back clean output | rejects a phone typed with spaces → accepts it and normalises | inputs strip spaces, dashes and case before validating |
| L19 | Jakob's law | People expect your app to work like the apps they already use | cart bottom left → cart top right | standard placements: logo top-start, cart and account top-end |
| L20 | Frequency of use | The more often something is used, the less it should animate | command palette animates every open → instant | actions used many times a day, or from the keyboard, have no motion |
| L21 | Origin awareness | Things grow out of where they were clicked or tapped, not from the centre | menu scales from the screen centre → from the button that opened it | popovers and menus set `transform-origin` to the trigger's side |
| L22 | Staggering | Bring a group in one after another, not all at once | ten cards pop together → each 30 to 50 ms after the last | stagger step 30 to 50 ms; whole group still done under 300 ms + 1 step per item, cap 8 staggered items |
| L23 | Rubber banding | Pulling past the end stretches, then springs back on release | list stops dead at the top → overscroll stretches and returns | drag past a limit moves at a fraction (about 0.3 to 0.5) of the finger, and springs back |
| L24 | Interruptible motion | People can change their mind mid-animation | menu must finish opening before it can close → reverses at once | a second click reverses from the current state; CSS transitions or springs, not chained timeouts |
| L25 | Von Restorff effect | The one that looks different is remembered | four identical plan cards → the recommended one stands out | one emphasised item per group, never two |
| L26 | Peak-end rule | People remember the best moment and the ending | form submits to a blank page → a clear success state | every flow ends on a visible confirmation (L10), and its peak moment gets the care |

Always: honour `prefers-reduced-motion` (lint M4). Reduce motion to an opacity
fade or nothing; never remove the feedback itself (L10, L17).

## Companion rules: explanatory motion (E1 to E8)

Added 2026-12-01 from Ariakit's reel on nested corner radii (https://www.instagram.com/reel/DgVq7kDSK1N/, 120 s, 1080x1920, read frame by frame at 0.5 fps;
the voice-over was not transcribed, the burnt-in captions were read). They apply to anything that teaches or shows state: intro, onboarding, a hub tour, a status explainer.
They are review items, not lint rules. Where one touches an existing law the law is named; none overrides it.

| # | Rule | Numbers observed or set | Why | Relates to |
|---|---|---|---|---|
| E1 | Show the broken version first, then the fix, in the same frame | the reel opens on the "off" card, shows the wrong arithmetic in red, then the corrected one | contrast teaches faster than a rule | L10, L26 |
| E2 | One idea per segment, and a tracker that shows where you are | 3 labelled segments across the top; the active label is white, a finished one turns green with a check, a special one (the "exception") stays amber; each segment fills continuously as it plays | people stay when they can see the end | L3 |
| E3 | Zoom to the detail, then change one value at a time | the camera crops to one corner; a drag handle scrubs padding 4, 5, 9, 10, 23 and everything else updates with it | the eye follows one cause and its effects | L3 |
| E4 | Every value on screen moves together, with no count-up | badges, formula digits and chart point all jump to the new value in the same frame while the handle moves | a counting number is jitter; the live scrub is the animation | `motion.md` rule 7 |
| E5 | Draw the proof as a graph when a rule has a range | a line plots the result against the gap, with a dot riding it as the handle moves; segments are labelled where the rule changes ("concentric", "half the card's radius", "own radius") | a rule with an exception is a curve, not a sentence | L12 |
| E6 | Captions arrive in short chunks with the key word marked | 2 to 4 words per chunk, a new chunk about every 1 to 2 s, key word in a filled pill (amber, violet or red) or an underline | each chunk is one breath; the highlight says what to remember | L3, L25 |
| E7 | End on the finished result, held | the final card sits still with the corrected corners and nothing else moves; the last tracker segment ticks green | the last frame is what is remembered | L26 |
| E8 | Demonstrate in a real context before and after the abstract part | the card with Like, Save, Send buttons and a bottom sheet ("Send to") appears between the math, showing the rule failing in a realistic screen | abstract rule, then proof it matters on the real thing | L12 |

Conflicts: none. Note for implementers: the reel moves elements by a pointer-driven scrub (`transform`), which fits `motion.md` rule 1; its durations were not measurable
at 0.5 fps, so use the repo's own tokens (`--dur-base` 180 ms, `--dur-slow` 240 ms) for the chunk changes rather than inventing timings.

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
