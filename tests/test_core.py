import tempfile, unittest
from pathlib import Path
from agent_skill_linter.__main__ import lint

class Tests(unittest.TestCase):
    def test_good_skill(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"SKILL.md"; p.write_text("---\ndescription: Use when checking docs\n---\n# Docs checker\nTrigger: docs tasks")
            self.assertFalse([x for x in lint(p) if x["severity"]=="error"])
    def test_dangerous_and_incomplete(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"SKILL.md"; p.write_text("rm -rf output")
            rules={x["rule"] for x in lint(p)}
            self.assertTrue({"missing-title","missing-description","unsafe-delete"} <= rules)

if __name__ == "__main__": unittest.main()
