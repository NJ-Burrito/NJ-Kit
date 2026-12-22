# Laya triage and the Pinterest routes

**Laya inside its envelope only.** Style-bucket triage is an 8-option classification
over free-text descriptions — read `nj-laya/SKILL.md`'s decision table first. It is
right at the edge of Laya's ADOPT-NARROW envelope (≤10 options); measured on kacs-v4
(2026-09-25) it scored 0.40 on 15 hand-labelled refs, so it failed its own gate and
the ECONOMY tier did the full triage. That is the expected outcome, not a bug to chase — run the
Laya gate anyway each time, because a cheap check that fails fast is still cheaper
than skipping straight to the ECONOMY model on faith. Never let Laya's raw bucket assignment reach
a slide un-reviewed (nj-laya rule 2: suggest-only).

**Pinterest.** Primary route is `nj-pinterest` — a headed Playwright browse on
The owner's own signed-in profile, under his verbal, personal, non-transferable
permission from Pinterest HQ ("verbal, nothing in writing"). `scripts/pinterest_search.py`
+ `scripts/PINTEREST-SETUP.md` (the API route) still ship in this skill as the
second path: the owner registers the Pinterest app and drops the token himself
(`credentials/pinterest.env`, gitignored) — a worker or the Lead never creates the
account either way. Without either route available, stage 0 falls back to free
public sources; the API script exits 3 with that instruction rather than failing
silently.
