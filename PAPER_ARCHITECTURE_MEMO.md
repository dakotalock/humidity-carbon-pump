# Paper architecture memorandum

**Audit date:** 2026-08-08  
**Role:** hostile scientific editor  
**Recommendation:** one focused equilibrium paper with one terminal kinetic
nonidentifiability theorem; reserve the broader stochastic-pump theory for a
separate manuscript.

## 1. Editorial verdict

The package can support one coherent paper if its organizing question is:

> What can equilibrium humidity-response data prove about carbon sorption, and
> what can they not prove about finite-time pumping?

The exact reachable-region theorem and the four-state product law belong in the
same paper.  They concern the same fixed-support finite-state equilibrium model,
the same water-activity perturbation, and complementary levels of description:
the first is model-class extremal geometry and the second is its smallest
chemically interpretable carbon--water linkage cell.

The rigorous three-state kinetic nonidentifiability theorem should also appear,
but only as the final principal theorem delimiting the equilibrium results.  It
should not open a second, coequal network-theory storyline.  The remaining
kinetic material in `THERMODYNAMIC_THEOREM_MEMO.md`---near-no-pumping bounds,
cycle-stoichiometry, minimum topology, tight-coupling criteria, and lift
bounds---should be omitted and developed separately.

Splitting the three selected results now would produce two weaker papers.  An
equilibrium-only paper risks looking like a chemical specialization of known
probability inequalities; a kinetic-only paper containing only the three-state
counterexample risks looking like an illustration of the classical fact that
barriers matter.  In one manuscript the kinetic theorem has a necessary logical
role: it proves that even a complete equilibrium response surface cannot certify
a pump.

## 2. Recommended title

**Exact Equilibrium Reachability and Kinetic Nonidentifiability in
Humidity-Driven Carbon Sorption**

This is narrower and more accurate than titles using “fundamental limits,”
“water-use limits,” “direct-air-capture design law,” or “carbon pump.”  The paper
does not prove process water consumption, a concentration lift, finite-time
productivity, or the existence of a working capture device.

If the kinetic theorem is removed, use instead:

**Exact Reachability and Interaction Bounds for Equilibrium
Humidity-Driven Carbon Sorption**

## 3. Exact contribution and novelty language

### 3.1 Defensible contribution statement

The paper combines established exponential-family identities and sharp
Jeffreys/total-variation and Hilbert/total-variation inequalities to obtain,
for a fixed-support pure water-chemical-potential tilt:

1. the exact feasible region of total variation `v` and normalized mean
   hydration displacement `delta` under an allowed hydration span;
2. the induced sharp Pareto frontier for the response of an arbitrary bounded
   carbon-payload observable, including binary extremizers and equality
   architecture;
3. an exact finite-water-activity/four-state interaction envelope,
   
   `f_max = tanh(log(rho)/4) tanh(beta |J|/4)`,
   
   with the optimizer and inverse interaction requirement; and
4. an explicit sequence of full-support, instantaneously detailed-balanced
   Markov protocols with identical complete equilibrium paths but integrated
   currents ranging from exactly zero to asymptotically one circulation per
   period.

### 3.2 Allowed novelty statement

> The underlying information inequalities, two-ligand binding polynomial,
> logistic contraction factors, and stochastic no-pumping theorem are prior
> art.  To the author's knowledge after the documented source search, the exact
> hydration--variation feasible region, its bounded-carbon Pareto
> specialization, the optimized finite-humidity carbon--water interaction
> formula, and the explicit order-one kinetic nonidentifiability construction
> have not previously been presented together as a model-audit framework for
> humidity-driven carbon sorption.  Priority is provisional pending external
> specialist review.

### 3.3 Prohibited novelty claims

Do not claim any of the following:

- a new sharp total-variation inequality;
- discovery of thermodynamic linkage, cooperativity, or allostery;
- discovery that transition barriers affect stochastic pumping;
- a universal water-consumption or regeneration-work lower bound;
- a universal material law independent of coarse graining;
- a new sorbent, a validated molecular descriptor, or a working carbon pump;
- experimental validation of the pure-tilt model;
- a universal theorem for hysteretic, morphology-changing, or support-changing
  sorbents.

## 4. Main theorem ordering

The manuscript should contain three theorem blocks, in this order.

### Block I. General equilibrium reachability

1. **Model definition.**  Fix the state space, support, temperature, carbon
   chemical potential, intrinsic energies, degeneracies, carbon payload, and
   water statistic.  Humidity changes only the coefficient of the water
   statistic.  Define `lambda`, `R_W`, `R_C`, `v`, `delta`, and `f`.
2. **Source-reduced lemmas.**  State and cite the exponential-tilt Jeffreys
   identity, the sharp Jeffreys--TV lower bound, TV duality, and the sharp
   Hilbert--TV upper bound.  Reproduce short proofs only to make conventions and
   equality cases self-contained.
3. **Theorem 1: fixed-span carbon ceiling.**  State
   `f <= v <= tanh(lambda R_W/4)` and its exact binary equality architecture.
   This is the chemically readable entry point.
