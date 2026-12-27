# House look: the one-object film

The default look for a film about one of the owner's tools (owner, 2026-12-27: this is what every commercial or reel about
a tool should feel like, be like and sound like). Source: the spec ad "Hello, world" for General Translation by Wylvo
Motion (instagram.com/reel/DhQeWEshOAv, 29.0 s, 16:9, 30 fps), measured from its frames and its sound. Take the rules, never its
frames, words, logo or music. `BRIEF.md` § look can choose another look; then `craft.md` alone applies.

## 1. The idea in one paragraph

One small object that belongs to the product carries the whole film. In the source it is a text caret with a language tag.
It types the hook, selects a word, wipes one scene into the next, redraws the interface and types the last words under
the logo. Nothing is explained that can be shown happening. The voice says a few short lines and leaves the rest to the
picture and the beat.

## 2. What was measured

| Time | Picture | Voice | Why it works |
|---|---|---|---|
| 0.0–2.0 | "hello, world" already on screen in frame 0; the code around it changes on the beat, then the camera pulls back to a wall of it | "Every programmer starts here," | an ordinary thing the audience has done themselves; no logo, no intro |
| 2.0–5.0 | the words break into empty boxes; the caret types "Fewer than 1 in 5 people speak English" | "but most of the world doesn't speak English." | the problem happens to the same object, with one number |
| 5.0–7.5 | the caret deletes the line; close-up on one broken line; the product's tag `<T>` lights up | "Say hello to them, too." | the product enters as one small part of the scene |
| 7.0–7.5 | near-stillness, the sound drops about 6 dB | none | a breath before the drop |
| 7.97 | the selected box grows into a full light screen: "Hola," | none; chopped vocals in the bed | the drop: black to light on the bar line, sound up about 3 dB |
| 8–13.9 | one greeting in many scripts; the ground flips black / light about once a second; each script has its own layout and construction lines | none; chopped vocals in the bed | one idea repeated in a new form each time: proof by variety |
| 13.9–19 | the caret wipes to a clean interface card; German makes the button 63 % wider, Arabic mirrors the screen | "Buttons make room." "Arabic flips the whole screen." | each feature is one visible change and a few words |
| 19.3–22.4 | black grows out of the pressed button; the button "Save" meets a swinging orange tag "Save $20"; the two translate differently | "It even knows save from save." | the cleverest feature last, as a joke with one new colour |
| 22.5–24.5 | the wall of code returns, now translated, and collapses into one bar of light | none | the bookend: the opening image with the problem solved |
| 24.5–27 | the light draws the logo stroke by stroke, then the name | the name | the logo is made of the film, not pasted after it |
| 27–29 | one line under the name; the caret types its last words | "Scale to every language." | one line, no list, no buttons |

Numbers: 120 BPM; 69 % of the visual events sit on the beat grid (chance 25 %); 0.9 visual events a second; no still
stretch of a quarter second or longer in 29 s; about 37 spoken words, 77 a minute over the film; −14.1 LUFS; hard cuts only
inside the montage (7.9–13.9 s) and once at 19.8 s. The bed reads as techno with chopped vocals; soft whooshes and
impact hits sit on many of the picture changes, a rising sweep leads into the wall's collapse, and a key press marks the last
typed line (`earshot` classifier guesses, not heard by a person). The montage vocals are not clear
words, so they are not counted in the spoken words.

## 3. The rules

1. **Choose the carrier first.** One object the product really has (a caret, a record dot, a pointer, a thread, a tag).
   It is in frame 0, it causes most changes, and it finishes the logo or the last line. If the product's name could be
   swapped for a competitor's and the carrier still made sense, choose again.
2. **Start inside a familiar thing.** Frame 0 is already moving and shows something the audience has done or suffered. No
   logo, title card or greeting before the end.
3. **Break that thing, then repair it.** The problem happens to the opening object. The product enters by 25 % of the film as
   one small part of the scene.
4. **A breath, then the drop.** About half a second of near-stillness and a lower bed, then the largest change of the film
   on a bar line. At 120 BPM a bar is 2 s: put the drop at 8 s in a 30 s film.
