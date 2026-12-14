---
name: nj-usermanual
description: The method and a gate for narrated, bilingual (Arabic/English) user-manual videos and PDFs made from one flow definition that drives the real web app (bring your own recording engine), with a live pointer and highlight synced to the narration, one-take TTS in a registered voice style, and masking checked by machine. Use for a user manual, staff manual, walkthrough or training video of a web portal; narration for a screen recording; cursor, pointer or highlight sync; a leaked value in a frame; fixing a manual's PDF or video without re-recording. Arabic: دليل المستخدم، فيديو الشرح، التعليق الصوتي، المؤشر، التظليل، إخفاء البيانات.
---

# nj-usermanual

One flow definition drives the browser, the stills, the narration, the video and the PDF, so a manual can never
describe something the automation did not do. This is the public, client-free method: the rules, the order of work
and one gate. It ships no recording engine; that is project code you write for your own app.

## The ten steps

1. Name the service and the output type (user manual, staff manual).
2. Write the task list.
3. Find the route to the service from the portal home, by buttons a user would press.
4. Harvest the service card and the form in both languages, then walk it by hand to a filed request.
5. Sort every element: S section, M mandatory field, T text, A attachment, X skip.
6. Design the navigation, and write a standalone end-to-end script that files a request alone. It passes before any voice is paid for.
7. Write the narration for both languages in the flow (one line per step), and pass the flow checklist.
8. Record Arabic, then English (at most two recordings at a time).
9. Build the PDF and the video, and run the machine gates.
10. Deliver into a fixed folder layout: `<kind>/<directorate>/<service>/<slug>.{ar,en}.{pdf,mp4}`.

Adjustments are never a full rebuild: rebuild offline from the recording you have, or re-record only the affected
steps and splice them in. Every real recording is preceded by a dry run of the same pipeline version.

## Pointer and highlight rules (the "video bible")

| # | Rule |
|---|---|
| P1 | No frozen stills: invisible anchors hold the frame while the narration plays |
| P2 | The field being talked about sits at the middle of the viewport |
| P3 | Zero twitch: no scroll or jump that the narration does not cause |
| P4 | Typing is shown live and holds the anchor |
| P5 | The cursor moves in the edition's direction: right to left in Arabic, left to right in English |
| P6 | On text, the cursor tracks the measured lines; on a word it sits on the baseline |
| P7 | Vertical lists: point to point, never sideways |
| P8 | A masked field: rest at the bottom centre of the mask |
| P9 | Controls and buttons are clicked at their centre |
| P10 | Cursor and highlight wait for the measured start of their narration line and stay until it ends |
| P11 | The highlight is a DOM overlay drawn live in the page while recording, never added in the edit |
| P12 | Scroll, cursor and clicks move at a steady slow pace; no mouse wheel |
| P13 | 1920x1080 everywhere; masks live in the page (DOM/CSS), never on the video |
| P14 | The picture ends with its narrated action: no silent static tail |

Each rule should map to one code symbol, one gate and one self-test, and the gate runs before every recording.

## Voice

- One TTS model and one registered voice style for manuals (warm, calm, unhurried, step by step). The style's direction is read from one styles file, never typed by hand.
- Each line is voiced once: no re-voice, no best-of-N, no second model judging the first. A person checks by ear.
- Arabic: full diacritics (tashkeel) on every word in the TTS input only; visible text (PDF, captions, screen) never carries them.
- Pace: Arabic about 115 words a minute (110-120), English 150. A list-heavy service gets a measured speed-up (cap 1.7x), not a text rewrite.

## Masking and test data

Mask every entered value and all account identity on the value's own leaf element; never let an environment tag,
build date or version row be legible. Validated values (IDs, licence numbers) come only from the project's test-data
source, never invented. A leak assertion scans every frame of the on-screen span, not a sample.

## Gate

`python scripts/narration_gate.py <narration.json>` checks a narration file: Arabic visible text carries no
tashkeel, every Arabic line has a fully diacritised TTS text, and the measured pace (when durations are present)
sits in the band. It prints one line per problem, then PASS or FAIL. `--selftest` proves each check fires.
