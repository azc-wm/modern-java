"""Check the real distribution, including routing and internal Markdown links."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def anchors(path):
    headings = re.findall(r"^#+ (.+)$", path.read_text(), re.M)
    return {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}


class SkillContracts(unittest.TestCase):
    def test_routing(self):
        for source in (ROOT / "src").glob("*/SKILL.template.md"):
            skill = ROOT / "skills" / source.parent.name
            entry = (skill / "SKILL.md").read_text()
            for reference in (skill / "references").glob("*.md"):
                self.assertIn(f"(references/{reference.name})", entry)
            for section in ("Engineering constraints", "Design preferences",
                            "Decision process", "Verification obligations", "Project constraints"):
                self.assertIn("## " + section, entry, skill.name)

    def test_local_links(self):
        for path in (ROOT / "skills").glob("**/*.md"):
            skill = (ROOT / "skills" / path.relative_to(ROOT / "skills").parts[0]).resolve()
            prose = re.sub(r"^```.*?^```", "", path.read_text(), flags=re.S | re.M)
            for link in re.findall(r"\]\(([^)]+)\)", prose):
                if link.startswith(("https://", "http://")):
                    continue
                with self.subTest(path=path, link=link):
                    name, _, fragment = link.partition("#")
                    target = (path.parent / name).resolve() if name else path
                    self.assertTrue(target.is_relative_to(skill))
                    self.assertTrue(target.is_file())
                    if fragment:
                        self.assertIn(fragment, anchors(target))