5. **One montage, locked to the beat.** One idea in five to eight forms, about one per two beats, each with its own layout.
   The ground may flip between near-black and light here. Hard cuts belong here, plus at most one elsewhere.
6. **A feature is a visible change plus a short line.** Three at most, three to seven words each. The change must be
   understood with the sound off. The cleverest one comes last and may be funny.
7. **Every other transition has a cause on screen:** the carrier wipes, a selection grows into the next ground, a pressed
   button spreads, a wall collapses into a line. No fades, no template transitions.
8. **The interface is an actor.** A simplified interface, redrawn as live layers so each part can move. Never a screenshot or
   a recording, and never a feature the product does not have.
9. **Very few colours.** Near-black, one light neutral, one accent that belongs to the carrier. A second accent appears
   once, for the joke or the turn.
10. **Show the construction.** Thin guides, grid crosses, measures and tags around the type, faint, moving with it. They
    must be true (a real width, a real grid), not decoration.
11. **Big type, close camera, then far.** Move between one word filling the frame and a wall of hundreds. Motion blur on
    fast moves; a slow drift on every hold.
12. **Bookend, logo, one line.** The opening image returns repaired, becomes the logo, and one line closes. The link and
    "free / open source" go in that line or in the post, not in a row of chips.

## 4. Sound

- **Voice:** few words, short lines, no hype words. At most 90 words a minute over the whole film in English, 70 in Arabic (scaled
  from the English figure, not measured)
  (`mm.py fit` checks it). Leave the montage and the bookend to the music. The house voice and the one-take rule stay.
- **Music:** 115–125 BPM, a clear pulse from the first frame, low end held back until the drop. Thinner under the feature
  lines, fuller again at the bookend, a last hit under the logo.
- **Effects:** soft whooshes on wipes, one impact per montage change, and otherwise small sounds made by what moves: a key per typed letter, a tick per beat
  change, a soft sweep for the carrier's wipe, a click for a press. Never a sound with no cause on screen.
- **Pick the bed before the animation**, take its beat times, and place every lead move on a beat. Picture follows music.
- Check with `nj-sound-judge` (`earshot critique`): launch-grade, and "visual events on the beat grid" at least twice its
  chance value.

## 5. Words on screen

The type is the picture, so there is no caption strip. The spoken line and the type on screen carry the same meaning without
one repeating the other. The `.srt` still ships in the release kit. `captions: burned` in the brief brings the strip back.
With the sound off, the film must still tell problem, product and result.

## 6. House rules that win over the source

NJ-Font; the ground is near-black, not pure black; a product with a dark-only rule (QA Wrap) keeps its interface dark, and
its montage flips between near-black and the accent colour instead of light; Arabic on screen without tashkeel and with Western digits; every number
has a row in `claims.md`; the Arabic film is composed in Arabic: the carrier travels right to left, and wordplay is
rewritten rather than translated.

## 7. Time profile (scale it, then snap to bars)

| Part | 20 s | 30 s | 45 s |
|---|---|---|---|
| Familiar thing | 0–2 | 0–2 | 0–4 |
| It breaks | 2–4 | 2–5 | 4–8 |
| Product enters, breath | 4–6 | 5–8 | 8–12 |
| Drop and montage | 6–10 | 8–14 | 12–20 |
| Features | 10–14 (two) | 14–22 (three) | 20–34 (three) |
| Bookend | 14–16 | 22–24 | 34–38 |
| Logo and line | 16–20 | 24–30 | 38–45 |

## 8. The test before boards

The director answers these in `PROPOSAL.md`, one line each. A missing or vague answer stops the proposal.

1. What is the carrier, and what does it do in each part?
2. What familiar thing is in frame 0, and how does it break?
3. Which bar holds the drop, and what changes on it?
4. What is the montage's one idea, and its five to eight forms?
5. What visible change proves each feature with the sound off?
6. How does the opening image return, and how does it become the logo?

Starting points, not decisions: for QA Wrap the carrier could be the record dot; for NJ-Font, the baseline the letters stand on.
