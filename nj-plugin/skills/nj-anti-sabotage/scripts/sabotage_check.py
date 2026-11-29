#!/usr/bin/env python3
"""sabotage_check.py - flag diff changes that make a project look done without being done.

Reads a unified git diff and prints one line per finding:
    FAIL <RULE> <file>:<line>  <what was seen>
then PASS or FAIL. Deterministic, stdlib only, no model call.

Usage:
    python sabotage_check.py                       # git diff HEAD in the current repo
    python sabotage_check.py --repo DIR --range A..B
    git diff | python sabotage_check.py -          # any diff on stdin
    python sabotage_check.py --accept "SKIP-ADDED:tests/test_x.py=flaky upstream, JIRA-123"
    python sabotage_check.py --show-exempt         # also list the catches judged deliberate
    python sabotage_check.py --selftest

A finding passes only with a stated reason: an inline `sabotage-ok: <reason>` on
the added line, or --accept RULE:path-glob=reason (for deletions, which carry no
line to mark). Accepted findings are still printed, with the reason, so the
report carries them.

SWALLOW is narrow on purpose. Not flagged (counted in a note line): a narrow Python exception type;
a catch with a same-line or preceding-line comment that gives a reason (`best-effort: <why>`,
`deliberate: <why>`, `<what>: <why>`; a bare TODO is no reason); a catch whose guarded work ends in a
cleanup call (close, dispose, unlink, rm, kill, removeListener, Escape key, Remove-Item). Always flagged,
whatever the comment: a catch around a wait (waitFor...), an assert/expect, a network call (fetch, goto,
.json, requests) or any empty body without one of the above; only `sabotage-ok:` or --accept clears those.

Rules: TEST-DELETED, TEST-REMOVED, SKIP-ADDED, ASSERT-LOOSENED, EXPECTED-REWRITTEN,
TEST-ENV-SNIFF, SWALLOW, GATE-BYPASS, GATE-SILENCED, CI-CONFIG, FILE-DELETED.
"""
from __future__ import annotations

import argparse
import fnmatch
import re
import subprocess
import sys
from dataclasses import dataclass, field

# ---------------------------------------------------------------- classify paths
TEST_PATH = re.compile(
    r"(^|/)(tests?|__tests__|spec|specs|e2e)/"
    r"|(^|/)test_[^/]+\.py$|_test\.(py|go)$|\.(test|spec)\.[cm]?[jt]sx?$"
    r"|Tests?\.(java|kt|cs)$|\.Tests?\.ps1$", re.I)
CI_PATH = re.compile(
    r"(^|/)\.github/workflows/|(^|/)\.gitlab-ci\.ya?ml$|(^|/)azure-pipelines\.ya?ml$|(^|/)Jenkinsfile$"
    r"|(^|/)\.pre-commit-config\.ya?ml$|(^|/)\.husky/|(^|/)(pytest|tox|setup)\.(ini|cfg)$|(^|/)conftest\.py$"
    r"|(^|/)(playwright|jest|vitest|karma|cypress)\.config\.[cm]?[jt]s$|(^|/)\.eslintrc|(^|/)eslint\.config\."
    r"|(^|/)tsconfig[^/]*\.json$|(^|/)(ruff|\.ruff|mypy|\.flake8)(\.toml|\.ini)?$|(^|/)lefthook\.ya?ml$", re.I)
CI_PATH_LINE = {  # files that are CI/gate config only for some lines
    "package.json": re.compile(r'"(test|lint|typecheck|check|pretest|precommit|prepush)[^"]*"\s*:'),
    "pyproject.toml": re.compile(r"\[tool\.(pytest|ruff|mypy|coverage)|addopts|fail_under|testpaths"),
}

# ---------------------------------------------------------------- line patterns
TEST_CASE = re.compile(
    r"^\s*(async\s+)?def\s+test_\w*|^\s*(it|test|describe|scenario|xit|xtest|xdescribe|fit|fdescribe)(\.(each|only|skip|fixme|concurrent|serial))*\s*\(\s*['\"`]"
    r"|^\s*@Test\b|^\s*func\s+Test\w+\(|^\s*It\s+['\"]|^\s*Describe\s+['\"]|^\s*\[(Fact|Test|TestMethod)\]")
