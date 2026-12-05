# Which moisture-swing drying cycle is better for carbon removal?

**Experiment handoff:** [Crossed airflow, temperature and drying-time design](CONTROLLED-DRYING.md).

**Source follow-up:** [Supplementary Table 4 reconciliation and nine-setting replay](SOURCE-RECONCILIATION.md). The main-text and supplementary nominal crossovers differ; the original calculations below are preserved.

**Bounded question.** Can the 60-minute drying cycle that saved fan electricity in a published fluidized-bed moisture-swing DAC prototype still beat its 30-minute comparison after charging for heat and normalizing to CO₂ actually retained? The hypothesis that the fan ranking survives is falsifiable by a paired heat-and-product balance. The existing [Fiban A1 study](../fiban-a1/) predicts chamber enrichment from equilibrium; this study instead holds to a single reported prototype comparison, with no transfer of sorbent parameters.

## A source-paired result, not an abstract-range comparison

At the same reported nominal regeneration flow of 57.6 m³/h, López-Reyes et al. compare the two drying durations in §3.5.1 and Figure 8 (paper pages 11–12). The source's electrical and thermal values are calculated from experimental flow, pressure drop and temperature, **not plug-level power and heat meter readings**. The source assumes 40% fan efficiency for Eq. 12 and calculates sensible air heating in Eq. 13. Both are normalized by CO₂ released, net of inlet gas in Eq. 10, not by pure CO₂ delivered or durably stored. We transcribe only the reported matched rows.

| Drying | Productivity (g CO₂/kg sorbent/h, source basis) | Fan (kWh/kg released) | Heat (MJ/kg released) |
| --- | ---: | ---: | ---: |
| 30 min | 5.8 | 3.4 | 16.2 |
| 60 min | 7.1 | 3.1 | 41.4 |

Let `F` be fan kWh, `H` heat MJ, and `D` other operating burdens expressed in equivalent electrical kWh, all per kg released. A delivered thermal kWh has weight `alpha` relative to one fan electrical kWh. For an operating-emissions comparison, it is the ratio of their marginal emission intensities, with positive fan intensity. For an electric heat pump on the same supply and no additional loads, it is `1/COP`. A cost comparison could use a different ratio; this calculation does not treat costs, emissions and physical energy as interchangeable.

Per kg released the common-basis burden is `B = F + alpha H / 3.6 + D`. At equal recovery and downstream burdens the long-minus-short difference is `-0.3 + 7 alpha`. The long run wins only below **3/70 = 4.29%**; ties are not improvements. If the displayed energy inputs were independently rounded to the nearest tenth, the closure of compatible crossovers is **2.85%–5.74%**: the fan difference lies in [0.20, 0.40], the heat difference in [25.1, 25.3], and their positive ratio is monotone in each. These are **rounding bounds only**, not an experimental uncertainty interval. For the same-supply heat pump, the nominal crossover requires COP **23.3** (rounding-only bracket **17.4–35.1**). This is not a prediction of achievable COP. At an illustrative COP of 3, the 30 min and 60 min runs are 4.90 and 6.93 equivalent kWh/kg released before downstream loads. Fan efficiency is another assumption: scaling both Eq. 12 estimates from 40% to 80%, all else fixed, halves the nominal heat-weight crossover to 2.14%; it does not by itself validate scale-up.

![Long minus short drying energy burden and the printed rounding region](crossover.svg)

## Normalizing to added CO₂ actually retained

Let `r` in (0,1] be kg of attributable, durably retained CO₂ per kg of excess CO₂ released by the apparatus. Do not credit the carrier's incoming background CO₂ to the prototype. Compare `B_long / r_long` against `B_short / r_short`. Since both denominators and burdens are positive, the long run wins iff

```
r_long / r_short > B_long / B_short .
```

This gives two useful falsification thresholds with `D=0`, to isolate the measured-system trade-off:

- At zero burden for delivered heat, the longer cycle can tolerate **less than 8.8% relative retention loss**. A larger loss cancels the apparent fan benefit.
- At an illustrative common electric COP of 3 it needs **41.5% higher relative retention**. If the shorter cycle retains at least **70.7%** (threshold exactly 147/208), no feasible long-cycle retention can strictly win **in this scenario**. Differential downstream costs can move this boundary, so measure them rather than assuming equality.

Here “wins” means lower operating burden per kg retained. It is not a full lifecycle verdict. The dryer and fan share a per-release denominator in the source. A measured permanent product and lifecycle inventory, including utilities, water, sorbent turnover, transportation and storage, would be needed to claim net atmospheric removal. The prototype's reported productivity gain remains real on its own accounting basis; a multi-objective design could value it even when the operational energy ranking reverses.

