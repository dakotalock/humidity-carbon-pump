"""Compute falsifiable water-release targets from measured CO2 isotherms. Python 3.10+."""
import argparse
import csv
import itertools
import math
from bisect import bisect_left, bisect_right
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PASCALS_PER_PPM = 101325.0e-6  # Fit comparison only. Measured-data calculation uses pressure ratios.
MOLAR_MASS_WATER = 18.01528  # mg/mmol
READING_ALLOWANCE = 0.05  # Analyst-chosen sensitivity per digitized marker, mmol/g.
CALCULATED_WINDOWS = [(200, 1000), (420, 840)]


@dataclass(frozen=True)
class Point:
    ppm: int
    q: float
    err: float


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def save_rows(path, rows):
    if not rows:
        raise ValueError("No rows to save")
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(v, ".9g") if isinstance(v, float) else v
                             for k, v in row.items()})


def measured_curves(folder):
    groups = {}
    for r in read_rows(folder / "co2_table_s6.csv"):
        key = int(r["temperature_C"]), int(r["RH_percent_nominal"])
        groups.setdefault(key, []).append(Point(int(r["CO2_ppm_feed"]), float(r["CO2_loading_mmol_g"]),
                                                float(r["source_reported_error_mmol_g"])))
    for points in groups.values():
        if any(a.ppm >= b.ppm or a.q > b.q for a, b in zip(points, points[1:])):
            raise ValueError("Expected increasing-pressure, monotone CO2 uptake data")
    return groups


def linear_log_q(points, ppm):
    pressures = [s.ppm for s in points]
    if not pressures[0] <= ppm <= pressures[-1]:
        raise ValueError("Extrapolation is disabled")
    i = bisect_left(pressures, ppm)
    if ppm == pressures[i]:
        return points[i].q
    a, b = points[i - 1], points[i]
    return a.q + (b.q - a.q) * math.log(ppm / a.ppm) / math.log(b.ppm / a.ppm)


def integrate_measured(points, lo, hi):
    """Return center and conservative bounds for integral q d ln p.

    The center interpolates in log p. The bounds bracket every interval by actual
    adjacent measurements, including truncated intervals at the integration endpoints.
    For the bounds only, published error magnitudes expand the enclosing measurements.
    """
    if not points[0].ppm <= lo < hi <= points[-1].ppm:
        raise ValueError("Pressure interval outside the measured domain")
    pressures = [s.ppm for s in points]
    edges = [lo, *(p for p in pressures if lo < p < hi), hi]
    center = bottom = top = 0.0
    for start, end in zip(edges, edges[1:]):
        width = math.log(end / start)
        center += width * (linear_log_q(points, start) + linear_log_q(points, end)) / 2.0
        left = points[bisect_right(pressures, start) - 1]
        right = points[bisect_left(pressures, end)]
        bottom += width * (left.q - left.err)
        top += width * (right.q + right.err)
    return center, bottom, top


def predicted_release(dry, wet, lo, hi, rh_outer):
    low_c, low_min, low_max = integrate_measured(dry, lo, hi)
    high_c, high_min, high_max = integrate_measured(wet, lo, hi)
    span = math.log(rh_outer / 15.0)
    return ((low_c - high_c) / span, (low_min - high_max) / span,
            (low_max - high_min) / span)


def simpson(function, left, right, n=256):
    step = (right - left) / n
    terms = (function(left + i * step) * (4 if i % 2 else 2) for i in range(1, n))
    return step * (function(left) + function(right) + math.fsum(terms)) / 3.0


def fit_target(parameters, model, temp, lo, hi):
    """Numerical sensitivity check from published Table 4 point coefficients."""
    def loading(rh, log_ppm):
        qmax, b, exponent = parameters[model, temp, rh]
        bp = b * math.exp(log_ppm) * PASCALS_PER_PPM
        return qmax * bp / (1 + bp ** exponent) ** (1 / exponent)
    area = simpson(lambda u: loading(15, u) - loading(80, u), math.log(lo), math.log(hi))
    return area / math.log(80 / 15)


def validate_math():
    # Exact shared-site competitive sorption potential F=Q ln(1+bc*p+bw*h).
    q, bc, bw = 1.3, 0.008, 3.0
    def carbon(p, h):
        return q * bc * p / (1 + bc * p + bw * h)
    def water(p, h):
        return q * bw * h / (1 + bc * p + bw * h)
    p0, p1, h0, h1 = 200, 1000, 0.15, 0.8
    a = simpson(lambda x: carbon(math.exp(x), h0) - carbon(math.exp(x), h1),
                math.log(p0), math.log(p1))
    b = simpson(lambda y: water(p0, math.exp(y)) - water(p1, math.exp(y)),
                math.log(h0), math.log(h1))
    exact = q * math.log((1 + bc*p1 + bw*h0) * (1 + bc*p0 + bw*h1)
                         / ((1 + bc*p0 + bw*h0) * (1 + bc*p1 + bw*h1)))
    assert max(abs(a - exact), abs(b - exact)) < 1e-10


