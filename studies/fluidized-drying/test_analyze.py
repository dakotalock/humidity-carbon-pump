import math
import unittest
from fractions import Fraction as F

from analyze import crossover, required_retention_ratio, reversible_work, rounding_band, source


class TestCrossover(unittest.TestCase):
    def setUp(self):
        r = source()
        self.s, self.l = r["short"], r["long"]

    def test_exact_pair_and_cop(self):
        a = crossover(self.s, self.l)
        self.assertEqual(a, F(3, 70))
        self.assertEqual(self.s.burden(a), self.l.burden(a))
        self.assertEqual(1/a, F(70, 3))
        self.assertLess(self.l.burden(0), self.s.burden(0))
        self.assertGreater(self.l.burden(F(1, 3)), self.s.burden(F(1, 3)))

    def test_rounding_all_corners(self):
        from itertools import product
        h = F("0.05")
        vals = [crossover(type(self.s)(self.s.fan+i*h, self.s.heat_mj+j*h),
                          type(self.l)(self.l.fan+k*h, self.l.heat_mj+m*h))
                for i,j,k,m in product((-1, 1), repeat=4)]
        self.assertEqual(rounding_band(self.s, self.l), (min(vals), max(vals)))

    def test_recovery_changes_decision(self):
        a = F(1, 3)
        threshold = required_retention_ratio(self.s, self.l, a)
        self.assertEqual(threshold, F(208, 147))
        self.assertLess(F(7, 10)*threshold, 1)
        self.assertGreater(F(3, 4)*threshold, 1)
        self.assertEqual(required_retention_ratio(self.s, self.l, 0), F(31, 34))

    def test_added_burdens_not_assumed_equal(self):
        a = crossover(self.s, self.l)
        self.assertEqual(required_retention_ratio(self.s, self.l, a, 1, 1), 1)
        self.assertGreater(required_retention_ratio(self.s, self.l, a, 0, 1), 1)

    def test_work_against_independent_integration(self):
        b, y = .000420, .002
        # Hold inert moles fixed at 1; integrate the work for withdrawing CO2.
        low, high = b/(1-b), y/(1-y)
        n = 20000
        dimensionless = sum(math.log1p(1/(low+(j+.5)*(high-low)/n)) for j in range(n))/n
        self.assertAlmostEqual(reversible_work(y,b),
                               dimensionless*8.314462618*298.15/(.0440095*3.6e6), places=9)

    def test_dilution_limit_and_monotonicity(self):
        b = .00042
        self.assertGreater(reversible_work(.0015,b), reversible_work(.002,b))
        ideal = -math.log(b)*8.314462618*298.15/(.0440095*3.6e6)
        self.assertAlmostEqual(reversible_work(b+1e-8,b), ideal, places=6)
        with self.assertRaises(ValueError):
            reversible_work(b,b)


if __name__ == "__main__":
    unittest.main()
