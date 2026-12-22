# What exists per model version

| Version | What it is | Where |
| --- | --- | --- |
| 5.6 | The shared skills with the 5.6 overlay | `versions/5.6/` |
| 5.5 | The same shared skills with the 5.5 overlay | `versions/5.5/` |
| older | The same shared skills with the older overlay (Opus 5, Sonnet 5, Haiku 4.5) | `versions/older/` |
| older releases | The skill texts as published before the 5.6 rebuild | release tags of `NJ-Burrito/NJ-Kit`, v3.19.0 and earlier |

No `originals.zip` ships here, so `switch.py original <skill>` says there is none.

A generation gets a new folder here with a `profile.json` and a `guide.md`. The crew agents whose `effort:` the switch sets are
`~/.claude/agents/crew-*.md`; set `NJ_CREW_AGENTS` to use another file pattern.
