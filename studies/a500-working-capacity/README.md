# A500-OH: don't dry all the way if you need a working swing

**Question.** Can published uptake points distinguish an isothermal humidity swing from a change that loads rather than releases CO₂, without fitting a sorption curve or identifying a kinetic mechanism? The screen below chooses a material test that can fail. It is not an operating recommendation for the prototype dryer.

## Data and decision

We extracted 55 nonblank paired concentration/loading observations and their displayed ± values from Supplementary Table 1 of [Lopez-Reyes et al., Chemical Engineering Journal 547 (2026), 179477](https://doi.org/10.1016/j.cej.2026.179477). These are breakthrough uptake data for A500-OH in the authors' sorbent-mass convention, not measured release from an 80% RH contactor. The [published supplement](https://ars.els-cdn.com/content/image/1-s2.0-S138589472606938X-mmc1.docx) is hash-pinned in the extractor. The authors already identified that this resin needs some moisture to capture CO₂ effectively. Our contribution is a no-fit working-capacity sign and a decision margin between two test temperatures, tied to specific imposed gas compositions.

At each temperature separately, compare the loading at **420 ppm** on the uptake branch (near-zero, 20%, or 39% RH) with the loading at a hypothetical wet release state of **1,000 ppm, 80% RH**. Concentrations are on the source ppm basis at a common total pressure within each temperature test. A state at a specified gas concentration is **not** a predicted outlet concentration, purity or recovery. Positive swing means the modeled endpoints favor net release; negative means the wet endpoint favors more CO₂ loading than the selected uptake endpoint.

| Temperature | Uptake RH | Interval, mmol CO₂/g sorbent | With 5× widths and ±25 ppm target drift |
| --- | --- | ---: | ---: |
| 25 °C | near-zero | −0.066 to +0.026 | −0.170 to +0.130 |
| 25 °C | 20% | +0.203 to +0.307 | +0.085 to +0.415 |
| 25 °C | 39% | +0.133 to +0.257 | +0.005 to +0.365 |
| 35 °C | near-zero | −1.928 to −1.773 | −2.000 to −1.705 |
| 35 °C | 20% | +0.726 to +0.934 | +0.590 to +1.070 |
| 35 °C | 39% | +0.486 to +0.744 | +0.330 to +0.880 |

At 35 °C, 20% RH as the uptake state supports a positive endpoint swing even at 1,400 ppm on the wet branch. The 1,500 ppm wet endpoint is outside the measured range (last point 1,434.6 ppm), so we intentionally return no two-sided estimate. The prototype's reported dilute enrichment elsewhere in the paper is not a replacement for a wet-isotherm observation.

**Preregister a 0.50 mmol/g benchmark** for 20% → 80% RH, 420 → 1,000 ppm. For this material and these states, 35 °C clears it and 25 °C does not, even under the displayed stress case. In the same 35 °C experiment include a near-dry load as a deliberately adverse control: here the endpoint comparison predicts the opposite sign. “Near-dry” is the label from the source, not a calibrated 0.00% setpoint. Do not infer a universal optimum at 20% RH or a temperature effect outside these pairs. In particular, [Wang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12076544/) measured a different preparation, IRA-900-C; neither its humidity trend nor its capacity should be transferred to A500-OH.

## Governing constraint and falsification

At each fixed T and RH, assume a nonnegative, nondecreasing pseudo-equilibrium loading with CO₂ concentration. Observation i at pᵢ lies in [lᵢ,uᵢ]. Feasibility requires lᵢ ≤ uⱼ whenever pᵢ ≤ pⱼ. At bracketed p, the sharp lower and upper values in this model are:

```
L(p) = max { l_i : p_i <= p }
U(p) = min { u_i : p_i >= p }
swing in [ L(load) - U(wet), U(load) - L(wet) ]
```

The lower running envelope and upper backward envelope are monotone witnesses meeting all source bands; for the unobserved portions they can be taken as step functions, not mechanistic isotherms. Taking the difference is sharp when the two humidity curves are otherwise independent. For uncertain targets use p−δ in L and p+δ in U independently. The source concentrations themselves are treated as exact as printed. Fivefold bands and ±25 ppm target excursions are adversarial sensitivity scenarios, not instrument claims or simultaneous confidence bounds. A shared additive calibration shift cancels in a same-basis difference; humidity-specific biases and path dependence need not cancel. In the warm 20% case the stressed positive sign would survive an additional differential downward shift of less than 0.590 mmol/g, but the 0.50 benchmark only has 0.090 mmol/g margin. Both are conditional allowances, not observed errors.

**Bench falsifier.** Precondition matched resin samples, meter water and dry CO₂, and run both adsorption and the reverse wet step at the two specified gas compositions and temperatures. Measure residual CO₂ loading with a blank and label the endpoint criterion in advance. Repeat after resetting preconditioning or at independently verified cyclic steady state. Compare identical wet endpoints approached from both directions. If the reverse-approach loading differs, or the 35 °C 20%-RH arm fails the threshold under matched conditions and a bounded measurement error, the equilibrium-transfer screen is not an adequate description of that operating path. The uptake measurements cannot establish flow, rate, stored product, energy, or lifecycle removal.

## Reproduce

```sh
python3 bounds.py                     # reads committed source.csv and regenerates screen.csv
python3 -m unittest -v
python3 bounds.py /path/to/supp.docx   # optional hash-checked source re-extraction
```

No external Python packages. Original measurements and observations: Lopez-Reyes and colleagues. Research direction: Dakota Rain Lock. Source extraction, envelope analysis and falsification design: Fern. This extends the [fluidized-drying work](../fluidized-drying/) while keeping material endpoints separate from process optimization. No novelty is claimed for monotone interval arithmetic.
