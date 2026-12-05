from fractions import Fraction as F
from itertools import combinations_with_replacement
import unittest
from bounds import data, difference, envelope, swing


class Bounds(unittest.TestCase):
    def test_exhaustive_integer_witnesses(self):
        rows = [(0,2,1),(2,3,2),(4,5,1)]
        candidates = [s for s in combinations_with_replacement(range(8),5)
                      if all(v-u <= s[p] <= v+u for p,v,u in rows)]
        for p in range(5):
            self.assertEqual(envelope(rows,p),
                             (min(s[p] for s in candidates),max(s[p] for s in candidates)))
        self.assertEqual(envelope(rows,2,drift=1),
                         (min(s[p] for s in candidates for p in [1,2,3]),
                          max(s[p] for s in candidates for p in [1,2,3])))

    def test_conflict_and_domain(self):
        with self.assertRaises(ValueError):
            envelope([(0,3,0),(4,2,0)],2)
        self.assertIsNone(envelope([(0,1,0),(4,2,0)],4,drift=1))
        self.assertIsNone(difference(None,(0,1)))

    def test_source_count_and_sign_flip(self):
        g=data()
        self.assertEqual(sum(map(len,g.values())),55)
        self.assertEqual(swing(g,35,"20",1000),(F(".726"),F(".934")))
        self.assertEqual(swing(g,35,"~0",1000),(F("-1.928"),F("-1.773")))

    def test_falsification_cutoff_survives_stress(self):
        g=data()
        self.assertLess(swing(g,25,"20",1000,5,25)[1],F(".5"))
        self.assertGreater(swing(g,35,"20",1000,5,25)[0],F(".5"))

    def test_no_1500ppm_extrapolation(self):
        g=data()
        self.assertGreater(swing(g,35,"20",1400,5,25)[0],0)
        self.assertIsNone(swing(g,35,"20",1500))
        self.assertIsNone(swing(g,25,"20",1150,5,25))


if __name__=="__main__":
    unittest.main()
