"""trash.py must refuse where Windows has no Recycle Bin (SSH, services): there a delete is permanent."""
import importlib.util
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

KIT = Path(__file__).resolve().parents[1]
SCRIPT = next(p for p in (KIT / "bundled/nj-safe-delete/scripts/trash.py", KIT.parent / "nj-safe-delete/scripts/trash.py") if p.exists())
spec = importlib.util.spec_from_file_location("trash_under_test", SCRIPT)
trash = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trash)


class NoBin(unittest.TestCase):
    def run_main(self, *extra):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "keep.txt"
            f.write_text("x", encoding="utf-8")
            args = ["trash.py", str(f), *[a.format(d=d) for a in extra]]
            out = io.StringIO()
            with mock.patch.object(sys, "argv", args), mock.patch.object(trash.sys, "platform", "win32"), \
                    mock.patch.object(trash, "has_recycle_bin", lambda: False), \
                    mock.patch.object(trash, "to_recycle_bin_windows", side_effect=AssertionError("must not delete")), redirect_stdout(out):
                code = trash.main()
            return code, f.exists(), out.getvalue()

    def test_refuses_and_touches_nothing(self):
        code, there, out = self.run_main()
        self.assertEqual((code, there), (1, True))
        self.assertIn("REFUSED", out)

    def test_fallback_dir_still_works(self):
        code, there, _ = self.run_main("--fallback-dir", "{d}/aside")
        self.assertEqual((code, there), (0, False))


if __name__ == "__main__":
    unittest.main()
