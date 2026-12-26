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
