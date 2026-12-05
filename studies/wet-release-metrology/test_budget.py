import unittest
from budget import bias_mmol_g, headspace_mmol_g, mass_closure_uncertainty, throughput_mol, wet_to_dry


class Budget(unittest.TestCase):
    def test_standard_flow_matches_ideal_molar_volume(self):
        self.assertAlmostEqual(throughput_mol(200,60),12/22.4139695446,places=8)
        # 5 ppm * 0.535 mol = 2.68 micromol; 0.005 g = 0.535 mmol/g.
        self.assertAlmostEqual(bias_mmol_g(5,200,60,5),.5353803,places=6)

    def test_dry_basis_null(self):
        for water in (.005,.030):
            self.assertAlmostEqual(wet_to_dry(400*(1-water),water),400)

    def test_headspace_signed_change_and_scale(self):
        lo=headspace_mmol_g(10,580,5)
        self.assertAlmostEqual(headspace_mmol_g(100,580,5),10*lo)
        self.assertAlmostEqual(headspace_mmol_g(10,-580,5),-lo)

    def test_mass_closure_water_and_balance(self):
        self.assertAlmostEqual(mass_closure_uncertainty(0,5,.1),.040935,places=5)
        self.assertGreater(mass_closure_uncertainty(5,5,.1),.05)

    def test_no_fake_flow_or_composition(self):
        with self.assertRaises(ValueError):
            throughput_mol(0,60)
        with self.assertRaises(ValueError):
            wet_to_dry(1,.99999999)
        with self.assertRaises(ValueError):
            bias_mmol_g(1,200,60,0)


if __name__ == "__main__":
    unittest.main()
