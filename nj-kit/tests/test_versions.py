"""The version switch: a round trip leaves the user's own choices alone. Runs in a temporary config folder."""
import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

SW = Path(__file__).resolve().parents[1] / "versions" / "switch.py"


def test_round_trip():
    with tempfile.TemporaryDirectory() as t:
        c = Path(t)
        (c / "agents").mkdir()
        mine = {"model": "opus", "env": {"PYTHONUTF8": "1"}, "hooks": {"Stop": []},
                "modelSettings": {"claude-opus-5-6": {"effortLevel": "low"}, "claude-sonnet-5": {"autoCompactWindow": 5}}}
        (c / "settings.json").write_text(json.dumps(mine), encoding="utf-8")
        for n, m in (("crew-leader", "opus"), ("crew-tester", "sonnet"), ("crew-harvester", "haiku")):
            (c / "agents" / f"{n}.md").write_text(f"---\nname: {n}\nmodel: {m}\n---\nBody effort: none\n", encoding="utf-8")
        (c / "agents" / "other.md").write_text("---\nname: other\nmodel: opus\n---\n", encoding="utf-8")

        def run(*a):
            return subprocess.run([sys.executable, "-X", "utf8", str(SW), *a], capture_output=True, text=True,
                                  env={**os.environ, "CLAUDE_CONFIG_DIR": t})

        def st(): return json.loads((c / "settings.json").read_text(encoding="utf-8"))
        def ag(n): return (c / "agents" / f"{n}.md").read_text(encoding="utf-8")

        assert run("check").returncode == 1
        none = run("original", "x")
        assert none.returncode == 1 and "there is none" in none.stdout
        run("use", "5.6", "--dry-run")
        assert st() == mine
        assert run("use", "5.6").returncode == 0 and run("check").returncode == 0
        first = st()
        assert first["modelSettings"]["claude-opus-5-6"] == {"effortLevel": "low", "autoCompactWindow": 1000000}
        assert "ANTHROPIC_DEFAULT_OPUS_MODEL" not in first["env"] and first["env"]["PYTHONUTF8"] == "1" and "hooks" in first
        assert "Kept as chosen" in run("status").stdout
        run("use", "5.5")
        assert st()["env"]["ANTHROPIC_DEFAULT_SONNET_MODEL"] == "claude-sonnet-5-5"
        assert "effort: high" in ag("crew-tester") and "Body effort: none" in ag("crew-tester")
        run("use", "older")
        assert st()["env"]["ANTHROPIC_DEFAULT_HAIKU_MODEL"] == "claude-haiku-4-5"
        assert "\neffort:" not in ag("crew-harvester")
        assert st()["modelSettings"]["claude-sonnet-5"]["autoCompactWindow"] == 5
        run("use", "5.6")
        assert run("check").returncode == 0 and st()["env"] == first["env"]
        assert "effort: medium" in ag("crew-tester") and ag("other") == "---\nname: other\nmodel: opus\n---\n"
        (c / "agents" / "crew-tester.md").write_text("---\nname: crew-tester\nmodel: sonnet\n---\n", encoding="utf-8")
        assert run("check").returncode == 1


class Versions(unittest.TestCase):
    def test_switch(self):
        test_round_trip()


if __name__ == "__main__":
    test_round_trip(); print("versions: PASS")
