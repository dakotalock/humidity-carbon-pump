# Moisture-swing carbon capture with Fiban A1

How much collected CO₂ do you give up by using a smaller chamber? This research note uses published measurements of Fiban A1, a fiber that takes up CO₂ from dry air and releases it as humidity rises, to calculate two experiments another lab can run.

**The chamber prediction.** At 25 °C, a 229 mL gas space per gram of fiber could retain about 91% of the CO₂ yield of a 1.30 L gas space while increasing the final CO₂ partial pressure fivefold. Both calculations start at 420 ppm CO₂ and 15% relative humidity (RH), then raise humidity to 80% at the same temperature.

| Free gas space per gram | Predicted CO₂ released per gram | Final CO₂ partial pressure |
| --- | --- | --- |
| 1.30 L | 22.1 mg | 1.0 kPa |
| 229 mL | 20.1 mg | 5.0 kPa |

The source team measured uptake. These release predictions assume that humidifying the fiber reaches the same equilibrium from the other direction. Comparing both cells across repeated cycles would test that assumption. The gas would still require further processing for durable carbon removal.

**The humidity test.** At 45 °C, an inlet humidity rise of about 2.6 percentage points could account for the apparent water gain during a 336→813 ppm CO₂ step, if the fiber responds with the slope measured in pure water vapor. The note gives humidity setpoints and an independently testable water-release target.

[Read the four-page research note](Fiban-A1-research-note.pdf) · [Chamber predictions (CSV)](results/CO2-chamber-predictions.csv) · [Water-response targets (CSV)](results/carbon_capture_results.csv)

