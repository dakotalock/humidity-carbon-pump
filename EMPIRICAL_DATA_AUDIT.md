# Empirical Data and Physical-Applicability Audit

**Audit date:** 2026-08-08  
**Scope:** the sharp equilibrium water-displacement/carbon-swing inequality developed in this project  
**Status vocabulary:** `PROVED`, `EMPIRICALLY AVAILABLE`, `CONDITIONAL`, `NOT ESTABLISHED`, `FALSE INTERPRETATION`, `OPEN`

## 1. Executive verdict

**Verdict: REVISE before presenting the theorem as an empirical material bound.** Public paired CO2/H2O co-sorption measurements exist, including at fixed temperature and nearly or exactly fixed CO2 partial pressure while water activity is varied. The most directly reusable published source found is the CC BY 4.0 Fiban A1 study of Guzzo, Wade, and Schulze (2025). The most extensive fixed-temperature binary-equilibrium source found is Constant et al. (2025) for CALF-20, Al-fumarate, and CAU-10-H. Nguyen et al. (2024) provide a compact seven-row CALF-20 table that is particularly easy to audit.

However, none of these bulk loading datasets by itself supplies the microscopic or correlation-domain normalization needed to turn

\[
\beta\,\Delta\mu_W\,\Delta\langle W\rangle
\ge 4f\operatorname{artanh}(f),
\qquad
f=\frac{|\Delta\langle C\rangle|}{\operatorname{range}(C)},
\]

into a sharp material-ranking inequality. The left side is extensive in the chosen amount of sorbent, whereas the normalized carbon swing (f) is unchanged when independent copies are aggregated. A gram-scale use is therefore formally valid only after the random variables and system size are declared, but it is not scale-invariant and becomes arbitrarily loose as sample mass increases. The theorem is scientifically interpretable at the level of a specified switching unit, adsorption site, pore domain, or correlation volume. Existing equilibrium loading tables do not identify that unit without an additional physical model.

The theorem also **must not be described as a lower bound on process water use**. Its Δ⟨W⟩ is an endpoint difference in equilibrium sorbed-water occupancy. It is not makeup water, evaporative loss, water circulated through a contactor, transient water displaced during a CO2 step, or net freshwater consumption.

Recommended empirical posture:

1. retain the theorem as a rigorous equilibrium-information bound;
2. use published data only as a conditional consistency/scale illustration;
3. state the correlation-domain and exact-tilt assumptions prominently;
4. do not claim experimental validation, a universal material limit, or a water-footprint limit;
5. seek author-supplied paired loading tables and reuse permission before publication when the source is not CC BY.

## 2. What an empirical test actually requires

Let the equilibrium distribution at water chemical potential μ be

\[
P_\mu(dx)=Z(\mu)^{-1}
\exp[-\beta H_0(x)+\beta\mu W(x)]\,\nu(dx),
\]

with the carbon chemical potential, temperature, reference Hamiltonian, state space, and reference measure fixed. The exact identity and the observable corollary require the following.

| Requirement | Empirical meaning | Typical status in published isotherms |
|---|---|---|
| Same (T) | identical temperature at both humidity endpoints | Often available |
| Same carbon chemical potential | fixed CO2 fugacity/partial pressure, not merely fixed total pressure | Sometimes available; often only approximately |
| Water activity known | use (a_W), with ideal-vapor approximation βΔμW = ln(a2/a1) at fixed (T) | RH normally reported; confined-phase activity remains model-dependent |
| Common state space and (H_0) | humidity changes only the field conjugate to water occupancy | Rarely demonstrated; swelling and phase changes are common |
| Equilibrium and path independence | adsorption/desorption histories reach the same state | Often not demonstrated; hysteresis/order effects occur |
| Joint endpoint means | paired CO2 and H2O loadings at each endpoint | Available in a small number of studies |
| Bounded carbon observable | justified “range(C)” for one declared unit | Usually not directly reported |
| Unit/correlation-domain size | site, cage, repeat unit, or independent domain to which (W,C) refer | Generally absent |
| Uncertainties | uncertainty in both loadings, RH/activity, temperature, and CO2 pressure | Incomplete in many tables |

At fixed (T), if the gas-phase water vapor is ideal and in equilibrium with the sorbent,

