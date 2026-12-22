---
name: nj-design-recipes
description: "Finds a tested build recipe among 190 by Meng To: scroll scenes, WebGL and Three.js effects, glass and dither styles, page layouts, 3D materials, SVG illustration styles, slop audit. Use when a design needs a named effect or look."
---

# Design recipes

190 small recipes, each one effect, layout, material or drawing style with its numbers, code and checks. By Meng To
(DesignCode), MIT, frozen copy; see [SOURCE.md](SOURCE.md). This skill picks the recipe. It does not set the art direction:
`nj-taste-frontend`, `nj-premium-design` or the project's own design system does.

## How to use it

1. Write down what the page or scene needs in one line: the subject, the one moment people should remember, the stack.
2. Search the index for that, for example `rg -i "scroll|reveal" <skill>/index/web-design.md`. Read a whole index only
   when the search finds nothing.
3. Open the one or two recipes that fit and read each `RECIPE.md` fully. Open its `references/`, `ARTICLE.md` or scripts
   only when the recipe sends you there. Do not load recipes "for inspiration".
4. Build it in the project's own stack, tokens and components. Copy the technique and its numbers, not the sample's brand,
   colours, copy or subject.
5. Check with the recipe's own review list, then the checks below.

| Need | Index |
|---|---|
| Buttons, menus, glass controls, captions, finding or removing AI-slop | [index/ui.md](index/ui.md) (9) |
| Page styles and layouts, scroll and text motion, backgrounds, cursor and hover effects, page types | [index/web-design.md](index/web-design.md) (115) |
| Three.js: materials, water, sky, light, cameras, objects, characters, scroll tours | [index/3d.md](index/3d.md) (51) |
| SVG people and spot illustrations in 15 fixed styles | [index/illustration.md](index/illustration.md) (15) |

Start here for the common requests:

| Request | Recipe |
|---|---|
| "It looks AI-made", before building or while fixing | [no-ai-design-slop](recipes/ui/no-ai-design-slop/RECIPE.md) |
| Review a page for slop without redesigning it | [audit-ai-design-slop](recipes/ui/audit-ai-design-slop/RECIPE.md) |
| A site with a strong scroll story | [cinematic-scroll-storytelling](recipes/web-design/cinematic-scroll-storytelling/RECIPE.md) |
| A walk through a 3D world by scrolling | [build-threejs-scroll-worlds](recipes/web-design/build-threejs-scroll-worlds/RECIPE.md) |
| A pricing page | [pricing-page](recipes/web-design/pricing-page/RECIPE.md) |
| Make 3D light and materials look real | [3d-wood-lighting-scorecard](recipes/3d/3d-wood-lighting-scorecard/RECIPE.md) |

## House rules win over a recipe

- **The project comes first.** Its design system, fonts, colours and copy replace the recipe's. The font named in a recipe is
  a sample; use the project's house font.
- **Agent and image-model names are history, not instructions.** Recipes mention Codex, Seedream, Gemini and others because
  that is how the samples were made. Work with the tools you have. Where a step needs a generated picture, use a supplied or
  licensed one; call a paid image model only when the owner asked for it.
- **One memorable effect per page.** Two heavy effects compete, and both cost frames.
- **No invented proof:** no made-up customers, numbers, quotes or logos, even where a sample has them.
- **Right-to-left pages:** mirror layout and horizontal motion. Split Arabic text by word, never by letter, because the
  letters join.
- **Installing a library** follows the project's rules. Prefer what is already installed; pin the version.
- Demo pages, pictures and fonts are not included. Links to them open the author's repository at the frozen commit.
  Two scripts expect one of those files (the caption font in `slipstream-captions`, the demo in
  `3d-wood-lighting-scorecard`): fetch it from there or pass your own. In `scroll-scrubbed-object-handoff` the code imports two
  modules (`material-maps.js`, `surface-light.js`) that the author never published: read it as a pattern and write those parts.
  Check the licence of any asset taken from there.

## Checks before saying done

- Looked at in a real browser at 1440 and 390 wide: nothing clipped, no sideways scroll, no console error.
- `prefers-reduced-motion` gives a still, complete page. Content shows without JavaScript or before the effect loads.
- Keyboard focus is visible, and text over an effect keeps its contrast.
- Animation loops stop off-screen; WebGL has a fallback and a capped pixel ratio.
- `nj-ui-motion-laws` for motion numbers and `nj-site-audit` before a site ships, when they are installed.

`python scripts/recipes.py check` tests this skill itself (links, index, no stray files) and ends in PASS or FAIL. The
illustration scripts need Playwright; on Windows set `CHROME_PATH` if they do not find a browser.