4. **Theorem 2: exact hydration--variation feasible region.**  For
   `a=lambda R` and an allowed real-valued span `osc(W)<=R`, state
   
   `4 v artanh(v)/a <= delta <= v`,
   `0<v<=tanh(a/4)`,
   
   with binary sufficiency.  Make the allowed-span and real-valued-statistic
   qualifications part of the theorem statement, not footnotes.
5. **Corollary 3: carbon--hydration Pareto frontier.**  State
   `f_max=h^{-1}(a delta)`, `h(x)=4x artanh(x)`, and its inverse.  Say explicitly
   that the optimization ranges over the reference law, statistic, and payload
   assignment; it is not generally attained by a fixed material.
6. **Equality architecture.**  Retain the complete equality characterization
   in the main text.  Move the quantitative four-defect decomposition and
   near-equality estimates to an appendix unless a referee specifically asks
   for them.

### Block II. Chemically interpretable architectures

7. **Corollary 4: independent-module ceiling.**  Retain one concise factorized
   result because it explains why independent small hydration domains cannot
   use their aggregate span as one switch.  Present it as a specialization of
   the source-reduced Hilbert--TV bound, not a new cooperativity principle.
8. **Theorem 5: four-state humidity--interaction product law.**  Introduce the
   cell explicitly as the classical two-ligand four-state binding polynomial.
   Give the binary-channel proof, the sign convention for `J`, the unique
   optimizer, the multiwater qualification, and the inverse target formula.
   State that the maximum is joint over the baseline carbon and water biases.

### Block III. What equilibrium data cannot establish

9. **Conditional Fiban A1 applicability box.**  Use no more than one page in
   the main text, with the complete numerical audit in an appendix.  Its sole
   conclusion is conditional rejection of one- and two-unit hydration-span
   models under the declared carbonate-range and pure-tilt assumptions.  State
   the source's order/history dependence as evidence against literal model
   validation.
10. **Theorem 6: kinetic nonidentifiability.**  Present the three-state ring
    sequence with identical full-support instantaneous equilibrium laws, zero
    current for fixed conductances, and gated current converging to one.  This
    theorem should be short, fully proved, and followed immediately by the
    inference consequence: equilibrium co-sorption data alone cannot certify
    finite-time pumpability.
11. **Scope conclusion.**  Separate equilibrium switching capacity from
    pumping, concentration lift, productivity, process water, and energy.

## 5. Include, append, omit

| Package item | Editorial disposition | Reason |
|---|---|---|
| Fixed-span ceiling | Main theorem | Cleanest material-level consequence, despite source-reduced probability core |
| Exact `(v,delta)` feasible region | Main theorem | Strongest candidate for genuinely new exact synthesis |
| Carbon Pareto frontier | Main corollary | Converts the feasible region into an inverse-design envelope |
| Full equality characterization | Main result | Makes the extremal architecture chemically interpretable |
| Four-defect quantitative decomposition | Appendix | Correct after repair but elementary and notation-heavy |
| Fixed-reference subset formula | Appendix or omit | Source-reduced to Cohen--Fausti and not needed for the main arc |
| Factorized-domain ceiling | One main corollary | Useful architecture consequence; broad cooperativity idea is prior art |
| Minimum large-domain capacity fraction | Omit | Elementary mixture bound; adds theorem count without enough insight |
| Hidden-reweighting certificate | Omit or one discussion equation | Source-reduced core and nonmechanistic residual; dilutes the paper |
| Pairwise secant decomposition | Appendix only | Exact but elementary; priority unresolved and not needed by main proofs |
| Four-state interaction product law | Main theorem | Exact, interpretable, and connects the abstract envelope to linkage thermodynamics |
| Fiban A1 calculation | Short box + appendix | Demonstrates falsification use, not validation |
| Three-state kinetic nonidentifiability | Final main theorem | Essential boundary on what equilibrium results mean |
| Near-no-pumping projection bound | Omit; reserve for kinetic paper | Begins a separate network-theory paper |
| Cycle-stoichiometry and no-slip criterion | Omit; reserve for kinetic paper | Distinct autonomous-pump problem |
| Four-state minimum pump topology | Omit; reserve for kinetic paper | Not needed for equilibrium manuscript |
| Chemical-potential lift bound | Omit | Established thermodynamics and already treated in moisture-pump literature |
| Molecular electronic-structure screen | Omit | Descriptor not validated and no result exists |
| kg-water/kg-CO2 conversion | Omit | Coarse-graining dependent and easily misread as process water use |

## 6. Recommended section architecture

1. Introduction and prior-art boundary
2. Fixed-support equilibrium humidity-tilt model
3. Sharp source-reduced probability bounds
4. Exact reachability region and carbon Pareto frontier
5. Extremizers and independent-module penalty
6. Four-state carbon--water interaction law
7. Conditional application to Fiban A1
8. Equilibrium paths do not determine pumpability
9. Limitations and measurements needed
10. Conclusions

Appendices:

A. Complete probability proofs and convention audit  
B. Four-defect identity and near-equality estimates  
C. Integer-occupancy and exact-span qualifications  
D. Three-state Markov asymptotics and numerical convergence  
E. Embedded Fiban data and uncertainty calculation  
F. Reproducibility and claim ledger

