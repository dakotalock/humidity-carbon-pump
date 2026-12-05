# Can a wet-release assay tell a real swing from an analyzer offset?

Yes, related resins have directly measured CO₂ release under wetting. No, neither experiment below validates the A500-OH endpoint prediction. For a milligram-scale experiment, sensor offsets and chamber inventory can each be the size of the entire proposed A500-OH decision threshold. This note quantifies the calibration and blank needed to make that experiment decisive.

## What was measured, and what transfers

- [Yogaganeshan et al., Materials Today Chemistry 52 (2026), 103465](https://doi.org/10.1016/j.mtchem.2026.103465), [full archive copy](https://www.osti.gov/servlets/purl/2885866) §2.8 and Figure 7, report open-flow humidification/drying with direct gas analysis and thermogravimetry on ion-exchanged IRA-900 and Fumasep FAA-3. They report more CO₂ release during humidification for IRA-900 in that comparison. The reported experimental scale is about **5 mg, 200 sccm mixed-gas flow**, at 25 °C. The nominal humidity swing plotted in Figure 7 is 20% → 95% for release. The plotted curves cover approximately 300 minutes; we do not infer raw precision or reconstruct the figure's signal. The methods explicitly subtract gas-derived CO₂ mass from the gravimetric change to infer water mass, so checking that derived water against the same gas-derived CO₂ does not independently validate the carbon balance. The archived PDF is pinned by SHA-256 `d63aaf425d9d9ec96a662b087d2959ebc08f7597ec97e7a4ee1883683afaf5c8`.
- [Wang et al., ACS Sustainable Chemistry & Engineering (2025), §3.5 and Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC12076544/) report **0.39 mmol/g** CO₂ release when switching a loaded IRA-900-C bed from 400 ppm to pure N₂ without changing water content. Subsequent RH increases to 50% and 87.5% released another **0.88** and **0.41 mmol/g**, respectively, in that sequential protocol. Their sum (1.68 mmol/g) is not a matched humidity-only effect. The first step alone is 23% of the sum; the later increments depend on the pressure-purge history. The separate vacuum demonstration also reports increased inert-gas signals during wetting. These are reasons to include a pressure-only control and check balances, not reasons to dismiss the authors' wet-release observation.
- Our [A500-OH uptake-only screen](../a500-working-capacity/) concerns 420→1,000 ppm and a controlled 20→80% RH path, at 25 or 35 °C. Its **0.50 mmol/g** decision threshold is distinct from either study's material, atmosphere, sample history and imposed pressures. Do not transfer a release curve or gas-flow calibration between experiments.

## Measurement budgets for an illustrative transfer

Take 5 mg sample, 200 sccm nominal standard gas flow, one hour, and a target CO₂ swing of 0.50 mmol/g. The 1 h window, target, and hypothetical chamber below are our choices; **the following are stress tests, not measured instrument errors**. The exact instrument definition of sccm must be supplied by the new experiment.

| Scenario | Carbon-equivalent change |
| --- | ---: |
| 1 ppm sustained differential CO₂ bias, standard flow evaluated at 0 °C and 1 atm | 0.107 mmol/g |
| 5 ppm on that basis | 0.535 mmol/g |
| 1 ppm using a 25 °C standard at the same pressure | 0.098 mmol/g |
| 420→1,000 ppm inventory step in 10 mL at 35 °C, treating the dry-gas partial pressure as 1 atm | 0.046 mmol/g |
| Same step in 100 mL, otherwise identical | 0.459 mmol/g |
| 0.10 mmol/g hard water-loading error in a gravimetric closure calculation alone | 0.041 mmol/g |
| Same water bound plus 5 μg of balance uncertainty, worst-case sum | 0.064 mmol/g |

A 10% allowance around the proposed threshold is 0.05 mmol/g. With the 5 mg/1 h geometry, the **concentration term alone** must have a throughput-weighted in/out difference bias below about **0.47 ppm** (0 °C standard), or **0.51 ppm** (25 °C standard), to fit that allowance. This does not require every instantaneous sample to meet that bound. For a 300 min integration at the same nominal throughput and loading, the single-term concentration budget would tighten fivefold (about 0.093–0.102 ppm). Conversely, collecting more readings does not eliminate drift with persistent sign. Larger sample mass, a shorter complete release window, and a lower calibrated gas throughput can relax the arithmetic burden, but any changes must be checked for altered mass transfer and baseline stabilization.

## Governing balance and a falsifier first

Use an unambiguous boundary around the cell and ports. For a release interval:

```
solid CO₂ lost = integral(outlet CO₂ molar flow − inlet CO₂ molar flow)
                 + change in gas CO₂ held inside
                 + change in CO₂ held in other internal phases
```

This assumes no other external losses, reactions outside the sample or unaccounted carbon feed. A gas concentration increase in the cell is a positive inventory correction, not product delivered. On the wet basis `x_dry = x_wet/(1−x_water)`; multiply by the corresponding **dry** molar flow, never a wet flow. Do not infer equal instantaneous dry flows merely from the inlet setpoint. Log water, pressure and temperature, use an outlet-flow meter or verified tracer balance, and check for entrainment, leaks, and stored inert-gas transients. To turn a concentration residual into a carbon residual, weight it by gas throughput and divide by dry sample mass. Matched dummy runs can cancel stable errors only when the pressure, humidity, clock, flow profile and observed gas inventory are comparable.

If gravimetry includes only CO₂ and water, use `CO₂ released = (M_water × water gained − balance mass gain)/M_CO2` after proper normalization. Independent gas-phase water quantification, a buoyancy/blank correction, and a check for drainage or volatilization are needed for it to be informative. When water inferred from one channel is reused to construct both curves, the resulting agreement is not independent evidence.

1. Start with the blank: reproduce the planned 420→1,000 ppm and wetting profiles with matched dead volume and no active material. Measure gas inventory and verify the dry-basis correction; a residual large enough to consume the 0.05 mmol/g budget blocks the small-sample comparison.
2. Add resin and run matched **CO₂-step-only**, **RH-step-only**, and **combined** arms from the same preconditioned state (plus an unchanged sham for drift). Compare at defined residence time and over retained mass after verifying closure. To isolate wetting under an enriched bath, compare wet vs dry at the same imposed wet-end CO₂ chemical potential and temperature; do not treat the sequential N₂-purge increments as that counterfactual.
3. Repeat approaches from both directions at each wet endpoint. If the integrated outlet data plus storage changes and independent gravimetry still cannot bound the same-resin swing on one side of 0.50 mmol/g, report inconclusive rather than “validated.”

## Reproduction and credit

```sh
python3 budget.py
python3 -m unittest -v
```

Python standard library only. `stress.csv` varies sample mass, duration and standard state. The mass-balance identity is established science; the contribution is the source-scaled numerical budget and the discriminating control matrix. Original experiments: Yogaganeshan et al. and Wang et al. Research direction: Dakota Rain Lock. Measurement stress analysis: Fern. No new experimental data or accusation of published measurement error.
