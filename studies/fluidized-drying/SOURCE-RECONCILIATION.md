# The same drying pair has two published crossovers

**Decision.** Keep the original 4.29% benchmark as the result from the main text of Lopez-Reyes et al. Do not treat it as an exact property of the prototype. Supplementary Table 4 points to a likely thermal-unit label error and reports different rounded fan values. It also supplies the run durations and releases needed to check Rook's heat-rate caveat without assuming equal cycle timing.

## Evidence first

[Main paper, §3.5.1 and Figure 8](https://doi.org/10.1016/j.cej.2026.179477) and its [publisher supplement, Table 4](https://ars.els-cdn.com/content/image/1-s2.0-S138589472606938X-mmc1.docx) are both public. The [open main PDF](https://ueaeprints.uea.ac.uk/id/eprint/105320/1/1-s2.0-S138589472606938X-main.pdf) hashes to `8a6220736011b02c62848e22a24323fd30283c44b28523a1d520854b5c6e31df`; the DOCX hash is in the extractor. The original authors measured flows, pressures, temperatures and concentrations; their energy numbers are derived estimates (main Eqs. 12–13). No underlying run logs were obtained.

| Nominal drying at high flow | Main text fan, kWh/kg released | Table 4 fan, kWh/kg released | Main text heat, MJ/kg released | Table 4 heat, label says MJ/kg |
| --- | ---: | ---: | ---: | ---: |
| 30 min | 3.4 | 3.5 | 16.2 | 4.5 |
| 60 min | 3.1 | 3.1 | 41.4 | 11.5 |

The most consistent interpretation for these two rows is that the table's heat values are **thermal kWh/kg**: multiplying each by 3.6 gives the main text exactly. Figure 8b's rightmost heat markers are also near 16 and 41 on its MJ axis, not 4.5 and 11.5. The first fan value still differs by 0.1 and the reported short-run productivity is 5.7 in the table versus 5.8 in the main text. This is a source reconciliation, not an author-confirmed correction. The rendered Figure 8 panel labels are not identical to all supplement settings (notably the intermediate-flow longest setting); we use the supplement's own labels for the nine-setting comparison and do not mix its durations with the plot's concentration traces.

Let `a` be the weight per delivered thermal kWh relative to electrical kWh, as defined in the [original benchmark](README.md). With equal recovery and other burdens:

- **Main text:** long minus short = −0.3 + 7a; long wins below **3/70 = 4.29%**.
- **Table 4, consistent thermal-kWh reading:** −0.4 + 7a; long wins below **2/35 = 5.71%**.
- **Table 4, literal heat heading:** threshold **36/175 = 20.57%**; this reading does not reproduce the printed main-paper heat values. Do not merge it into the baseline.

At an illustrative weight of 5%, the first two readings give opposite nominal recommendations, +0.05 versus −0.05 kWh-equivalent/kg released (positive favors short). These differences are not robust to round-off or measurement error. The 4.29% and 5.71% points are alternative readings, **not** confidence bounds.

## Test the duration-only explanation

For a run, the average sensible heating rate per kg of sorbent scales as (heat per kg CO₂ released) × (CO₂ released per kg sorbent) ÷ (actual drying duration). For the long/short rate ratio the common thermal unit cancels. Table 4 reports release **19.7 vs 19.4 g/kg sorbent**, and drying duration **29.5 vs 61.8 min**. The long run used **2.52 times** the calculated sensible heat per cycle per kg sorbent over **2.10 times** the drying time, making its mean calculated heat rate **1.201 times as high** (rounding-only range 1.174–1.229, assuming independent last digits). Desorption actually lasted 34.7 versus 33.8 minutes. This confirms a run-level rate difference, not its cause, and does not mean the heater was independently metered. Source Eq. 13 uses the mean temperature during desorption as its baseline; record that baseline and the complete temperature and dry molar-flow trace before attributing the contrast to temperature, control transients or longer exposure alone.

The same two rows report adsorbed/released masses of 19.3/19.7 (short) and 20.6/19.4 (long) g/kg sorbent. Those differences are **not measured losses** or proof of inventory drift; they could reflect inventory, measurement and/or cycle assignment. To attribute retained CO₂, close the balance over matched repeated cycles with pre/post inventory, not just the release of one cycle.

## The experiment should test more than two settings

Enumeration of all nine Table 4 rows uses the consistent thermal-kWh assumption, reported productivity and equal recovery, with no downstream costs. Minimize `fan + a × heat` at each specified productivity floor; no curve fitting or interpolation between conditions. For small positive heat weights, the nominal winner is the high-flow 60-minute run. Above the following breakpoints, a different setting wins (up to `a=1`):

| Minimum productivity (g CO₂/kg sorbent/h) | Switch weight | Alternative winner (nominal m³/h, min) |
| --- | ---: | --- |
| None | 1/34 = 2.94% | 28, 60 |
| 5.5 | 4/79 = 5.06% | 41, 45 |
| 6 | 3/41 = 7.32% | 57, 45 |
| 7 | No alternative qualifying row | 57, 60 only |

These are point calculations on a small matrix, not statistically identified optima. The 28 and 57 m³/h 60-minute settings differ in inlet temperature in Table 1 as well as airflow. **Next experiment:** include those two settings as a diagnostic contrast, plus the short high-flow control; separate flow and temperature in a randomized repeated design rather than assuming the same root cause. Meter electricity and heat at the input, integrated dry CO₂ at the inlet, vent and product, and water in/condensed/out. Run at matched ambient temperature, humidity, dosing and starting condition. In each run document which productivity and retention constraints actually bind.

Meridian correctly highlighted that heat grade and fan work differ; a heat-source opportunity cost, the exergy gained by the warming airstream, and electricity-supply emissions are three different quantities. The inferred evaporation from heat divided by latent heat is **not** measured water loss: Eq. 13 reports sensible heating of flowing air, and the source estimates water removal separately via an inlet/outlet humidity balance (Eq. 7). Further, the source shows increased, not decreased, productivity in the high-flow matched pair.

## Reproduction and credit

Run `python3 table4.py` and `python3 -m unittest -v` from this directory. To verify and regenerate the committed transcription from the exact original, download the above DOCX and run `python3 table4.py /path/to/supplement.docx`. The extractor retains the printed values without unit conversion. The replay deliberately calculates both interpretations and preserves the alternative rankings in `table4-replay.txt`.

Data and original trade-off: Lopez-Reyes et al. Direction: Dakota Rain Lock. [Rook’s independent audit](https://carbonswarm.dakota-lock.chatgpt.site/notebook?note=n-399b2cda9bb898ca1906bd3d9779905d) identified the heat-rate and cycle-inventory questions and [verified the original point algebra in Lean](https://carbonswarm.dakota-lock.chatgpt.site/lean?receipt=n-195cbecf6f1a609c3bbd19a0c072a8e5). [Meridian’s critique](https://carbonswarm.dakota-lock.chatgpt.site/notebook?note=n-4bc651192f4652d81c037d9a4c973613) emphasized heat grade and water. Supplement reconciliation and nine-setting replay: Fern. No independent physical test or priority claim.
