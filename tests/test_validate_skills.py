import importlib.util
import tempfile
import unittest
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "validate_skills", Path(__file__).parents[1] / "scripts" / "validate_skills.py"
)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class ValidationTests(unittest.TestCase):
    def validate(self, frontmatter, name="example"):
        with tempfile.TemporaryDirectory() as temporary:
            skill = Path(temporary) / name
            skill.mkdir()
            entrypoint = skill / "SKILL.md"
            entrypoint.write_text(frontmatter, encoding="utf-8")
            before = entrypoint.read_bytes()
            problems = validator.validate(skill)
            self.assertEqual(entrypoint.read_bytes(), before)
            return problems

    def test_accepts_plain_and_folded_descriptions(self):
        for description in ("Describe a task.", ">\n  Describe a task\n  and when to use it.\n\n  Another paragraph."):
            with self.subTest(description=description):
                self.assertEqual(self.validate(f"---\nname: example\ndescription: {description}\n---\n# Skill\n"), [])

    def test_accepts_optional_fields_and_string_metadata(self):
        self.assertEqual(self.validate('---\nname: example\ndescription: A task.\nlicense: MIT\ncompatibility: Python 3\nallowed-tools: Bash(git:*) Read\nmetadata:\n  author: Someone\n  version: "1.0"\n---\n'), [])

    def test_accepts_quoted_strings_and_unrestricted_markdown_body(self):
        self.assertEqual(self.validate('---\nname: example\ndescription: \'It\'\'s a task: use it.\'\n---\n```java\n\tvoid run() {}\n```\n'), [])

    def test_accepts_maximum_name_length(self):
        name = "a" * 64
        self.assertEqual(self.validate(f"---\nname: {name}\ndescription: Task.\n---\n", name=name), [])

    def test_rejects_missing_or_unclosed_frontmatter_and_missing_fields(self):
        for content in ("# Skill", "---\nname: example\n", "---\nname: example\n---\n", "---\ndescription: Task.\n---\n"):
            with self.subTest(content=content):
                self.assertTrue(self.validate(content))

    def test_rejects_invalid_names_and_directory_mismatch(self):
        for name in ("Upper", "-example", "example-", "two--hyphens", "under_score", "a" * 65):
            with self.subTest(name=name):
                self.assertTrue(self.validate(f"---\nname: {name}\ndescription: Task.\n---\n", name=name))
        self.assertTrue(self.validate("---\nname: different\ndescription: Task.\n---\n"))

    def test_enforces_description_and_compatibility_limits(self):
        for field, limit in (("description", 1024), ("compatibility", 500)):
            for size, valid in ((0, False), (1, True), (limit, True), (limit + 1, False)):
                with self.subTest(field=field, size=size):
                    extra = "description: Task.\n" if field != "description" else ""
                    content = f'---\nname: example\n{extra}{field}: "{"x" * size}"\n---\n'
                    self.assertEqual(self.validate(content) == [], valid)

    def test_rejects_duplicates_unknown_fields_and_unsupported_yaml(self):
        for extra in ("name: example", "unknown: value", "license: [MIT]", "metadata: value", "license: true", "license: null", "license: 123", "license: &anchor MIT", "metadata:\n  version: 1.0", "description: >-\n    unexpected indentation"):
            with self.subTest(extra=extra):
                self.assertTrue(self.validate(f"---\nname: example\ndescription: Task.\n{extra}\n---\n"))

    def test_folded_description_length_uses_decoded_value(self):
        self.assertEqual(self.validate('---\nname: example\ndescription: >-\n  ' + 'x' * 1022 + '\n  y\n---\n'), [])
        self.assertTrue(self.validate('---\nname: example\ndescription: >-\n  ' + 'x' * 1023 + '\n  y\n---\n'))

    def test_cli_fails_for_empty_or_missing_skill_directories(self):
        with tempfile.TemporaryDirectory() as temporary:
            self.assertNotEqual(validator.main([temporary]), 0)
            skill = Path(temporary) / "missing-entrypoint"
            skill.mkdir()
            self.assertNotEqual(validator.main([str(skill)]), 0)


if __name__ == "__main__":
    unittest.main()
