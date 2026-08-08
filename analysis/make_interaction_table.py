"""Generate exact four-state humidity--interaction design targets."""

from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.water_carbon_bounds import (  # noqa: E402
    maximum_carbon_fraction,
    minimum_four_state_interaction,
)


OUTPUT = ROOT / "results" / "four_state_interaction_targets.csv"
TEMPERATURE_K = 298.15
GAS_CONSTANT_KJ_PER_MOL_K = 8.31446261815324e-3


def main() -> None:
    rows: list[dict[str, object]] = []
    for humidity_ratio in (2.0, 4.0, 9.0):
        for water_gap in (1, 2, 3, 5):
            effective_ratio = humidity_ratio**water_gap
            infinite_coupling_ceiling = maximum_carbon_fraction(
                float(water_gap), math.log(humidity_ratio)
            )
            for target_fraction in (0.25, 0.50, 0.80, 0.90):
                row: dict[str, object] = {
                    "humidity_activity_ratio": humidity_ratio,
                    "water_state_gap": water_gap,
                    "target_carbon_fraction": target_fraction,
                    "infinite_interaction_ceiling": infinite_coupling_ceiling,
                }
                if target_fraction < infinite_coupling_ceiling:
                    beta_abs_j = minimum_four_state_interaction(
                        target_fraction, effective_ratio
                    )
                    row.update(
                        {
                            "feasible_at_finite_interaction": True,
                            "minimum_beta_abs_J": beta_abs_j,
                            "minimum_abs_J_kJ_per_mol_at_298_15K": (
                                beta_abs_j
                                * GAS_CONSTANT_KJ_PER_MOL_K
                                * TEMPERATURE_K
                            ),
                        }
                    )
                else:
                    row.update(
                        {
                            "feasible_at_finite_interaction": False,
                            "minimum_beta_abs_J": "",
                            "minimum_abs_J_kJ_per_mol_at_298_15K": "",
                        }
                    )
                rows.append(row)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
