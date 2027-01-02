"""Offline regression checks for public profile data and generated output."""
import copy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import refresh_profile
import tracker_helpers


class DashboardParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.statuses = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article" and "data-status" in attrs:
            self.statuses.append(attrs["data-status"])


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "docs/assets/profile-data.json").read_text())

    def test_snapshot_valid(self):
        self.assertIs(tracker_helpers.validated(self.data), self.data)

    def test_duplicate_status_refused(self):
        data = copy.deepcopy(self.data)
        data["closed"].append(copy.deepcopy(data["merged"][0]))
        with self.assertRaises(ValueError):
            tracker_helpers.validated(data)

    def test_incomplete_search_refused(self):
        with patch.object(refresh_profile, "api", return_value={"incomplete_results": True, "total_count": 0}):
            with self.assertRaises(RuntimeError):
                refresh_profile.prs("merged")

    def test_closed_unmerged_query(self):
        with patch.object(refresh_profile, "api", return_value={"incomplete_results": False, "total_count": 0, "items": []}) as api:
            self.assertEqual(refresh_profile.prs("closed"), [])
        self.assertIn("is%3Aclosed+is%3Aunmerged", api.call_args.args[0])

    def test_excludes_owned_prs(self):
        items = [
            {"html_url": "https://github.com/bhumika-231206/own/pull/1", "title": "owned", "pull_request": {}},
            {"html_url": "https://github.com/other/repo/pull/2", "title": "external", "pull_request": {}},
        ]
        with patch.object(refresh_profile, "api", return_value={"incomplete_results": False, "total_count": 2, "items": items}):
            self.assertEqual([p["title"] for p in refresh_profile.prs("open")], ["external"])

    def test_recent_ml_domain_classification(self):
        pairs = [
            ("pyro-ppl/numpyro", "ML / statistics"),
            ("turhancan97/FeatLens", "ML / statistics"),
            ("featrs/featrs", "ML / statistics"),
            ("NowDataLab/NowEDA", "Data analysis"),
            ("mohamadar77/ai-voice-deepfake-detector", "AI evaluation"),
            ("ChatWith-Technologies/ChatWith-Government", "Data engineering"),
            ("example/unknown", "Other engineering"),
        ]
        for repo, expected in pairs:
            with self.subTest(repo=repo):
                self.assertEqual(tracker_helpers.domain({"url": f"https://github.com/{repo}/pull/1"}), expected)

    def test_dashboard_statuses_match_data(self):
        parser = DashboardParser()
        parser.feed((ROOT / "docs/contributions.html").read_text())
        self.assertEqual(parser.statuses.count("Merged"), len(self.data["merged"]))
        self.assertEqual(parser.statuses.count("Closed unmerged"), len(self.data["closed"]))
        self.assertEqual(parser.statuses.count("Draft"), sum(p["draft"] for p in self.data["open"]))
        self.assertEqual(parser.statuses.count("Open"), sum(not p["draft"] for p in self.data["open"]))


if __name__ == "__main__":
    unittest.main()