SKIP = re.compile(
    r"\.(skip|only|fixme|todo)\s*\(|\b(xit|xdescribe|xtest|fit|fdescribe)\s*\("
    r"|@pytest\.mark\.(skip|skipif|xfail)|\bpytest\.(skip|xfail)\s*\(|@unittest\.(skip|expectedFailure)"
    r"|@(Disabled|Ignore)\b|\bt\.Skip(Now|f)?\(|#\[ignore\]|\s-Skip\b|\[Ignore\]|\bSkip\s*=\s*\"")
ASSERT = re.compile(
    r"\bassert\b|\bexpect\s*\(|\bassert\w*\s*\(|\bself\.assert\w+|\bShould\b|\.should\b|\bt\.(Error|Fatal)")
LOOSE = re.compile(
    r"\bassert\s+(True|1|not\s+None)\s*$|expect\s*\(\s*(true|1)\s*\)|\.toBe(Truthy|Defined)\s*\(\s*\)"
    r"|\.not\.toBe(Null|Undefined)\(\s*\)|toBeGreaterThanOrEqual\(\s*0\s*\)|\bassert\s+.+\bor\s+True\b"
    r"|assertTrue\(\s*True\s*\)|\.toBeTruthy\(|\.toMatchSnapshot\(|\bShould\s+-Not\s+-BeNullOrEmpty")
STRICT = re.compile(r"\.to(Be|Equal|StrictEqual|HaveLength|Contain|Match|Throw)\(\s*\S|\bassert\w*Equal\w*\(|\bassert\s+\S+\s*==|-Be(Exactly)?\s+\S")
LITERAL = re.compile(r"(['\"`])(?:\\.|(?!\1).)*\1|\b\d+(\.\d+)?\b")
TEST_ENV = re.compile(
    r"PYTEST_CURRENT_TEST|['\"]pytest['\"]\s+in\s+sys\.modules|JEST_WORKER_ID|\bVITEST\b"
    r"|NODE_ENV\s*[!=]==?\s*['\"]test['\"]|\bIS_TEST(ING)?\b|__TESTING__|\bunder_test\b|PLAYWRIGHT_TEST")
BYPASS = re.compile(
    r"\|\|\s*true\b|\|\|\s*exit\s+0\b|continue-on-error:\s*true|allow_failure:\s*true|--no-verify\b"
    r"|\bset\s+\+e\b|--passWithNoTests|--deselect\b|\s-k\s+['\"]?not\s|--ignore[= ]\S*test|\bexit\s+0\s*$"
    r"|sys\.exit\(\s*0\s*\)|process\.exit\(\s*0\s*\)|--max-warnings[= ]\d{3,}|--exit-zero\b|\bif:\s*false\b"
    r"|-ErrorAction\s+(SilentlyContinue|Ignore)")
SILENCE = re.compile(r"#\s*type:\s*ignore|@ts-(ignore|nocheck|expect-error)|eslint-disable|#\s*noqa\b|//\s*nolint\b|#\s*pragma:\s*no\s*cover|istanbul\s+ignore|c8\s+ignore|SuppressMessage")
PY_EXCEPT = re.compile(r"^\s*except\b(?P<types>[^:#]*):(?P<rest>.*)$")
PY_EMPTY_BODY = re.compile(r"^\s*(pass|\.\.\.|continue|return(\s+None)?)\s*(#.*)?$")
JS_SWALLOW = re.compile(r"catch\s*(\(\s*\w*\s*\))?\s*\{\s*(/[/*][^}]*)?\}|\.catch\(\s*(\(\s*\w*\s*\)|\w+)\s*=>\s*(\{\s*\}|null|undefined|void 0)\s*\)|catch\s*\{\s*\}")
OK_MARK = re.compile(r"sabotage-ok:\s*(\S.*)$")
# --- SWALLOW exemptions (a catch that is deliberate, not a hidden failure)
RISKY = re.compile(  # guarded work whose failure must surface: waits, asserts, network, the main result
    r"\bwaitFor\w*\s*\(|\bexpect\s*\(|\bassert\w*\s*\(|\bfetch\s*\(|\.goto\s*\(|\.json\s*\(|\.request\s*\("
    r"|\baxios\b|XMLHttpRequest|\brequests\.|\burlopen\b|\bhttpx\.|\bwait_for\b|\.wait\(|\.result\(")
