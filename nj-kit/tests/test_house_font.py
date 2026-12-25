"""The kit ships its house face, and install.py names the copies the way the PDF vault reads them."""
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("kit_install", KIT / "scripts" / "install.py")
install = importlib.util.module_from_spec(spec)
spec.loader.exec_module(install)


class HouseFont(unittest.TestCase):
    def test_vault_copies(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(install.fill_font_vault(Path(tmp)), 8)
            names = sorted(f.name for f in (Path(tmp) / "fonts" / "licensed").iterdir())
        self.assertEqual(len(names), 8)
        # font-css.mjs skips, in silence, any file that is not <Family>-<weight>[i].ttf
        self.assertTrue(all(re.fullmatch(r"NJ (Sans|Serif Text|Serif Display)-(400|500|700)\.ttf", n) for n in names), names)
        self.assertTrue((KIT / "fonts" / "nj-font" / "OFL-NJ-Font.txt").is_file())


if __name__ == "__main__":
    unittest.main()
