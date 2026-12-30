import tempfile
import unittest
from pathlib import Path

from scripts.validate_catalog import validate


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.skill = self.root / "skills" / "quality & security" / "example"
        (self.skill / "agents").mkdir(parents=True)
        (self.skill / "assets").mkdir()
        self.file = self.skill / "SKILL.md"
        self.file.write_text("---\nname: example\ndescription: A sample skill.\n---\n# Instructions\n", encoding="utf-8")
        self.manifest = self.skill / "agents" / "openai.yaml"
        self.manifest.write_text(
            "interface:\n  display_name: Example\n  short_description: Sample\n"
            "  default_prompt: Use example\n  icon_small: assets/icon.svg\n  icon_large: assets/icon.svg\n",
            encoding="utf-8",
        )
        (self.skill / "assets" / "icon.svg").write_text("<svg/>", encoding="utf-8")
        (self.root / "README.md").write_text("[Example](skills/quality%20%26%20security/example/SKILL.md)\n", encoding="utf-8")
        (self.skill.parent / "README.md").write_text("[Example](example/SKILL.md)\n", encoding="utf-8")

    def assert_issue(self, fragment):
        self.assertTrue(any(fragment in error for error in validate(self.root)), validate(self.root))

    def test_valid_catalog(self):
        self.assertEqual([], validate(self.root))

    def test_wrong_name(self):
        self.file.write_text(self.file.read_text().replace("name: example", "name: wrong"))
        self.assert_issue("must match directory name")

    def test_non_string_description(self):
        self.file.write_text(self.file.read_text().replace("description: A sample skill.", "description: 42"))
        self.assert_issue("description must be")

    def test_duplicate_yaml_key(self):
        self.file.write_text(self.file.read_text().replace("name: example", "name: example\nname: duplicate"))
        self.assert_issue("duplicate key")

    def test_invalid_yaml(self):
        self.file.write_text("---\nname: [\n---\nInstructions")
        self.assert_issue("while parsing")

    def test_empty_body(self):
        self.file.write_text("---\nname: example\ndescription: Sample\n---\n")
        self.assert_issue("empty instruction body")

    def test_missing_manifest(self):
        self.manifest.unlink()
        self.assert_issue("openai.yaml")

    def test_missing_icon(self):
        (self.skill / "assets" / "icon.svg").unlink()
        self.assert_issue("must reference an existing file")

    def test_icon_escapes_skill(self):
        self.manifest.write_text(self.manifest.read_text().replace("assets/icon.svg", "../../README.md"))
        self.assert_issue("inside the skill directory")

    def test_broken_local_link(self):
        with (self.root / "README.md").open("a") as stream:
            stream.write("[Broken](missing.md)")
        self.assert_issue("broken local link")

    def test_missing_catalog_entry(self):
        (self.root / "README.md").write_text("# Empty")
        self.assert_issue("missing direct catalog link")

    def test_ignore_external_and_fenced_examples(self):
        with (self.root / "README.md").open("a") as stream:
            stream.write("[External](https://example.org)\n```md\n[Example](missing.md)\n```\n")
        self.assertEqual([], validate(self.root))

    def test_broken_symlink(self):
        discovery = self.root / ".agents" / "skills"
        discovery.mkdir(parents=True)
        (discovery / "example").symlink_to("../../missing")
        self.assert_issue("invalid local skill symlink")


if __name__ == "__main__":
    unittest.main()
