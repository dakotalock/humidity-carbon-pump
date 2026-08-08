#!/usr/bin/env python3
"""Generate every numerical curve used by the proposed paper."""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
sys.path.insert(0, str(ROOT))

from src.stochastic_pump import asymptotic_countermodels, integrated_cycle_current


def write_rows(name: str, fieldnames: list[str], rows: list[dict[str, float]]) -> None:
    RESULTS.mkdir(exist_ok=True)
    with (RESULTS / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def span_ceiling() -> None:
    rows = []
    for value in np.linspace(0.0, 12.0, 241):
        rows.append(
            {
                "lambda_Rw": float(value),
                "maximum_fraction": math.tanh(float(value) / 4.0),
            }
        )
    write_rows("span_ceiling_curve.csv", ["lambda_Rw", "maximum_fraction"], rows)


def feasible_region() -> None:
    humidity_span = 4.0
    ceiling = math.tanh(humidity_span / 4.0)
    rows = []
    for variation in np.linspace(0.0, ceiling, 241):
        value = float(variation)
        lower = 0.0 if value == 0.0 else 4.0 * value * math.atanh(value) / humidity_span
        rows.append(
            {
                "variation": value,
                "lower_displacement": lower,
                "upper_displacement": value,
            }
        )
    write_rows(
        "feasible_region_curve.csv",
        ["variation", "lower_displacement", "upper_displacement"],
        rows,
    )


def interaction_curves() -> None:
    rows = []
    for interaction in np.linspace(0.0, 16.0, 241):
        value = float(interaction)
        for ratio in (2.0, 4.0, 9.0):
            humidity_factor = math.tanh(math.log(ratio) / 4.0)
            rows.append(
                {
                    "beta_abs_interaction": value,
                    "humidity_ratio": ratio,
                    "maximum_fraction": humidity_factor * math.tanh(value / 4.0),
                }
            )
    write_rows(
        "interaction_product_curves.csv",
        ["beta_abs_interaction", "humidity_ratio", "maximum_fraction"],
        rows,
    )


def kinetic_counterexample() -> None:
    rows = []
    for delta in (0.30, 0.20, 0.15, 0.10, 0.075, 0.05, 0.035, 0.025, 0.015, 0.010):
        fixed, gated = asymptotic_countermodels(delta)
        _, fixed_current = integrated_cycle_current(fixed)
        _, gated_current = integrated_cycle_current(gated)
        rows.append(
            {
                "delta": delta,
                "epsilon": delta**3,
                "fixed_current": float(np.mean(fixed_current)),
                "gated_current": float(np.mean(gated_current)),
                "gated_edge_spread": float(np.ptp(gated_current)),
            }
        )
    write_rows(
        "kinetic_counterexample_curve.csv",
        ["delta", "epsilon", "fixed_current", "gated_current", "gated_edge_spread"],
        rows,
    )


def main() -> None:
    span_ceiling()
    feasible_region()
    interaction_curves()
    kinetic_counterexample()


if __name__ == "__main__":
    main()
