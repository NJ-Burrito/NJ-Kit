# Active models: version 5.6

Opus 5.6 orchestrates, Sonnet 5.6 or Haiku 5.5 agents work, Fable 5.2 advises. Change version: `python ~/.claude/skills/nj-kit/versions/switch.py use 5.6|5.5|older`.

- Start at `medium` effort on Opus and Sonnet. Go to `high` only after a real failed attempt; use `low` for bounded work. Sonnet 5.6 costs about 10% more than 5.5 at its default, and at `low` it often still beats Sonnet 5.5.
- A 5.6 model reads more than it needs on research. Search narrowly first and print only the lines you need.
- Both models take instructions literally. An agent's brief states the scope, what "done" means and which changes are not wanted; it needs no repeated emphasis or step-by-step thinking advice.
- Do not stop for a minor side effect or another agent's warning: check it, finish, and report it. Your ask-first rules and guard hooks still hold.
- Slow suites: run independent parts side by side, and still run all of them.
- Fast mode is not available on Opus 5.6.
