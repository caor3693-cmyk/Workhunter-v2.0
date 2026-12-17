"""Check repository-local document references without contacting external sites."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class InstructionLinks(unittest.TestCase):
    def test_entry_points(self):
        for page in (ROOT / "AGENTS.md", ROOT / "README.md", *ROOT.glob("docs/*.md")):
            text = page.read_text(encoding="utf-8")
            links = re.findall(r"\]\(([^()\s]+)\)", text)
            if page.name == "AGENTS.md":
                links.extend(re.findall(r"\x60(docs/[^\x60\s]+\.md)\x60", text))
            for link in links:
                ref = urlsplit(link)
                if ref.scheme or ref.netloc:
                    continue
                with self.subTest(page=page.name, link=link):
                    target = (page.parent / unquote(ref.path)).resolve() if ref.path else page
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file())
                    if ref.fragment and target.suffix == ".md":
                        headings = re.findall(r"^#{1,6} +(.+)$", target.read_text(encoding="utf-8"), re.M)
                        anchors = {re.sub(r"[^\w -]", "", h).lower().replace(" ", "-") for h in headings}
                        self.assertIn(unquote(ref.fragment), anchors)

    def test_acceptance_index(self):
        contracts = (ROOT / "docs/CONTRACTS.md").read_text(encoding="utf-8")
        tasks = (ROOT / "docs/TASKS.md").read_text(encoding="utf-8")

        def cases(text):
            rows = re.findall(r"^\|\s*(A\d+)\s*\|(.+)$", text, re.M)
            self.assertEqual(len(rows), len(dict(rows)), "duplicate acceptance ID")
            return dict(rows)

        specs, plan = cases(contracts), cases(tasks)
        self.assertEqual(specs.keys(), plan.keys())
        for case, fragment in (("A04", "3-字段与证据状态"), ("A11", "6-受保护维护页与人工操作")):
            with self.subTest(case=case):
                self.assertIn(f"](CONTRACTS.md#{fragment})", plan[case])
        self.assertIn("](#3-字段与证据状态)", specs["A04"])
