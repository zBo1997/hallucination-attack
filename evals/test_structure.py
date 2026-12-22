import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "hallucination-attack"

class StructureTests(unittest.TestCase):
    def test_skill_manifest(self):
        data = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(data.startswith("---\n"))
        front = data.split("---\n", 2)[1]
        self.assertIn("name: hallucination-attack\n", front)
        desc = re.search(r"^description: (.+)$", front, re.M)
        self.assertIsNotNone(desc)
        self.assertLessEqual(len(desc.group(1)), 1024)
        self.assertLess(len(data.splitlines()), 500)

    def test_local_markdown_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if re.match(r"https?://|#", link):
                    continue
                target = (path.parent / link.split("#")[0]).resolve()
                self.assertTrue(target.is_relative_to(ROOT), f"{path}: {link}")
                self.assertTrue(target.exists(), f"{path}: {link}")

    def test_language_pairs(self):
        for base in ("README", "examples/product-brief", "skills/hallucination-attack/assets/brief-template", "skills/hallucination-attack/references/domain-lenses"):
            en = ROOT / (base + (".en.md" if base == "examples/product-brief" else ".md"))
            zh = ROOT / (base + ".zh-CN.md")
            self.assertTrue(en.is_file())
            self.assertTrue(zh.is_file())

    def test_eval_cases(self):
        cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 8)
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        self.assertEqual({c["language"] for c in cases}, {"en", "zh-CN"})
        for c in cases:
            self.assertTrue(c["input"])
            self.assertGreaterEqual(len(c["expected"]), 3)

if __name__ == "__main__":
    unittest.main()
