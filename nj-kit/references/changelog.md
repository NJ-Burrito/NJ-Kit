# Changelog

## Changelog

- 2026-11-19 (3.1.4): `nj-jira-to-automation` and `nj-qa-pipeline` gain the live Flowable check through the back-office «متابعة الطلبات» page (plugin 2.4.7).
- 2026-11-13 (3.1.3): `nj-agent-halo` carries NJ-QA 3.0's halo: dusk ribbon with outline, crew faces, engine registry, no silver; only NJ-QA windows get one.
- 2026-11-13 (3.1.2): `nj-agent-halo` draws only on windows the NJ-QA tool opens; the keeper ends after 2 minutes with no NJ-QA window.
- 2026-11-13 (3.1.1): naming and category rule documented here; `manifest.json` gains `categories` and a `category` per skill.
- 2026-11-13 (3.1.0): new plugin skill `nj-ui-motion-laws` (20 UI motion and UX laws, `motion_lint.py` gate).
- 2026-11-13 (3.0.0): every shipped skill renamed `nj-<what it does>` and grouped by purpose; new `nj-animation-direction` (plugin) and `nj-untangle-codebase` (kit).
- 2026-11-09: release gate `scripts/publish-check.py` in the public repo: fails on credentials, private project data, machine paths and font files before any push (PASS/FAIL, `--selftest`).

- 2026-10-19 (evening): Jira attachment allowlist (the owner): png/jpg/jpeg/mp4/webm/gif/md only; `ALLOWED_EXT` + `check_attachable` in `nj_rank.py` (+ .pdf, per the owner; `register` also drops non-allowed files and prints them; refuses at `attach`, `file_one` keeps others local as `local_only`); tests added; docs in nj-rank, nj-jira (SKILL, bug-template, rest-recipes), nj-qa-pipeline

- 2026-10-19 (later): Jira stage label (the owner): one fixed label `phase2-uat` on every new Bug/Task (supersedes `<stage>-<SERVICE-SLUG>`); single home `STAGE_LABEL` in `nj_rank.py` + `nj-jira/SKILL.md` § Jira stage label; nj-rank defaults to it. `nj-jira/references/bug-template.md` rewritten: canonical Bug layout = PROJ-1234 (Verdict/Source, Where, Steps, Expected, Actual, Evidence; no metadata lines in body; Jira evidence unmasked). SSO: new account only, kept out of skills (PROJ CLAUDE.md); Automation Tests SSO OTP wait raised to 30 min.

- 2026-10-19: Jira rules (the owner): nj-rank one Task per (service, work type), never per note; only PROJ work is tasked (`file` skips other projects, test added); nj-jira Bug description carries no Priority/Severity/Labels/Assignee/related/Environment lines or sections (fields and links only).

- 2026-10-16 (later, overnight): `nj-knowledge-book` hardened while upgrading its own first book: stem-less probe (`probe_bank.py`, stage 3c), bank audit 3d, `calc:` in key files (`move_calc.py`), objective-id prefixes, `twin_front`, ordinal labels, whole-word Arabic avoid rules, `kb.py verify` refuses retracted entries; 124-assertion selftest. Lessons in its `reference/known-failures.md`. nj-safe-delete gained the percent-name / directory-watcher note; nj-pdf-typography documents `outline`.

- 2026-10-16: new skill `nj-knowledge-book` (sourced, gated knowledge book: page kinds, teaching gate, quote-bound verification, blind audit, Arabic twin, PDF with outline, `plan`, council stage; 86-assertion selftest) from the QA Engineer repo, built through a 5-POV devil council over 3 rounds. nj-evidence now ships `scripts/kb.py` + `rules.py` (run in place, `kb/kb.json` required) and lost the "build a knowledge base" trigger to it. nj-pdf-typography `renderPdf` gained `outline` (bookmarks). Manifest: skill_notes for both, tooling optional pymupdf.

- 2026-10-09: project skill `project-automation-tests` (pipeline of the Automation Tests suite) listed in manifest `project_skills`, export.py OURS, and junctioned into `<project-root>/.claude/skills`.

- 2026-10-04 (later): nj-kit plugin 1.3.5 — worker-rules R18, never rewrite the owner's working tree (no reset --hard / stash / checkout -- .), after a worker wiped an uncommitted CLAUDE.md. `<NJ_PLUGIN_ROOT>` is back and is the bundled source again.

- 2026-10-04: export.py bundles `~/.claude/projects/*/memory/` (credential-shaped files skipped) and the nj-kit plugin; install.py restores both; new section Account or machine switch. `<NJ_PLUGIN_ROOT>` was missing, so the plugin cache copy is the bundled source.
- 2026-10-18: nj-jira evidence method (the owner): bug-template.md § Evidence rules rewritten (viewport + red ring + minimal mask, no .txt/.json, named shots, «الدليل» lists all); pointers in nj-jira / nj-qa-pipeline / nj-rank SKILL.md; new nj-jira/scripts/evidence-shot.ts + ring-pdf.py (generic, no credentials).
