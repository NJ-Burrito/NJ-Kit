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

## Who does what (one service at a time)

| Role | Does |
|---|---|
| Leader (strongest model) | decides what is narrated and in what order, writes the script and the step design (ring scope, cursor behaviour, step number), authors and freezes the flow, voices once, compiles and delivers |
| Harvester | harvests the service card and the application screens in both languages, interactively: opens every list, toggles every choice to reveal conditional sections, notes every control in DOM order; files nothing |
| Requirements analyst | reads the service's requirements document: purpose, fields and conditions, outputs (type, count, for approval / rejection / none), version dates, every point where it and the app disagree |
| Advisor | reviews the script and step design before any voice is paid for |
| Recorders (one per language, in parallel) | dry run, real run, acceptance check, gates on the frozen flow; they edit nothing |
| PDF builder | builds the PDFs from the recording's own numbered stills, never a second walk |

The app wins for what is on screen; the requirements document fills what the app does not show. Agents sleep: each
one is woken by its leader (or the owner), does one task, reports and stops; a complication stops it and goes up,
and it continues only when told. "Continue" resumes the same agent, it is not a fresh spawn.

Token discipline: one service at a time (parallel services overload the machine and timing gates fail at random);
one dry run per language, and the same failure twice means stop and ask; on a failure read the log, never re-run
to see; small briefs of paths, one harvest feeding everyone, fresh agents for each service, a token budget per
agent, and logs to files with one completion notice instead of polling.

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
| P15 | The ring holds exactly what the line talks about: a section's title/legend and every control in it, a table with its header row; it never crosses text |
| P16 | Section first, then focus: ring the whole section while it is introduced, then move to its parts |
| P17 | Every highlight carries its step number, in the video and in the PDF still of the same step (all or none) |
| P18 | No teleport: every cursor move, including line to line, is a smooth glide tied to the words |
| P19 | Choices: the cursor visits each radio option as it is named; a dropdown is opened and its options are pointed at (all when 6 or fewer, else 3 and "others"), never the placeholder |
| P20 | Prefilled read-only sections: ring the section, the cursor rests on its title, the narration names the fields in 2-3 words each |
| P21 | After a button that loads a new page, the next line waits until the page has loaded |
| P22 | Narration follows the form in DOM order; every actionable control is narrated or explicitly excluded |

The pointer and ring rules are checked on the finished recording, not only on fixtures: the rules above were all
broken once by a recording whose fixture gates passed.

Each rule should map to one code symbol, one gate and one self-test, and the gate runs before every recording.

## Voice

- One TTS model and one registered voice style for manuals (warm, calm, unhurried, step by step). The style's direction is read from one styles file, never typed by hand.
- Each line is voiced once: no re-voice, no best-of-N, no second model judging the first. A person checks by ear.
- Arabic: full diacritics (tashkeel) on every word in the TTS input only; visible text (PDF, captions, screen) never carries them.
- Pace: Arabic about 115 words a minute (110-120), English 150 (145-155), gauged on the whole edition. ONE speed-up factor per edition, the smallest that reaches the band's lower edge, with a ceiling (about 1.5x total for Arabic): per-line speed-ups up to 1.7x sounded rushed next to unhurried lines. An edition the ceiling leaves under band gets a written exception and a listening check; the band is never widened.

## Masking and test data

Mask every entered value and all account identity on the value's own leaf element; never let an environment tag,
build date or version row be legible. Validated values (IDs, licence numbers) come only from the project's test-data
source, never invented. A leak assertion scans every frame of the on-screen span, not a sample.

## Gate

`python scripts/narration_gate.py <narration.json>` checks a narration file: Arabic visible text carries no
tashkeel, every Arabic line has a fully diacritised TTS text, and the measured pace (when durations are present)
sits in the band. It prints one line per problem, then PASS or FAIL. `--selftest` proves each check fires.
