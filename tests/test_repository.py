"""Unit tests for the static Control-System repository checker."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_repository import check_repository  # noqa: E402


class RepositoryCheckTests(unittest.TestCase):
    def test_valid_repository_with_scilab_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("# Demo\n", encoding="utf-8")
            (root / "experiment.sci").write_text("disp(1)\n", encoding="utf-8")
            self.assertEqual(check_repository(root), [])

    def test_missing_readme_and_scilab_source_are_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            errors = check_repository(Path(directory))
            self.assertIn("README.md is missing", errors)
            self.assertIn("No .sce or .sci Scilab source files were found", errors)

    def test_broken_local_markdown_link_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text("[missing](missing.sci)\n", encoding="utf-8")
            (root / "experiment.sci").write_text("disp(1)\n", encoding="utf-8")
            self.assertIn("Broken local Markdown link: missing.sci", check_repository(root))


if __name__ == "__main__":
    unittest.main()