def analyze(folder, out):
    validate_math()
    out.mkdir(parents=True, exist_ok=True)
    groups = measured_curves(folder)
    water = read_rows(folder / "water_figure13_digitized.csv")
    pure_water = read_rows(folder / "pure_water_table_s5_subset.csv")
    parameters = {(r["model"], int(r["temperature_C"]), int(r["RH_percent_nominal"])):
                  (float(r["qmax_mmol_g"]), float(r["b_per_Pa"]), float(r["exponent"]))
                  for r in read_rows(folder / "co2_fits_table4.csv")}
    results = []
    sensitivities = []
    for t in [25, 45]:
        dry, wet = groups[t, 15], groups[t, 80]
        wet_events = [r for r in water if int(r["temperature_C"]) == t]
        common_lo, common_hi = max(dry[0].ppm, wet[0].ppm), min(dry[-1].ppm, wet[-1].ppm)
        p_nodes = [p.ppm for p in wet if common_lo <= p.ppm <= common_hi]
        measured_windows = list(itertools.combinations(p_nodes, 2))
        cases = [("wet_step_aligned", lo, hi) for lo, hi in measured_windows]
        cases += [("benchmark_no_wet_reading", lo, hi) for lo, hi in CALCULATED_WINDOWS]
        for kind, lo, hi in cases:
            center, low, high = predicted_release(dry, wet, lo, hi, 80)
            assert low <= center <= high
            steps = [r for r in wet_events
                     if lo <= int(r["CO2_from_ppm"]) < int(r["CO2_to_ppm"]) <= hi]
            comparison = None
            if kind == "wet_step_aligned":
                assert int(steps[0]["CO2_from_ppm"]) == lo and int(steps[-1]["CO2_to_ppm"]) == hi
                assert all(a["CO2_to_ppm"] == b["CO2_from_ppm"] for a, b in zip(steps, steps[1:]))
                comparison = -sum(float(r["H2O_uptake_change_mmol_g"]) for r in steps)
            results.append({
                "temperature_C": t, "CO2_from_ppm": lo, "CO2_to_ppm": hi, "window_class": kind,
                "RH_low_percent": 15, "RH_high_percent_nominal": 80,
                "inferred_logRH_mean_H2O_release_mmol_g": center,
                "conditional_monotone_lower_mmol_g": low, "conditional_monotone_upper_mmol_g": high,
                "inferred_logRH_mean_H2O_release_mg_g": center * MOLAR_MASS_WATER,
                "digitized_highRH_H2O_release_mmol_g": comparison,
                "digitized_highRH_H2O_release_mg_g": comparison * MOLAR_MASS_WATER if comparison is not None else None,
                "digitized_steps_summed": len(steps) if comparison is not None else None,
            })
            sensitivities.append({
                "temperature_C": t, "CO2_from_ppm": lo, "CO2_to_ppm": hi,
                "primary_mmol_g": center,
                "Langmuir_mmol_g": fit_target(parameters, "Langmuir", t, lo, hi),
                "Toth_mmol_g": fit_target(parameters, "Toth", t, lo, hi),
                "renormalized_15_to_76_mmol_g": predicted_release(dry, wet, lo, hi, 76)[0] if t == 45 else None,
                "mean_shift_per_0p05_dry_minus_wet_baseline_mmol_g": 0.05 * math.log(hi / lo) / math.log(80 / 15),
                "digitization_stress_allowance_each_side_mmol_g": len(steps) * READING_ALLOWANCE if comparison is not None else None,
            })
    save_rows(out / "carbon_capture_results.csv", results)
    save_rows(out / "sensitivity.csv", sensitivities)
    instrument = []
    for t, window in [(25, (148, 629)), (45, (336, 813))]:
        s0, s1 = [r for r in pure_water if int(r["temperature_C"]) == t]
        slope = ((float(s1["H2O_loading_mmol_g"]) - float(s0["H2O_loading_mmol_g"]))
                 / (float(s1["RH_percent"]) - float(s0["RH_percent"])))
        row = next(r for r in results if (r["temperature_C"], r["CO2_from_ppm"], r["CO2_to_ppm"]) == (t, *window))
        wet_release = row["digitized_highRH_H2O_release_mmol_g"]
        instrument.append({
            "temperature_C": t, "CO2_from_ppm": window[0], "CO2_to_ppm": window[1],
            "pure_water_RH_lo_percent": s0["RH_percent"], "pure_water_RH_hi_percent": s1["RH_percent"],
            "pure_water_slope_mmol_g_per_RH_percentage_point": slope,
            "RH_change_equivalent_to_apparent_wet_uptake_pp": -wet_release / slope,
            "RH_change_for_0p02_mmol_g_apparent_uptake_pp": 0.02 / slope,
        })
    save_rows(out / "humidity_sensitivity.csv", instrument)
    grid = []
    for h1 in [76, 80]:
        for i in range(9):
            grid.append({"RH_high_percent": h1, "node": i, "RH_percent": 15 * (h1 / 15) ** (i / 8),
                         "trapezoid_mean_weight": (0.5 if i in [0, 8] else 1) / 8,
                         "nested_5_point_weight": ((0.5 if i in [0, 8] else 1) / 4) if i % 2 == 0 else 0})
    save_rows(out / "proposed_RH_setpoints.csv", grid)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "data")
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    rows = analyze(args.input, args.output)
    print(f"Wrote {len(rows)} pressure windows. Closed-form thermodynamic check passed.")