\[
\beta\Delta\mu_W=\log\frac{a_{W,2}}{a_{W,1}}
\approx \log\frac{\mathrm{RH}_2}{\mathrm{RH}_1}.
\]

This expression cannot use a nominal zero-humidity endpoint because μW diverges as (a_W\downarrow0). A finite measured lower activity is required.

## 3. A decisive scale obstruction

### Proposition 3.1 (replication makes the mean-range corollary non-intensive)

Let one switching domain have endpoint distributions (P_0,P_1), water count (W), bounded carbon observable (C), and carbon range (R_C>0). Form (n) independent copies, with

\[
W^{(n)}=\sum_{j=1}^n W_j,
\qquad
C^{(n)}=\sum_{j=1}^n C_j.
\]

Then

\[
\Delta\langle W^{(n)}\rangle=n\Delta\langle W\rangle,
\quad
\Delta\langle C^{(n)}\rangle=n\Delta\langle C\rangle,
\quad
\operatorname{range}(C^{(n)})=nR_C,
\]

so that (f_n=f_1), while

\[
J(P_1^{\otimes n},P_0^{\otimes n})=nJ(P_1,P_0)
=n\beta\Delta\mu_W\Delta\langle W\rangle.
\]

Consequently the lower bound

\[
n\beta\Delta\mu_W\Delta\langle W\rangle
\ge 4f_1\operatorname{artanh}(f_1)
\]

becomes progressively less restrictive as (n) increases.

**Proof.** Expectations and essential ranges add for independent copies of additive observables. Relative entropy is additive under product measures, hence so is Jeffreys divergence. The normalized mean swing (f_n) is the ratio of two quantities that both scale by (n). Substitution gives the displayed result. □

### Consequence

The inequality is correct for every declared finite system, but its sharpness is not invariant under arbitrary aggregation. Reporting ΔqW in mmol g⁻¹ and (f) from a bulk carbon capacity does not identify the theorem's natural unit. One must additionally specify, for example:

- one ion-exchange site with a stoichiometric carbon occupancy range;
- one MOF cage or crystallographic repeat unit;
- one statistically independent adsorption domain;
- a rigorously justified randomly selected site marginal;
- or a measured correlation volume.

Without such a normalization, bulk data can test sign and order-of-magnitude consistency but cannot establish a sharp material limit or rank sorbents fairly.

## 4. Candidate dataset matrix

| Source and system | Paired CO2/H2O endpoint loadings? | Fixed (T)? | Fixed (p_{CO2})? | Public numeric access | Reuse posture | Theorem-audit verdict |
|---|---:|---:|---:|---|---|---|
| Guzzo, Wade & Schulze (2025), Fiban A1 moisture-swing fiber | Yes, at 25 °C and 150 ppm for 15%/80% RH, assembled from CO2 isotherm points and water co-sorption experiment | Yes | Yes for the dedicated 150 ppm comparison | Main article CC BY 4.0; Table S5/S6 and Fig. 14 identified; raw data on request | Best reuse candidate with attribution; digitized values must be labeled as digitized | **Best direct moisture-swing candidate, but path/order effects challenge exact equilibrium tilt** |
| Constant et al. (2025), CALF-20, Al-fumarate, CAU-10-H | Yes; extensive binary equilibrium mapping | Yes, 30 °C | Fixed-CO2 slices appear selectable from mapped grid; verify exact SI rows before calculation | ACS article and official ACS Figshare SI; transient XLSX advertised | Article copyrighted; repository license must be checked per file. Recorded audit metadata indicated CC BY-NC 4.0 for SI, creating commercial-journal ambiguity | **Best extensive equilibrium grid; permission/licensing and switching-unit normalization remain** |
| Nguyen et al. (2024), CALF-20 | Yes; seven paired equilibrium loadings printed in Table 4 | Approximately, 22.2–24.2 °C | No: pure CO2 carrier plus water at fixed total pressure makes dry CO2 partial pressure vary with RH | ChemRxiv preprint openly readable; exact seven rows printed | CC BY-NC-ND 4.0 preprint; new analysis of facts differs from reproducing/adapting the work, but permission is prudent | **Excellent compact sanity dataset, not an exact fixed-μC theorem test** |
| Wilkins, Sawada & Rajendran (2020), zeolite 13X | Competitive binary loadings reported across RH; up to 98% CO2-loading reduction at ~74.4% RH | Yes, 22 °C | Competitive tests at 0.99 bar; exact feed composition grid must be checked in full paper/SI | Article/SI accessible through Springer to subscribers/free SI, but no open data license located | Copyrighted; request numeric data or permission | **Scientifically relevant, legally inconvenient, not moisture-swing chemistry** |
| Wang & LeVan (2010), zeolites 5A and 13X | True binary equilibrium at three water loadings | Yes, 0, 25, 50 °C | CO2 isotherms can in principle be interpolated to common (p_{CO2}) | Tables/figures in article | ACS copyright; no open data license located | **Strong foundational comparison; interpolation and permission required** |
| Lopez-Marques et al. (2026), IRA900 moisture-swing resin | CO2 isotherms versus RH and a separate pure-water model; simultaneous paired water loading under CO2 not established in the checked material | Yes | Yes for CO2 isotherms | Free ACS SI | Copyrighted ACS; paired water endpoint missing | **Useful for carbon-range/IEC modeling, insufficient alone for ΔW** |
| Young et al. (2021), binary-isotherm process models | Model-based rather than a new paired experimental loading table | Model-dependent | Model-dependent | Article/model equations | Check publisher terms | **Prior-art/model comparison only, not validation data** |

