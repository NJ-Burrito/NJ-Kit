# Traps already paid for

## Traps already paid for: do not rediscover them

| Symptom | Cause | Fix |
|---|---|---|
| PowerPoint says "the file is corrupt" after you add autoplay | Hand-written `<p:timing>` with a `<p:video>` media node | Let PowerPoint write it: `scripts/postprocess-deck.ps1` (COM: MediaPlay effect "with previous" plus a fade transition). Never hand-edit timing XML. |
| `addMedia() cover value lacks a base64 header` | pptxgenjs wants the poster as a data URI | `'data:image/png;base64,' + fs.readFileSync(png).toString('base64')` |
| `remotion still --image-format=pdf` fails | Remotion 4.0.528 has no PDF still | Build the PDF twin from `templates/pdf/`: the same components render as plain DOM at their last frame (`FrameOverride`), Chrome prints them with `--print-to-pdf`, and the text stays real |
| PDF pages are cropped or shifted | `@remotion/player`'s `<Thumbnail>` mis-scales in print | Don't use Thumbnail for print. Use `FrameOverride` with direct rendering. |
| `useCurrentFrame() can only be called inside a composition` in the PDF | `AbsoluteFill` and `Img` in 4.0.5xx read the timeline | Use `Fill` (a plain div) and `Pic` (Img in video, img in PDF) from `theme.ts` |
| pypdf returns scrambled Arabic | pypdf's bidi handling | Use poppler (`pdftotext`, `pdffonts`, `pdftoppm`) only. The winget copy is under `%LOCALAPPDATA%\Microsoft\WinGet\Packages\oschwartz10612.Poppler*` |
| Wrong picture on a slide | A screenshot was cropped from the wrong file index | Read the image you crop, and name crops after what they show |
| Arabic deck shows the wrong charts | The Arabic JSON carried different figure ids from the English one | Figure ids are layout, not words. Map them from the language whose headings they match, and log it. |
| Clips fail to bundle halfway through a batch | `npm i` ran while the renders were running | Install everything before the batch starts |
| LibreOffice and pdftoppm are missing, so there's no visual QA | Not installed on this machine | Export slides with PowerPoint itself: `Presentations.Open(...).Slides(i).Export(png)` |
| Contrast fix values are wrong in a report | The ratio was guessed | Compute every ratio with `gates.py contrast`, and never write one from memory |
| `laya_ask.mjs` runs but its `main()` never fires on Windows | `import.meta.url === 'file://' + argv[1]` never matches Windows path formatting (backslashes, missing leading slash) | Compare against `pathToFileURL(process.argv[1]).href` instead (fixed in `nj-laya/scripts/laya_ask.mjs`, kacs-v4 2026-09-25) |
| A stale clip, rendered before a code fix, ships silently | The PPTX build reused `clips/<ID>.mp4` without checking it was built from the current source | Before building the PPTX, compare every clip's mtime against the newest file under `remotion/src` and re-render anything older. 4 stale clips shipped once on deck-v4. |
| `visual_gate.mjs` looks clean past the first few slides | It stops counting at 5 overlap failures, so every slide after the first bad one is never checked | Run an uncapped overlap probe (`scripts/overlap_probe.mjs`) across every slide, or gate per slide instead of per batch |
| The repo root `package.json` changes underneath a deck build | `npm install` run inside a scratch subfolder walked up and found the repo root instead | Install with `npm install --prefix <project folder>`. Never `git checkout` root files to "undo" it — that discards whatever else changed there since. |
| A python process the deck build didn't start gets killed | `taskkill /IM python.exe` kills every python process on the machine, not just the one this build launched | Stop servers by the PID you recorded when you started them, never by image name |
| A worker declines "build the whole deck" as too large | Nothing bounds the ask | Brief the build as checkpoints: CP1 scaffold + 2 slides + the full rehearsal chain (words→glyphs→scene→still→clip→PDF→PPTX end to end on 2 slides); CP2 core slides; CP3 backups + credits + all stills; a devil look at the CP3 stills; then the full render |
| A STANDARD builder's visuals score 3–6/10 against the storyboard | Matching a storyboard's exact layout and motion under judgement, not just building it, is a FRONTIER-tier call | Escalate the visual fix pass to FRONTIER in writing (`CAPABILITY_LIMIT`), don't re-run the same tier hoping for a better roll |
| The PDF twin's page count doesn't match the PPTX's clip count | The PDF prints one page per *slide*; the PPTX has one clip per *click step*, and some slides (S04-style) have several | Expected, not a bug — state both counts in the report so nobody "fixes" the mismatch |
