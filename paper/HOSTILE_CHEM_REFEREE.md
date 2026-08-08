# Hostile physical-chemistry and carbon-capture referee report

**Manuscript audited:** `paper/main.tex` and `paper/equilibrium_architecture.tex`  
**Empirical dossier audited:** `EMPIRICAL_APPLICABILITY.md`  
**Primary empirical source checked:** S. Guzzo, J. Wade, and P. Schulze, *Chemical Engineering Journal* **514** (2025) 163024, including its supplementary Table S6  
**Audit date:** 2026-08-08

## Verdict

**MAJOR REVISION.**

The finite-state equilibrium theorems may be publishable as conditional model
diagnostics, and I found no fatal physical-chemistry error in the algebraic
four-state partition function. The manuscript is unusually candid about what
it does not prove. It nevertheless remains unsuitable for submission in its
present form for five reasons:

1. the sign of the four-state interaction is not connected to the physical
   direction of moisture-swing release versus humidity-enhanced uptake;
2. the Fiban A1 normalization mixes a bulk capacity in mmol g\(^{-1}\) with an
   integer molecular water span without first defining the per-domain map that
   makes this inference meaningful;
3. the three-state kinetic counterexample has no declared carbon stoichiometry,
   reservoir contacts, or productive carbon current, so it is not yet a
   carbon-sorption model;
4. the identification of a humidity ratio with a water-activity ratio needs a
   fugacity/equilibrium qualification, especially for a dynamic breakthrough
   experiment that displays protocol dependence; and
5. several bibliography records are demonstrably wrong despite the source
   ledger describing them as checked.

These are repairable. The empirical subsection should remain a conditional
stress test, preferably in an appendix or boxed example. It cannot be presented
as validation, molecular-domain identification, or evidence that Fiban A1 is
near an extremal architecture.

## 1. What survives the chemistry review

The following statements are physically defensible if their model qualifiers
remain visible.

- At fixed temperature and carbon chemical potential, a finite state model in
  which humidity changes only the water chemical potential has the exponential
  tilt used in the paper.
- The water-span and carbon-range results are valid properties of that declared
  state model. They are not universal material bounds because both ranges depend
  on state support and coarse-graining.
- The four weights \(1,x,y,\kappa xy\) are the classical two-ligand linkage
  cell. The formula for the mean carbon occupancy is correct.
- The Fiban A1 values reproduced from supplementary Table S6 are accurate:
  \(0.80457\pm0.00006\) at 123 ppm and
  \(0.8133\pm0.0001\) at 233 ppm for 25 deg C, 15% RH, and
  \(0.16314\pm0.00006\) at 148 ppm for 25 deg C, 80% RH. The source names the
  uncertainty column `errqCO2`; the manuscript should not imply that this is a
  complete systematic or replicate uncertainty budget.
- Guzzo et al. report IEC \(=1.68\) mmol charge g\(^{-1}\) and infer a
  theoretical incremental CO2 capacity of \(0.84\) mmol g\(^{-1}\) because one
  carbonate replaces two chloride ions. The manuscript correctly identifies
  this number as a model-dependent normalization rather than a directly
  observed microstate range.
- Guzzo et al. explicitly report an inconsistency associated with the order in
  which water and CO2 were introduced. It is correct to treat this as evidence
  against a unique one-parameter equilibrium branch.
- The manuscript appropriately refuses claims about a new material, absolute
  capacity, process-water use, regeneration work, kinetics, durability, or
  delivery of a concentrated product gas.

## 2. Major objection: the pure-tilt model needs a chemically exact statement

Lines 127--141 of `paper/main.tex` define

\[
p_i\propto q_i\exp(\lambda W_i),\qquad
\lambda=\beta\Delta\mu_W.
\]

This is correct only when the following are held fixed between endpoints:

- temperature;
- carbon fugacity or carbon chemical potential;
- the set of accessible macrostates;
- standard-state macrostate free energies and degeneracies;
- the meaning of the water-conjugate coordinate \(W_i\); and
- equilibrium with a single water reservoir at each endpoint.

The text lists most of these restrictions, but it does not say whether \(W_i\)
is a literal water molecule count or a generalized real-valued coordinate. If
\(W_i\) is a molecule count, the tilt follows from the grand-canonical water
term. If it is a general fitted hydration coordinate, then \(\Delta\mu_W\) is
only its conjugate field and the later language about integer water molecules
does not follow.

### Required repair

Add a definition distinguishing:

1. **molecular-count models:** \(W_i=N_{W,i}\in\mathbb Z_{\ge0}\), so
   \(\lambda=\beta(\mu_{W,1}-\mu_{W,0})\); and
