"""Check repository-local document references without contacting external sites."""
import json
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
        expected = {f"A{i:02}" for i in range(1, 13)}
        self.assertEqual(specs.keys(), expected)
        self.assertEqual(plan.keys(), expected)
        for case, fragment in (("A04", "3-字段与证据状态"), ("A11", "6-受保护维护页与人工操作")):
            with self.subTest(case=case):
                self.assertIn(f"](CONTRACTS.md#{fragment})", plan[case])
        self.assertIn("](#3-字段与证据状态)", specs["A04"])

    def test_school_scope(self):
        seed = json.loads((ROOT / "config/schools.json").read_text(encoding="utf-8"))
        schools = [(row["school_key"], row["name"]) for row in seed["schools"]]
        product = (ROOT / "docs/PRODUCT.md").read_text(encoding="utf-8")
        documented = re.findall(r"^\|\s*([a-z]+)\s*\|\s*([^|\n]+?)\s*\|[ \t]*$", product, re.M)
        self.assertEqual(seed["target_school_count"], 10)
        self.assertEqual(len(schools), 10)
        self.assertEqual(len(dict(schools)), 10)
        self.assertCountEqual(schools, documented)

    def test_manual_checklist(self):
        manual = (ROOT / "docs/MANUAL_QA.md").read_text(encoding="utf-8")
        actual = re.findall(r"^\|\s*(G\d+-\d+)\s*\|", manual, re.M)
        expected = [
            f"G{gate}-{i:02}"
            for gate, count in enumerate((6, 8, 8, 6, 8))
            for i in range(1, count + 1)
        ]
        self.assertEqual(actual, expected)

    def test_release_dependencies(self):
        project = json.loads((ROOT / "config/project.json").read_text(encoding="utf-8"))
        gate = project["release_gate"]
        items = {item["number"]: item for item in project["items"]}
        self.assertCountEqual(gate["requires_gate_issues"], range(1, 6))
        self.assertIs(gate["automatic_by_date"], False)
        self.assertIs(gate["all_required_feedback_retested_required"], True)
        release = items[gate["issue"]]
        self.assertEqual(release["kind"], "release")
        required = {items[i]["pm_id"] for i in gate["requires_gate_issues"]}
        self.assertTrue((required | {"PM-W06"}).issubset(release["dependencies"]))
