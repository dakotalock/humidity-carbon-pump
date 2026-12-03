"""Size two humidity-controlled, CO2-closed cells from measured Fiban A1 isotherms."""
import argparse
import math
from bisect import bisect_left, bisect_right
from pathlib import Path

from analyze import ROOT, PASCALS_PER_PPM, linear_log_q, measured_curves, save_rows

R = 8.31446261815324  # Pa m3 mol-1 K-1
MOLAR_MASS_CO2 = 44.0095  # mg/mmol
FEED_PPM = 420
START_PA = FEED_PPM * PASCALS_PER_PPM
TARGETS_KPA = (0.1, 0.2, 0.5, 1.0, 2.0, 3.0, 4.0, 5.0)


def loading_bounds(points, ppm):
    pressures = [p.ppm for p in points]
    if not pressures[0] <= ppm <= pressures[-1]:
        raise ValueError("Target outside measured pressure range")
    a = points[bisect_right(pressures, ppm) - 1]
    b = points[bisect_left(pressures, ppm)]
    return a.q - a.err, b.q + b.err


def design(folder, output):
    output.mkdir(parents=True, exist_ok=True)
    curves = measured_curves(folder)
    rows = []
    comparison = []
    for temp in (25, 45):
        dry, wet = curves[temp, 15], curves[temp, 80]
        start_q = linear_log_q(dry, FEED_PPM)
        start_low, start_high = loading_bounds(dry, FEED_PPM)
        tk = temp + 273.15
        by_kpa = {}
        for kpa in TARGETS_KPA:
            p = kpa * 1000
            equivalent_ppm = p / PASCALS_PER_PPM
            final_q = linear_log_q(wet, equivalent_ppm)
            wet_low, wet_high = loading_bounds(wet, equivalent_ppm)
            release = start_q - final_q
            release_low, release_high = start_low - wet_high, start_high - wet_low
            # mmol/g = mol/kg, and m3/kg = L/g. Added gas is p minus the initial CO2 pressure.
            volume_factor = R * tk / (p - START_PA)
            volume = volume_factor * release
            gas_increase = (p - START_PA) * volume / (R * tk)
            if not math.isclose(gas_increase + final_q, start_q, rel_tol=1e-12):
                raise AssertionError("Carbon mass balance failed")
            row = {
                "data_kind": "equilibrium_prediction", "temperature_C": temp, "loaded_at_RH_percent": 15,
                "release_RH_percent_nominal": 80, "reference_total_pressure_Pa": 101325,
                "initial_CO2_ppm": FEED_PPM, "target_CO2_partial_pressure_kPa": kpa,
                "dry_loaded_CO2_mmol_g": start_q, "wet_remaining_CO2_mmol_g": final_q,
                "CO2_released_mg_g": release * MOLAR_MASS_CO2,
                "conditional_lower_CO2_mg_g": release_low * MOLAR_MASS_CO2,
                "conditional_upper_CO2_mg_g": release_high * MOLAR_MASS_CO2,
                "free_gas_volume_L_g": volume, "conditional_lower_volume_L_g": volume_factor * release_low,
                "conditional_upper_volume_L_g": volume_factor * release_high,
            }
            rows.append(row)
            by_kpa[kpa] = row
        a, b = by_kpa[1], by_kpa[5]
        w1_lo, _ = loading_bounds(wet, 1000 / PASCALS_PER_PPM)
        _, w5_hi = loading_bounds(wet, 5000 / PASCALS_PER_PPM)
        p1, p2 = ((9175, 57527) if temp == 25 else (9120, 57364))
        measured_change = linear_log_q(wet, p2) - linear_log_q(wet, p1)
        comparison.append({
            "temperature_C": temp, "target_pair_kPa": "1 to 5",
            "CO2_mg_g_sacrificed_by_raising_target": a["CO2_released_mg_g"] - b["CO2_released_mg_g"],
            "equilibrium_yield_retained_fraction": b["CO2_released_mg_g"] / a["CO2_released_mg_g"],
            "conditional_retention_lower_fraction": (start_low - w5_hi) / (start_low - w1_lo),
            "measured_wet_anchor_lo_ppm": p1, "measured_wet_anchor_hi_ppm": p2,
            "measured_wet_anchor_pressure_ratio": p2 / p1,
            "measured_extra_wet_CO2_loading_mmol_g": measured_change,
            "measured_extra_wet_CO2_loading_mg_g": measured_change * MOLAR_MASS_CO2,
        })
    save_rows(output / "CO2-chamber-predictions.csv", rows)
    save_rows(output / "chamber_tradeoff.csv", comparison)
    return rows, comparison


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "data")
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    rows, trade = design(args.input, args.output)
    print(f"Wrote {len(rows)} chamber predictions and {len(trade)} tradeoff comparisons. Mass balances passed.")
