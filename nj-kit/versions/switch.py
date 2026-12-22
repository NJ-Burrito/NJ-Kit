"""Choose the model version this machine works on: 5.6, 5.5 or older.

  switch.py status            which version is active, and whether everything matches it
  switch.py check             the same, exit 1 on a mismatch
  switch.py use 5.5 [--dry-run]
  switch.py original <skill>  where the skill's text from before the 5.6 rebuild is, and how it differs

`use` changes four things and nothing else: the alias pins in settings.json `env`, missing `modelSettings` entries
(an effort you chose is never overwritten), ~/.claude/rules/active-models.md, and `effort:` in the crew agents
(~/.claude/agents/crew-*.md; set NJ_CREW_AGENTS to another file pattern).
The skills are one shared text for all versions. Restart Claude Code or reload the VS Code window after a switch."""
import argparse, json, os, re, shutil, sys, time, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLAUDE = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
PIN_KEYS = ("ANTHROPIC_DEFAULT_OPUS_MODEL", "ANTHROPIC_DEFAULT_SONNET_MODEL", "ANTHROPIC_DEFAULT_HAIKU_MODEL")
VERSIONS = ("5.6", "5.5", "older")
CREW = os.environ.get("NJ_CREW_AGENTS") or "crew-*.md"


def profile(v):
    return json.loads((HERE / v / "profile.json").read_text(encoding="utf-8"))


def wanted_settings(cur, p):
    s = json.loads(json.dumps(cur))
    env = s.setdefault("env", {})
    for k in PIN_KEYS:
        env.pop(k, None)
    env.update(p["pins"])
    ms = s.setdefault("modelSettings", {})
    for model, want in p["model_settings"].items():
        for k, v in want.items():
            ms.setdefault(model, {}).setdefault(k, v)
    return s


def wanted_agent(name, text, p):
    head = re.match(r"---\r?\n.*?\r?\n---", text, re.S)
    if not head:
        return text
    fm = head[0]
    model = re.search(r"^model:\s*(\S+)", fm, re.M)
    eff, tier = p["agent_effort"], model[1] if model else ""
    level = eff[name] if name in eff else eff["leader"] if tier == "opus" else eff.get(tier)
    nl = "\r\n" if "\r\n" in fm else "\n"
    new = re.sub(r"^effort:.*\r?\n", "", fm, flags=re.M)
    if level:
        new = re.sub(r"^(model:[^\r\n]*)", rf"\1{nl}effort: {level}", new, count=1, flags=re.M)
    return new + text[head.end():]


def read(p):
    return p.read_bytes().decode("utf-8") if p.exists() else ""


def plan(v):
    """[(path, new text)] for every file that differs from version v."""
    p, out = profile(v), []
    sp = CLAUDE / "settings.json"
    cur = json.loads(read(sp) or "{}")
    new = wanted_settings(cur, p)
    if new != cur:
        out.append((sp, json.dumps(new, indent=2, ensure_ascii=False) + "\n"))
    guide, gp = read(HERE / v / "guide.md"), CLAUDE / "rules" / "active-models.md"
    if read(gp) != guide:
        out.append((gp, guide))
    for a in sorted((CLAUDE / "agents").glob(CREW)):
        t = read(a)
        n = wanted_agent(a.stem, t, p)
        if n != t:
            out.append((a, n))
    return out


def active():
    m = re.search(r"^# Active models: (?:version )?(\S+)", read(CLAUDE / "rules" / "active-models.md"), re.M)
    return m[1] if m and m[1] in VERSIONS else None


def use(v, dry):
    changes = plan(v)
    for path, text in changes:
        print(("would write " if dry else "write ") + str(path))
        if dry:
            continue
        if path.exists() and path.name == "settings.json":
            shutil.copy2(path, path.with_name(f"settings.json.bak-models-{time.strftime('%Y-%m-%d-%H%M%S')}"))
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes(text.encode("utf-8"))
        os.replace(tmp, path)
    print(f"{'would switch' if dry else 'active'}: {v}" + ("" if changes else " (nothing to change)"))
    if not dry and changes:
        print("Reload the VS Code window (or start a new session) for it to take effect.")


def status(strict):
    v = active()
    if not v:
        print("no version is active: run `switch.py use 5.6`")
        return 1
    p, off = profile(v), plan(v)
    m = p["models"]
    print(f"active: {v}  (opus = {m['opus']}, sonnet = {m['sonnet']}, haiku = {m['haiku']}, advisor = {m['advisor']})")
    ms = json.loads(read(CLAUDE / "settings.json") or "{}").get("modelSettings", {})
    for model, want in p["model_settings"].items():
        has = ms.get(model, {}).get("effortLevel")
        if has and has != want["effortLevel"]:
            print(f"note: {model} is set to effort {has}; Anthropic's starting point is {want['effortLevel']}. Kept as chosen.")
    for path, _ in off:
        print(f"MISMATCH {path}")
    print("FAIL" if off else "PASS")
    return int(bool(off) and strict)


def original(skill):
    z = HERE / "5.5" / "originals.zip"
    if not z.exists():
        print("there is none: this kit ships no texts from before the 5.6 rebuild (use the earlier release tags)")
        return 1
    with zipfile.ZipFile(z) as f:
        hits = [n for n in f.namelist() if f"/{skill}/" in f"/{n}"]
        if not hits:
            print(f"no original of {skill} (it was not rebuilt for 5.6)")
            return 1
        dst = HERE / "_originals"
        f.extractall(dst, hits)
    print(f"{len(hits)} files under {dst}: compare or copy back by hand; the live skill was not touched")
    return 0


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="cmd", required=True)
    s.add_parser("status"), s.add_parser("check")
    u = s.add_parser("use"); u.add_argument("version", choices=VERSIONS); u.add_argument("--dry-run", action="store_true")
    o = s.add_parser("original"); o.add_argument("skill")
    x = a.parse_args()
    if x.cmd == "use":
        return use(x.version, x.dry_run)
    if x.cmd == "original":
        return original(x.skill)
    return status(x.cmd == "check")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