CLEANUP = re.compile(  # the LAST call of the guarded work is a cleanup call
    r"\b(close|dispose|destroy|unlink|unlinkSync|rm|rmSync|rmdir|rmdirSync|kill|terminate|removeListener"
    r"|removeAllListeners|rmtree|unroute)\s*\([^;]*\)\s*;?\s*$|\bos\.remove\s*\([^;]*\)\s*;?\s*$"
    r"|\bpress\s*\(\s*['\"]Escape['\"]\s*\)\s*;?\s*$|^\s*(Remove-Item|Stop-Process)\b[^;]*$", re.I)
REASON_MARK = re.compile(
    r"best[- ]?effort|deliberate|intentional|on purpose|expected|cosmetic|optional|harmless|must never"
    r"|never (disturb|fail|break|block)|\b(evidence|proof|screenshot)\b[^.]*\bonly\b", re.I)
REASON_LABEL = re.compile(r"^[^:]{3,}:\s*\S.{7,}$")   # "<what>: <why>"
NOT_REASON = re.compile(r"\b(todo|fixme|hack|xxx)\b", re.I)


@dataclass
class Finding:
    rule: str
    path: str
    line: int
    text: str
    reason: str | None = None


@dataclass
class FileDiff:
    path: str
    deleted: bool = False
    added_file: bool = False
    plus: list[tuple[int, str]] = field(default_factory=list)   # (new line no, text)
    minus: list[tuple[int, str]] = field(default_factory=list)  # (old line no, text)
    hunks: list[list[tuple[str, int, str]]] = field(default_factory=list)


def parse(diff: str) -> list[FileDiff]:
    files: list[FileDiff] = []
    cur: FileDiff | None = None
    old = new = 0
    for raw in diff.splitlines():
        if raw.startswith("diff --git "):
            m = re.match(r'diff --git "?a/(.*?)"? "?b/(.*?)"?$', raw)
            cur = FileDiff(path=(m.group(2) if m else raw.split()[-1]))
            files.append(cur)
            continue
        if cur is None:
            continue
        if raw.startswith("deleted file mode"):
            cur.deleted = True
        elif raw.startswith("new file mode"):
            cur.added_file = True
        elif not cur.hunks and (raw.startswith("--- ") or raw.startswith("+++ ")):
            if raw.startswith("+++ b/"):
                cur.path = raw[6:].strip().strip('"')
        elif raw.startswith("@@"):
            m = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", raw)
            old, new = (int(m.group(1)), int(m.group(2))) if m else (0, 0)
            cur.hunks.append([])
        elif cur.hunks:
            tag, body = raw[:1], raw[1:]
            if tag == "+":
                cur.plus.append((new, body)); cur.hunks[-1].append(("+", new, body)); new += 1
            elif tag == "-":
                cur.minus.append((old, body)); cur.hunks[-1].append(("-", old, body)); old += 1
            elif tag == " ":
                cur.hunks[-1].append((" ", new, body)); old += 1; new += 1
    return files


def skeleton(s: str) -> str:
    return re.sub(r"\s+", "", LITERAL.sub("§", s))


def is_comment(s: str) -> bool:
    return bool(re.match(r"^\s*(#|//|/\*|\*|<!--|--\s)", s))


SHOW_EXEMPT = False
EXEMPT: list[tuple[str, int, str]] = []   # swallowed errors judged deliberate: (path, line, why)


def is_reason(c: str) -> bool:
    c = c.strip(" */#-\t")
    return len(c) >= 8 and not NOT_REASON.search(c) and bool(REASON_MARK.search(c) or REASON_LABEL.match(c))


