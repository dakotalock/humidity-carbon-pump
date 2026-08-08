from __future__ import annotations

import csv
from decimal import Decimal
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def _tex_scientific(value: float | Decimal, digits: int) -> str:
    mantissa, exponent = f"{value:.{digits}e}".split("e")
    return f"${mantissa}\\times10^{{{int(exponent)}}}$"


class PaperConsistencyTests(unittest.TestCase):
    def test_printed_kinetic_table_matches_frozen_csv(self) -> None:
        manuscript = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
        with (ROOT / "paper" / "data" / "kinetic_counterexample_curve.csv").open(
            newline="", encoding="utf-8"
        ) as handle:
            for row in csv.DictReader(handle):
                delta = float(row["delta"])
                expected = (
                    f"{delta:.3f}&"
                    f"{_tex_scientific(Decimal(row['delta']) ** 3, 4)}&"
                    f"{_tex_scientific(float(row['fixed_current']), 2)}&"
                    f"{float(row['gated_current']):.6f}&"
                    f"{_tex_scientific(float(row['gated_edge_spread']), 2)}"
                    "\\\\"
                )
                self.assertIn(expected, manuscript)


if __name__ == "__main__":
    unittest.main()
