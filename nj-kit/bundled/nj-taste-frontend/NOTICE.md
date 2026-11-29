# Notice: tasteskill 2.5.1 and its assets

This folder is a copy of `skills/taste-skill` from [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) at commit 952435f (tasteskill 2.5.1), MIT licence, (c) 2026 Leonxlnx: the licence text is `LICENSE-tasteskill`. Local changes: the skill name `nj-taste-frontend`, a shorter `description`, the install name added to the Stop hook's search paths, and the "No AI-slop fallback" block at the end of `SKILL.md`.

What the assets are, and what was left out of this public copy:

| Asset | Licence | Here |
|---|---|---|
| Scripts, references, components, effects, scenes, UI fragments, rendered object stills | MIT (the author's own work) | kept |
| 66 bundled photographs in `assets/photos/img` and the demo photographs, from Wikimedia Commons | CC0, CC BY 2.0/3.0/4.0, CC BY-SA 2.0/3.0/4.0, Public Domain Mark; author, licence and source page per photograph in `assets/photos/photos.json` and each folder's `credits.json` | kept, unmodified from the author's copies (resized WebP/JPEG); credit them when you use one |
| 23 demo photographs from Unsplash | Unsplash License, which does not allow compiling photos into a collection | left out. Since NJ-Kit 3.5.1 every demo page that used one points at a bundled Wikimedia Commons photograph instead (credits updated on each page and in each folder's `credits.json`); the skill itself fetches Unsplash frames on demand from `photos.json` and credits them |
| `assets/objects/photo-kit/photos/room.jpg`, `platform.jpg`, `concrete.jpg` | CC0: Kleseus (anvil in a forge), NonNerd (chain on a cassette), Brandi Redd (card sheets), from Wikimedia Commons | added in 3.5.1 as the photo kit's replacements for three Unsplash stand-ins: the bundled `assets/photos/img` and `assets/layout/img` files cropped to 3:2 and saved as 1920x1280 JPEG |
| Brand and file-type icons in `assets/icons/demo` and `assets/ui/icons` | drawings CC0 (Gil Barbara logos, Simple Icons), MIT (vscode-icons), ISC (Lucide); `icons-credits.json` lists each | kept. Every mark is its owner's trademark: use it only to name a tool the product really works with |

`scripts/publish-check.py` skips four pattern rules for this folder only (long digits, phone, email, secret-assignment): the matches are SVG path numbers, photo-page URLs, hash constants and sample emails.
