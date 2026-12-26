from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"research"))
import group_leakage as g

class GroupLeakageTest(unittest.TestCase):
    def test_disjoint_groups(self):
        train,test=g.split(g.dataset(),True)
        self.assertFalse({r[0] for r in train} & {r[0] for r in test})
        self.assertEqual(len(train)+len(test),1200)

    def test_deterministic_and_leakage(self):
        a=g.experiment()
        self.assertEqual(a,g.experiment())
        self.assertGreater(a["random row split"]["overlap_groups"],0)
        self.assertEqual(a["held-group split"]["overlap_groups"],0)
        self.assertGreater(a["random row split"]["accuracy"],a["held-group split"]["accuracy"])
        self.assertLess(a["random row split"]["brier"],a["held-group split"]["brier"])
