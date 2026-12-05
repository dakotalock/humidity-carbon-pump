from fractions import Fraction as F
from pathlib import Path
import unittest

from table4 import burden, data, pair_power_bracket, power_ratio, regimes, report


class Table4(unittest.TestCase):
    def setUp(self):
        self.rows = data()
        self.s = self.rows["57, 30"]
        self.l = self.rows["57, 60"]

    def test_source_numbers(self):
        self.assertEqual(len(self.rows), 9)
        self.assertEqual(self.s["heat_printed_value"] * F("3.6"), F("16.2"))
        self.assertEqual(self.l["heat_printed_value"] * F("3.6"), F("41.4"))
        self.assertEqual(self.s["fan_kwh_kg"], F("3.5"))

    def test_nominal_decision_flip(self):
        a = F(".05")
        self.assertEqual(burden(self.l,a) - burden(self.s,a), F("-.05"))
        self.assertEqual(F("-.3") + 7*a, F(".05"))

    def test_heat_rate(self):
        args = [self.s["heat_printed_value"], self.l["heat_printed_value"],
                self.s["released_g_kg"], self.l["released_g_kg"],
                self.s["reg_min"], self.l["reg_min"]]
        self.assertEqual(power_ratio(*args), F(658145,547857))
        lo,hi = pair_power_bracket(self.s,self.l)
        self.assertGreater(lo,F("1.17"))
        self.assertLess(hi,F("1.23"))

    def test_all_settings_checked_at_interior_sample_weights(self):
        for floor in map(F,["0","5.5","6","7"]):
            for scale in (F(1),F(5,18)):
                intervals = regimes(self.rows,floor,scale)
                self.assertEqual(intervals[0][0],0)
                self.assertEqual(intervals[-1][1],1)
                for i in range(1,200):
                    a=F(i,200)
                    hits=[w for lo,hi,w in intervals if lo<a<hi]
                    values={k:burden(v,a,scale) for k,v in self.rows.items()
                            if v["productivity_g_kg_h"]>=floor}
                    if hits:
                        self.assertEqual(hits[0],tuple(k for k in values
                                                       if values[k]==min(values.values())))

    def test_guards_and_replay(self):
        with self.assertRaises(ValueError):
            regimes(self.rows,8)
        self.assertEqual(report(), Path(__file__).with_name("table4-replay.txt").read_text())


if __name__ == "__main__":
    unittest.main()