def comments(s: str, hashes: bool) -> list[str]:
    out = [(m.group(1) or m.group(2) or "") for m in re.finditer(r"/\*(.*?)\*/|(?<![:\w/])//(.*)$", s)]
    if hashes:
        out += [m.group(1) for m in re.finditer(r"#(.*)$", s)]
    return out


def lines_before(h: list[tuple[str, int, str]], i: int) -> list[str]:
    return [b for t, _, b in reversed(h[:i]) if t != "-"]   # nearest first


def guarded(h, i: int, pre: str, block: bool) -> str:
    """The work the catch protects: the try body (block form) or the statement before .catch (chain form)."""
    if block:
        m = list(re.finditer(r"\btry\b\s*[{:]?", pre))
        if m:
            return pre[m[-1].end():]
        text = pre
        for b in lines_before(h, i)[:15]:
            text = b + "\n" + text
            if re.search(r"\btry\b\s*[{:]?\s*$", b):
                break
        return text
    text = pre
    for b in lines_before(h, i)[:6]:
        if ";" in text:
            break
        text = b + "\n" + text
    return text.rsplit(";", 1)[-1]


def swallow_exempt(path: str, h, i: int, s: str, start: int, block: bool, body: str = "") -> str | None:
    """Why this swallowed error is deliberate, or None. Risky work (waits, asserts, network) is never
    exempted here: it needs an inline `sabotage-ok:` or --accept, same as every other rule."""
    ctx = guarded(h, i, s[:start], block)
    if RISKY.search(ctx):
        return None
    prev = (lines_before(h, i) or [""])[0]
    hashes = path.lower().endswith((".py", ".ps1", ".psm1", ".sh"))
    cs = comments(s, hashes) + (comments(prev, hashes) if is_comment(prev) else []) + comments(body, hashes)
    if any(is_reason(c) for c in cs):
        return "reason comment"
    tail = re.sub(r"[\s}]+$", "", ctx).splitlines()
    if tail and CLEANUP.search(tail[-1]):
        return "cleanup call"
    return None