The abstract should not be drafted until the exact-reachability priority audit
and the kinetic-identifiability source audit are closed.

## 7. Current editorial blockers

1. **Priority remains uncertain.**  The exact feasible region needs a focused
   search in joint ranges of total variation, Jeffreys divergence,
   exponential-family moment changes, distributionally robust optimization,
   and binary experiments.  Negative carbon-capture searches are insufficient.
2. **The four-state formula is not deep general mathematics.**  Its value is a
   clean carbon--water finite-activity specialization.  The paper must cite
   Wyman, Weber, Ehlert, Birkhoff--Bushell, Dobrushin, and the fixed-odds-ratio
   extremum literature already listed in `INTERACTION_PRODUCT_AUDIT.md`.
3. **The kinetic principle has close prior art.**  The manuscript may claim the
   explicit sharp construction, not the generic discovery that identical wells
   with different barriers can pump differently.
4. **Minor proof-text defects remain.**  In `EXTREMAL_DESIGN_THEOREM.md`, the
   proof of Corollary 6.2 mislabels equality items, and the payload terms are
   referred to as equation `(6.3)` although they are defined in `(6.4)`.
   Corollary 6.3 repeats that wrong equation reference.  Repair before reuse.
5. **Code naming is stale.**  Tests still use `three_defect_*` names after the
   theorem was repaired to four defects.  Rename them before release to avoid
   an audit contradiction.
6. **The claim ledger is incomplete.**  Add a separate row for the global
   humidity--interaction product law and its prior-art status.
7. **Fiban does not validate the model.**  The empirical section must retain
   carbon-range ambiguity, switching-domain ambiguity, and reported history
   dependence in the same paragraph as its numerical conclusion.
8. **Piecewise protocols must remain piecewise.**  Do not silently promote the
   kinetic theorem to smooth protocols.  A smooth-approximation lemma would be
   needed for that stronger statement.

## 8. Journal fit

### Primary: Physical Chemistry Chemical Physics

PCCP is the best combined-paper fit.  Its official scope expressly welcomes
theory, computation, statistical mechanics, thermodynamics, materials, energy,
and surfaces/interfaces, while requiring significant innovation or physical
insight.  The paper therefore needs the Fiban applicability test and the
four-state linkage interpretation, not only abstract inequalities.

Official scope: <https://www.rsc.org/journals-books-databases/about-journals/pccp/>

**Editorial risk:** medium to high.  A desk editor may regard the mathematics as
classical inequalities plus an elementary binding model.  The exact feasible
region, extremizers, and sharp kinetic identifiability counterexample must be
visible in the cover letter and abstract; “fundamental water-use limit” wording
would likely trigger rejection.

### Fallback: Adsorption

This is the most natural specialist audience if PCCP rejects the significance
case.  The manuscript would need to foreground state-model falsification,
co-sorption measurements, and the Fiban example, while keeping the kinetic
theorem as a final limitation.

**Editorial risk:** lower topical risk, but a referee may still demand more
direct connection to experimentally resolvable sorption domains.

### Alternative if the kinetic program is split: Physical Review E

PRE's official scope includes probability, stochastic processes, statistical
mechanics, thermodynamics, networks, and chemical kinetics.  A separate paper
combining kinetic nonidentifiability, the quantitative near-no-pumping bound,
cycle-stoichiometry, and the exact no-slip criterion could fit PRE.  The present
equilibrium carbon-sorption paper alone is a weaker PRE fit.

Official scope: <https://journals.aps.org/pre/about> and
<https://journals.aps.org/authors/guidelines-section-selection-physical-review-e>

### Aspirational but not preferred: The Journal of Chemical Physics

JCP publishes rigorous quantitative chemical physics of long-lasting value.
The package is in scope, but its probability and linkage engines are classical
and its physical validation is conditional.  It is a plausible fallback only
if the exact feasible-region priority audit is unusually favorable.

Official journal statement:
<https://publishing.aip.org/publications/journals/special-topics/jcp/>

### Not recommended in the current form: Chemical Engineering Science

The official scope requires outstanding research founded in chemical
engineering science.  This package has no reactor, flux, scale-up, or process
optimization theorem.  Submitting there would invite a relevance rejection
unless the paper is materially expanded beyond its current, more rigorous
equilibrium-statistical scope.

Official scope:
<https://www.sciencedirect.com/journal/chemical-engineering-science>

## 9. Acceptance-oriented bottom line

The publishable unit is not “a universal new carbon-capture law.”  It is an
exact and auditable boundary for a deliberately narrow finite-state equilibrium
model, plus a theorem proving that even perfect equilibrium characterization
does not identify kinetic pumping.

**Proceed with one combined manuscript.**  Keep the exact reachable region,
Pareto frontier, four-state product law, and one kinetic nonidentifiability
theorem.  Remove the derivative certificate collection and all broader pump
network theory.  Target PCCP first, with Adsorption as the specialist fallback.
Develop the full kinetic network results later as a separate PRE-oriented
paper.
