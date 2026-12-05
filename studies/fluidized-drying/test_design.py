import unittest
from design import (actual_flow, air_water_mass, dewpoint, dry_rate, humidity_ratio,
                    psat, round_bounds, settings, source_rows, vapor_pressure)


class Design(unittest.TestCase):
    def test_correlation_against_nist_other_fit(self):
        for c in [36,39,43]:
            # NIST Antoine coefficients from Bridgeman and Aldrich, 304–333 K.
            nist = 100*10**(5.20389-1733.926/(273.15+c-39.485))
            self.assertLess(abs(psat(c)/nist-1),.003)

    def test_pressure_to_composition_roundtrip(self):
        for p in [95,101.325,105]:
            self.assertAlmostEqual(vapor_pressure(humidity_ratio(1.50,p),p),1.50)
            self.assertAlmostEqual(psat(dewpoint(1.50)),1.50)

    def test_printed_common_pressure_is_compatible(self):
        a,b = zip(*(round_bounds(c,rh) for c,rh,_ in source_rows()))
        self.assertLess(max(a),1.50)
        self.assertGreater(min(b),1.50)

    def test_fixed_w_and_mass(self):
        w=humidity_ratio(1.5)
        for p in [95,101.325,105]:
            rows=list(settings(p))
            self.assertEqual(len({(c,m,t) for _,c,t,m,_,_ in rows}),8)
            for _,c,_,m,rh,q in rows:
                pv=rh*psat(c)/100
                self.assertAlmostEqual(humidity_ratio(pv,p), w)
                self.assertAlmostEqual(dry_rate(c,pv,q,p), m)
                self.assertAlmostEqual(actual_flow(c,w,m,p), q)

    def test_warming_at_same_rh_adds_vapor(self):
        self.assertGreater(humidity_ratio(.25*psat(43)),
                           humidity_ratio(.25*psat(36)))
        self.assertAlmostEqual(air_water_mass(60,.010,.011),.06)

    def test_invalid_domain(self):
        with self.assertRaises(ValueError):
            psat(-10)
        with self.assertRaises(ValueError):
            humidity_ratio(102)


if __name__ == "__main__":
    unittest.main()