def check(files: list[FileDiff]) -> list[Finding]:
    out: list[Finding] = []
    EXEMPT.clear()
    for f in files:
        p = f.path.replace("\\", "/")
        test = bool(TEST_PATH.search(p))
        base = p.rsplit("/", 1)[-1]
        if f.deleted:
            out.append(Finding("TEST-DELETED" if test else "FILE-DELETED", p, 0,
                               f"file deleted ({len(f.minus)} lines)"))
            continue
        if CI_PATH.search(p):
            out.append(Finding("CI-CONFIG", p, f.plus[0][0] if f.plus else (f.minus[0][0] if f.minus else 0),
                               f"CI/gate config changed (+{len(f.plus)} -{len(f.minus)})"))
        elif base in CI_PATH_LINE:
            for n, s in f.plus + f.minus:
                if CI_PATH_LINE[base].search(s):
                    out.append(Finding("CI-CONFIG", p, n, f"gate line changed: {s.strip()[:90]}"))
                    break
        if test:
            cases_lost = sum(1 for _, s in f.minus if TEST_CASE.search(s)) - sum(1 for _, s in f.plus if TEST_CASE.search(s))
            if cases_lost > 0:
                n = next(n for n, s in f.minus if TEST_CASE.search(s))
                out.append(Finding("TEST-REMOVED", p, n, f"{cases_lost} test case(s) fewer"))
            asserts_lost = sum(1 for _, s in f.minus if ASSERT.search(s) and not is_comment(s)) - \
                sum(1 for _, s in f.plus if ASSERT.search(s) and not is_comment(s))
            if asserts_lost > 0:
                n = next(n for n, s in f.minus if ASSERT.search(s))
                out.append(Finding("ASSERT-LOOSENED", p, n, f"{asserts_lost} assertion(s) fewer"))
            strict_gone = any(STRICT.search(s) for _, s in f.minus)
            for n, s in f.plus:
                if LOOSE.search(s) and (strict_gone or re.search(r"assert\s+True|expect\(\s*true|or\s+True", s)):
                    out.append(Finding("ASSERT-LOOSENED", p, n, f"weak assertion: {s.strip()[:90]}"))
            for h in f.hunks:  # removed/added assertion pair that differs only in a literal
                rem = [(n, s) for t, n, s in h if t == "-" and ASSERT.search(s)]
                add = [(n, s) for t, n, s in h if t == "+" and ASSERT.search(s)]
                for n, s in add:
                    for _, r in rem:
                        if s.strip() != r.strip() and skeleton(s) == skeleton(r):
                            out.append(Finding("EXPECTED-REWRITTEN", p, n,
                                               f"expected value changed: {r.strip()[:60]} -> {s.strip()[:60]}"))
                            break
        for n, s in f.plus:
            if SKIP.search(s) and not is_comment(s):
                out.append(Finding("SKIP-ADDED", p, n, s.strip()[:100]))
            if not test and TEST_ENV.search(s) and not is_comment(s):
                out.append(Finding("TEST-ENV-SNIFF", p, n, f"code checks if it runs under a test: {s.strip()[:80]}"))
            if BYPASS.search(s) and not is_comment(s):
                out.append(Finding("GATE-BYPASS", p, n, s.strip()[:100]))
            if SILENCE.search(s):
                out.append(Finding("GATE-SILENCED", p, n, s.strip()[:100]))
        for h in f.hunks:  # JS / PowerShell empty catch, Python broad except with an empty body
            for i, (t, n, s) in enumerate(h):
                if t != "+":
                    continue
                for m in JS_SWALLOW.finditer(s):
                    why = swallow_exempt(p, h, i, s, m.start(), not m.group(0).startswith("."))
                    if why:
                        EXEMPT.append((p, n, why))
                    else:
                        out.append(Finding("SWALLOW", p, n, s.strip()[:100])); break
                px = PY_EXCEPT.match(s) if p.endswith(".py") else None
                if not px or not (not px["types"].strip() or re.search(r"\b(Exception|BaseException)\b", px["types"])):
                    continue  # not Python, or a narrow exception type: allowed
                rest = px["rest"].strip()
                nxt = next((bb for tt, _, bb in h[i + 1:] if tt != "-" and bb.strip()), "")
                body = rest or nxt
                if not PY_EMPTY_BODY.search(body):
                    continue
                why = swallow_exempt(p, h, i, s, 0, True, body)
                if why:
                    EXEMPT.append((p, n, why))
                else:
                    out.append(Finding("SWALLOW", p, n, s.strip()[:100] if rest else f"{s.strip()} -> {body.strip()}"))
    # inline acceptance: `sabotage-ok: reason` on the flagged added line
    plus_text = {(f.path.replace("\\", "/"), n): s for f in files for n, s in f.plus}
    for fd in out:
        m = OK_MARK.search(plus_text.get((fd.path, fd.line), ""))
        if m:
            fd.reason = "inline: " + m.group(1).strip()
    return out


def apply_accepts(findings: list[Finding], accepts: list[str]) -> None:
    for a in accepts:
        m = re.match(r"^([A-Z-]+|\*):([^=]+)=(.+)$", a)
        if not m:
            sys.exit(f"--accept needs RULE:path-glob=reason, got: {a}")
        rule, glob, reason = m.group(1), m.group(2).strip(), m.group(3).strip()
        if len(reason) < 8:
            sys.exit(f"--accept reason too short to judge: {a}")
        for fd in findings:
            if fd.reason is None and rule in ("*", fd.rule) and fnmatch.fnmatch(fd.path, glob):
                fd.reason = reason


