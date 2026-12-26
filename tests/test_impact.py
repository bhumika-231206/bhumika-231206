import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
import impact_helpers as impact


class ImpactTests(unittest.TestCase):
    def test_selected_source_only(self):
        tree={"tree":[{"type":"blob","path":"src/a.py"},{"type":"blob","path":"src/b.tsx"},{"type":"blob","path":"tests/a.py"},{"type":"tree","path":"src/fake.py"}]}
        self.assertEqual(impact.source_counts(tree,("src/",)),{"Python":1,"TypeScript":1})
        with self.assertRaises(ValueError):
            impact.source_counts({"truncated":True},("src/",))

    def test_output_valid(self):
        data=json.loads((ROOT/"docs/assets/profile-data.json").read_text())
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            with patch.object(impact,"ROOT",root),patch.object(impact,"OUT",root):
                impact.render_impact(data)
                impact.render_research()
                for name in ("impact.svg","domains.svg","technologies.svg","research-mae.svg"):
                    ET.parse(root/name)
                report=(root/"MONTHLY_REPORTS.md").read_text()
                self.assertEqual(sum(report.count(p["url"]) for p in data["merged"]),len(data["merged"]))
                self.assertNotIn("docs/index.html",report)

    def test_readme_keeps_personal_site_unlinked(self):
        text=(ROOT/"README.md").read_text()
        self.assertNotIn("github.io/bhumika-231206/",text)
        self.assertNotIn("](docs/index.html)",text)

    def test_calibration_demo(self):
        sys.path.insert(0,str(ROOT/"research"))
        from calibration_demo import scores
        self.assertAlmostEqual(scores(.8)[0],scores(.99)[0])
        self.assertAlmostEqual(scores(.8)[1],.16)
        self.assertAlmostEqual(scores(.99)[1],.1961)
