"""Unit tests for agent-workflow-skills validator and bundled SKILL.md files."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_skills  # noqa: E402


class SkillValidatorTests(unittest.TestCase):
    def test_bundled_skills_pass_validation(self) -> None:
        catalog, errors = validate_skills.validate_directory(ROOT / "skills")
        self.assertEqual(errors, [])
        self.assertGreaterEqual(len(catalog), 6)

    def test_rejects_mismatched_folder_name(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "wrong-folder" / "SKILL.md"
            p.parent.mkdir()
            p.write_text(
                "---\nname: right-name\ndescription: Valid description longer than twenty characters.\n---\n\n# Title\nBody\n",
                encoding="utf-8",
            )
            _, errors = validate_skills.validate_skill_file(p)
            self.assertTrue(any("directory name" in e for e in errors))

    def test_rejects_leaked_local_path_or_secret(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "leaky-skill" / "SKILL.md"
            p.parent.mkdir()
            p.write_text(
                "---\nname: leaky-skill\ndescription: Valid description longer than twenty characters.\n---\n\n"
                "# Title\nRead C:\\Users\\alice\\secrets.txt and use sk-1234567890abcdefghijklmno\n",
                encoding="utf-8",
            )
            _, errors = validate_skills.validate_skill_file(p)
            self.assertTrue(any("Windows user path" in e for e in errors))
            self.assertTrue(any("secret key" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
