---
name: nj-game-anything
description: "Turns a subject, a procedure or a set of rules into a playable browser game people learn by playing, with the open-source Game-Anything toolkit (HKUDS, MIT) in its own folder. Use for: make a learning game, gamify this topic, a training game for staff, a game that teaches a rule or process. Not for a game with no subject to teach. Arabic: حوّل الفكرة إلى لعبة، لعبة تعليمية، لعبة تدريب للموظفين."
metadata:
  category: "Motion, video & sound"
  author: Nader Alzghoul
  created: 2026-12-20
---

# nj-game-anything

Game-Anything (github.com/HKUDS/Game-Anything, MIT) gives an agent templates, a local server and checks that
really play the game. This skill installs it safely and holds the design test; the toolkit's own skills do
the building once it is there.

## 1. Decide if it is a game (before any install)

Write 3 concepts, one paragraph each: the player's role, the main verb, what is at stake, how the subject's
main rule decides who wins. Drop a concept that fails any of these:

1. **Swap test:** replace the subject's rules with made-up ones. If play feels the same, it teaches nothing.
2. The knowledge shows only in text, questions or rewards, not in what the player does.
3. Progress is only a growing number.
4. The player mostly reads, or picks from a list.
5. Each turn has one obviously right move, or the screen says which it is.

Show the survivors to the owner and let them choose.

## 2. Install, in a folder of its own

```bash
mkdir <project>-game && cd <project>-game
npx --yes game-anything@0.1.3 init
npx --no-install ga doctor --require-browser
```

- **Never run it inside an existing repo.** It writes about 40 skills into that folder for each coding
  assistant it knows (`.claude/skills`, `.agents/skills`, `.codebuddy/skills`). In its own folder they load only there.
- It needs Node 20.10+ and about 450 MB in the folder, plus a headless Chromium in Playwright's shared cache.
- The version is pinned: the project is weeks old and changes daily. Read the changelog before moving it.

## 3. Build

```bash
npx --no-install ga start game "<the owner's exact words>" --mode native   # guided = staged approvals
npx --no-install ga serve game --json      # share this link as soon as the first loop works
npx --no-install ga next game              # what to do next
npx --no-install ga verify game            # plays it: launch, render, input, rules, sound
npx --no-install ga export game            # one file that plays offline
```

Follow the `ga-start` skill it installed. Source every rule of the subject before it becomes a rule of the game.

## House rules

- **Claude only.** Never pass a provider flag or a key (image, video, 3D or "first look" providers). Use the
  offline art studio and the bundled assets.
- **Fonts and language:** the project's own typeface; Arabic right to left, tested in Arabic.
- **No real names, records or client data** in a game: invent the cases.
- Nothing is published to GameHub, and no pull request is opened there, unless the owner asks.

Tried on 2026-12-20: install clean, a template game created, `ga verify --only launch,render,input` PASS on Windows 11.