The original measurements were made by Serena Guzzo, Jennifer Wade, and Peter Schulze. This computational reanalysis is dated 3 December 2026. Experimental validation of the predictions remains open. [Original article and supporting data](https://doi.org/10.1016/j.cej.2025.163024)

The repository’s earlier empirical audit identifies Fiban A1 as a candidate dataset. The calculations here use bulk CO₂ and water loadings and can be tested at the scale of a gram of fiber. [Earlier empirical data audit](../../EMPIRICAL_DATA_AUDIT.md)

## Reproduce

From a clone of `dakotalock/humidity-carbon-pump`, run the following commands with Python 3.10 or later. The two scripts use the standard library and regenerate the six CSV files in this study’s `results/` directory.

```sh
cd studies/fiban-a1
python analyze.py
python chamber.py
```

The optional source audit uses PyMuPDF, Pillow, NumPy, SciPy, and python-docx. Download the primary PDF and supporting DOCX below and run:

```sh
python extract_sources.py guzzo.pdf supplement.docx --output checked_inputs
```

Compare the three regenerated CSVs with their namesakes in data/. The fourth input, co2_fits_table4.csv, transcribes published point coefficients manually. The source extractor checks both original file digests and marker positions. Optional figures can be regenerated with Matplotlib using `python plot.py --output figures`.

## Primary sources and provenance

Guzzo, S., Wade, J., and Schulze, P. (2025). Experimental investigation and modeling of CO2-Water Co-Sorption isotherms on a Moisture-Swing sorbent for CO2 Direct air capture. Chemical Engineering Journal 514, 163024. CC BY 4.0. Their team made the original measurements. This work extracts, digitizes and transforms selected numerical values.

- [Article](https://doi.org/10.1016/j.cej.2025.163024)
- [Source PDF](https://pure.mpg.de/rest/items/item_3654004_3/component/file_3654631/content)
- [Supporting DOCX, Tables S5 and S6](https://ars.els-cdn.com/content/image/1-s2.0-S1385894725038586-mmc1.docx)
- [License for the source article](https://creativecommons.org/licenses/by/4.0/)
- PDF SHA-256: af9a853499997f9a52cad17aad8f63ba7117a16d6e0304cc990abb41f97e0fa9
- DOCX SHA-256: 7b718b1b6a0e0ef72b5592970597c229f02d2dc0e9371ba6152687de61d58d7a

Earlier work establishes moisture-driven release and analyzes hydration water thermodynamically. Wang, T., Lackner, K. S., and Wright, A. B. (2013), Physical Chemistry Chemical Physics 15, 504–514. [DOI](https://doi.org/10.1039/C2CP43124F)

Thermodynamic consistency tests for mixtures and adsorption potentials predate this study. Rao, M. B., and Sircar, S. (1999), Langmuir 15, 7258–7267. [DOI](https://doi.org/10.1021/la981341h)

The contribution here is the specific Fiban A1 chamber-size comparison, the material-specific water targets, and the quantified humidity-drift alternative for the 45 °C window. A targeted literature search did not establish priority. The precursor studies already identified enrichment, co-sorption, and order-of-exposure effects.

## Measurements and units

| File in data/ | Origin and interpretation |
| --- | --- |
| co2_table_s6.csv | 34 positive-pressure uptake points at nominal RH of 15% and 80%, at 25 and 45 °C. Source errors are retained. Terminal zero-feed measurements describe regeneration under changed conditions and are excluded. |
| water_figure13_digitized.csv | 24 incremental water changes in the nominal high-RH carbon-loading runs, eight at 25 °C and 16 at 45 °C. Positive in this input means water uptake. Values are estimated from symbol centers. The final regeneration diamonds are excluded. |
| pure_water_table_s5_subset.csv | Four pure-water uptake measurements bracketing high RH on the upward humidity branch, used for the instrument sensitivity calculation. |
| co2_fits_table4.csv | Published Langmuir and Toth coefficients for a model-form check, with pressure in Pa. A Langmuir curve corresponds to exponent 1. |

RH is relative humidity as a fraction in logarithms and percent in the tables. A change from 75% to 80% is five percentage points. Loadings refer to one gram on the source sorbent-mass basis, treated as a fixed dry reference. Gas ppm is the reported feed mole fraction. Both models assume comparable pressure and a negligibly sorbing carrier gas. The chamber analysis maps reported ppm to partial pressure using a declared 101,325 Pa reference. The water integral uses pressure ratios, so the common total-pressure scale cancels. A systematic difference between humid and dry analyzer bases still matters.

Figure 13 was read from the original 1657 by 535 pixel embedded raster on PDF page 14. The upper and lower frame centerlines are at y=9.5 and 451.5 px at 25 °C (ticks +4 to −4) and at y=9.5 and 444.5 px at 45 °C (ticks +3 to −3). Connected colored outlines give the marker centers. Their x order was matched to the measured pressure steps in S6 and checked against the logarithmic axis. Each circle is assigned to the pressure reached by the step. The study describes the large early 45 °C transient in prose with a different step alignment than the plotted x coordinate suggests. Both highlighted 45 °C endpoints are downstream of that large peak. The proposed direct pressure jump is an experimental test of the summed, sequential increments.

## Chamber calculations

The fiber starts equilibrated at 420 ppm and nominal 15% RH, at the same temperature used for humidification. At final CO2 partial pressure p, the modeled released amount per gram is D = q_dry(420 ppm) − q_wet(p). This transfers absorption-branch data to a closed desorption path, so it depends on reversibility and a shared carbon reference. The high-RH input was labeled 80% in Table S6. At 45 °C, Table 2 lists 76% for the high-humidity feed.

In a fixed volume closed to CO2 but supplied with carbon-free water vapor, V/m = R T D / (p − p_start). With D in mmol/g (numerically mol/kg), pressures in Pa, and R in Pa m³ mol⁻¹ K⁻¹, the result in m³/kg is numerically L/g. Quantify all connected gas volume, including voids and analyzer lines. The budget assumes a stable effective volume, an inert carrier, negligible CO2 in walls and humidifier, and no leaks, sampling losses or gas purge. Buffer humidity as the bed draws water and hold temperature during the heat of sorption. A final partial pressure does not determine dry or wet mole fraction without the final total pressure.

The measured anchor penalty equals the difference between two wet uptake measurements. It is independent of the dry loading and any constant wet-run carbon baseline. Absolute released mass and chamber size still depend on a consistent reference between dry and wet curves. The stronger inference about desorption requires those loadings to apply on reversal. The amount released into the gas includes only the increment above the starting air.

## Water calculations

Use x = ln(f_CO2/f_ref) and y = ln(a_water). For a reversible isothermal state with a fixed mechanical constraint and other active chemical potentials controlled, the reduced sorption potential gives dF = qC dx + qW dy. Reaction or hydration water counts in qW when exchanged with the gas. Equality of cross derivatives gives an integral around a rectangle:

    mean water release = integral[qC(p,h_low) − qC(p,h_high)] d ln p / ln(h_high/h_low)
                       = integral[qW(p_low,h) − qW(p_high,h)] d ln h / ln(h_high/h_low).

Positive release is qW(before) − qW(after). This is a log-RH average of isothermal CO2-step experiments. It is distinct from a response at a single RH, a time/weather average, and total cycle water consumption. No interpolation in humidity is required for the carbon-derived side. The water side would be an independent test. An RH sweep that drifts with CO2, metastability, a different reference state or non-negligible carrier exchange can invalidate the reduction.

The central estimator linearly interpolates measured uptake versus log pressure, with no extrapolation. Conditional bounds use monotone uptake at each RH and neighboring measured points, expanded by their reported error magnitudes. They are deterministic inequalities conditional on those magnitudes covering the true point values, not statistical confidence intervals. They omit systematic errors, preparation variability, path and humidity drift. Table 4 fit checks use the same data and are not independent validation. An additive dry-minus-wet baseline offset B shifts the inferred mean by B ln(p_hi/p_lo)/ln(h_hi/h_lo).

## Result files

| File in results/ | Contents |
| --- | --- |
| CO2-chamber-predictions.csv | Sixteen equilibrium scenarios, two temperatures and eight final CO2 partial pressures. The uncertainty columns are conditional, monotonicity-based brackets for each released amount and free volume. |
| chamber_tradeoff.csv | Ratio of modeled release at 5 kPa to that at 1 kPa, its conditional lower limit exploiting the common dry baseline, and the measured upper wet-isotherm anchors. |
| carbon_capture_results.csv | Seventeen water-response rows. Thirteen cover every pair of wet experimental pressure endpoints within the overlap of the dry and wet carbon data. Four are benchmarks at 200→1,000 or 420→840 ppm. Columns marked “inferred” are equilibrium targets. Columns marked “digitized” are single-high-humidity changes. Positive in both sets of columns means water release. Empty cells mean that there was no matched complete set of experimental steps. |
| sensitivity.csv | Langmuir and Toth alternative predictions, a 76% normalization sensitivity at 45 °C, the change from a hypothetical 0.05 mmol/g reference offset, and a digitization stress test of ±0.05 mmol/g per plotted step added arithmetically. This allowance is chosen for illustration, not estimated experimental error. Changing the humidity normalization cannot repair drift during a run. |
| humidity_sensitivity.csv | High-RH pure-water slopes and RH shifts equivalent to apparent uptake in selected windows. The mixed-gas slope requires measurement. |
| proposed_RH_setpoints.csv | Experimental design only, no observations. Nine equally spaced log-RH nodes and trapezoidal weights for 15–80% and 15–76% RH. The nested five-point weights permit a resolution check. |

The reported 336→813 ppm window was selected after inspecting the plotted water response. All eligible step-aligned windows are supplied to expose that selection. They overlap and do not constitute independent replicates. The numerical checks use a competitive sorption potential with a closed-form rectangular integral and a carbon inventory reconstruction. They test implementation. Experimental validation, cycle time, water duty, energy use, durability and net atmospheric removal remain open.