## 5. Detailed source assessments

### 5.1 Fiban A1: Guzzo, Wade, and Schulze (2025)

**Primary source.** Serena Guzzo, Jennifer Wade, and Peter Schulze, “Experimental investigation and modeling of CO2-Water Co-Sorption isotherms on a Moisture-Swing sorbent for CO2 Direct air capture,” *Chemical Engineering Journal* **514** (2025), 163024, [doi:10.1016/j.cej.2025.163024](https://doi.org/10.1016/j.cej.2025.163024). An author/publisher version is publicly hosted by the Max Planck Society and states a [CC BY 4.0 license](https://pure.mpg.de/view/item_3654004).

**Relevant measurements.** The article reports:

- single-component water isotherms at 25 and 45 °C, with values in its Table S5;
- CO2 isotherms at 15% and 80% RH at 25 and 45 °C, with values in Table S6;
- at 25 °C and 15% RH, a reported plateau near 0.82 mmol CO2 g⁻¹ by roughly 150–200 ppm;
- at 25 °C and 80% RH, much higher carbon partial pressure is required for saturation and the plateau is below about 0.4 mmol g⁻¹;
- dedicated water breakthrough experiments at 25 °C and 150 ppm CO2 for 15% and 80% RH, compared in Fig. 14.

Thus the study contains the right experimental coordinates for a two-endpoint pair: (T=25 ^\circ\mathrm C), (p_{CO2}=150\) ppm, and (a_W\approx0.15,0.80). The exact numerical pair should be taken from Tables S5/S6 and the underlying Fig. 14 data, not visually guessed from prose.

**Critical applicability problem.** The authors report that the inferred water loading can depend on whether water or CO2 is introduced first, and discuss apparently inconsistent water behavior under different experiment sequences. That is evidence of history dependence, kinetic trapping, or experimental-protocol dependence. Any of these can invalidate the assumed one-parameter equilibrium exponential family. This dataset is therefore valuable both as the closest direct moisture-swing test and as a possible falsification of the naive equilibrium interpretation.

**Reuse.** The article is CC BY 4.0, making attributed reuse and adapted plots substantially cleaner than for the other candidates. The paper says data will be made available on request. Before numerical publication, request:

1. Tables S5 and S6 in machine-readable form;
2. the numerical points behind Fig. 14;
3. equilibrium criteria and replicate uncertainties;
4. sample ion-exchange capacity and its uncertainty;
5. exact sequence of gas changes for each paired endpoint.

**Status:** `CONDITIONAL`. This is the recommended empirical illustration only if the protocol dependence is modeled or explicitly treated as a violation test.

### 5.2 CALF-20/Al-fumarate/CAU-10-H: Constant et al. (2025)

**Primary source.** Noëlie Constant et al., “Binary CO2/H2O Adsorption on CO2 Capture Metal–Organic Frameworks CALF-20, Al-Fumarate and CAU-10-H Using Microscale Dynamic Column Breakthrough,” *Industrial & Engineering Chemistry Research* **64** (2025), 1712–1729, [doi:10.1021/acs.iecr.4c03772](https://doi.org/10.1021/acs.iecr.4c03772). The [official ACS Figshare supporting-information record](https://acs.figshare.com/articles/journal_contribution/Binary_CO_sub_2_sub_H_sub_2_sub_O_Adsorption_on_CO_sub_2_sub_Capture_Metal_Organic_Frameworks_CALF-20_Al-Fumarate_and_CAU-10-H_Using_Microscale_Dynamic_Column_Breakthrough/28156393) should control file-level reuse terms.

**Relevant measurements.** The paper reports quantitative competitive equilibrium CO2 and H2O loadings at 30 °C. CALF-20 was mapped across multiple CO2 and water concentrations; Al-fumarate and CAU-10-H were tested under pure-CO2/water competition. This is the richest checked source for choosing a constant-(p_{CO2}), variable-water slice.

**Limitations.** These are physisorbent competition experiments for post-combustion capture, not a moisture-swing ion-exchange cycle. The mathematical theorem is indifferent to that distinction, but any claim about DAC moisture-swing chemistry is not. Further, MOF unit-cell occupancy and cooperative water clusters make the independent switching-domain normalization nontrivial.

**Reuse.** The journal article is ACS-copyrighted. The audit record for the supporting item indicated a noncommercial Creative Commons license, but the exact license attached to each file must be rechecked immediately before reuse. A commercial journal publication may not qualify as noncommercial. The safe path is to request written permission or author-supplied data under an explicit reusable license. This paragraph is a risk assessment, not legal advice.

**Status:** `EMPIRICALLY AVAILABLE` for paired equilibrium means; `NOT ESTABLISHED` for a sharp per-domain theorem test.

### 5.3 Compact seven-row CALF-20 table: Nguyen et al. (2024)

**Primary source.** Tai T. T. Nguyen et al., “Competitive CO2/H2O Adsorption on CALF-20,” *Industrial & Engineering Chemistry Research* **63** (2024), 3265–3281, [doi:10.1021/acs.iecr.3c04266](https://doi.org/10.1021/acs.iecr.3c04266). The corresponding [ChemRxiv preprint](https://doi.org/10.26434/chemrxiv-2023-f3rzv) is CC BY-NC-ND 4.0.

The preprint's Table 4 reports:

| T (°C) | total P (bar) | RH (%) | H2O loading (mmol g⁻¹) | CO2 loading (mmol g⁻¹) |
|---:|---:|---:|---:|---:|
| 22.2 | 0.97 | 13 | 0.137 | 2.95 |
| 22.5 | 0.97 | 18 | 0.22 | 2.93 |
| 24.2 | 0.97 | 23 | 0.45 | 2.90 |
| 22.7 | 0.97 | 32 | 1.07 | 2.51 |
| 23.1 | 0.97 | 47 | 2.08 | 2.00 |
| 23.1 | 0.97 | 72 | 7.85 | 0.26 |
| 22.5 | 0.97 | 87 | 9.01 | 0.03 |

These are unusually convenient paired measurements. They are **not**, however, an exact fixed-(p_{CO2}) test. Water vapor was added to a nominal pure-CO2 carrier at fixed total pressure, so the dry CO2 partial pressure decreases as water vapor pressure increases. Temperature also varies by about 2 °C. A theorem comparison would require fugacity correction and interpolation to common (T,p_{CO2}), with propagated uncertainty. Treating the raw rows as exact endpoints would confound both fields.

The CC BY-NC-ND license permits sharing the unadapted preprint under its terms but does not authorize adaptation of the licensed work. Numeric facts and independently generated analysis may be treated differently by applicable law; publisher/author permission remains the conservative path. Do not reproduce the source table's formatting or figures without checking rights.

**Status:** `EMPIRICALLY AVAILABLE` as a compact sanity set; `NOT ESTABLISHED` as an exact test of the theorem.

### 5.4 Zeolite benchmarks

**Wang and LeVan (2010).** Yu Wang and M. Douglas LeVan, “Adsorption Equilibrium of Binary Mixtures of Carbon Dioxide and Water Vapor on Zeolites 5A and 13X,” *Journal of Chemical & Engineering Data* **55** (2010), 3189–3195, [doi:10.1021/je100053g](https://doi.org/10.1021/je100053g). Binary equilibria were measured at 0, 25, and 50 °C for water loadings of 1.0, 3.4, and 9.4 mol kg⁻¹. Common-(p_{CO2}) endpoints can potentially be interpolated from the binary isotherms. The source is foundational but copyrighted and not a direct moisture-swing sorbent.

**Wilkins, Sawada, and Rajendran (2020).** Nicholas Stiles Wilkins, James A. Sawada, and Arvind Rajendran, “Measurement of competitive CO2 and H2O adsorption on zeolite 13X for post-combustion CO2 capture,” *Adsorption* **26** (2020), 765–779, [doi:10.1007/s10450-020-00199-3](https://doi.org/10.1007/s10450-020-00199-3). Competitive experiments were performed at 22 °C and 0.99 bar, with up to a reported 98% CO2-loading reduction near 74.4% RH while water loading was not reduced relative to the single-component value. The full feed grid and loading table must be inspected before selecting common-(p_{CO2}) pairs. No open data license was located.

**Status:** good external-physics checks; poor first choices for a legally uncomplicated, moisture-swing-specific empirical section.

### 5.5 Sources that do not provide the required pair

The following are useful for models or carbon-range estimates but do not, on the material checked, independently provide the paired endpoint means needed here:

- Horacio Lopez-Marques et al., “CO2 Sorption in Moisture Swing Anion Exchange Resins for Direct Air Capture: Experimental Isotherm Determination and Modeling,” *Environmental Science & Technology* **60** (2026), 1781–1790, [doi:10.1021/acs.est.5c11862](https://doi.org/10.1021/acs.est.5c11862): CO2 isotherms versus RH and a pure-water sorption model; no checked simultaneous H2O loading under CO2 at both endpoints. Its agreement between total CO2 uptake and ion-exchange capacity may help define a one-site carbon range, but not ΔW.
- James Young et al., “The impact of binary water–CO2 isotherm models on optimal performance of sorbent-based direct air capture processes,” *Energy & Environmental Science* (2021), [doi:10.1039/D1EE01272J](https://doi.org/10.1039/D1EE01272J): model/process comparison rather than a new paired loading dataset.

## 6. Exact physical assumptions likely to fail

### 6.1 Humidity may change more than one thermodynamic field

The exponential-tilt identity assumes that changing humidity changes only the coefficient of one fixed water observable (W). Real sorbents may exhibit:

- polymer swelling or pore dilation;
- humidity-dependent ion dissociation and proton transfer;
- carbonate/bicarbonate/hydroxide speciation changes;
- capillary condensation and new liquid-like phases;
- crystallographic transitions;
- changing accessible site count;
- irreversible hydrolysis or degradation;
- morphology-dependent metastability.

Any of these can make (H_0), the state space, or even the identity of (W) humidity-dependent. In that case the Jeffreys identity acquires additional terms and the simple corollary is not applicable.

### 6.2 Equilibrium means can hide hysteresis

An adsorption point reached by humidifying a dry sample need not equal one reached by drying a wet sample. An accumulating sequence of nominal RH endpoints is insufficient: the endpoints must belong to the same equilibrium branch. At minimum, adsorption/desorption agreement, repeated cycling, or a kinetic model with an equilibrium extrapolation is needed.

### 6.3 Carbon occupancy range is not automatically the reported capacity

The theorem requires the essential range of a bounded random variable (C) on the declared domain. A fitted Langmuir saturation (q_{\max}), a single measured plateau, or an ion-exchange capacity can approximate that range only with a structural argument. Multilayer adsorption, multiple carbonate stoichiometries, pore condensation, inaccessible sites, and sample-mass ambiguity can invalidate a naive identification.

### 6.4 Mean data cannot test sharpness

The observable corollary can be evaluated from means if the model and range are accepted. But equality or near-equality in the Jeffreys–total-variation inequality depends on the full endpoint distributions. Isotherms do not report those microstate distributions. A bulk mean test can therefore show only consistency or contradiction under assumptions, not saturation of the information-theoretic bound.

## 7. Why this is not a water-use theorem

At least five different quantities are commonly called “water use”:

1. **Equilibrium sorbed-water swing:** Δ⟨W⟩ between two endpoint states.
2. **Transient displaced water:** water leaving or entering during a CO2 concentration step at nominally fixed RH.
3. **Circulating water:** total water passed through humidifiers, contactors, condensers, or purge streams.
4. **Makeup/consumptive water:** water irreversibly lost by evaporation, entrainment, discharge, degradation, or incomplete recovery.
5. **Freshwater withdrawal:** upstream water supplied to the process, which depends on recovery infrastructure and water source.

The theorem contains only item 1. It does not determine items 2–5.

In a cyclic sorbent process the sorbed inventory returns to its initial value, so its net cycle change is zero even when large quantities of water cross reservoir boundaries. Conversely, a large endpoint occupancy swing could be achieved with nearly closed water recovery and small makeup loss. Therefore neither Δ⟨W⟩ nor Δ⟨W⟩/|Δ⟨C⟩| is a water footprint.

Likewise,

\[
\beta\Delta\mu_W\Delta\langle W\rangle
\]

is the Jeffreys divergence for the exact equilibrium tilt. It is dimensionless and nonnegative. It is not automatically the work of a device. A reversible process-work statement requires a complete path and reservoir balance, including the amount of water actually transferred between reservoirs. Actual work additionally includes mass transfer, pressure drop, heat, vacuum/compression, condensation, and irreversibility.

The Fiban A1 paper reports, for one transient protocol, roughly 3 mmol g⁻¹ of water desorbed while about 0.2 mmol g⁻¹ of CO2 was absorbed, a molar ratio near 15:1, and compares this with a previously discussed 5:1 thermodynamic limit. That transient ratio is not the theorem's equilibrium endpoint ΔW and must not be used interchangeably with it.

**Prohibited language:**

- “minimum liters of water per tonne CO2”;
- “fundamental water consumption”;
- “water required by any moisture-swing process”;
- “minimum regeneration work”;
- “water efficiency of a material”;

unless a separate cycle-level derivation supplies those meanings.

## 8. Legally and scientifically defensible reuse workflow

This section is not legal advice. Publisher terms, licenses, database rights, and the intended venue should be checked before publication.

1. **Prefer CC BY 4.0 sources.** The Guzzo et al. article is the cleanest checked source for attributed digitization and redrawing.
2. **Do not copy published figure artwork.** Redraw from numerical values and cite the source.
3. **Label extracted values.** Mark each value `reported`, `author-supplied`, or `digitized`.
4. **Quantify digitization error.** Use calibrated axes, repeat extraction, and combine axis-resolution and marker-width uncertainty.
5. **Respect NC/ND restrictions.** CC BY-NC and CC BY-NC-ND are poor foundations for adapted figures in a commercial journal. Seek author/publisher permission.
6. **Treat free access as different from an open license.** Free supporting information is not automatically licensed for republication or adaptation.
7. **Publish provenance.** Record DOI, table/figure, endpoint conditions, extraction date, software, transformations, and uncertainty.
8. **Request raw values.** Raw author-supplied tables are preferable to digitization, especially where history/order effects matter.

## 9. Minimum protocol for a defensible calculation

For any selected material:

1. Declare the thermodynamic unit and justify its carbon range (R_C).
2. Use two endpoints with the same (T), carbon fugacity, material history, and phase.
3. Convert RH to water activity and use βΔμW = ln(aW,2/aW,1) only under the ideal-vapor reservoir approximation.
4. Convert bulk loadings to occupancy per declared unit using independently measured site density or unit-cell mass.
5. Propagate uncertainty in both loadings, activity, temperature, site density, and digitization.
6. Check that ΔμW Δ⟨W⟩ ≥ 0. A robust sign failure falsifies the single equilibrium-tilt description for those endpoints.
7. Evaluate the inequality as a **consistency test under declared assumptions**, not as validation of microscopic mechanism.
8. Repeat with adsorption and desorption branches. Branch dependence is a model-failure signal, not noise to average away.
9. Report the replication/scale caveat and do not compare materials whose switching units are defined differently.

## 10. Recommended empirical program

### Primary program: Fiban A1 falsification-oriented case study

Use the CC BY 4.0 Guzzo et al. dataset at 25 °C, 150 ppm CO2, and 15% versus 80% RH. Request the exact numerical values behind Tables S5/S6 and Fig. 14. Define a candidate per-fixed-charge unit using measured ion-exchange capacity, then test whether the paired endpoints are compatible with a single equilibrium tilt. Treat the reported order dependence as the central stress test.

**Success condition:** the result is stable to uncertainty and history branch, and the per-site normalization is chemically justified.

**Falsification condition:** different preparation orders give incompatible endpoint water occupancies at the same reservoirs, or the inequality is violated beyond uncertainty under every plausible site normalization. That would show that humidity changes hidden state variables or that the endpoints are not equilibrium states.

### Backup program: CALF-20 multi-humidity consistency grid

Use Constant et al. after obtaining permission and a machine-readable equilibrium table. Select several fixed-(p_{CO2}), 30 °C humidity pairs. Compare possible normalizations: unit cell, accessible adsorption site, and empirically inferred cooperative water domain. The aim is not material ranking but identification of the domain scale on which the bound ceases to be vacuous.

### Compact teaching/sanity dataset

Use the seven Nguyen et al. rows only after correcting/interpolating to common (T,p_{CO2}). Present it explicitly as a near-fixed-condition physisorption example, not as direct validation of a moisture-swing DAC theorem.

## 11. Data requests that would materially improve the audit

### To Guzzo, Wade, and Schulze

- Tables S5/S6 as CSV;
- raw water and CO2 inlet/outlet traces for the 25 °C, 150 ppm, 15%/80% RH experiments;
- equilibrium stopping criteria and replicate errors;
- exact gas-introduction sequence;
- dry mass and ion-exchange-capacity uncertainty;
- permission to redistribute a processed two-endpoint table under CC BY 4.0.

### To Constant et al.

- equilibrium summary table rather than only transient XLSX;
- exact fixed-CO2 slices and uncertainties;
- adsorption/desorption history and equilibrium criterion;
- crystallographic/site normalization information;
- explicit permission/license for derived numerical tables in a journal article.

### To Wilkins, Sawada, and Rajendran

- paired equilibrium CO2/H2O table with feed fugacities and uncertainty;
- permission to publish a small derived table;
- confirmation of whether the exact same carbon partial pressure was used across RH.

## 12. Claim ledger

| Claim | Status | Reason |
|---|---|---|
| Public studies report paired equilibrium CO2 and H2O loadings across humidity | `EMPIRICALLY AVAILABLE` | Multiple primary sources identified |
| A direct fixed-(T), fixed-(p_{CO2}) moisture-swing pair exists for Fiban A1 | `EMPIRICALLY AVAILABLE` | Dedicated 25 °C, 150 ppm, 15%/80% RH experiments reported |
| Those Fiban endpoints belong to a unique equilibrium exponential family | `NOT ESTABLISHED` | Reported order/history effects challenge the assumption |
| Constant et al. provide the richest checked competitive-equilibrium grid | `EMPIRICALLY AVAILABLE` | Quantitative 30 °C binary mapping reported |
| Bulk mmol g⁻¹ data alone make the sharp corollary a material ranking | `FALSE INTERPRETATION` | Replication/scale obstruction |
| Δ⟨W⟩ is process water use | `FALSE INTERPRETATION` | Endpoint sorbed inventory differs from throughput and consumption |
| βΔμW Δ⟨W⟩ is automatically minimum regeneration work | `FALSE INTERPRETATION` | No full cyclic path/reservoir accounting |
| A justified site/correlation-domain mapping would permit a conditional test | `CONDITIONAL` | Requires structural and equilibrium assumptions |
| Existing data can establish sharpness/equality | `NOT ESTABLISHED` | Full endpoint distributions are unavailable |
| The theorem can be published without an empirical validation claim | `PROVED` as a scope conclusion | It is a mathematical result; data can be presented as an illustration or falsification program |

## 13. Final recommendation

**GO for the theorem as a theoretical result; REVISE the empirical framing.** The strongest honest empirical section would say:

> Published CO2/H2O co-sorption datasets supply the endpoint means needed for conditional evaluation of the bound, but current bulk measurements do not identify the theorem's natural switching domain, and reported history dependence in a leading moisture-swing dataset challenges the exact equilibrium-tilt assumption. The inequality is therefore used here as a falsifiable consistency constraint, not as a validated water-use or process-performance limit.

That statement is supportable. A claim that the theorem already imposes a universal minimum water consumption or ranks existing carbon-capture materials is not.
