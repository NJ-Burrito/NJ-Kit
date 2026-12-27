"""The version line must show the version that ships, from the place the hook calls."""
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"][0]
SCRIPT = ROOT / "nj-plugin/skills/nj-toolbox/scripts/nj_notice.py"


class VersionNotice(unittest.TestCase):
    def run_hook(self, event, newest, font=None, **env):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "latest.json").write_text(json.dumps({"at": time.time(), "ok": True, "version": newest, "font": font}), encoding="utf-8")
            r = subprocess.run([sys.executable, str(SCRIPT)], input=json.dumps(event).encode(), capture_output=True,
                               env={**os.environ, "NJ_KIT_CACHE": d, **env})
        self.assertEqual(r.returncode, 0)
        return json.loads(r.stdout) if r.stdout.strip() else None

    def test_every_place_says_the_same_version(self):
        manifest = json.loads((ROOT / "nj-plugin/.claude-plugin/plugin.json").read_text(encoding="utf-8"))
        newest = re.search(r"^## (\S+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M).group(1)
        shipped = (SCRIPT.parents[1] / "VERSION").read_text(encoding="utf-8").strip()
        # plugin.json is the one Claude Code reads: when it stands still, nobody gets the update
        self.assertEqual({shipped, manifest["version"], PLUGIN["version"]}, {newest})

    def test_the_plugin_can_load(self):
        # plugin.json plus a "strict": false entry that lists skills is refused by Claude Code (3.26.0 and older did not load)
        self.assertNotEqual(PLUGIN.get("strict"), False)
        hooks = json.loads((ROOT / "nj-plugin/hooks/hooks.json").read_text(encoding="utf-8"))["hooks"]
        for name in ("PreToolUse", "UserPromptExpansion"):
            self.assertIn("skills/nj-toolbox/scripts/nj_notice.py", hooks[name][0]["hooks"][0]["command"])

    def test_update_current_and_silence(self):
        use = {"session_id": "s", "hook_event_name": "PreToolUse", "tool_input": {"skill": "nj-kit:nj-chart"}}
        out = self.run_hook(use, "99.0.0")
        self.assertIn("99.0.0", out["systemMessage"])
        self.assertIn(PLUGIN["version"], out["systemMessage"])
        self.assertEqual(out["hookSpecificOutput"]["hookEventName"], "PreToolUse")
        self.assertEqual(list(self.run_hook(use, PLUGIN["version"])), ["systemMessage"])  # up to date: nothing for the model
        typed = self.run_hook({"hook_event_name": "UserPromptExpansion", "command_name": "nj-kit:nj-chart"}, "99.0.0")
        self.assertEqual(typed["hookSpecificOutput"]["hookEventName"], "UserPromptExpansion")
        self.assertIsNone(self.run_hook({"tool_input": {"skill": "someone:else"}}, "99.0.0"))
        self.assertIsNone(self.run_hook(use, "99.0.0", NJ_KIT_NOTICE="off"))


    def test_an_older_nj_font_is_reported(self):
        # the smallest file with a head table: one table record, then version and fontRevision 1.100 (release 1.1.0)
        font = struct.pack(">4xH6x", 1) + struct.pack(">4sIII", b"head", 0, 28, 8) + struct.pack(">ii", 65536, round(1.1 * 65536))
        use = {"session_id": "s", "hook_event_name": "PreToolUse", "tool_input": {"skill": "nj-kit:nj-chart"}}
        with tempfile.TemporaryDirectory() as d:
            self.assertNotIn("NJ-Font", self.run_hook(use, PLUGIN["version"], font="1.1.1", NJ_FONT_DIR=d)["systemMessage"])
            Path(d, "NJSans-Regular.ttf").write_bytes(font)
            out = self.run_hook(use, PLUGIN["version"], font="1.1.1", NJ_FONT_DIR=d)
            self.assertIn("NJ-Font 1.1.0 is installed, 1.1.1 is out", out["systemMessage"])
            self.assertIn("NJ-Font", out["hookSpecificOutput"]["additionalContext"])
            self.assertEqual(list(self.run_hook(use, PLUGIN["version"], font="1.1.0", NJ_FONT_DIR=d)), ["systemMessage"])


if __name__ == "__main__":
    unittest.main()
