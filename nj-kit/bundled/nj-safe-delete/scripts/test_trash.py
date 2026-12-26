"""python test_trash.py : a link is removed, its target stays; a real folder still goes to the bin (Windows)."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

TRASH = Path(__file__).with_name("trash.py")
base = Path(tempfile.mkdtemp(prefix="nj-trash-"))


def link(name: str, target: Path) -> Path:
    at = base / name
    if sys.platform == "win32":
        subprocess.run(["cmd", "/c", "mklink", "/J", str(at), str(target)], check=True, capture_output=True)
    else:
        at.symlink_to(target, target_is_directory=True)
    return at


def trash(*paths, extra=()) -> None:
    out = subprocess.run([sys.executable, str(TRASH), *map(str, paths), *extra], capture_output=True, text=True, encoding="utf-8")
    assert out.returncode == 0, out.stdout + out.stderr


real = base / "real"
real.mkdir()
(real / "keep.txt").write_text("keep")
aside = ("--fallback-dir", str(base / "aside"))

for name, spelled, extra in (("a", "{}", ()), ("b", "{}/", ()), ("c", "{}", aside)):
    at = link(name, real)
    trash(spelled.format(at), extra=extra)
    assert not os.path.lexists(at), f"link {name} is still there"
    assert (real / "keep.txt").read_text() == "keep", f"link {name} took its target"

gone = base / "gone"
gone.mkdir()
broken = link("broken", gone)
gone.rmdir()
trash(broken)
assert not os.path.lexists(broken), "broken link is still there"

# A real folder that holds a link: the folder goes, the link's target stays.
holder = base / "holder"
holder.mkdir()
link("holder/inner", real)
trash(holder)
assert not holder.exists() and (real / "keep.txt").exists(), "nested link took its target"

trash(base)
assert not base.exists()
print("trash.py: links and folders OK")
