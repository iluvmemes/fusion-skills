import unittest
import numpy as np
from seam_audit import audit


class SeamTests(unittest.TestCase):
    def setUp(self):
        self.path = np.array([[0,0,0], [1,0,0]])
        self.a = np.array([[[0,0,0], [1,0,0], [0,1,0]]])
        self.b = np.array([[[1,0,0], [0,0,0], [0,-1,0]]])

    def check_issue(self, name, result):
        self.assertFalse(result["topology_ok"])
        self.assertEqual(result["edge_indices"][name], [0])

    def test_flat(self):
        r = audit(self.a, self.b, self.path, "exact")
        self.assertTrue(r["topology_ok"])
        self.assertEqual(r["normal_angle_deg"]["median"], 0)

    def test_reversed(self):
        r = audit(self.a, self.b[:,::-1], self.path, "exact")
        self.check_issue("same_direction", r)
        self.assertEqual(r["normal_angle_deg"]["median"], 180)

    def test_missing(self):
        r = audit(self.a, self.b[:0], self.path, "exact")
        self.check_issue("free", r)
        self.check_issue("missing_bridge", r)

    def test_nonmanifold(self):
        self.check_issue("nonmanifold", audit(self.a, self.b.repeat(2,0), self.path, "exact"))

    def test_wrong_sheet(self):
        r = audit(np.vstack([self.a,self.b]), self.b[:0], self.path, "exact")
        self.check_issue("wrong_side", r)
        self.assertEqual(r["counts"]["free"], 0)

    def test_bracket(self):
        base = np.array([[4,3,2],[4,3,7],[4,8,2],[4,8,7]])
        flange = np.array([[4,3,2],[4,3,7],[9,3,2],[9,3,7]])
        r = audit(base[[[0,1,2],[2,1,3]]], flange[[[1,0,2],[1,2,3]]], base[:2], "exact")
        self.assertTrue(r["topology_ok"])
        self.assertEqual(r["normal_angle_deg"]["max"], 90)

    def test_collapsed(self):
        self.check_issue("collapsed", audit(self.a, self.b, self.path/10, 0))

    def test_degenerate(self):
        self.b[0,2] = [2,0,0]
        self.check_issue("degenerate", audit(self.a, self.b, self.path, "exact"))

    def test_repeated(self):
        r = audit(self.a, self.b, self.path[[0,1,0]], "exact")
        self.assertFalse(r["topology_ok"])
        self.assertEqual(r["counts"]["repeated"], 2)

    def test_decimal_matching_is_a_separate_claim(self):
        shifted = self.b.astype(float)
        shifted[0,:,2] += 1e-11
        self.check_issue("missing_bridge", audit(self.a, shifted, self.path, "exact"))
        self.assertTrue(audit(self.a, shifted, self.path, 9)["topology_ok"])
        self.assertFalse(audit(self.a, shifted, self.path, 12)["topology_ok"])

    def test_closed_square_duct(self):
        path = np.array([[0,0,1],[2,0,1],[2,2,1],[0,2,1],[0,0,1]])
        def band(start, stop):
            low = path + [0,0,start-1]
            high = path + [0,0,stop-1]
            return np.array([[a,b,c] for a,b,c in zip(low[:-1],low[1:],high[:-1])] +
                            [[a,b,c] for a,b,c in zip(high[:-1],low[1:],high[1:])])
        report = audit(band(0,1),band(1,2),path,"exact")
        self.assertTrue(report["topology_ok"])
        self.assertEqual(report["opposite_direction"],4)
        self.assertEqual(report["normal_angle_deg"]["max"],0)
