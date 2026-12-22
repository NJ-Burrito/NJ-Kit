# Search and AEO/GEO detail

## Contents

- Search rules on structured data, files, the family and keywords
- AEO/GEO rules learned and limits to state in every report
- Manual items M1-M10

1. **Indexing first (G1).** Only the portfolio home was in Google; a better title earns nothing until the page is indexed. Check **both** verification forms, a `google*.html` file at the host root **and** a `google-site-verification` meta. A paid audit reported "not verified" by checking only the meta. Output the Search Console checklist: submit `sitemap.xml`, request indexing page by page, read the Pages report after a few days.
2. **On-page gaps that mattered (G2–G9, G13, G15).** Title over 60; description outside 70–160 (Arabic ones truncated or duplicated from the English twin); og:image a square logo instead of a 1200x630 file (check it exists and its pixels); missing og:image:alt and twitter:image:alt; canonical missing or wrong; one h1 and ordered headings; img alt and width/height; a GIF over 1 MB (use mp4/webm plus poster); a `/try/` page that should be `noindex`.
3. **Structured data and hreflang (G5, G7).** hreflang en/ar/x-default must be reciprocal and self-referencing; JSON-LD must parse; ItemList/FAQPage `@id` must not repeat across languages; `Person.sameAs` lists every sibling site.
4. **Technical files (G10–G12).** 404.html exists and a nonexistent path returns 404; `sitemap.xml` (or an index) lists every page, every URL returns 200; `robots.txt` does not block the site and names the sitemap; `llms.txt` links resolve.
5. **The family (G14).** Every site of the family links to every sibling (QA-Wrap, Business-Wrap, NJ-Kit, NJ-Whip, Profile-Wrap, NJ-Flush, NJ-Sort, story-wrap, NJ-Wallpaper, portfolio at `https://nj-burrito.github.io/`). The list is configurable: names, URLs, or a file.

8. **Keywords without paid data.** Autocomplete is a relative signal, **not a search volume**. One primary phrase per page. Title formula `Brand: primary phrase, qualifier`, 60 characters at most. Description 155 at most, opening with the visitor's own problem wording ("Desktop icons keep moving?"). Search volume is not visits; low-competition niche phrases beat big head terms for a small site. Measure in Search Console 4–8 weeks after indexing.

**Evidence vs claim.** Every AEO finding carries `basis`: `evidence` = a vendor document or a measurement; `claim` = hygiene or an untested belief (entity consistency, `sameAs`, awesome-list inclusion, question headings, FAQ). Say which in the report. Google's own guidance: be indexed and snippet-eligible, no special schema, `llms.txt` not used, "still SEO". Everything beyond that is for other engines on weaker evidence.

1. **Crawler access is the one hard gate.** Allow the search bots; the training switch is separate. ChatGPT-User and Perplexity-User may ignore robots.txt.

3. **Third-party presence beats the project's own site**, and a 0-1 star project is structurally disadvantaged. Listings, listicles, community posts and package registries are the lever; on-page edits are necessary, not sufficient.
4. **English is the primary, citation-rich page; the Arabic twin sits on top.** An Arabic query was answered from English-only sources in the 2026-12-03 probe. Keep the Latin brand inside the Arabic sentence.
5. **Do not create Wikidata or Wikipedia items** without independent references (notability), and do not add FAQ markup for rich results (Google stopped showing them).
6. **Repeat across days.** Re-running one prompt straight away returned the same links in the same order; immediate repeats are not independent samples.

**Limits to state in every report**
- AI answers are non-deterministic; one answer proves nothing; report rates with Wilson 95 % intervals and call a change only when the intervals do not overlap.
- The automated engine is Claude Code's WebSearch tool (a US-only proxy), not what a claude.ai user sees; it says nothing about ChatGPT, Perplexity or Google. Those are a manual panel.
- Personalisation, location and memory shift answers; engines and index sources change without notice; keep dates on every row.
- A prompt that names the brand cannot prove a mention (the answer echoes it): the mention rate and share of voice use brand-free prompts only; navigational prompts are read by hand.
- First-party reports (Bing AI Performance, Search Console) count citations, not rank.
- An on-site pass is not a visibility result.

**Manual M1-M10 (needs the owner's accounts, a human decision or a blocked API)**
- M1 Search Console: verify each site, submit sitemaps, read the Generative AI report.
- M2 Bing Webmaster Tools: verify, import from GSC, read AI Performance (best free source of real citation data).
- M3 IndexNow: submit changed URLs after each deploy (needs the key and a deploy hook).
- M4 Listings: AlternativeTo, Product Hunt, SourceForge, winget/Scoop/Chocolatey, Chrome Web Store; honest descriptions only.
- M5 Awesome-list PRs, and a Show HN or Reddit post per project when there is a real story; no spam.
- M6 Third-party content: a truthful comparison page, a short YouTube demo, a dev.to or Medium write-up linking the repo.
- M7 Wikidata/Wikipedia, only after independent coverage exists.
- M8 Social preview image, repo About sidebar, pinned repos, profile README (UI only).
- M9 Reddit presence checks (the API answers 403).
- M10 Product-name decision for Arabic (Latin and Arabic spelling used consistently).
