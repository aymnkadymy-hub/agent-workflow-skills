"""Synthetic fixtures for the documentation index validator."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_skills import validate


class ValidatorTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.skill = self.root / "skills" / "example"
        self.skill.mkdir(parents=True)
        self.file = self.skill / "SKILL.md"
        self.file.write_text("---\nname: example\ndescription: A fixture\n---\n# Example\nBody\n")
        self.readme = self.root / "README.md"
        self.readme.write_text("[Example](skills/example/SKILL.md)\n")

    def test_valid(self):
        self.assertEqual(validate(self.root), (1, []))

    def test_incomplete_directory(self):
        extra = self.root / "skills" / "incomplete"
        extra.mkdir()
        (extra / "notes.md").write_text("An incomplete skill")
        self.assertTrue(any("incomplete/SKILL.md" in error for error in validate(self.root)[1]))

    def test_missing_readme(self):
        self.readme.unlink()
        self.assertTrue(any("README.md: cannot read" in error for error in validate(self.root)[1]))

    def test_invalid_name(self):
        self.file.write_text(self.file.read_text().replace("name: example", "name: mismatch"))
        self.assertTrue(any("mismatched name" in error for error in validate(self.root)[1]))

    def test_broken_index(self):
        self.readme.write_text("[Missing](skills/missing/SKILL.md)")
        errors = validate(self.root)[1]
        self.assertTrue(any("missing from README" in error for error in errors))
        self.assertTrue(any("broken link" in error for error in errors))

    def test_delimiter_must_be_a_line(self):
        self.file.write_text("---\nname: example\ndescription: Fixture---\nBody\n")
        self.assertTrue(any("frontmatter/body" in error for error in validate(self.root)[1]))

    def test_link_cannot_escape_skills(self):
        self.readme.write_text(self.readme.read_text() + "[Outside](skills/../README.md)\n")
        self.assertTrue(any("broken link skills/../README.md" in error for error in validate(self.root)[1]))

    def test_symlink(self):
        self.file.unlink()
        other = self.root / "other.md"
        other.write_text("external fixture")
        self.file.symlink_to(other)
        self.assertTrue(any("missing or invalid" in error for error in validate(self.root)[1]))


if __name__ == "__main__":
    unittest.main()
