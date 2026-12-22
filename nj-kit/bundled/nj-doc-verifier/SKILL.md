---
name: nj-doc-verifier
description: 'Audit a document against the system it describes (SRS, requirements, user or staff manual «دليل المستخدم»، «دليل الموظف», README, API reference, release notes). Triggers: verify, audit, review, «تدقيق الوثيقة»، «راجع الوثيقة»، «هل الوثيقة مطابقة», stale screenshots, untestable requirements.'
---

# Verifying a document against the built system

## The one question

**Does the document say what the system does?**

Not: is it well written. Not: are the commas right. A document can be
immaculate prose and still be wrong in every claim it makes, and that is the
failure this skill exists to catch. Language review is a different job —
`nj-proofread` owns it. Do not spend this pass on it.

The client's own method, in Arabic, is `references/method-ar.md`. **It is the
core and it is verbatim — read it before the first check and never edit it.**
Everything below generalises it to other document types and adds what the
standards literature contributes; the additions are marked `[+]` so the
client's method stays separable from ours.

## The pass, in order

Six steps. Each one leaves something the next reads, so a revision re-runs one
step instead of all six.

| # | Step | What it produces |
|---|---|---|
| 0 | **Frame** — document type, what it claims to describe, one document or two revisions, what the reader will do with the audit | The audit's own boundary, written down |
| 1 | **Ladder** — list the sources that outrank the document, with paths, and mark the ones you could not get | The profile's `evidence_ladder`, and the seed of section 8 |
| 2 | **Mechanical** — `scripts/doc_scan.py` with the profile | `candidates.csv`. Candidates, never findings |
| 3 | **Judgement** — work check by check from the profile table below, not page by page | The findings, each with its citation |
| 4 | **Confirm** — anything decisive is seen at the source: the rendered page, the model element, the registry row | The right to write the row |
| 5 | **Report** — the client's eight sections | The deliverable |

Reading the document front to back finds almost nothing. Step 3 is organised by
check for that reason; `references/worked-example.md` gives one full pass with
the share of findings each step actually produced.

## Rule one: do not audit the document by itself

Reading a document on its own produces stylistic notes only. The findings worth
money come from comparing it against the sources of the system that exists,
because **the document is the suspect, not the reference.**

### The evidence hierarchy (do not reorder)

| # | Source | What it settles |
|---|---|---|
| 1 | **Authoritative configuration / catalogue** — service registry, `request-types`, product config, `package.json`, OpenAPI spec, feature flags | The definition: outputs, fees, durations, categories, channels, attachments, owning body, version |
| 2 | **The executable model or the code** — `.bpmn20.xml`, the router, the controller, the workflow YAML, the migration | What the system actually *does*: steps, roles, actions, timers, notifications, terminal states |
| 3 | **Message / enum / i18n registries** — `messages_ar`, `en.json`, validation schemas, DB enums | Allowed values, mandatory fields with their codes, the wording of messages, verbatim |
| 4 | **The live UI or the running system** — the portal, the CLI's `--help`, the deployed endpoint | What the user actually sees when the model is silent |
| 5 | **The document under audit** | Nothing. It carries no authority. It is the thing being examined |

Three consequences, and they are the whole discipline:

- **A conflict between two higher sources is a discovery, not a puzzle to
  solve.** Document it, escalate it, and keep auditing. Deciding which of them
  is right is someone else's authority.
- **A missing source is stated, not guessed around.** Write the finding as
  «غير متحقَّق منه» / *unverified*. Absence of evidence is neither a verdict of
  wrong nor a verdict of right, and converting it into either is the fastest
  way to lose the client's trust in the whole report.
- **[+] Version-match first.** Confirm the system release you are checking and
  the document version on the cover are the same release. An as-built check
  against a mismatched build is not a weak check — it is invalid, and every
  finding in it is unattributable [6].

## Before you start: collect the sources

Do not begin auditing before you know which sources exist and which are
missing. List them, with paths, at the top of your notes; the report's
reservations section is built from that list.

For a worked list of sources (a PROJ SRS, and what to extract from its process model), read the example section near the end of `references/evidence-profiles.md` when building the list for such a project.

## The profile: one file per project, naming that project's evidence

The method travels; the sources do not. Everything local lives in a
`profile.json` kept **next to the documents it serves**, never inside this
skill — the evidence ladder with a path per tier, the identifier patterns, the
optional/mandatory and vague-wording vocabularies in the document's languages,
the template's columns, and the live UI's base URL with the *location* of its
credentials. Nothing reads a credential; the location is all that is ever
printed.

- `profile.example.json` (skill root) — a filled generic copy to adapt.
- `references/evidence-profiles.md` — the ladder per document type and the key-by-key schema.
- PROJ: `<project>/.claude/nj-doc-verifier.profile.json`.

If you find yourself editing this SKILL.md to add a project rule, it belongs in
a profile instead, or the skill stops travelling.

## The mechanical pass: `doc_scan.py`

Machine work first, so the reading time goes to judgement.

```bash
PYTHONUTF8=1 python ~/.claude/skills/nj-doc-verifier/scripts/doc_scan.py "doc.pdf" \
    --profile <project>/.claude/nj-doc-verifier.profile.json --out audit-out/
```

