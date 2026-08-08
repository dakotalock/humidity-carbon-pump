# Claim Inventory

**Manuscript audited:** `main.tex` with `equilibrium_architecture.tex`  
**Audit date:** 2026-08-08  
**Purpose:** expose the proof, source, physical-assumption, and priority status of every major claim.

## Status vocabulary

- **PROVED:** proved in the manuscript under the displayed hypotheses.
- **REDUCED TO NAMED SOURCE:** the substantive theorem is established prior art; the manuscript either quotes or rederives the needed specialization.
- **CONDITIONAL:** valid only after an additional physical or interpretive assumption not established by the paper.
- **NUMERICALLY VERIFIED:** independently checked by the code/tests, but not thereby proved.
- **PROVISIONALLY NOVEL SYNTHESIS/APPLICATION:** no exact equivalent was found in the documented focused search; this is not a priority claim.
- **OPEN:** not established.
- **FALSE:** contradicted by the manuscript or known counterexamples.

## Mathematical and physical claim ledger

| ID | Claim | Manuscript location | Proof/source dependency | Status | Priority assessment | Prohibited stronger reading |
|---|---|---|---|---|---|---|
| M1 | A fixed-support endpoint change driven only by water chemical potential has `p_i = q_i exp(lambda W_i)/Z`. | Section 2, Eq. `tilt` | Model definition; requires fixed support, temperature, carbon chemical potential, intrinsic state free energies, and degeneracies. | **ASSUMED MODEL CLASS** | Standard grand-canonical/exponential-family form. | Not a general law for hysteretic, morphology-changing, or multi-field humidity response. |
| M2 | `J(p,q)=lambda Delta W`. | Lemma `jeffreys` | Direct algebra in manuscript. | **PROVED** | Standard exponential-family identity; no novelty claim. | `Delta W` is not process-water consumption. |
| M3 | `J(p,q) >= 4 v artanh(v)` for the manuscript's half-`L1` total variation convention. | Lemma `classical`, Eq. `JTV` | Gilardoni 2006/2010; Sason 2015; finite binary reduction discussed in proof. | **REDUCED TO NAMED SOURCE** | Classical sharp divergence bound. | Not a new Pinsker inequality. |
| M4 | A likelihood-ratio log-span at most `H` implies `v <= tanh(H/4)`. | Lemma `classical`, Eq. `HTV` | Binette 2019; Cohen--Fausti 2023/2024; endpoint chord argument outlined. | **REDUCED TO NAMED SOURCE** | Classical sharp likelihood/Hilbert bound. | Not a new projective-contraction theorem. |
| M5 | A normalized bounded carbon observable satisfies `f <= v`. | Eq. `fTV` | Total-variation duality. | **PROVED; ELEMENTARY** | Standard. | Does not make `R_C` an intensive material property. |
| M6 | The exact feasible `(v,delta)` region under allowed water span `R` is `h(v)/a <= delta <= v`, `v <= tanh(a/4)`, and every feasible point has a binary real-statistic realization. | Theorem `region` | M2--M5 plus explicit two-state construction. | **PROVED** | **PROVISIONALLY NOVEL SYNTHESIS** only; the boundaries and binary-extremizer paradigm are prior art. | Not a new generic information-theoretic inequality; exact sufficiency need not survive integer water-state constraints. |
| M7 | At prescribed normalized hydration displacement, `f_max(delta)=h^{-1}(a delta)`. | Theorem `pareto` | M5--M6 and a swapped binary construction. | **PROVED** | **PROVISIONALLY NOVEL CARBON/HUMIDITY APPLICATION**; core is a sharp divergence--IPM specialization. | Not an absolute capacity, water-footprint, or cycle-productivity frontier. |
| M8 | Independent factorized domains obey the weighted domain ceiling and the displayed minimum-domain-size exclusion. | Theorem `domains`, Eqs. `domainbound`--`domainsize` | M4--M5 applied blockwise, product factorization, additivity, triangle inequality. | **PROVED SPECIALIZATION** | Application-level synthesis only. | A violation does not uniquely prove molecular cooperativity. |
| M9 | For fixed water endpoints in the four-state linkage cell, optimizing the carbon bias gives the logistic difference `tanh(|Delta d|/4)`. | Proposition `fixedend` | Direct one-variable logistic optimization. | **PROVED** | Classical two-ligand/logistic structure. | Does not validate the cell for a real sorbent. |
| M10 | Joint optimization over carbon and water biases gives `tanh(log rho/4) tanh(|log kappa|/4)`, with the stated unique finite optimizer for `kappa != 1`. | Theorem `product-law` | Exact channel factorization and two independent logistic optimizations. | **PROVED** | **PROVISIONALLY NOVEL CARBON--HUMIDITY SPECIALIZATION**; linkage architecture and each contraction factor are classical. | Not a universal humidity ceiling for real sorbents. |
| M11 | The sign of the humidification response equals `sign(kappa-1)=-sign(Delta G_int)`, and the inverse interaction threshold follows. | Eq. `responsesign`; interaction-threshold corollary | Direct algebra plus inversion of M10. | **PROVED** | Model-specific application. | `Delta G_int` is not activation energy, process work, or a coarse-graining-independent microscopic pair energy. |
| M12 | A periodically varied equilibrium law with fixed symmetric conductances has zero integrated current. | Lemma `nopump` | Direct gradient-current proof; Rahav--Horowitz--Jarzynski 2008 and Mandal--Jarzynski 2011. | **PROVED / REDUCED TO NAMED SOURCE** | Classical no-pumping special case. | Not a new no-pumping theorem. |
| M13 | The same complete time-indexed equilibrium path is compatible with zero current and with a gated current approaching one circulation per period. | Theorem `nonidentifiability` | Explicit three-state construction, uniform Duhamel/phase-map bounds, periodic-state convergence, current balance. | **PROVED** | Generic phenomenon **SOURCE-GROUNDED** in Rahav et al. 2008 and Chernyak--Sinitsyn 2009; only the sorption measurement warning is application-level. | The ring is not a chemically embedded carbon pump and the probability current is not a productive carbon flux. |
| M14 | The exact allowed-span gap decomposes into unused-span, likelihood-balance, interior-support, and payload-misalignment defects. | Appendix, Proposition `defects` | Algebraic decomposition; separate zero-actual-span case. | **PROVED** | Exact but elementary bookkeeping; no standalone novelty claim. | Small scalar defect is not, without additional estimates, a norm-stability theorem. |
| E1 | The three carbon loadings in Table `data` and the nominal conditions are reported by Guzzo--Wade--Schulze 2025. | Section `empirical` | Primary article/SI Table S6; documented in `EMPIRICAL_DATA_AUDIT.md`. | **EMPIRICALLY CONSTRAINED** | No novelty claim. | `errqCO2` is not a complete experimental uncertainty budget. |
| E2 | Local monotonicity plus the reported loading-error intervals gives the displayed carbon-swing and normalized-`f` brackets. | Section `empirical`, Eq. `fiban-f` | Arithmetic verified independently; local monotonicity is an added assumption. | **CONDITIONAL / NUMERICALLY VERIFIED** | Model-exclusion illustration. | Not a fitted or validated equilibrium model. |
| E3 | Under equivalent two-charge domains of density `0.84 mmol g^-1`, one incremental carbon range per domain, a pure water tilt, and integer domain water counts, spans one and two are excluded. | Section `empirical`, Eq. `fiban-span` | M6/M7 plus source capacity normalization and explicit domain assumptions. | **CONDITIONAL** | Application only. | Does not identify a three-water complex, domain size, or mechanism. |
| E4 | Digitized Figure 14 marker centers give the stated RH/water-loading sensitivity interval. | Section `empirical` | Manual axis-calibrated digitization described in manuscript and audit. | **EMPIRICALLY CONSTRAINED / CONDITIONAL** | No novelty claim. | Reading intervals are not experimental error bars and arise from a separate protocol. |
| S1 | The exact capped-Hilbert reachable-region packaging was not found in the focused primary-source search. | Introduction; `REACHABLE_REGION_PRIORITY_AUDIT.md` | Documented search across sharp divergence, joint-range, likelihood-band, Hilbert-metric, and divergence--IPM literature. | **PROVISIONALLY NOVEL SYNTHESIS** | Low-to-moderate priority confidence; external information-theory review required. | Absence from the checked search is not proof of priority. |
| S2 | The exact four-state carbon--humidity simultaneous optimization was not found in the checked linkage or sorption literature. | Introduction; Section `fourstate`; `INTERACTION_PRODUCT_AUDIT.md` | Focused source comparison. | **PROVISIONALLY NOVEL SPECIALIZATION** | External linkage/adsorption review required. | The factors and four-state architecture themselves are not new. |

## Claims explicitly rejected by the paper

| Claim | Status | Reason |
|---|---|---|
| A new carbon-capture material has been discovered. | **FALSE** | No material screening, synthesis, or validation is performed. |
| The results bound absolute gravimetric capacity. | **FALSE** | `R_C` is an externally declared state-space range. |
| `Delta W` is a process-water requirement. | **FALSE** | It is an equilibrium expectation difference in a declared domain. |
| `beta |Delta G_int|` is cycle energy or regeneration work. | **FALSE** | It is an equilibrium four-macrostate nonadditivity. |
| Equilibrium endpoint data certify finite-time pumping. | **FALSE** | Theorem `nonidentifiability` provides an explicit counterexample. |
| The Fiban A1 calculation validates the pure-tilt model. | **FALSE** | It is a conditional exclusion calculation, and the source reports order dependence. |
| The paper proves practical capture, concentration, durability, or economic benefit. | **FALSE** | None of those process variables is modeled. |

## Submission disposition

The theorem package is mathematically refereeable only with the priority and
scope language above. The main novelty risk is that M6 is a short constructive
packaging of classical extremal inequalities. The main physical risk is that
the fixed-support pure-tilt model excludes mechanisms known to occur in real
humidity-responsive sorbents.
