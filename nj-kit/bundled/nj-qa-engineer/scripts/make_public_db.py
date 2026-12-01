"""Copy the QA knowledge base's qa.db into this skill as a publishable copy.

What changes against the source db (the knowledge base's own kb\\qa.db, passed as an argument; it stays untouched):
- `log` table emptied (agent run data, not knowledge).
- quotes from ISTQB sample-exam sources blanked (copyrighted; we link them, never copy them).
- every other quote longer than MAX chars trimmed to MAX + a pointer to its locator.
Claims, statuses, verifier names, sources and locators are kept, so `kb.py query` still works.

Usage:  PYTHONUTF8=1 python make_public_db.py <source qa.db> <target qa.db>
        PYTHONUTF8=1 python make_public_db.py --selftest
"""
import os, shutil, sqlite3, sys, tempfile

MAX = 400
TRIM = " … [trimmed for the public copy; read the source at its locator]"


def sample_exam_ids(c):
    return {r[0] for r in c.execute(
        "select id from sources where lower(name) like '%sample exam%' or lower(name) like '%sample-exam%'")}


def cites(source_ids, bad):
    return any(p.strip().isdigit() and int(p) in bad for p in (source_ids or "").split(","))


def make(src, dst):
    if os.path.abspath(src) == os.path.abspath(dst):
        sys.exit("refusing to overwrite the source db")
    shutil.copyfile(src, dst)
    c = sqlite3.connect(dst)
    bad = sample_exam_ids(c)
    blanked = trimmed = 0
    for eid, sids, q in c.execute("select id, source_ids, quote from entries").fetchall():
        if not q:
            continue
        if cites(sids, bad):
            c.execute("update entries set quote='' where id=?", (eid,)); blanked += 1
        elif len(q) > MAX:
            c.execute("update entries set quote=? where id=?", (q[:MAX] + TRIM, eid)); trimmed += 1
    c.execute("delete from log")
    c.commit(); c.execute("vacuum"); c.close()
    return blanked, trimmed


def selftest():
    d = tempfile.mkdtemp()
    src, dst = os.path.join(d, "a.db"), os.path.join(d, "b.db")
    c = sqlite3.connect(src)
    c.execute("create table sources(id integer, name text)")
    c.execute("create table entries(id integer, source_ids text, quote text)")
    c.execute("create table log(ts text)")
    c.executemany("insert into sources values(?,?)", [(1, "Syllabus v4"), (2, "CTFL Sample Exam A Questions")])
    c.executemany("insert into entries values(?,?,?)", [(1, "1", "x" * 900), (2, "1, 2", "exam text"), (3, "1", "short")])
    c.execute("insert into log values('t')"); c.commit(); c.close()
    assert make(src, dst) == (1, 1)
    c = sqlite3.connect(dst)
    q = dict(c.execute("select id, quote from entries"))
    assert q[2] == "" and q[3] == "short" and q[1].startswith("x" * MAX) and q[1].endswith(TRIM)
    assert c.execute("select count(*) from log").fetchone()[0] == 0
    c.close()
    try:
        make(src, src); raise AssertionError("must refuse")
    except SystemExit:
        pass
    print("selftest PASS")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) == 3:
        b, t = make(sys.argv[1], sys.argv[2])
        print(f"public db written: {b} sample-exam quotes blanked, {t} long quotes trimmed, log emptied")
    else:
        sys.exit(__doc__)
