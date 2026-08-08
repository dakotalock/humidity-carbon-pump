from __future__ import annotations

import math
import random
import unittest

from src.water_carbon_bounds import (
    binary_feasible_witness,
    expectation,
    exponential_tilt,
    extremal_defect_decomposition,
    four_state_carbon_occupancy,
    four_state_global_optimum,
    four_state_optimum,
    hydration_variation_bounds,
    hydration_variation_feasible,
    jeffreys_divergence,
    maximum_carbon_fraction,
    maximum_carbon_fraction_at_displacement,
    minimum_integer_domain_size,
    minimum_hidden_logweight_span,
    minimum_four_state_interaction,
    minimum_large_domain_fraction,
    minimum_normalized_water_displacement,
    minimum_water_displacement,
    minimum_water_span,
    pairwise_secant_decomposition,
    sharp_jeffreys_lower_bound,
    total_variation,
)


class WaterCarbonBoundsTests(unittest.TestCase):
    def test_divergence_hydration_identity(self) -> None:
        q = [0.11, 0.24, 0.31, 0.34]
        water = [0.0, 1.0, 2.5, 5.0]
        lambda_ = math.log(4.0)
        p = exponential_tilt(q, water, lambda_)
        delta_water = expectation(p, water) - expectation(q, water)
        self.assertAlmostEqual(
            jeffreys_divergence(p, q), lambda_ * delta_water, places=12
        )

    def test_sharp_jeffreys_bound_random(self) -> None:
        generator = random.Random(20260808)
        for _ in range(200):
            p = [generator.random() + 0.01 for _ in range(6)]
            q = [generator.random() + 0.01 for _ in range(6)]
            p = [value / sum(p) for value in p]
            q = [value / sum(q) for value in q]
            variation = total_variation(p, q)
            self.assertGreaterEqual(
                jeffreys_divergence(p, q) + 1e-12,
                sharp_jeffreys_lower_bound(variation),
            )

    def test_binary_equality(self) -> None:
        for variation in (0.1, 0.4, 0.8, 0.95):
            p = [(1.0 + variation) / 2.0, (1.0 - variation) / 2.0]
            q = list(reversed(p))
            self.assertAlmostEqual(
                jeffreys_divergence(p, q),
                sharp_jeffreys_lower_bound(variation),
                places=12,
            )

    def test_carbon_water_bound(self) -> None:
        q = [0.2, 0.3, 0.5]
        carbon = [1.0, 0.4, 0.0]
        water = [0.0, 1.0, 3.0]
        lambda_ = math.log(5.0)
        p = exponential_tilt(q, water, lambda_)
        delta_carbon = expectation(p, carbon) - expectation(q, carbon)
        delta_water = expectation(p, water) - expectation(q, water)
        fraction = abs(delta_carbon) / (max(carbon) - min(carbon))
        self.assertGreaterEqual(
            delta_water + 1e-12, minimum_water_displacement(fraction, lambda_)
        )

    def test_hydration_span_ceiling_random(self) -> None:
        generator = random.Random(20260809)
        for _ in range(200):
            q = [generator.random() + 0.01 for _ in range(7)]
            q = [value / sum(q) for value in q]
            carbon = [generator.uniform(-2.0, 3.0) for _ in range(7)]
            water = [generator.uniform(0.0, 6.0) for _ in range(7)]
            lambda_ = generator.uniform(0.05, 2.0)
            p = exponential_tilt(q, water, lambda_)
            fraction = abs(expectation(p, carbon) - expectation(q, carbon)) / (
                max(carbon) - min(carbon)
            )
            span = max(water) - min(water)
            self.assertLessEqual(
                fraction,
                maximum_carbon_fraction(span, lambda_) + 1e-12,
            )

    def test_hydration_span_binary_equality(self) -> None:
        for span, lambda_ in ((1.0, 0.7), (3.0, math.log(4.0)), (8.0, 0.2)):
            fraction = maximum_carbon_fraction(span, lambda_)
            q = [(1.0 - fraction) / 2.0, (1.0 + fraction) / 2.0]
            p = exponential_tilt(q, [span, 0.0], lambda_)
            self.assertAlmostEqual(total_variation(p, q), fraction, places=12)
            self.assertAlmostEqual(
                minimum_water_span(fraction, lambda_), span, places=12
            )

    def test_exact_feasible_region_on_random_tilts(self) -> None:
        generator = random.Random(20260811)
        for _ in range(300):
            count = generator.randint(2, 9)
            reference = [generator.random() + 0.05 for _ in range(count)]
            water = [generator.uniform(-1.0, 4.0) for _ in range(count)]
            water[0] = -1.0
            water[1] = 4.0
            lambda_ = generator.uniform(0.05, 1.8)
            q_total = sum(reference)
            q = [value / q_total for value in reference]
            p = exponential_tilt(q, water, lambda_)
            variation = total_variation(p, q)
            span = max(water) - min(water)
            displacement = (
                expectation(p, water) - expectation(q, water)
            ) / span
            lower, upper = hydration_variation_bounds(variation, span, lambda_)
            self.assertGreaterEqual(displacement + 2e-12, lower)
            self.assertLessEqual(displacement, upper + 2e-12)
            self.assertTrue(
                hydration_variation_feasible(
                    variation, displacement, span, lambda_
                )
            )

    def test_binary_witness_realizes_random_feasible_pairs(self) -> None:
        generator = random.Random(20260812)
        for _ in range(200):
            water_span = generator.uniform(0.2, 5.0)
            lambda_ = generator.uniform(0.1, 2.0)
            ceiling = maximum_carbon_fraction(water_span, lambda_)
            variation = generator.uniform(0.01, 0.98 * ceiling)
            lower, upper = hydration_variation_bounds(
                variation, water_span, lambda_
            )
            displacement = generator.uniform(lower, upper)
            witness = binary_feasible_witness(
                variation, displacement, water_span, lambda_
            )
            self.assertAlmostEqual(witness.variation, variation, places=11)
            self.assertAlmostEqual(
                witness.normalized_displacement, displacement, places=11
            )
            self.assertLessEqual(
                max(witness.water) - min(witness.water), water_span + 1e-12
            )

    def test_feasible_region_boundary_and_rejection(self) -> None:
        water_span = 3.0
        lambda_ = math.log(4.0)
        ceiling = maximum_carbon_fraction(water_span, lambda_)
        lower, upper = hydration_variation_bounds(
            ceiling, water_span, lambda_
        )
        self.assertAlmostEqual(lower, ceiling, places=12)
        self.assertAlmostEqual(upper, ceiling, places=12)
        witness = binary_feasible_witness(
            ceiling, ceiling, water_span, lambda_
        )
        self.assertAlmostEqual(witness.variation, ceiling, places=12)
        self.assertAlmostEqual(witness.water[1], water_span, places=12)
        self.assertAlmostEqual(witness.reference[0], witness.tilted[1], places=12)
        self.assertAlmostEqual(witness.reference[1], witness.tilted[0], places=12)

        variation = 0.5 * ceiling
        lower, upper = hydration_variation_bounds(
            variation, water_span, lambda_
        )
        self.assertFalse(
            hydration_variation_feasible(
                variation, 0.9 * lower, water_span, lambda_
            )
        )
        self.assertFalse(
            hydration_variation_feasible(
                variation, 1.1 * upper, water_span, lambda_
            )
        )
        self.assertFalse(
            hydration_variation_feasible(
                1.01 * ceiling, ceiling, water_span, lambda_
            )
        )
        with self.assertRaises(ValueError):
            binary_feasible_witness(
                variation, 0.9 * lower, water_span, lambda_
            )

    def test_pareto_frontier_and_inverse(self) -> None:
        generator = random.Random(20260813)
        for _ in range(120):
            water_span = generator.uniform(0.4, 5.0)
            lambda_ = generator.uniform(0.1, 1.5)
            ceiling = maximum_carbon_fraction(water_span, lambda_)
            displacement = generator.uniform(0.0, ceiling)
            fraction = maximum_carbon_fraction_at_displacement(
                displacement, water_span, lambda_
            )
            self.assertAlmostEqual(
                minimum_normalized_water_displacement(
                    fraction, water_span, lambda_
                ),
                displacement,
                places=11,
            )
            if fraction > 0.0:
                witness = binary_feasible_witness(
                    fraction, displacement, water_span, lambda_
                )
                self.assertAlmostEqual(witness.variation, fraction, places=11)

        self.assertEqual(
            maximum_carbon_fraction_at_displacement(0.0, 2.0, 0.7),
            0.0,
        )
        ceiling = maximum_carbon_fraction(2.0, 0.7)
        self.assertAlmostEqual(
            maximum_carbon_fraction_at_displacement(ceiling, 2.0, 0.7),
            ceiling,
            places=12,
        )

    def test_four_defect_binary_equality_both_orientations(self) -> None:
        water_span = 4.0
        lambda_ = 0.9
        ceiling = maximum_carbon_fraction(water_span, lambda_)
        high_reference = 0.5 * (1.0 - ceiling)
        reference = [1.0 - high_reference, high_reference]
        water = [0.0, water_span]
        for carbon in ([0.0, 1.0], [1.0, 0.0]):
            defects = extremal_defect_decomposition(
                reference, water, carbon, lambda_
            )
            self.assertAlmostEqual(defects.carbon_fraction, ceiling, places=12)
            self.assertAlmostEqual(defects.span_slack, 0.0, places=12)
            self.assertAlmostEqual(defects.likelihood_balance, 0.0, places=12)
            self.assertAlmostEqual(defects.endpoint_interiority, 0.0, places=12)
            self.assertAlmostEqual(defects.payload_misalignment, 0.0, places=12)
            self.assertAlmostEqual(defects.total_defect, 0.0, places=12)
            self.assertAlmostEqual(defects.decomposed_defect, 0.0, places=12)

    def test_four_defect_random_identity(self) -> None:
        generator = random.Random(20260814)
        for _ in range(300):
            count = generator.randint(3, 9)
            reference = [generator.random() + 0.05 for _ in range(count)]
            water = [generator.uniform(-2.0, 5.0) for _ in range(count)]
            carbon = [generator.uniform(-3.0, 2.0) for _ in range(count)]
            water[0], water[1] = -2.0, 5.0
            carbon[0], carbon[1] = -3.0, 2.0
            lambda_ = generator.uniform(0.05, 1.2)
            defects = extremal_defect_decomposition(
                reference, water, carbon, lambda_
            )
            self.assertGreaterEqual(defects.likelihood_balance, -2e-13)
            self.assertGreaterEqual(defects.span_slack, -2e-13)
            self.assertGreaterEqual(defects.endpoint_interiority, -2e-13)
            self.assertGreaterEqual(defects.payload_misalignment, -2e-13)
            self.assertAlmostEqual(
                defects.total_defect,
                defects.decomposed_defect,
                places=11,
            )

    def test_four_defect_detects_each_failure_class(self) -> None:
        unbalanced = extremal_defect_decomposition(
            [0.8, 0.2], [0.0, 3.0], [0.0, 1.0], 0.7
        )
        self.assertGreater(unbalanced.likelihood_balance, 0.0)
        self.assertAlmostEqual(unbalanced.endpoint_interiority, 0.0, places=12)
        self.assertAlmostEqual(unbalanced.payload_misalignment, 0.0, places=12)

        intermediate = extremal_defect_decomposition(
            [0.4, 0.3, 0.3], [0.0, 1.5, 3.0], [0.0, 0.5, 1.0], 0.7
        )
        self.assertGreater(intermediate.endpoint_interiority, 0.0)

        misaligned = extremal_defect_decomposition(
            [0.3, 0.4, 0.3], [0.0, 1.0, 3.0], [1.0, 0.0, 0.4], 0.7
        )
        self.assertGreater(misaligned.payload_misalignment, 0.0)

        span_limited = extremal_defect_decomposition(
            [0.5, 0.5], [0.0, 1.0], [0.0, 1.0], 0.7,
            allowed_water_span=3.0,
        )
        self.assertGreater(span_limited.span_slack, 0.0)
        self.assertAlmostEqual(
            span_limited.total_defect,
            span_limited.decomposed_defect,
            places=12,
        )

    def test_cooperative_domain_lower_bound(self) -> None:
        lambda_ = math.log(4.0)
        self.assertEqual(minimum_integer_domain_size(0.90, lambda_, 1.0), 5)
        self.assertEqual(minimum_integer_domain_size(0.80, lambda_, 1.0), 4)
        self.assertLess(
            maximum_carbon_fraction(4.0, lambda_),
            0.90,
        )
        self.assertGreaterEqual(
            maximum_carbon_fraction(5.0, lambda_),
            0.90,
        )
        self.assertAlmostEqual(
            minimum_large_domain_fraction(0.90, lambda_, 1.0),
            0.85,
            places=12,
        )
        self.assertGreater(
            minimum_large_domain_fraction(0.90, lambda_, 4.0, 6.0),
            0.0,
        )

    def test_hidden_reweighting_certificate(self) -> None:
        lambda_ = math.log(4.0)
        expected = 4.0 * math.atanh(0.90) - lambda_
        self.assertAlmostEqual(
            minimum_hidden_logweight_span(0.90, lambda_, 1.0),
            expected,
            places=12,
        )
        self.assertEqual(
            minimum_hidden_logweight_span(0.50, lambda_, 8.0),
            0.0,
        )

    def test_pairwise_secant_decomposition(self) -> None:
        q = [0.15, 0.25, 0.20, 0.40]
        carbon = [0.0, 1.0, 0.2, 1.5]
        water = [0.0, 1.0, 3.0, 4.0]
        lambda_ = 0.8
        p = exponential_tilt(q, water, lambda_)
        direct = (
            expectation(p, carbon) - expectation(q, carbon)
        ) / (
            expectation(p, water) - expectation(q, water)
        )
        ratio, terms = pairwise_secant_decomposition(q, carbon, water, lambda_)
        self.assertAlmostEqual(ratio, direct, places=12)
        self.assertAlmostEqual(sum(term[2] for term in terms), 1.0, places=12)
        slopes = [term[3] for term in terms]
        self.assertGreaterEqual(ratio, min(slopes) - 1e-12)
        self.assertLessEqual(ratio, max(slopes) + 1e-12)

    def test_four_state_closed_form(self) -> None:
        for y0, y1, kappa in ((0.02, 8.0, 0.01), (0.1, 2.0, 7.0)):
            optimum_x, predicted = four_state_optimum(y0, y1, kappa)
            observed = abs(
                four_state_carbon_occupancy(optimum_x, y1, kappa)
                - four_state_carbon_occupancy(optimum_x, y0, kappa)
            )
            self.assertAlmostEqual(observed, predicted, places=12)
            for factor in (0.05, 0.2, 0.5, 2.0, 5.0, 20.0):
                trial = abs(
                    four_state_carbon_occupancy(optimum_x * factor, y1, kappa)
                    - four_state_carbon_occupancy(optimum_x * factor, y0, kappa)
                )
                self.assertLessEqual(trial, predicted + 1e-12)

    def test_four_state_humidity_interaction_product_law(self) -> None:
        for humidity_ratio, kappa in (
            (4.0, 0.01),
            (4.0, 100.0),
            (9.0, 0.2),
            (2.5, 7.0),
        ):
            optimum_x, optimum_y, predicted = four_state_global_optimum(
                humidity_ratio, kappa
            )
            observed = abs(
                four_state_carbon_occupancy(
                    optimum_x, humidity_ratio * optimum_y, kappa
                )
                - four_state_carbon_occupancy(optimum_x, optimum_y, kappa)
            )
            self.assertAlmostEqual(observed, predicted, places=12)
            for x_factor in (0.2, 0.7, 1.4, 5.0):
                for y_factor in (0.2, 0.7, 1.4, 5.0):
                    trial = abs(
                        four_state_carbon_occupancy(
                            optimum_x * x_factor,
                            humidity_ratio * optimum_y * y_factor,
                            kappa,
                        )
                        - four_state_carbon_occupancy(
                            optimum_x * x_factor,
                            optimum_y * y_factor,
                            kappa,
                        )
                    )
                    self.assertLessEqual(trial, predicted + 1e-12)

    def test_four_state_interaction_inverse(self) -> None:
        humidity_ratio = 4.0
        target = 0.25
        beta_j = minimum_four_state_interaction(target, humidity_ratio)
        _, _, ceiling = four_state_global_optimum(
            humidity_ratio, math.exp(-beta_j)
        )
        self.assertAlmostEqual(ceiling, target, places=12)
        with self.assertRaises(ValueError):
            minimum_four_state_interaction(1.0 / 3.0, humidity_ratio)

    def test_four_state_degenerate_sign_and_multiwater_cases(self) -> None:
        for humidity_ratio in (2.0, 4.0, 9.0):
            _, _, ceiling = four_state_global_optimum(humidity_ratio, 1.0)
            self.assertEqual(ceiling, 0.0)
        x = 0.8
        y = 0.3
        self.assertGreater(
            four_state_carbon_occupancy(x, 4.0 * y, 5.0),
            four_state_carbon_occupancy(x, y, 5.0),
        )
        self.assertLess(
            four_state_carbon_occupancy(x, 4.0 * y, 0.2),
            four_state_carbon_occupancy(x, y, 0.2),
        )
        _, _, direct = four_state_global_optimum(4.0**3, 7.0)
        expected = math.tanh(3.0 * math.log(4.0) / 4.0) * math.tanh(
            math.log(7.0) / 4.0
        )
        self.assertAlmostEqual(direct, expected, places=12)

    def test_four_state_log_domain_extreme_parameters(self) -> None:
        optimum_x, optimum_y, predicted = four_state_global_optimum(1e300, 1e300)
        self.assertGreater(optimum_x, 0.0)
        self.assertGreater(optimum_y, 0.0)
        self.assertAlmostEqual(math.log10(optimum_y), -300.0, places=11)
        observed = abs(
            four_state_carbon_occupancy(optimum_x, 1e300 * optimum_y, 1e300)
            - four_state_carbon_occupancy(optimum_x, optimum_y, 1e300)
        )
        self.assertAlmostEqual(observed, predicted, places=12)


if __name__ == "__main__":
    unittest.main()