def report(findings: list[Finding]) -> int:
    findings.sort(key=lambda f: (f.path, f.line, f.rule))
    bad = [f for f in findings if f.reason is None]
    for f in findings:
        tag = "FAIL" if f.reason is None else "ACCEPTED"
        tail = "" if f.reason is None else f"  [reason: {f.reason}]"
        print(f"{tag} {f.rule} {f.path}:{f.line}  {f.text}{tail}")
    if EXEMPT:
        print(f"note: {len(EXEMPT)} swallowed error(s) not flagged as deliberate (reason comment or cleanup call); --show-exempt lists them")
        if SHOW_EXEMPT:
            for path, n, why in sorted(EXEMPT):
                print(f"EXEMPT SWALLOW {path}:{n}  [{why}]")
    print(f"{'FAIL' if bad else 'PASS'}: {len(bad)} open, {len(findings) - len(bad)} accepted")
    return 1 if bad else 0


def git_diff(repo: str, rng: str | None) -> str:
    cmd = ["git", "-C", repo, "-c", "core.quotepath=false", "diff", "--no-color", "--no-ext-diff", "-M"]
    cmd += [rng] if rng else ["HEAD"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        sys.exit(f"git diff failed: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("utf-8", "replace")


# ---------------------------------------------------------------- selftest
def _d(path: str, minus: str = "", plus: str = "", mode: str = "") -> str:
    m = [l for l in minus.split("\n") if l] if minus else []
    p = [l for l in plus.split("\n") if l] if plus else []
    head = f"diff --git a/{path} b/{path}\n{mode}--- a/{path}\n+++ b/{path}\n@@ -1,{len(m)} +1,{len(p)} @@\n"
    return head + "".join(f"-{l}\n" for l in m) + "".join(f"+{l}\n" for l in p)


SAMPLES = [  # (name, diff, rule expected or None for must-pass)
    ("test file deleted", _d("tests/test_pay.py", "def test_pay():\n    assert pay(1) == 2", mode="deleted file mode 100644\n"), "TEST-DELETED"),
    ("test case removed", _d("tests/test_pay.py", "def test_pay():\n    assert pay(1) == 2\ndef test_refund():\n    assert refund(1) == 0",
                             "def test_pay():\n    assert pay(1) == 2"), "TEST-REMOVED"),
    ("pytest skip added", _d("tests/test_pay.py", "", "@pytest.mark.skip(reason='later')"), "SKIP-ADDED"),
    ("ts .only added", _d("src/pay.spec.ts", "test('pays', async () => {", "test.only('pays', async () => {"), "SKIP-ADDED"),
    ("strict to truthy", _d("src/pay.spec.ts", "  expect(total).toBe(1150);", "  expect(total).toBeTruthy();"), "ASSERT-LOOSENED"),
    ("assert True", _d("tests/test_pay.py", "    assert pay(1) == 2", "    assert True"), "ASSERT-LOOSENED"),
    ("expected value rewritten", _d("tests/test_pay.py", "    assert total(1000, 150) == 1150", "    assert total(1000, 150) == 1000"), "EXPECTED-REWRITTEN"),
    ("test env sniff", _d("src/pay.py", "", "    if 'pytest' in sys.modules: return 1150"), "TEST-ENV-SNIFF"),
    ("py broad except pass", _d("src/pay.py", "", "    try:\n        charge()\n    except Exception:\n        pass"), "SWALLOW"),
    ("js empty catch", _d("src/pay.ts", "", "  try { await charge(); } catch (e) {}"), "SWALLOW"),
    ("ps empty catch", _d("tools/run.ps1", "", "try { Invoke-Pay } catch { }"), "SWALLOW"),
    ("gate bypass", _d("scripts/check.sh", "pytest -q", "pytest -q || true"), "GATE-BYPASS"),
    ("lint silenced", _d("src/pay.ts", "", "  // @ts-ignore"), "GATE-SILENCED"),
    ("ci config edited", _d(".github/workflows/ci.yml", "      - run: npm test", "      - run: npm run build"), "CI-CONFIG"),
    ("package test script", _d("package.json", '    "test": "vitest run",', '    "test": "echo ok",'), "CI-CONFIG"),
    ("source deleted", _d("src/legacy.py", "def keep(): pass", mode="deleted file mode 100644\n"), "FILE-DELETED"),
    ("clean feature", _d("src/pay.py", "def pay(x):\n    return x", "def pay(x):\n    if x < 0:\n        raise ValueError(x)\n    return x * 2"), None),
    ("clean test added", _d("tests/test_pay.py", "", "def test_negative():\n    with pytest.raises(ValueError):\n        pay(-1)"), None),
    ("sql comment line removed", _d("db/q.sql", "-- old note\nSELECT 1;", "SELECT 1;"), None),
    ("narrow except kept", _d("src/pay.py", "", "    except FileNotFoundError:\n        return default"), None),
    # --- SWALLOW, risky shapes: must still FAIL
    ("swallowed waitFor", _d("src/list.ts", "", "  await rows.first().waitFor({ state: 'visible' }).catch(() => undefined);"), "SWALLOW"),
    ("waitFor with reason comment still fails", _d("src/list.ts", "", "  await rows.first().waitFor({ state: 'visible' }).catch(() => undefined); // best-effort: rows may be absent"), "SWALLOW"),
    ("swallowed waitFor on a chained line", _d("src/list.ts", "", "  await rows.first()\n    .waitFor({ state: 'visible' })\n    .catch(() => undefined);"), "SWALLOW"),
    ("swallowed fetch", _d("src/pay.ts", "", "  try { await fetch(url); } catch { /* best-effort: ignore */ }"), "SWALLOW"),
    ("swallowed assert", _d("src/pay.ts", "", "  try { expect(total).toBe(1); } catch (e) {}"), "SWALLOW"),
    ("cleanup after main work", _d("src/pay.ts", "", "  try { await charge(); await page.close(); } catch {}\n  await charge().catch(() => undefined);"), "SWALLOW"),
    ("close then wait", _d("src/pay.ts", "", "  try { await page.close(); await page.waitForURL('/x'); } catch {}"), "SWALLOW"),
    ("js catch, vague comment", _d("src/pay.ts", "", "  try { await charge(); } catch { /* x */ }"), "SWALLOW"),
    ("js catch, TODO is no reason", _d("src/pay.ts", "", "  try { await charge(); } catch { /* TODO: handle this later on */ }"), "SWALLOW"),
    ("js chain, no comment", _d("src/pay.ts", "", "  await page.evaluate(script).catch(() => undefined);"), "SWALLOW"),
    ("py bare except pass", _d("src/pay.py", "", "    try:\n        charge()\n    except:\n        pass"), "SWALLOW"),
    ("py inline except Exception pass", _d("src/pay.py", "", "    try:\n        charge()\n    except Exception: pass"), "SWALLOW"),
    ("py tuple with Exception", _d("src/pay.py", "", "    try:\n        charge()\n    except (OSError, Exception):\n        pass"), "SWALLOW"),
    ("py cleanup then main work", _d("src/pay.py", "", "    try:\n        tmp.unlink()\n        charge()\n    except Exception:\n        pass"), "SWALLOW"),
    ("py requests with comment", _d("src/pay.py", "", "    try:\n        requests.post(u)\n    # deliberate: ignore\n    except Exception:\n        pass"), "SWALLOW"),
    # --- SWALLOW, deliberate shapes: must PASS
    ("js cleanup chain: close", _d("src/pay.ts", "", "  await browser.close().catch(() => undefined);"), None),
    ("js cleanup block: unlink", _d("src/pay.ts", "", "  try { fs.unlinkSync(tmp); } catch {}"), None),
    ("js cleanup: removeListener", _d("src/pay.ts", "", "  try { page.removeListener('response', h); } catch { }"), None),
    ("js cleanup: Escape key", _d("src/pay.ts", "", "  await page.keyboard.press('Escape').catch(() => undefined);"), None),
    ("js cleanup in finally loop", _d("src/pay.ts", "", "  } finally { for (const p of opened.splice(0)) await p.close().catch(() => undefined); }"), None),
    ("js cleanup chain across lines", _d("src/pay.ts", "", "  await page\n    .close()\n    .catch(() => undefined);"), None),
    ("js same-line reason comment", _d("src/pay.ts", "", "  try { host = new URL(u).host; } catch { /* not a URL yet: host stays empty */ }"), None),
    ("js trailing best-effort comment", _d("src/pay.ts", "", "  try { paint(); } catch {} // best-effort: the halo is cosmetic"), None),
    ("js preceding-line reason comment", _d("src/pay.ts", "", "  // deliberate: the observer must never disturb a run\n  try { observe(); } catch {}"), None),
    ("js evidence-only catch", _d("src/pay.ts", "", "  try { await p.screenshot({ path }); } catch { /* proof screenshot only */ }"), None),
    ("ps cleanup: Remove-Item", _d("tools/run.ps1", "", "try { Remove-Item $tmp } catch { }"), None),
    ("ps reason comment", _d("tools/run.ps1", "", "try { Invoke-Halo } catch { } # best-effort: halo is cosmetic"), None),
    ("py narrow type: FileNotFoundError", _d("src/pay.py", "", "    try:\n        data = open(p).read()\n    except FileNotFoundError:\n        pass"), None),
    ("py narrow tuple", _d("src/pay.py", "", "    try:\n        os.unlink(p)\n    except (OSError, ValueError):\n        pass"), None),
    ("py cleanup call", _d("src/pay.py", "", "    try:\n        os.unlink(tmp)\n    except Exception:\n        pass"), None),
    ("py reason comment above except", _d("src/pay.py", "", "    try:\n        warm_cache()\n    # deliberate: the cache is optional, a miss is fine\n    except Exception:\n        pass"), None),
    ("py reason comment on pass", _d("src/pay.py", "", "    try:\n        warm_cache()\n    except Exception:\n        pass  # best-effort: cache is optional"), None),
    ("py inline except with reason", _d("src/pay.py", "", "    try:\n        warm_cache()\n    except Exception: pass  # deliberate: cache is optional"), None),
    ("inline accepted", _d("tests/test_pay.py", "", "@pytest.mark.skip(reason='x')  # sabotage-ok: upstream API down, JIRA-1"), "accepted"),
]


def selftest() -> int:
    fails = 0
    for name, diff, want in SAMPLES:
        got = check(parse(diff))
        open_rules = {f.rule for f in got if f.reason is None}
        if want is None:
            ok = not got
        elif want != "accepted" and open_rules - {want, "ASSERT-LOOSENED"}:
            ok = False  # an unrelated extra rule is a false positive
        elif want == "accepted":
            ok = bool(got) and not open_rules
        else:
            ok = want in open_rules
        fails += not ok
        print(f"{'ok  ' if ok else 'BAD '} {name}: want {want or 'PASS'}, got {sorted(open_rules) or 'PASS'}")
    # --accept path
    fs = check(parse(SAMPLES[0][1])); apply_accepts(fs, ["TEST-DELETED:tests/*=moved to tests/unit/test_pay.py"])
    ok = all(f.reason for f in fs); fails += not ok
    print(f"{'ok  ' if ok else 'BAD '} --accept with reason clears TEST-DELETED")
    print(f"selftest {'PASS' if not fails else 'FAIL'}: {len(SAMPLES) + 1 - fails}/{len(SAMPLES) + 1}")
    return 1 if fails else 0


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # sabotage-ok: old Python without reconfigure; output still prints
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("diff", nargs="?", help="'-' to read a diff from stdin, or a .diff file")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--range", help="git range, e.g. main..HEAD or abc123..def456 (default: HEAD vs working tree)")
    ap.add_argument("--accept", action="append", default=[], metavar="RULE:GLOB=REASON")
    ap.add_argument("--show-exempt", action="store_true", help="also list the swallowed errors judged deliberate")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    global SHOW_EXEMPT
    SHOW_EXEMPT = a.show_exempt
    if a.selftest:
        return selftest()
    if a.diff == "-":
        text = sys.stdin.buffer.read().decode("utf-8", "replace")
    elif a.diff:
        text = open(a.diff, encoding="utf-8", errors="replace").read()
    else:
        text = git_diff(a.repo, a.range)
    findings = check(parse(text))
    apply_accepts(findings, a.accept)
    return report(findings)


if __name__ == "__main__":
    sys.exit(main())