2. **general state-coordinate models:** \(W_i\in\mathbb R\), for which the
   theorems are mathematical but no molecular-count conclusion is available.

State the thermodynamic control as

\[
\lambda=\log\!\frac{f_{W,1}}{f_{W,0}},
\]

where \(f_W\) is water fugacity in a fixed standard-state convention. Only
then state

\[
\lambda\simeq\log\!\frac{\mathrm{RH}_1}{\mathrm{RH}_0}
\]

for equilibrated, effectively ideal water vapor at the same temperature.
Relative humidity is an experimental label; water chemical potential is the
thermodynamic variable. A dynamic column set point is not, by itself, proof
that the sorbent has reached the corresponding equilibrium chemical potential.

## 3. Major objection: Fiban A1 does not identify an integer switching domain

The calculation in lines 515--537 of `paper/main.tex` is dimensionlessly
correct after normalizing the observed swing by \(0.84\) mmol g\(^{-1}\).
The physical sentence that follows is not yet adequately grounded. A quantity
reported per gram is not literally "the range of one switching domain."

The chemically plausible interpretation is more specific:

- define a minimal domain containing two fixed cationic charge sites;
- define \(C\in\{0,1\}\) as the *incremental gas-derived CO2 occupancy* relative
  to the carbonate-preloaded reference state, not the total number of carbon
  atoms already present in the ionic domain;
- identify \(0.84\) mmol domains g\(^{-1}\) with the population of equivalent,
  accessible two-charge domains; and
- assume the bulk loading is the domain density times a common mean occupancy.

Only under this map does division by \(0.84\) produce a per-domain carbon
occupancy fraction with \(R_C=1\), after which an integer \(W\) can be read as
a molecular water count on the same domain. Real Fiban A1 need not consist of
independent, homogeneous, fixed pairs. Charge-site heterogeneity, overlapping
carbonate pairs, inaccessible exchange capacity, multiple ionic species, and
polymer hydration all break this identification.

### Required repair

Replace the phrase

> “If that capacity is identified with the carbon range of one switching
> domain”

with an explicit per-domain construction such as the one above. Then state the
inference in one sentence containing all three conditions:

> Conditional on equivalent two-charge domains of density 0.84 mmol g\(^{-1}\),
> one incremental CO2-equivalent range per domain, and a fixed-support pure
> water tilt whose domain water coordinate is an integer molecule count, the
> data exclude water spans one and two.

If the author does not want to adopt that chemically strong construction, the
integer conclusion must be removed and the result retained only as a
dimensionless bulk normalization sensitivity calculation.

The doubled \(1.68\) mmol g\(^{-1}\) scenario is acceptable only as an abstract
normalization stress test. It should not be described as an equally plausible
carbonate reaction model, because the source's \(0.84\) value follows from the
two-charge carbonate stoichiometry of the incremental moisture-swing uptake.

## 4. Major objection: the Fiban example is conditional in more ways than the
current section displays

The source itself explains the moisture-swing chemistry through carbonate,
bicarbonate, hydroxide, and different hydration shells. Its reported sequence
dependence means that the endpoints can depend on preparation path. This is
not a small perturbation of the pure-tilt hypothesis; it is a direct warning
that support, speciation, or effective standard free energies may change.

The paper is right to call the calculation a stress test, but the following
repairs are required.

1. Label the tabulated `errqCO2` values as the source's reported integration or
   loading-error column, not a complete experimental confidence interval.
2. State that monotonicity of the low-RH isotherm between 123 and 233 ppm is an
   additional assumption used to bracket the unmeasured 148 ppm point.
3. The digitized water points arise from a separate plotted experiment with a
   different protocol. They must not be treated as measurement uncertainty on
   the carbon endpoints. Call the \(R_W\ge2.20368\) calculation a separate
   sensitivity scenario, or remove it from the main text.
4. If the digitized calculation remains, reproduce in the PDF the two read
   points, axis calibration, reading intervals, and the distinction between
   digitization error and experimental uncertainty. Those details currently
   appear only in `EMPIRICAL_APPLICABILITY.md`.
5. Move this material to an appendix or a visually delimited conditional
   example. The theory does not need it, and the known protocol dependence
   prevents it from validating the model.

The defensible conclusion is model exclusion, not domain identification:

> The observations are incompatible with the conjunction of the declared
> two-charge-domain normalization, a fixed-support pure water tilt, and a water
> span no greater than two. They do not identify which member of the
> conjunction fails.

## 5. Major objection: the four-state interaction has a physically decisive
sign that the paper suppresses

In `paper/equilibrium_architecture.tex`, the manuscript defines

