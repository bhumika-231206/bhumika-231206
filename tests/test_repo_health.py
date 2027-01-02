import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import repo_health as health

class HealthTests(unittest.TestCase):
    def test_unavailable_not_success(self):
        def missing(_path):
            raise OSError("unavailable")
        self.assertTrue(all(row is None for rows in health.collect(missing).values() for row in rows))

    def test_safe_status(self):
        rows=health.collect(lambda _: {"workflow_runs":[{"id":12,"status":"completed","conclusion":"success"}]})
        self.assertEqual(rows["QueueLess"][0]["conclusion"],"success")
        rows=health.collect(lambda _: {"workflow_runs":[{"id":12,"status":"bad|value","conclusion":None}]})
        self.assertIsNone(rows["QueueLess"][0])

    def test_project_specific_workflows(self):
        calls = []
        def api(path):
            calls.append(path)
            return {"workflow_runs":[{"id":12,"status":"completed","conclusion":"success"}]}
        rows = health.collect(api)
        self.assertEqual(set(rows), {"QueueLess", "opensource-compass-v2", "DriftGuard", "ml-research-lab"})
        self.assertEqual(len(calls), 8)
        self.assertIn("/repos/bhumika-231206/DriftGuard/actions/workflows/ci.yml/runs?branch=main&per_page=1", calls)
        self.assertIn("/repos/bhumika-231206/ml-research-lab/actions/workflows/research.yml/runs?branch=main&per_page=1", calls)
        self.assertEqual(rows["DriftGuard"][1:], [None, None])
        self.assertEqual(rows["ml-research-lab"][1:], [None, None])
        with tempfile.TemporaryDirectory() as d:
            with patch.object(health, "ROOT", Path(d)):
                health.render_health(rows, "2027-01-02")
            report = (Path(d)/"REPOSITORY_HEALTH.md").read_text()
            self.assertIn("DriftGuard/actions/runs/12", report)
            self.assertIn("ml-research-lab/actions/runs/12", report)
            self.assertEqual(report.count("| Not tracked | Not tracked |"), 2)

    def test_milestones_svg(self):
        data=json.loads((ROOT/"docs/assets/profile-data.json").read_text())
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            (p/"docs/assets").mkdir(parents=True)
            with patch.object(health,"ROOT",p):
                health.render_milestones(data)
                ElementTree.parse(p/"docs/assets/milestones.svg")
                health.render_health({r:[None]*3 for r in health.PROJECTS},data["pr_as_of"])
                self.assertIn("Unavailable",(p/"REPOSITORY_HEALTH.md").read_text())
