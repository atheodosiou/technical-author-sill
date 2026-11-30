import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from package_skill import build, FILES

class PackageTests(unittest.TestCase):
    def fixture(self, root):
        source = root / "technical-author"
        for name in FILES:
            path = source / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("synthetic template", encoding="utf-8")
        return source

    def test_allowlist_and_determinism(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = self.fixture(root)
            (source / "private.md").write_text("private")
            a, b = root / "a.zip", root / "b.zip"
            self.assertEqual(build(source, a), build(source, b))
            with ZipFile(a) as archive:
                self.assertEqual(set(archive.namelist()), {"technical-author/" + n for n in (*FILES, "LICENSE")})
                self.assertEqual(archive.read("technical-author/LICENSE"), (Path(__file__).resolve().parents[1] / "LICENSE").read_bytes())

    def test_missing_entry(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = self.fixture(root)
            (source / "SKILL.md").unlink()
            with self.assertRaises(ValueError):
                build(source, root / "a.zip")
            self.assertFalse((root / "a.zip").exists())

    def test_missing_license(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = self.fixture(root)
            with self.assertRaises(ValueError):
                build(source, root / "a.zip", license_path=root / "LICENSE")
            self.assertFalse((root / "a.zip").exists())

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = self.fixture(root)
            dest = root / "a.zip"
            dest.write_bytes(b"existing")
            with self.assertRaises(FileExistsError):
                build(source, dest)
            self.assertEqual(dest.read_bytes(), b"existing")

    def test_reject_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = self.fixture(root)
            target = root / "private.md"
            target.write_text("private")
            (source / "SKILL.md").unlink()
            try:
                (source / "SKILL.md").symlink_to(target)
            except OSError:
                self.skipTest("Symlinks unavailable")
            with self.assertRaises(ValueError):
                build(source, root / "a.zip")

    def test_reject_output_inside_skill(self):
        with tempfile.TemporaryDirectory() as d:
            source = self.fixture(Path(d))
            with self.assertRaises(ValueError):
                build(source, source / "a.zip")
