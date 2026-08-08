# Data Provenance Audit

**Empirical scope:** one deliberately small conditional calculation using
reported and digitized values from Guzzo, Wade, and Schulze (2025).  
**Verdict:** provenance is adequate for a cited model-exclusion illustration,
not for validation, fitting, or material ranking.

## 1. Primary source

Serena Guzzo, Jennifer Wade, and Peter Schulze, “Experimental investigation
and modeling of CO2--water co-sorption isotherms on a moisture-swing sorbent for
CO2 direct air capture,” *Chemical Engineering Journal* **514** (2025),
163024, DOI `10.1016/j.cej.2025.163024`.

The accessible publisher/author version displays a CC BY 4.0 license. The
manuscript reproduces numerical facts with attribution and does not reproduce a
source figure. This audit is not legal advice; the final venue's reuse policy
should still be checked.

## 2. Reported values used

| Quantity | Value | Source location | Status |
|---|---:|---|---|
| Temperature | `25 degC` | experiment condition | reported |
| Nominal low/high RH | `15%`, `80%` | SI Table S6/experiment labels | reported |
| High-humidity target CO2 pressure | `148 ppm` | SI Table S6 | reported |
| Low-RH loading at `123 ppm` | `0.80457 +/- 0.00006 mmol g^-1` | SI Table S6 | reported |
| Low-RH loading at `233 ppm` | `0.8133 +/- 0.0001 mmol g^-1` | SI Table S6 | reported |
| High-RH loading at `148 ppm` | `0.16314 +/- 0.00006 mmol g^-1` | SI Table S6 | reported |
| Ion-exchange capacity | `1.68 mmol charge g^-1` | primary article text | reported |
| Incremental carbonate capacity | `0.84 mmol CO2 g^-1` | source's two-charge inference | reported/inferred by source |

The printed `errqCO2` values are treated only as the source's loading-error
entries. They are not labeled confidence intervals and are not assumed to
cover systematic uncertainty.

## 3. Digitized values used only for sensitivity

The centers of two red markers in source Figure 14 were read after linear
calibration to the printed `0--100% RH` and `0--25 mmol H2O g^-1` axes.
Marker width, axis thickness, and repeated calibration produced:

| Quantity | Central reading | Reading interval | Status |
|---|---:|---:|---|
| low RH | `13.3%` | `12.5--14.1%` | digitized |
| high RH | `76.6%` | `75.8--77.4%` | digitized |
| low water loading | `3.31` | `3.01--3.61 mmol g^-1` | digitized |
| high water loading | `15.92` | `15.57--16.27 mmol g^-1` | digitized |

These are reading intervals, not experimental uncertainties. They arise from
a separate protocol and are not merged statistically with the carbon table.

## 4. Derived quantities and assumptions

| Derived quantity | Formula | Additional assumption |
|---|---|---|
| Low-RH loading bracket at 148 ppm | endpoint error bounds plus local monotonicity between 123 and 233 ppm | positive-pressure isotherm locally monotone |
| Carbon swing bracket | `q_L-q_H` | uses the monotone bracket |
| `f` bracket | swing divided by `0.84` | equivalent two-charge domains; one incremental CO2 range per domain; homogeneous common mean occupancy |
| `lambda` | `log(RH_H/RH_L)` | fixed temperature, ideal/effective water vapor, equilibrated endpoints, common fugacity standard state |
| Minimum water span | `4 artanh(f_lower)/lambda` | fixed-support pure water tilt on the declared domain |
| Integer minimum span | ceiling of continuous bound | same domain `W` is a literal molecule-count difference |
| Bulk water difference | digitized high minus low loading | separate-protocol sensitivity only |

The calculation rejects only the conjunction of all assumptions. It cannot
identify which assumption fails.

## 5. Machine-readable mirror

`../results/empirical_applicability.csv` contains 34 records: source inputs,
digitized inputs, arithmetic outputs, theorem outputs, and normalization
sensitivities. Its SHA-256 at audit time is:

`6df8f3c9d2fda0e550441432aa6e0af7231024cef0b62207039c22c34e7bae02`.

The three source carbon rows needed for the principal conditional calculation
are printed in the PDF. The digitized RH and water values and their intervals
are printed in the adjacent paragraph. Therefore the empirical reasoning is
PDF-auditable without the CSV.

## 6. Physical validity risks

1. The source reports protocol/order dependence, challenging a unique
   equilibrium one-parameter tilt.
2. Bulk charge capacity does not identify a unique finite-state switching
   domain.
3. Carbonate/bicarbonate/hydroxide speciation, polymer hydration,
   heterogeneity, and inaccessible sites may violate the domain map.
4. Relative humidity labels do not prove internal equilibrium water activity.
5. The low-RH 148 ppm value is bracketed, not directly measured.
6. The water and carbon observations used in the sensitivity discussion are
   not one joint raw-data record with a complete covariance structure.

## 7. Claims permitted and prohibited

**Permitted:** under the explicit domain and pure-tilt assumptions, the
reported carbon swing is inconsistent with water spans one and two; the result
is normalization sensitive and does not locate the failed assumption.

**Prohibited:** experimental validation, inferred molecular complex,
identified cooperative domain, process-water requirement, sorbent ranking,
mechanism identification, or prediction of practical capture performance.
