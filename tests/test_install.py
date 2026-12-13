import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import install


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.project = Path(self.tmp.name) / "project with spaces"
        self.project.mkdir()

    def run_install(self, *extra):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return install.main(["--project", str(self.project), "--harness", "both", *extra])

    def test_preview_is_read_only(self):
        self.assertEqual(self.run_install(), 0)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_apply_selection_and_conflict(self):
        options = ["--skills", "code-review,verification", "--apply"]
        self.assertEqual(self.run_install(*options), 0)
        for directory in (".opencode", ".agents"):
            self.assertTrue((self.project / directory / "skills" / "code-review" / "SKILL.md").is_file())
            self.assertTrue((self.project / directory / "skills" / "verification" / "SKILL.md").is_file())
        self.assertEqual(self.run_install(*options), 1)

    def test_conflict_stops_all_writes(self):
        conflict = self.project / ".agents" / "skills" / "code-review"
        conflict.mkdir(parents=True)
        (conflict / "SKILL.md").write_text("keep", encoding="utf-8")
        self.assertEqual(self.run_install("--skills", "code-review", "--apply"), 1)
        self.assertFalse((self.project / ".opencode").exists())
        self.assertEqual((conflict / "SKILL.md").read_text(encoding="utf-8"), "keep")

    def test_reject_unknown_and_repo(self):
        self.assertEqual(self.run_install("--skills", "../outside", "--apply"), 1)
        with self.assertRaises(ValueError):
            install.plan(install.ROOT, "opencode")

    def test_reject_symlink_parent(self):
        try:
            (self.project / ".agents").symlink_to(self.project, target_is_directory=True)
        except OSError:
            self.skipTest("Symlinks not available")
        self.assertEqual(self.run_install("--apply"), 1)
        self.assertFalse((self.project / ".opencode").exists())


if __name__ == "__main__":
    unittest.main()
