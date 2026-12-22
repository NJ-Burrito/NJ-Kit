# Companion rules: explanatory motion (E1 to E8)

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
