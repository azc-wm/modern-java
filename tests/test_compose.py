import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "compose.py"
if SCRIPT.exists():
    SPEC = importlib.util.spec_from_file_location("compose", SCRIPT)
    compose = importlib.util.module_from_spec(SPEC)
    SPEC.loader.exec_module(compose)
else:
    compose = None


POLICY = "## Shared policy\n\nUse the shared rule.\n"


def make_skill(root, name="example", body="Body.\n", resource=b"resource bytes\x00\xff"):
    skill = root / "src" / name
    skill.mkdir(parents=True, exist_ok=True)
    (skill / "SKILL.template.md").write_text(
        f"---\nname: {name}\ndescription: A skill for tests.\n---\n{body}",
        encoding="utf-8",
    )
    (skill / "references").mkdir(exist_ok=True)
    (skill / "references" / "guide.md").write_bytes(resource)


def make_root():
    temporary = tempfile.TemporaryDirectory()
    root = Path(temporary.name)
    (root / "policies").mkdir()
    (root / "policies" / "shared.md").write_text(POLICY, encoding="utf-8")
    return temporary, root


class ComposeTests(unittest.TestCase):
    def test_composes_policy_and_preserves_frontmatter_and_resources(self):
        temporary, root = make_root()
        with temporary:
            make_skill(root, body="<!-- @include policies/shared.md -->\n\nBody.\n")

            self.assertEqual(compose.compose(root), 0)

            output = (root / "skills" / "example" / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(output.startswith("---\nname: example\ndescription: A skill for tests.\n---\n"))
            self.assertIn(POLICY, output)
            self.assertNotIn("@include", output)
            self.assertEqual(
                (root / "skills" / "example" / "references" / "guide.md").read_bytes(),
                b"resource bytes\x00\xff",
            )

    def test_multiple_skills_can_include_the_same_policy(self):
        temporary, root = make_root()
        with temporary:
            for name in ("first", "second"):
                make_skill(root, name, "<!-- @include policies/shared.md -->\n")

            self.assertEqual(compose.compose(root), 0)
            for name in ("first", "second"):
                generated = (root / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn(POLICY, generated)

    def test_rejects_missing_policy(self):
        temporary, root = make_root()
        with temporary:
            make_skill(root, body="<!-- @include policies/missing.md -->\n")

            with self.assertRaises(compose.CompositionError):
                compose.compose(root)

    def test_rejects_malformed_directive(self):
        temporary, root = make_root()
        with temporary:
            make_skill(root, body="Text <!-- @include policies/shared.md -->\n")

            with self.assertRaises(compose.CompositionError):
                compose.compose(root)

    def test_rejects_path_traversal_and_paths_outside_policies(self):
        for directive in (
            "<!-- @include policies/../README.md -->\n",
            "<!-- @include README.md -->\n",
            "<!-- @include /policies/shared.md -->\n",
        ):
            temporary, root = make_root()
            with self.subTest(directive=directive), temporary:
                make_skill(root, body=directive)
                with self.assertRaises(compose.CompositionError):
                    compose.compose(root)

    def test_rejects_nested_inclusion(self):
        temporary, root = make_root()
        with temporary:
            (root / "policies" / "shared.md").write_text(
                "<!-- @include policies/another.md -->\n", encoding="utf-8"
            )
            (root / "policies" / "another.md").write_text("Nested.\n", encoding="utf-8")
            make_skill(root, body="<!-- @include policies/shared.md -->\n")

            with self.assertRaises(compose.CompositionError):
                compose.compose(root)

    def test_rejects_repository_policy_dependencies_in_generated_skills(self):
        temporary, root = make_root()
        with temporary:
            (root / "policies" / "shared.md").write_text(
                "See policies/another.md for details.\n", encoding="utf-8"
            )
            make_skill(root, body="<!-- @include policies/shared.md -->\n")

            with self.assertRaises(compose.CompositionError):
                compose.compose(root)

    def test_check_detects_stale_artifacts(self):
        temporary, root = make_root()
        with temporary:
            make_skill(root)
            (root / "skills" / "old-skill").mkdir(parents=True)
            (root / "skills" / "old-skill" / "SKILL.md").write_text("stale", encoding="utf-8")

            self.assertNotEqual(compose.compose(root, check=True), 0)

    def test_generation_removes_skills_without_sources(self):
        temporary, root = make_root()
        with temporary:
            make_skill(root)
            compose.compose(root)
            shutil.rmtree(root / "src" / "example")

            self.assertEqual(compose.compose(root), 0)
            self.assertEqual(list((root / "skills").rglob("*")), [])

    def test_generation_is_deterministic_and_idempotent(self):
        temporary, root = make_root()
        with temporary:
            make_skill(root, body="<!-- @include policies/shared.md -->\n")

            self.assertEqual(compose.compose(root), 0)
            generated = root / "skills" / "example" / "SKILL.md"
            before = generated.read_bytes()
            first_mtime = generated.stat().st_mtime_ns
            self.assertEqual(compose.compose(root), 0)
            self.assertEqual(generated.read_bytes(), before)
            self.assertEqual(generated.stat().st_mtime_ns, first_mtime)

    def test_check_reports_drift_without_modifying_files(self):
        temporary, root = make_root()
        with temporary:
            make_skill(root)
            compose.compose(root)
            generated = root / "skills" / "example" / "SKILL.md"
            generated.write_text("drift", encoding="utf-8")
            before = generated.read_bytes()

            self.assertNotEqual(compose.main(["--check"], root=root), 0)
            self.assertEqual(generated.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
