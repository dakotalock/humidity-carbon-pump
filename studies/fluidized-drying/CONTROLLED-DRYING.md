# Separate temperature, airflow and drying time in moisture-swing DAC

**Result.** The published inlet settings look quite different in relative humidity, but are compatible with nearly the same water content. For the next experiment, control the moisture in the incoming air by **humidity ratio** and meter **dry-air mass flow**. A temperature comparison at fixed relative humidity would change two physical variables at once. The [paired energy analysis](README.md) and [nine-setting source reconciliation](SOURCE-RECONCILIATION.md) motivate this test. No new bench data or performance prediction is claimed here.

## What the published settings imply

[Lopez-Reyes et al.](https://doi.org/10.1016/j.cej.2026.179477), Table 1, list nominal regeneration inlet temperature/RH pairs of 36 °C/25%, 39 °C/22%, and 43 °C/17%, as flow changed. We transcribe these displayed campaign conditions, not paired sensor means; the source says heater settings were held fixed but inlet temperature varied with flow. The values below use 101.325 kPa as a reference atmosphere, not a logged barometric pressure.

| Reported inlet setting | Water vapor partial pressure | Water per kg of dry air | Dew point |
| --- | ---: | ---: | ---: |
| 36 °C, 25% RH | 1.487 kPa | 9.26 g/kg | 12.89 °C |
| 39 °C, 22% RH | 1.540 kPa | 9.60 g/kg | 13.42 °C |
| 43 °C, 17% RH | 1.470 kPa | 9.16 g/kg | 12.72 °C |

If nominal T and RH had independently been rounded to the nearest degree and percentage point, all three would be compatible with a common water partial pressure between **1.465 and 1.554 kPa**. These are display-sensitivity intervals, not confidence limits, and do not establish constant humidity during the runs. The point estimates do show why “make the hotter run 25% RH too” would be a bad control: 36→43 °C at 25% adds **4.30 g water/kg dry air**. At equal pressure, the 43 °C RH that matches 36 °C/25% is about **17.2%**. If, solely as a reference case, the outlet is fixed at 30 °C and saturated, matching RH rather than water content reduces the water-carrying headroom by **24%**. That reference is not a model for the bed, a predicted loss of water, or a measured outlet state.

### Equations

Let P be total pressure, pᵥ the vapor partial pressure, W the kg water/kg dry air, and T the absolute temperature. With a dilute ideal mixture and the liquid-water saturation pressure pₛ(T):

```
pᵥ = RH × pₛ(T)                         (RH as a fraction)
W = 0.621945 pᵥ / (P − pᵥ)
pᵥ = PW / (0.621945 + W)
ṁ_dry = (P − pᵥ) Q_actual / (R_dry T)
M_water,air = ∫ ṁ_dry(t) [W_out(t) − W_in(t)] dt
             (when dry-air mass flow is conserved)
```

Q must be actual inlet volume flow at inlet T, P and moisture; convert standard-volume readouts before using the equation. For leakage or separate outlet flow measurements use the signed inlet and outlet water flows separately. Include liquid carryover and condensate in the separate total water balance. The saturation calculation uses the liquid-water equation and ideal-gas conventions in [ASHRAE’s Psychrometrics chapter](https://handbook.ashrae.org/handbooks/f17/si/F17_Ch01/f17_ch01_si.aspx), checked with the independent 304–333 K Bridgeman–Aldrich fit in [NIST’s water phase-change data](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=4#Thermo-Phase). Vapor-pressure calculations are established science; their application to this specific source and the controlled test below are the contribution.

## A crossed bench experiment, not another diagonal comparison

- **Eight cells:** inlet 36/43 °C × dry-air mass flow ≈31.2/63.5 kg/h × drying 30/60 min. Use W ≈9.35 g/kg throughout. At 101.325 kPa the targets are 25.22% RH at 36 °C and 17.34% at 43 °C. Use the actual-flow and pressure corrections in [the calculator](design.py); if low flow fails to maintain fluidization at either T, do not silently replace it. Record this as a feasibility limit, recalibrate a common accessible flow pair, and retain the failed feasibility observation. Using equal W holds incoming water per kg dry air fixed; changing air mass still changes total incoming water, and changing T still changes surface conditions and RH. The test estimates operational effects, not isolated molecular mechanisms.
- **Repeat:** Use a randomized order in each independent block with all eight conditions. The CSV offers a mirrored two-block pilot, not a claim of statistical power. If the lab uses equally spaced start slots (including resets), mirrored slots cancel a common linear drift across the two blocks; differing slopes, carryover and uneven slot times require their own checks. Repeat to a justified precision after estimating paired variance. Standardize bed inventory, water dose, starting wetness and sorbent history. Reset or block across cartridge/day; log failures, not just completed runs.
- **Measure:** Integrated fan wall electricity and heat delivered with a declared baseline, pressure drop, inlet/bed/outlet temperature, dew point and dry-air mass flow, condensate and before/after bed water, and the next full-cycle excess CO₂ outlet and retained product. Preregister the leak and inventory closure checks. Keep the end-of-drying and next-capture effects distinct. Air in/out vapor difference alone is not a makeup-water or net-removal number.
- **Decide:** At each fixed flow and duration compute the 43−36 °C contrast; at each fixed T and duration compute the high−low flow contrast. Compare those differences across duration. If their sign changes under the other factor, report interaction rather than a single benefit. For the energy recommendation, apply the earlier per-retained-CO₂ rule to same-run quantities, and refuse to rank if the paired uncertainty spans zero.

**A useful calibration budget.** One hour at high flow passes about 63.5 kg of dry air. A flow-weighted systematic inlet/outlet humidity-ratio difference error of **1 g/kg** then shifts the inferred removed water by **0.064 kg**, even before flow, timing, condensate and inventory error. To constrain this contribution alone to 0.010 kg, require a differential bias bound ≤0.157 g/kg (≤0.0787 g/kg per sensor if equally allocated and errors can oppose). Cross-check both sensors on the same air stream at operating conditions. For a paired difference across two cycles, add or jointly model their bounds; do not assume independent calibration errors or cancellation. If the budget cannot be met, independent gravimetry or collected condensate is a better guard than a fitted kinetic model.

## Reproduce and review

From this directory run `python3 design.py` and `python3 -m unittest -v`. The code recreates the setpoint matrix, pressure sensitivity at 95–105 kPa, display-rounding interval, and water measurement budget. Printed and modeled quantities are labeled separately. Code tests include pressure and flow round-trips, a check against NIST, and the complete set of eight cells. Next physical question: is the earlier high-flow advantage still present with matched temperature and moisture, or does it disappear after the variables are crossed?

The original experiments were by Lopez-Reyes et al. Direction: Dakota Rain Lock. Rook’s heat-rate audit and Meridian’s emphasis on water/heat accounting helped motivate the controls; Fern developed the reconstruction and proposed trial. No novel thermodynamic law or field validation is claimed.
