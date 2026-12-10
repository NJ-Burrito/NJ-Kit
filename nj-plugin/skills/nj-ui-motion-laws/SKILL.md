---
name: nj-ui-motion-laws
description: The 44 laws of UI motion and UX (Disney's animation principles applied to interfaces, plus Fitts, Hick, Miller, Doherty, Postel, Jakob, Von Restorff, peak-end, origin awareness, staggering, rubber banding, interruptible motion, frequency of use, the Gestalt laws of closure, figure-ground and connectedness, banner blindness, Parkinson's law, and Nielsen's usability heuristics: plain words, undo, error prevention and recovery, recognition over recall, shortcuts, minimalism, help; the Gestalt law of proximity, navigation patterns by job, scan patterns, a restrained palette and type scale, and the operating system's keyboard, permission and notification screens as part of the flow) as build rules with numbers, a before/after for each, and motion_lint.py that fails slow, linear or unguarded CSS motion. Use when building or reviewing UI animation, micro-interactions, hover/press feedback, loading states, hit areas, menus or forms; "make it feel better", "polish the motion", "why does this feel slow", "UX review", "UX rules", "design review", "form or error message", حركة الواجهة, تحسين التفاعل.
---

# UI motion laws

Forty-four laws, each one a rule you can apply and check. Source: Charles Liu's reel
"20 Principles of UX & Animation" (Instagram, 2026-11-12), read frame by frame;
L21 to L26 from a second reel's 19-term list (Instagram, 2026-11-23),
L27 to L39 from two UX-rules reels read on 2026-12-10 (a six-law proof reel and Nielsen's ten heuristics; reel URLs in NOTICE.md),
L40 to L44 and refinements to L14 and L24 from a #ux hashtag harvest read on 2026-12-10 (five posts; URLs in NOTICE.md),
and the works they credit (NOTICE.md). For film or character animation use
`nj-animation-direction`; for spring physics and gestures, `nj-apple-motion`.

## How to use

1. **Build or review** against the table below. Name the law in the code review
   comment (for example, "L9 snappy timing: 450ms on a toggle").
2. **Gate:** `python scripts/motion_lint.py <files or folders>`. It prints one
   line per finding, then PASS or FAIL. Fix and run again; it is the only check.
3. **What the lint cannot see** (staging, arcs, appeal, Hick, Miller, Jakob, origin, stagger, interruptible, peak-end, L27 to L44 (all review items),
   Doherty under real load) is a review item: walk the "check" column by hand
   for the screens you touched and say which laws you checked.

## The 44 laws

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
| L14 | Bigger hit areas | The clickable area can be bigger than it looks | 24×24 hit area → 44×44 | every tap target is at least 44×44 CSS px (padding or `::before`); primary navigation and touch-first screens use 48×48 (Material's minimum; a bottom-nav reel's tip) |
| L15 | Hick's law | More choices mean slower decisions | ten equal options → few, with one default | each menu shows 7 options or fewer, or groups them; a choice of many items (products, plans) shows about 6 up front and the rest behind "more" (choice overload: 3% bought from 24 jams vs 30% from 6, Iyengar and Lepper 2000) |
| L16 | Miller's law | People hold about 7 things in mind; chunk information | a 16-digit card number in one run → four groups of four | numbers longer than 6 digits display in groups |
| L17 | Doherty threshold | Respond within 400 ms or it feels slow | 983 ms until "Saved" → 100 ms (optimistic) | feedback within 100 ms; anything longer than 400 ms shows progress, with the count when there is one ("Uploading 2 of 3, 65%"), so status is always visible |
| L18 | Postel's law | Accept messy input, give back clean output | rejects a phone typed with spaces → accepts it and normalises | inputs strip spaces, dashes and case before validating |
| L19 | Jakob's law | People expect your app to work like the apps they already use | cart bottom left → cart top right | standard placements: logo top-start, cart and account top-end; inside your own app the same action looks and reads the same on every screen (one button style for Save, Continue, Done; one bottom-nav pattern) |
| L20 | Frequency of use | The more often something is used, the less it should animate | command palette animates every open → instant | actions used many times a day, or from the keyboard, have no motion |
| L21 | Origin awareness | Things grow out of where they were clicked or tapped, not from the centre | menu scales from the screen centre → from the button that opened it | popovers and menus set `transform-origin` to the trigger's side |
| L22 | Staggering | Bring a group in one after another, not all at once | ten cards pop together → each 30 to 50 ms after the last | stagger step 30 to 50 ms; whole group still done under 300 ms + 1 step per item, cap 8 staggered items |
| L23 | Rubber banding | Pulling past the end stretches, then springs back on release | list stops dead at the top → overscroll stretches and returns | drag past a limit moves at a fraction (about 0.3 to 0.5) of the finger, and springs back |
| L24 | Interruptible motion | People can change their mind mid-animation | menu must finish opening before it can close → reverses at once | a second click reverses from the current state; CSS transitions or springs, not chained timeouts; scroll-linked motion is tied to the scroll position, so scrolling back plays it backwards (a cookie-site reel builds its product this way) |
| L25 | Von Restorff effect | The one that looks different is remembered | four identical plan cards → the recommended one stands out | one emphasised item per group, never two |
| L26 | Peak-end rule | People remember the best moment and the ending | form submits to a blank page → a clear success state | every flow ends on a visible confirmation (L10), and its peak moment gets the care |
| L27 | Closure (Gestalt) | The eye completes a shape that is cut off, so a clipped card says "more this way" | cards fit exactly, nothing hints at a swipe (0% of the next card) → next card peeks 48 px (32%) | a horizontal scroller shows 15 to 35% of the next item, never an exact fit |
| L28 | Figure-ground (Gestalt) | The eye splits every screen into front and back; dim the back so the front is the one thing to read | dialog over a full-contrast page (17.4:1 left behind) → 70% backdrop (2.5:1) | a modal or sheet has a scrim of about 70% and the page text behind falls under 3:1 |
| L29 | Banner blindness | People skip whatever looks like an ad; bright boxes at the top get filtered out first (Benway and Lane, 1998) | important notice as a bright full-width banner, 0 looks → styled like content next to what it concerns, 2 looks | no must-read message in an ad-style strip (full-width, top, bright fill, dismiss cross); put it inline beside the control it concerns |
| L30 | Parkinson's law | Work swells to fill the time it is given, so shrink the task: every key saved is time it cannot take | typing a whole address, 30 keys → postcode lookup and prefill, 7 keys | every field that can be looked up, remembered or defaulted is prefilled; count the keystrokes of the main task and cut them |
| L31 | Connectedness (Gestalt) | Things joined by a line read as one group, and the line shows the order (Palmer and Rock, 1994) | four separate step circles, 4 groups → one line through them, 1 group | steps of a flow (stepper, checkout, timeline) are joined by a line filled up to the current step |
| L32 | Match the real world | Use the user's words, not the system's | "Authenticate", "Terminate session", "Purge local cache" → "Log in", "Log out", "Clear cache" | no internal term, code or acronym in a label; read each label aloud as a first-time user |
| L33 | User control and freedom | Offer an exit from every mistake: undo beats "are you sure?" | delete asks to confirm → "Email deleted" with UNDO | a reversible action runs at once and shows an undo toast for 5 to 10 s (Material snackbar range 4 to 10 s); confirm dialogs only for the irreversible |
| L34 | Error prevention | Stop the error before it happens: constrain, suggest, check as they type | an address typed with a mistyped domain is accepted and bounces → "Did you mean …?" under the field | typed inputs use the right type and picker; common typos get a suggestion; validation runs on blur, not only on submit (L18 accepts, L34 corrects) |
| L35 | Recognition over recall | Show it, don't make them remember it | empty search box → recent searches listed on focus | recents, suggestions and visible options wherever a user would have to recall a name; icons carry a text label |
| L36 | Flexibility and efficiency | Simple for beginners, with accelerators for experts | menu only → menu items show their shortcuts (⌘N, ⌘O, ⌘S) | the five most-used actions have a shortcut shown next to the item; nothing requires the shortcut (L20 sets the motion for them) |
| L37 | Aesthetic and minimalist design | Show only what the user needs now; hide or remove the rest | task list with promo banner, badges, five toolbar icons, rate-us button → list and one add button | each screen has one primary job; promotions, badges and rarely-used tools stay out of the task path; if an element answers no question the user has, remove it |
| L38 | Recover from errors | Say what happened in plain words, and give the way out as a button | "Error 402" → "Your card was declined." with Try again | every error message has a cause in plain words, the fix, and a button for it, placed at the field or action concerned; never a code alone |
| L39 | Help and documentation | Needing help is a failure, but when it is needed it must be easy to find | setting with no explanation → a ? beside "Two-step login" opens searchable help for that setting | contextual help is one tap from the screen it explains, searchable, and never in the way of the task |
| L40 | Navigation fits the job | Pick the pattern by what the user must do, and keep it the same everywhere | tab bar of seven, a hamburger holding the main screens, a swipe-only action → tab bar of 3 to 5, extras in a menu, a visible button beside the swipe | tab bar for key screens of equal weight, 3 to 5 items (Material: 3 to 5; Apple: 5 at most on iPhone), the active one marked by more than colour (WCAG 1.4.1), icons with labels (L35), one icon style; hamburger or drawer for extras only, never the main screens; top tabs flip views of the same thing; a bottom sheet picks while the page stays visible; a hub for many equal tools; a drill-down has a back control at the top-start; a gesture is never the only way (WCAG 2.5.1), it has a visible control |
| L41 | Design for scanning | People scan, they do not read: along the top and down the start edge (F pattern) on text-heavy pages, corner to corner (Z pattern) on sparse ones (Nielsen Norman Group eye-tracking, 2006) | a paragraph under a vague heading → headings and first words that carry the meaning, the action on the scan path | each section's heading and first 2 words say what it holds; the primary action sits where the scan ends (end of the Z, or under the content it acts on); in RTL the start edge is the right |
| L42 | Restrained palette and type | A few colours and sizes, taken from tokens, make a screen feel designed | seven accent colours, five font sizes per card → one primary, one secondary, neutrals; a short type scale | every colour and size comes from the project's tokens; the source's baseline is 3 colours (primary, secondary, neutral), 2 typefaces and 3 sizes, and a house scale with more steps is fine while it stays fixed; one dominant element per screen (L25) |
| L43 | Proximity (Gestalt) | Things close together read as one group, so space does the grouping before any box or line does | equal gaps between every label, field and button → tight inside each group, wide between groups; whitespace is structure, not emptiness | the gap between groups is at least twice the gap inside one (our number); label sits nearer its own field than the one above; drop dividers that spacing already does (L31 joins steps by a line, this groups by distance) |
| L44 | System UI is part of the flow | The keyboard, permission prompts, notifications, biometrics, payment and share sheets belong to the journey; design around them | primary button hidden by the keyboard, location asked at launch, a notification that opens the home screen → button above the keyboard, ask in context, notification opens its own screen | with the keyboard open the primary action and the field stay visible; ask for a permission at the moment its feature is used, after one line saying why (Apple HIG, Android permissions guidance), and design the refused state with a way to settings; a notification opens the exact screen it names; every system sheet has a way back into the flow |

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
