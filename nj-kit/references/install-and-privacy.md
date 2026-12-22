# Installing, privacy, new machines and repos

## Private by default, and why that is the default

**Eight people share one Claude account.** That matters less than it sounds for
skills, and more than it sounds for everything else, so the two need separating:

- **Skills are files on a disk, not account state.** Anything under
  `~/.claude/skills/` is yours because it is on your machine. A teammate signed
  into the same account on their laptop cannot read it, edit it, or know it
  exists. That is why `--scope user` is the default.
- **Account state is genuinely shared.** claude.ai skill sync, uploaded
  sessions, artifacts — all eight see those. This cannot be fixed from inside a
  client; the only defence is not to publish, which is what the privacy block
  below turns off.

`--scope project` puts the skills in the repo instead. That is right for a team
convention and wrong for a private toolkit, so it adds `.claude/skills/` to
`.gitignore` unless you pass `--commit` to say you meant to share it. Your own
rule — nothing of yours reaches the team except through a commit you made on
purpose — is exactly what that flag is.

## What `install.py` does

1. **Checks tooling** — `pdftotext`, `pandoc`, `node`, `python`, and optionally
   `duckdb`. It looks past `PATH` into the usual Windows install locations,
   because a shell opened before an installer ran reports things as missing that
   are installed; "restart your shell" and "go install it" are different
   answers and it gives the right one.
2. **Installs the skills.** Ours are copied from `bundled/` — no registry has
   them. The third-party ones are re-fetched from source by `npx skills add`, so
   a new machine gets current versions rather than a stale snapshot. The
   **project** skills are neither: they are linked to the repo that owns them,
   and skipped with a message when that repo is not on this machine.
3. **Re-applies the trimmed descriptions** from `description-overrides.json`
   via `scripts/apply-descriptions.py`. A fetched third-party skill arrives with
   upstream's long description, and descriptions are the only cost paid in
   *every* session (the 2026-09-18 audit: 5,463 words down to ~1,675), so
   without this step a fresh install silently gives the saving back. The step is
   non-fatal: a description 40 words too long is a token cost, not a broken
   install. `python scripts/apply-descriptions.py --check` reports drift after
   any later skill update.
4. **Applies the privacy settings** to user scope (see below).
5. **Adds the MCP servers** — playwright with real Chrome and a persistent
   profile, context7. (Figma removed 2026-10-10; MCP env values are never exported.)
   **Installs the hooks** (2026-10-10) into user settings.json, backup first; paths are rewritten to this machine's home, and a hook whose script is not on this machine is skipped and named.

Nothing is written without a backup beside it, and `--check` does none of it.

## The privacy block

Written to `~/.claude/settings.json`, which is per-machine. **Teammates are
unaffected — they keep controlling each other's sessions exactly as before.**

| setting | what it stops |
| --- | --- |
| `disableRemoteControl` | anyone driving this machine's sessions from claude.ai |
| `remoteControlAtStartup` | the bridge opening itself each session |
| `crossSessionInbound: refuse` | inbound `SendMessage` from any other session |
| `isolatePeerMachines` | peer sessions on other machines reaching this one |
| `autoUploadSessions` | this machine's transcripts appearing on claude.ai |
| `syncClaudeAiSkills` / `syncClaudeAiPlugins` | account-level skills mixing with local ones |

**Be clear about the limit.** These stop *your machine* participating. They do
not make a shared login private: anyone with the credentials can sign in
somewhere else and use the account. If the work genuinely needs to be
inaccessible to the other seven, it needs a separate login, not a setting.

## Account or machine switch

Changing the Claude account email does not touch `~/.claude` on the same
machine. This section is for a new machine, a profile reset or a fresh
`~/.claude`. Added 2026-10-04.

**Carried by the zip** (`bundled/`, `manifest.json`):

