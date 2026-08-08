"""Generate exact water-displacement targets from the proved theorem."""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.water_carbon_bounds import (  # noqa: E402
    minimum_integer_domain_size,
    minimum_water_displacement,
    minimum_water_span,
)


OUTPUT = ROOT / "results" / "water_displacement_targets.csv"


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    humidity_pairs = ((0.10, 0.90), (0.20, 0.80), (0.30, 0.70), (0.40, 0.80))
    target_fractions = (0.25, 0.50, 0.75, 0.80, 0.90, 0.95)
    rows = []
    for dry, wet in humidity_pairs:
        lambda_ = math.log(wet / dry)
        for fraction in target_fractions:
            water_per_cell = minimum_water_displacement(fraction, lambda_)
            water_span = minimum_water_span(fraction, lambda_)
            rows.append(
                {
                    "dry_water_activity": dry,
                    "wet_water_activity": wet,
                    "activity_ratio": wet / dry,
                    "target_carbon_working_fraction": fraction,
                    "minimum_mean_water_displacement_per_cell": water_per_cell,
                    "minimum_water_state_span_per_cell": water_span,
                    "minimum_domain_sites_if_span_one_per_site": (
                        minimum_integer_domain_size(fraction, lambda_, 1.0)
                    ),
                    "formal_kg_endpoint_water_change_per_kg_co2_range": (
                        water_per_cell * 18.01528 / 44.0095
                    ),
                    "scope": (
                        "fixed-unit equilibrium state statistic; not process water use"
                    ),
                }
            )
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