\[
\kappa=e^{-\beta J},\qquad
J=G_{CW}+G_0-G_C-G_W
\]

and then optimizes the **absolute** carbon swing. The magnitude theorem is
correct, but carbon capture and carbon release are directional phenomena.
From the manuscript's own channel factorization,

\[
\operatorname{sign}[\theta_C(x,\rho y)-\theta_C(x,y)]
=\operatorname{sign}(\kappa-1)=-\operatorname{sign}(J)
\]

for \(J\ne0\). Therefore, under the paper's convention:

- \(J>0\), equivalently \(\kappa<1\), gives *decreased* carbon occupancy when
  humidity rises and is the antagonistic coupling required for wet release;
- \(J<0\), equivalently \(\kappa>1\), gives humidity-enhanced carbon uptake,
  the opposite direction.

An inverse condition on \(|J|\) is insufficient as a moisture-swing design
criterion because half of the allowed signs drive the wrong direction.

### Required repair

1. Add the displayed sign relation immediately after the product-law theorem.
2. Split the corollary into a magnitude statement and a directional statement.
   For humidification-induced release, write the threshold with \(J>0\), not
   only \(|J|\).
3. Rename this interaction quantity, preferably
   \(\Delta G_{\mathrm{int}}\), because \(J(p,q)\) already denotes Jeffreys
   divergence in the main text. Reusing \(J\) for two unrelated quantities is
   unacceptable in a chemistry manuscript.
4. Define the biases physically, for example \(x=K_C a_C\) and
   \(y=K_W a_W\) in the strict one-carbon/one-water linkage model. State that
   optimizing over \(x,y\) means optimizing over abstract standard-state
   biases; they are not two freely tunable operating controls of a fixed
   material.
5. State that \(\Delta G_{\mathrm{int}}\) is an effective standard-state
   macrostate free-energy nonadditivity. It depends on the chosen state
   coarse-graining and cannot be inferred as a microscopic pair interaction
   energy from bulk swing data alone.
6. The replacement \(\rho\mapsto\rho^m\) is valid only for a fixed integer
   stoichiometric water difference \(m\) with unchanged standard free energies
   and no additional hydration states. Add that hypothesis.

The 20--80% RH ceiling of one third is therefore a clean exclusion result only
for this exact binary linkage cell at equilibrium. It is not a ceiling for
anion-exchange sorbents, whose carbonate/bicarbonate/hydroxide chemistry has
multiple ionic and hydration states.

## 6. Major objection: the kinetic ring is not yet a carbon pump

Lines 330--455 of `paper/main.tex` define a generic three-state Markov ring.
No state carries a declared carbon inventory, no transition exchanges carbon
with a low- or high-chemical-potential reservoir, and no edge current is shown
to equal captured, transferred, or released CO2. A circulation of one
probability unit is not automatically a carbon flux.

The theorem does prove the important abstract statement that an equilibrium
path does not identify driven Markov currents when conductance gating is
unknown. It does **not**, without an embedding, prove the existence or absence
of a productive finite-time carbon pump.

### Required repair: choose one route

**Route A, preferred for the present paper:** call this a generic kinetic
nonidentifiability counterexample used to delimit the equilibrium analysis.
Replace “carbon-sorption specialization” and “finite-time humidity-driven
carbon pump” by “finite-state Markov current” unless a carbon mapping is
provided.

**Route B:** define carbon labels, reservoir-contact edges, local-detailed-
balance chemical work, and a productive carbon current. Then prove that the
two models share the relevant equilibrium carbon observables while their
productive carbon currents differ. This would be a substantially stronger and
more physically specific theorem.

Under either route, explicitly say that the constructed current is not a
measured capture rate, does not include gas-phase mass transfer, and does not
establish carbon delivery against a chemical-potential gradient.

## 7. Title and abstract

The current title is restrained compared with a material-discovery claim, but
it still places the generic kinetic theorem “in humidity-driven carbon
sorption.” Unless the kinetic construction is chemically embedded, use a more
model-specific title, for example:

> **Exact Reachability Bounds for Fixed-Support Humidity Tilts and Kinetic
> Nonidentifiability in Finite-State Sorption Models**

or

> **Equilibrium Reachability Diagnostics for Finite-State
> Humidity-Responsive Carbon Sorption**

The abstract needs the following substitutions.

- Replace “carbon working-fraction frontier” by “range-normalized equilibrium
  endpoint-swing frontier.” A working capacity normally implies a realizable
  cycle, whereas this paper has not established cycle time or reversibility.
- Replace “cooperative-domain model-rejection tests” by “conditional
  small-domain exclusion tests.” A violation does not uniquely identify
  cooperativity.
