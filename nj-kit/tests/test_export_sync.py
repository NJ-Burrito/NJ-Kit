"""The Stop hook's change check: fast, still sees every edit, and the hook stays in the background on a new machine."""
import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(f"{name}_under_test", SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def put(path, mtime):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x", encoding="utf-8")
    os.utime(path, (mtime, mtime))


class ExportSync(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.export = load("export")

    def stamp(self):
        return self.export.newest_content(self.tmp, self.tmp / "nj-kit")

    def test_sees_edits_and_ignores_skipped_folders_and_own_output(self):
        put(self.tmp / "a" / "SKILL.md", 1000)
        put(self.tmp / "a" / "deep" / "er" / "x.py", 2000)
        for noise in ("a/node_modules/p/i.json", "a/.git/c.json", "a/__pycache__/c.py", "a/fonts/f.json",
                      "nj-kit/bundled/b/SKILL.md", "nj-kit/manifest.json", "a/picture.png"):
            put(self.tmp / noise, 9000)
        self.assertEqual(self.stamp(), 2000)
        put(self.tmp / "a" / "SKILL.md", 3000)
        self.assertEqual(self.stamp(), 3000)

    def test_never_enters_a_skipped_folder(self):
        put(self.tmp / "a" / "SKILL.md", 1000)
        put(self.tmp / "a" / "node_modules" / "p" / "i.json", 9000)
        seen, real = [], os.scandir
        with mock.patch("os.scandir", lambda p=".": (seen.append(str(p)), real(p))[1]):
            self.stamp()
        self.assertTrue(seen)
        self.assertEqual([p for p in seen if "node_modules" in p], [])

    def test_linked_project_skill_is_not_scanned(self):
        put(self.tmp / "a" / "SKILL.md", 1000)
        put(self.tmp / "repo-skill" / "SKILL.md", 9000)
        put(self.tmp / "b" / "repo-skill" / "x.md", 2000)
        with mock.patch.object(self.export, "PROJECT_SKILLS", {"repo-skill"}):
            self.assertEqual(self.stamp(), 2000)

    def test_background_hook_stays_in_the_background_on_a_new_machine(self):
        install = load("install")
        old, new = self.tmp / "old", self.tmp / "new"
        (old / ".claude").mkdir(parents=True)
        (new / ".claude").mkdir(parents=True)
        hooks = [{"type": "command", "command": "echo bg", "async": True}, {"type": "command", "command": "echo fg"}]
        (old / ".claude" / "settings.json").write_text(json.dumps({"hooks": {"Stop": [{"hooks": hooks}]}}), encoding="utf-8")
        with mock.patch.object(self.export.Path, "home", lambda: old):
            manifest = {"hooks": self.export.live_hooks({})}
        with mock.patch.object(install, "MANIFEST", manifest), mock.patch.object(install, "USER_CLAUDE", new / ".claude"), \
                mock.patch.object(install, "_missing_paths", lambda cmd: []):
            install.apply_hooks(check_only=False)
        got = json.loads((new / ".claude" / "settings.json").read_text(encoding="utf-8"))["hooks"]["Stop"]
        self.assertEqual([h.get("async") for g in got for h in g["hooks"]], [True, None])


if __name__ == "__main__":
    unittest.main()