It prints each declared source as FOUND or MISSING (the missing ones go to section 8, never a silent gap) and writes `candidates.csv`; its checks are listed in `references/evidence-profiles.md`.

**It emits candidates, not findings.** Every row is confirmed at the source or
dropped. What it cannot do is the whole of the judgement pass: whether an
optional field is actually enforced, whether an enum is complete, whether a
promise has a mechanism, internal contradiction, and the omissions.

## Document types: which sources, which checks

Pick the row, then read the matching section of
`references/checks-by-doctype.md` (and `references/check-catalogue.md` for the
checks that apply to every type), which expands each check with one concrete
worked example. The ten SRS checks are §3 of the client's method and are not
paraphrased away here.

The table of document types, with each type's evidence sources and the checks that find things, is at the end of `references/checks-by-doctype.md`; read your type's row before step 3.

Whatever the type, the shape of the work is identical: **claim → source →
verdict → citation.** A finding without a citation is deleted before the report
is written.

## [+] Checks the standards add

After the type's own checks, apply the twelve `[+]` standards checks (singular, verifiable, no escape clauses, traced both ways, run every command once, and the rest): read the list at the end of `references/checks-by-doctype.md` before step 3.

## Arabic PDFs — read this before any grep

Text extracted from an Arabic PDF is de-shaped and reordered
(`الإلكترونية` → `اإللكرتونية`، `آلاء` → `آالء`). Counting or grepping corrupt
text produces confident wrong findings, which is worse than no finding.

1. **Check fidelity first.** `python scripts/fold_ar.py --check-extraction
   "<file>.pdf"` prints the first 600 characters through poppler and flags the
   known corruption signatures. Compare what it prints against the rendered
   page before trusting any count.
2. **Poppler only** — `pdftotext -enc UTF-8`. pymupdf and pdfium drop Arabic
   words silently; measured 6/9 and 0/9 words against poppler's 9/9 on one
   sentence, and two of them agreeing is one shared bidi bug, not corroboration.
3. **Build the automated comparisons on Latin identifiers**, which survive
   de-shaping: `BR-01`, `FR-14`, `ERROR_00452`, `2018/41`.
4. **Fold Arabic before comparing**: `آأإا→ا`، `ىي→ي`، `ة→ه`, drop the
   diacritics and the tatweel — `python scripts/fold_ar.py` does exactly this
   on stdin. Folded text is for matching only; **quote the original**.
5. **To decide anything, render the page to an image and read it.** Every
   conclusive finding in the report must have been *seen* on the page.

## Comparing two versions

Trust neither the filename nor the date; compare sizes and content, and read
the version on the cover. Compare **identifier sets, not prose**:

```
python scripts/id_diff.py "old.pdf" "new.pdf" --json diff.json
```

Then read the end of `references/check-catalogue.md` before writing the comparison: search before reporting a removal, and separate what was fixed, what remains and what the update made worse.

## Strict rules

- Verify before you report. A plausible finding is not a finding.
- Never invent the correct value. Report the discrepancy, not your guess at it.
- Keep «خاطئ» *wrong* separate from «غير متحقَّق منه» *unverified*.
- Do not resolve a conflict between two sources — document it and escalate.
- Every finding carries its citation: file, line, key, table, page. A finding
  without one is deleted.
- **Start with what is correct.** A report that opens with sixty defects and
  never says what held up reads as an attack and gets argued with instead of
  acted on.

## Report format

Keep the client's eight sections, in this order, bilingual headings. Parallel
items go in tables, one or two lines each.

The fill-in skeleton with the eight headings is in `references/report-template.md`; read it before writing the report.

Write the report in the language of the document. Section 8 lists every source
that was missing, every block boundary you were unsure of, and every finding
marked unverified — it is what keeps the other seven sections trustworthy.

Score every row twice, in two separate columns: **severity** by the consequence
if the document ships unchanged (blocking / major / minor / note) and
**confidence** by what settled it (confirmed / probable / unverified). Merging
them is how «خاطئ» and «غير متحقَّق منه» quietly become one thing.
`references/report-template.md` carries both scales, the row-writing rules and
the fill-in skeleton. Defects you find in the *system* rather than the document
go at the end of section 8 under their own heading, never mixed into 3–6.

## Self-check before delivery

From §8 of the client's method, plus the additions:

- [ ] Every "optional" field checked against the mandatory-field error codes
- [ ] Every value list compared with its enum
- [ ] Every promised notification, deadline and output has its evidence
- [ ] Extraction fidelity verified before any Arabic count
- [ ] Every conclusive finding seen on a rendered page
- [ ] Every finding carries a citation
- [ ] «خاطئ» separated from «غير متحقَّق منه»
- [ ] No invented number, article or role key
- [ ] What is correct is stated
- [ ] **[+]** Every requirement singular and verifiable; every id traceable both
      ways; every command in a manual or README run once; document version and
      system build confirmed to match

## Running it under nj-delegate

If delegated under `nj-delegate`, read `references/delegation.md` first. The audit is read-only in every case: never edit the document being audited.

Run the scripts with `PYTHONUTF8=1` on Windows — cp1252 cannot print a single
Arabic character, and the failure is a crash, not a degradation.