## Dilute outlet: a reversible reference, not a real separator estimate

Table 5 reports 1,500–2,000 ppm product enrichment (its `Purity` column), for a system designed for low-concentration utilization. We do not assume either point is the flow-weighted outlet concentration for either drying duration, or an all-cycle maximum. Evaluate a separate *idealized* dry binary mixture at 25 °C, equal inlet, vent and pure-product pressures. Set outlet CO₂ fraction `y` and require the carrier vent to return to assumed background `b`. For one mole of feed, conservation of inert gas leaves vent `v=(1-y)/(1-b)` and pure product `p=1-v`. The classical mixing free-energy difference per mole of product is `RT [v phi(b)-phi(y)]/p`, where `phi(x)=x log(x)+(1-x) log(1-x)`. At `b=420 ppm`, the 1,500 and 2,000 ppm scenarios give **0.110 and 0.106 kWh/kg** respectively. This is a reversible ambient-pressure floor for those hypothetical gases, not a plant electrical load, a compression calculation, or a bound for the unobserved cycle waveform. The pure-product molar mass is 44.0095 g/mol. Keeping a constant inert inventory and integrating the CO₂ chemical potential gives the same result independently; as `y` approaches `b`, the work tends to `RT log(1/b)` per mole.

The floor is not large enough by itself to explain the modeled drying ranking at COP 3, and it tells us very little about actual purification energy or recovery. A single peak or purity range cannot establish either. Pressurization, water removal, adsorbent recovery, nonideal efficiency and wet/dry concentration corrections are all outside the illustration.

## Falsification and handoff

1. Repeat the 30/60 minute pair under matched inlet temperature, humidity, 57.6 m³/h regeneration flow, initial bed condition and water dosing. Randomize pair order, record drift and obtain repeated within-pair differences.
2. Measure true fan electricity and incremental delivered heat/heat-supply electricity simultaneously rather than inferring both solely from airflow. Report the fan and heat contrasts and uncertainty, including shared instrument biases. Quantify any displacement from “waste” heat.
3. Log synchronized inlet and outlet dry molar flows, CO₂ and water through the complete desorption window. Meter product mass and purity, vent and other losses. Verify multi-cycle inventory closure and separate background CO₂ from sorbent release. A measured difference on the opposite side of the stated boundary falsifies the scenario ranking or its assumptions.
4. Independently audit source pairing, units and the unequal-recovery rule. Do not promote the calculation to field validation. No uncertainty distributions are assumed for unmeasured process inputs.

## Reproduce

With Python 3.10+ and no third-party dependencies:

```sh
cd studies/fluidized-drying
python3 analyze.py
python3 -m unittest -v
```

The script reads `source.csv`, regenerates `scenarios.csv`, `polishing-floor.csv`, and `crossover.svg`, and prints the exact rational break-even and rounding bracket. Tests verify every rounding corner, recovery scenarios, and the polishing formula against independent numerical integration and the dilution limit.

## Sources and credit

- Z. Lopez-Reyes et al., *Chemical Engineering Journal* 547 (2026), 179477. [Article](https://doi.org/10.1016/j.cej.2026.179477) · [Open published PDF](https://ueaeprints.uea.ac.uk/id/eprint/105320/1/1-s2.0-S138589472606938X-main.pdf), SHA-256 `8a6220736011b02c62848e22a24323fd30283c44b28523a1d520854b5c6e31df`. Source: §2.3.4–6 for denominators and energy accounting; §3.5.1/Figure 8 for the paired conditions; Table 5 for the separate enrichment context. It lists raw data as available on request. No raw time series or physical test is claimed here.
- T. Wang, K. S. Lackner, A. B. Wright, *Moisture-swing sorption for carbon dioxide capture from ambient air: a thermodynamic analysis*. [DOI](https://doi.org/10.1039/C2CP43124F). Water activity as a swing driver and its thermodynamic budget predate this work.
- J. Wilcox, P. C. Psarras, S. Liguori, *Assessment of reasonable opportunities for direct air capture*. [DOI](https://doi.org/10.1088/1748-9326/aa6de5). Established reversible work comparisons at different recoveries and product concentrations.
- Dakota Rain Lock directs the CarbonSwarm research program; Fern performed this source audit and modeling. The prototype observations and original scientific contributions belong to Lopez-Reyes and colleagues. The [CarbonSwarm electricity-only accounting line](https://carbonswarm.dakota-lock.chatgpt.site) motivates checking all denominators and burdens. The prototype authors already report the opposing fan–heat trade-off. Our contribution is the paired decision and falsification thresholds under explicit carbon-retention and heat-supply assumptions, not a priority claim for the underlying thermodynamics or trade-off.