| What | Where in the zip | Restored by |
| --- | --- | --- |
| Our skills | `bundled/<skill>/` | `install.py` |
| Plugin nj-kit (nj-method, nj-delegate, nj-agent-ops, nj-supervise, nj-writer, ...) | `bundled/nj-plugin/` (source `<NJ_PLUGIN_ROOT>` was missing on 2026-10-04, so the installed cache copy 1.3.4 is bundled) | `install.py` copies it to `<NJ_PLUGIN_ROOT>`, then the two `claude plugin` commands below |
| Standing instructions | `bundled/CLAUDE.md` | `install.py` (never overwrites a differing file) |
| Auto-memory, every project | `bundled/memory/<project-dir>/` | `install.py` (never over a newer file) |
| Hooks and statusLine | `manifest.json` `hooks` (live from settings.json) | `install.py` |
| MCP config, third-party roster, house fonts | `manifest.json`, `fonts/` | `install.py` |

Memory files over 1 MB, binary files, and any file holding a credential-shaped
value are skipped by `export.py` and named in its output. The 2026-10-04 scan
found none.

**Not carried, redo by hand:** the Claude login; claude.ai connectors (
Claude Docs), claude.ai artifacts and cloud sessions; the `TAISCE_TOKEN`
environment variable (taisce MCP); the OpenRouter key (voice pipeline); the GROQ
key. Keys and tokens are never in the kit by design. Project credentials
live in each project's own CLAUDE.md or env file.

**Restore commands** (PowerShell, after extracting the zip to `<NJ_KIT_ROOT>`):

```powershell
$env:PYTHONUTF8 = '1'
python <NJ_KIT_ROOT>/scripts/install.py --check   # report only
python <NJ_KIT_ROOT>/scripts/install.py            # skills, CLAUDE.md, memory, plugin, MCP
claude plugin marketplace add <NJ_PLUGIN_ROOT>
claude plugin install nj-kit@nj-kit
# then set TAISCE_TOKEN, the OpenRouter key and the GROQ key as user environment variables, and sign in to the claude.ai connectors
```

## Setting up a genuinely new repo

```bash
cd <new repo>
python <path-to>/nj-kit/scripts/install.py --scope project
```

Then, for a TypeScript project, the typecheck Stop hook: the manifest names it,
and `nj-pdf-typography` needs its font vault refilled with
`node scripts/fetch-fonts.mjs Cairo` since `bundled/` deliberately omits fonts.

### Skills that belong to the repo — linked, never copied

Some skills are not portable and should not be: project skills describe one portal, one pipeline and one document standard, they
are tracked by their own repository, and that repo — not this kit — is their authority.
They are listed in `manifest.json` → `project_skills` (empty in the public kit) and **`install.py` links
them**, from `<working directory>/.claude/skills/<name>` to the repo's own copy:

```bash
# what install.py does, and what to do by hand if you are wiring one up
powershell -NoProfile -Command "New-Item -ItemType Junction \
  -Path '<project-root>/.claude/skills/project-e2e' \
  -Target '<project-root>/project-tests/.claude/skills/project-e2e'"
# elsewhere: ln -s <repo>/.claude/skills/<name> <cwd>/.claude/skills/<name>
```

Three things this exists to prevent:

- **A copy drifts, silently.** Two originals means the agent reads one and the
  reviewer reads the other, and nothing announces the divergence.
- **Claude Code loads `.claude/skills` from the working directory, not from a
  subdirectory of it.** Opened at the PROJ root, the three skills inside
  `project-tests` never loaded at all. The junctions created 2026-09-06 are what
  make them load from either directory.
- **`mklink` is the wrong tool under Git Bash** — MSYS rewrites the arguments of
  `cmd //c mklink /J` before cmd sees them, and it fails on valid paths.
  PowerShell's `New-Item -ItemType Junction` works and needs no elevation.

`--scope project` will **not** add `.claude/skills/` to the `.gitignore` of a
repo that already tracks it (`git ls-files` decides). Ignoring a tracked
directory untracks nothing — git keeps the files and quietly stops offering the
next edit, so a skill change goes uncommitted and nobody is told.
