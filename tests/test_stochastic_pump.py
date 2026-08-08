from __future__ import annotations

import unittest

import numpy as np

from src.stochastic_pump import (
    asymptotic_countermodels,
    integrated_cycle_current,
    standard_countermodels,
)


class StochasticPumpTests(unittest.TestCase):
    def test_same_equilibria_different_pumpability(self) -> None:
        fixed, gated = standard_countermodels(duration=1.5)
        self.assertEqual(
            tuple(phase.equilibrium for phase in fixed),
            tuple(phase.equilibrium for phase in gated),
        )
        _, fixed_current = integrated_cycle_current(fixed)
        _, gated_current = integrated_cycle_current(gated)
        self.assertLess(np.max(np.abs(fixed_current)), 1e-10)
        self.assertGreater(np.min(gated_current), 0.25)
        self.assertLess(np.max(gated_current) - np.min(gated_current), 1e-10)

    def test_periodic_cycle_conservation(self) -> None:
        _, gated = standard_countermodels(duration=0.8)
        _, current = integrated_cycle_current(gated)
        self.assertLess(float(np.max(current) - np.min(current)), 1e-10)

    def test_gated_sequence_approaches_unit_circulation(self) -> None:
        previous = 0.0
        for delta in (0.20, 0.10, 0.05, 0.025, 0.010):
            fixed, gated = asymptotic_countermodels(delta)
            _, fixed_current = integrated_cycle_current(fixed)
            _, gated_current = integrated_cycle_current(gated)
            self.assertLess(float(np.max(np.abs(fixed_current))), 1e-10)
            current = float(np.mean(gated_current))
            self.assertGreater(current, previous)
            previous = current
        self.assertGreater(previous, 0.95)


if __name__ == "__main__":
    unittest.main()