- Replace “carbon-design synthesis” by “carbon-sorption model-diagnostic
  synthesis.” The theorems constrain declared state models; they do not yet
  prescribe a realizable material.
- State that the product law is for a sign-agnostic **magnitude** and that the
  direction depends on the interaction sign.
- If Route A above is chosen, describe the kinetic theorem as a generic Markov
  counterexample, not a carbon-pump construction.
- Retain the final sentence excluding new-material, water, energy, and device
  claims.

The introduction's sentence that humidity-responsive sorbents are “usually
evaluated” through endpoint data is broad and uncited. “Often characterized by
equilibrium or quasi-equilibrium co-sorption measurements” is safer.

## 8. Bibliographic and source-audit errors

The source ledger says these records were checked, but the current BibTeX has
at least three direct metadata errors.

1. `Wang2011`: the DOI record and primary title are **“Moisture Swing Sorbent
   for Carbon Dioxide Capture from Ambient Air,”** not “Moisture-swing
   sorption ...”.
2. `Wade2023`: the third author is **Winston Wang**, not Wenzhong Wang.
3. `Rahlfs2019`: the authors are **Volker Rahlfs and Helmuth Zimmermann**, not
   Vincent Rahlfs and Hans Zimmermann.

Correct these entries and rerun a DOI-by-DOI metadata check. The Wyman, Weber,
and Sigg citations support the generic linkage architecture, but they do not
validate a four-state CO2--water mechanism for a real sorbent. The four-state
section should also cite the moisture-swing thermodynamic literature already
in the bibliography and explicitly label its cell as a generic linkage
surrogate.

The Rahlfs clinical-effect-size paper is an unusual citation for one logistic
factor. Because the manuscript already gives a complete proof, either identify
the exact proposition used or omit the citation rather than implying that it
is a chemistry antecedent.

## 9. Minor but mandatory corrections

- The symbol \(J\) is used both for Jeffreys divergence and interaction free
  energy. Rename one of them.
- The discussion of \(\beta|J|\) in `paper/main.tex` should use the renamed
  interaction symbol and retain the statement that it is not process work.
- Figure 1's caption says “the shaded set,” but the current plotting code has no
  fill command. Fix the plot or the caption.
- State whether the CC BY 4.0 license is being invoked for the article alone or
  also for its supplementary information. The numerical facts can be cited,
  but the licensing claim should be precise.
- “Open dataset” is too strong if only a small table and a digitized figure are
  being reused. “Openly accessible reported measurements” is safer unless the
  data license is explicitly audited.

## 10. Exact repair checklist

### Submission blockers

- [ ] Define molecular-count versus generalized water coordinates.
- [ ] Replace the RH identity by the exact water-fugacity relation plus an ideal
      fixed-temperature approximation.
- [ ] Add an explicit per-domain map before making the Fiban integer-span
      inference, or remove that inference.
- [ ] Add the sign of the four-state response and distinguish wet release from
      humidity-enhanced uptake.
- [ ] Rename the interaction \(J\) and define \(x,y,\kappa\) as effective
      standard-state linkage parameters.
- [ ] Demote the three-state ring to a generic kinetic counterexample or embed
      it in a chemically defined carbon pump.
- [ ] Correct the three bibliography records listed above.

### Strongly recommended

- [ ] Move the Fiban calculation to an appendix or conditional example box.
- [ ] Distinguish `errqCO2` from total experimental uncertainty.
- [ ] Reproduce the digitization method in the PDF or remove the digitized
      sensitivity claim.
- [ ] Rewrite the title and abstract using “range-normalized endpoint swing,”
      “conditional model exclusion,” and “model diagnostic.”
- [ ] State explicitly that the four-state cell is not a carbonate--bicarbonate
      speciation model for Fiban A1.

## 11. Recommended post-revision claim

After these repairs, the physical-chemistry claim can be stated as follows:

> For finite-state equilibrium models in which humidity acts only through a
> water-chemical-potential tilt on fixed support, the paper derives exact
> range-normalized reachability and exclusion criteria. In a separate generic
> four-state linkage cell it derives a sharp magnitude envelope, with the
> direction of carbon response fixed by the interaction sign. These results are
> conditional diagnostics of declared state architectures. They neither
> validate a particular sorbent nor establish finite-time carbon pumping.

That statement is narrow, useful, and refereeable. The current stronger
physical language is not yet justified.

## Final recommendation

**Do not submit the current draft.** Revise the chemical mapping and empirical
normalization before journal selection. If every submission blocker is fixed,
I would support sending the manuscript for external review as a theoretical
model-diagnostic paper, with the Fiban A1 calculation explicitly subordinate
to the mathematical results.
