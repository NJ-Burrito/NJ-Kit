---
name: nj-codebase-graph
description: 'Builds a queryable knowledge graph from code, docs, papers or media. Use for any question on a codebase''s architecture or file relationships, especially when graphify-out/ exists.'
---

> NJ-Kit: this skill.md and the pipeline step files split out of it are in the repo. The graphify package and platform skill files are fetched with `python nj-kit/scripts/fetch_assets.py graphify-package` (sha256-checked, from PyPI).

# /nj-codebase-graph

> **Safe usage (security audit 2026-10-27):** graphifyy 0.9.66 and older are affected by GHSA-pcc4-rvhr-2pr8 (a hostile repo can make indexing read arbitrary host files, for example `.ssh/id_rsa`). This kit pins 0.9.70, the fixed version. Even so, run `/nj-codebase-graph <url>` only on repositories you trust, never on code from a stranger, and never with `--break-system-packages`.

Turn any folder of files into a navigable knowledge graph with community detection, an honest audit trail, and three outputs: interactive HTML, GraphRAG-ready JSON, and a plain-language GRAPH_REPORT.md.

## Usage

`/nj-codebase-graph [path | GitHub URL ...]` runs the full pipeline (the current directory by default). `query "<question>"`, `path "A" "B"`, `explain "X"` and `add <url>` work on the graph. All flags are listed in `references/usage.md`; read it when the user asks for a flag or for help.

## What graphify is for

Drop any folder of code, docs, papers, images, or video into graphify and get a queryable knowledge graph. Persistent across sessions, honest audit trail (EXTRACTED/INFERRED/AMBIGUOUS), community detection surfaces cross-document connections you wouldn't think to ask about.

## What You Must Do When Invoked

If the user invoked `/nj-codebase-graph --help` or `/nj-codebase-graph -h` (with no other arguments), print the contents of the `## Usage` section above verbatim and stop. Do not run any commands, do not detect files, do not default the path to `.`. Just print the Usage block and return.

**Fast path — existing graph:** Before doing anything else, check whether `graphify-out/graph.json` exists. The expected location is `graphify-out/graph.json` relative to the **current working directory** (i.e. the project root where you are running commands). If it exists AND the user's request is a natural-language question about the codebase (e.g. "How does X work?", "What calls Y?", "Trace the data flow through Z") and NOT an explicit rebuild command (`--update`, `--cluster-only`, or a bare path/URL that implies fresh extraction): **skip Steps 1–5 entirely and jump straight to `## For /nj-codebase-graph query`.** Run `graphify query "<question>"` immediately. Do not run detect. Do not check corpus size. Do not ask the user to narrow. The graph is already built — use it.

If no path was given, use `.` (current directory). Do not ask the user for a path.

If the path argument starts with `https://github.com/` or `http://github.com/`, treat it as a GitHub URL - run Step 0 before anything else, then continue with the resolved local path.

Follow these steps in order. Do not skip steps.

### Step 0 - GitHub repos and multi-path merge (only if a URL or several paths)

Only when the path is one or more `https://github.com/...` URLs, or several local subfolders to merge. See `references/github-and-merge.md` for the clone, cross-repo merge, and monorepo flow, then continue with the resolved local path. A plain local path skips this step.

### Steps 1 and 2 - Ensure graphify is installed, then detect files

Read `references/build-setup.md` before running any build step, and run its two code blocks as written. Stop if no supported files are found, list any files skipped as sensitive, and over 2,000,000 words or 500 files show the warning and ask which subfolder to run on (unless there are no subfolders).

### Step 2.5 - Video and audio (only if video files detected)

Skip this step entirely if `detect` returned zero `video` files. When the corpus has video or audio, see `references/transcribe.md` to transcribe them to text first, then treat the transcripts as doc files in Step 3.

### Step 3 - Extract entities and relationships

Read `references/extraction.md` before Step 3; it holds every command for Parts A, B and C. The rules that apply to every build:

- **Note whether `--mode deep` was given** and pass `DEEP_MODE=true` to every subagent.
- **graphify needs no API key. Never ask the user for one, and never block on one.**
- Run AST extraction (Part A) and semantic extraction (Part B) in parallel. A code-only corpus skips Part B but still writes the empty semantic file.
- Semantic extraction uses the Agent tool with `subagent_type="general-purpose"` (never `Explore`), all calls in one message; reading the files yourself is forbidden.
- Verify each reported file was read to its end (Step B3.5) before merging.

### Steps 4 to 6 - Build, health check, label, export

Read `references/build-report.md` before Step 4. Substitute `IS_DIRECTED` and `IS_FORCE`. If the graph is empty, stop and tell the user. Surface any `GRAPH HEALTH WARNING` in the final summary. Never force past the shrink guard unless the shrink is intentional. Label every community, then generate the HTML (unless `--no-viz`); the Obsidian vault only with `--obsidian`.

### Steps 6b-8 - Wiki, Neo4j, FalkorDB, SVG, GraphML, MCP, benchmark (only on their flags)

These run only when their flag is present (`--wiki`, `--neo4j`/`--neo4j-push`, `--falkordb`/`--falkordb-push`, `--svg`, `--graphml`, `--mcp`) or, for the token-reduction benchmark, when `total_words` exceeds 5,000. A default run with no export flags skips all of them. See `references/exports.md` for each one. Run any `--wiki` export before Step 9 cleanup so `.graphify_labels.json` is still available.

---

### Step 9 - Save manifest, update cost tracker, clean up, and report

Run the Step 9 block in `references/build-report.md`, then report as it describes: the outputs and their absolute path, the God Nodes, Surprising Connections and Suggested Questions sections only, and an offer to trace the most interesting question.

---

## Interpreter guard for subcommands

Before any subcommand below (`--update`, `--cluster-only`, `query`, `path`, `explain`, `add`), check that `graphify-out/.graphify_python` exists; if it is missing, run the guard block in `references/build-setup.md` first.

## For --update and --cluster-only

Both are non-default subcommands. `--update` re-extracts only new or changed files; `--cluster-only` reruns clustering on the existing graph. See `references/update.md` for both flows.

---

## For /nj-codebase-graph query

When `graphify-out/graph.json` already exists and the user asks a question about the corpus, answer from the graph rather than rebuilding it:

```bash
graphify query "<question>"
```

Before traversal, expand the question against the graph's own vocabulary so a wording mismatch does not collapse the answer to noise. If the `graphify query` CLI is unavailable, fall back to an inline NetworkX traversal of `graphify-out/graph.json`. Answer using only what the graph output contains, and quote `source_location` when citing a specific fact. For that vocab-expansion step, the BFS/DFS traversal modes, the `--budget` cap, the NetworkX fallback, `save-result` feedback, and the `/nj-codebase-graph path` and `/nj-codebase-graph explain` flows, see `references/query.md`.

---

## For /nj-codebase-graph add and --watch

Neither is part of the default build. When the user runs `/nj-codebase-graph add <url>` to fetch a URL into the corpus, or passes `--watch` to auto-rebuild on file changes, see `references/add-watch.md`.

---

## For the commit hook and native CLAUDE.md integration

When the user asks to install the post-commit auto-rebuild hook or wire graphify into a project's CLAUDE.md, see `references/hooks.md`.

---

## Honesty Rules

- Never invent an edge. If unsure, use AMBIGUOUS.
- Never skip the corpus check warning.
- Always show token cost in the report.
- Never hide cohesion scores behind symbols - show the raw number.
- Never run HTML viz on a graph with more than 5,000 nodes without warning the user.
