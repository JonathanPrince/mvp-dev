"""Release manifest (scripts/release/manifest.py, ADR-0008)."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "release" / "manifest.py"
GIT = shutil.which("git")


@unittest.skipUnless(GIT, "git not found")
class Manifest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root, True)
        (self.root / "scripts" / "release").mkdir(parents=True)
        shutil.copy(SCRIPT, self.root / "scripts" / "release" / "manifest.py")
        (self.root / "VERSION").write_bytes(b"9.9.9\n")
        (self.root / "a.txt").write_bytes(b"alpha\n")
        self.git("init", "-q")
        self.git("config", "core.autocrlf", "false")
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@invalid", "commit", "-q", "-m", "t")

    def git(self, *args):
        subprocess.run([GIT, "-C", str(self.root), *args], check=True, capture_output=True)

    def run_manifest(self, cmd):
        p = subprocess.run([sys.executable, "-I", str(self.root / "scripts" / "release" / "manifest.py"), cmd],
                           capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr

    def test_write_then_check_passes(self):
        self.assertEqual(self.run_manifest("write")[0], 0)
        m = json.loads((self.root / "MANIFEST.json").read_text())
        self.assertEqual((m["name"], m["version"], m["manifest_schema"]), ("mvp-dev", "9.9.9", 2))
        self.assertEqual([f["path"] for f in m["files"]], ["VERSION", "a.txt", "scripts/release/manifest.py"])
        rc, out = self.run_manifest("check")
        self.assertEqual(rc, 0, out)

    def test_write_refuses_a_dirty_tree(self):
        (self.root / "a.txt").write_bytes(b"changed\n")
        rc, out = self.run_manifest("write")
        self.assertEqual(rc, 1, out)
        self.assertFalse((self.root / "MANIFEST.json").exists())

    def test_check_names_each_mismatch(self):
        self.run_manifest("write")
        (self.root / "a.txt").write_bytes(b"changed\n")
        (self.root / "b.txt").write_bytes(b"new\n")
        self.git("add", "b.txt")
        (self.root / "VERSION").write_bytes(b"9.9.10\n")
        rc, out = self.run_manifest("check")
        self.assertEqual(rc, 1, out)
        for want in ("differs: a.txt", "tracked but not in manifest: b.txt", "differs from VERSION"):
            self.assertIn(want, out)

    def test_check_reports_a_missing_file(self):
        self.run_manifest("write")
        (self.root / "a.txt").unlink()
        rc, out = self.run_manifest("check")
        self.assertEqual(rc, 1, out)
        self.assertIn("missing: a.txt", out)

    def test_usage(self):
        self.assertEqual(self.run_manifest("publish")[0], 2)


if __name__ == "__main__":
    unittest.main()
