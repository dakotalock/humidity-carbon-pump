# Paper Dependency Graph

## 1. Logical graph

```text
Fixed finite support + full-support q + pure water tilt
                    |
                    v
        Exponential-tilt identity (PROVED)
                    |
     +--------------+------------------+
     |                                 |
     v                                 v
Sharp Jeffreys--TV bound       Bounded-observable duality
(SOURCE-REDUCED)               (ELEMENTARY)
     |                                 |
     +---------------+-----------------+
                     |
                     v
       Exact hydration--variation region
       (PROVED; provisionally novel synthesis)
                     |
          +----------+-----------+
          |                      |
          v                      v
Carbon--hydration Pareto   Factorized-domain ceiling
(PROVED specialization)   (PROVED specialization)

Likelihood-span/Hilbert--TV ceiling (SOURCE-REDUCED)
                     |
                     +----> span ceiling / factorized-domain corollaries
                     |
                     +----> four-defect decomposition (PROVED algebra)

Classical four-state linkage architecture
                     |
       fixed-endpoint logistic optimization
                     |
                     v
       humidity--interaction product law
       (PROVED; provisionally novel specialization)
                     |
                     v
       sign rule + inverse interaction test

Time-indexed equilibrium path + detailed-balanced rate representation
                     |
        +------------+-------------+
        |                          |
        v                          v
fixed conductances            sequential gating
no-pumping                    phase-map limit
(SOURCE-REDUCED/PROVED)       (PROVED)
        |                          |
        +------------+-------------+
                     |
                     v
structural kinetic nonidentifiability
(PROVED construction; source-grounded phenomenon)

Guzzo et al. reported values + monotonicity + domain normalization
                     |
                     v
conditional Fiban A1 small-span exclusion
(CONDITIONAL; not validation)
```

## 2. Result-by-result dependencies

| Result | Internal dependencies | External dependencies | Physical assumptions |
|---|---|---|---|
| Lemma `jeffreys` | Eq. `tilt` | none needed for proof | equilibrium, fixed support, one water field |
| Lemma `classical`, Jeffreys part | TV convention | Gilardoni; Sason; Guntuboyina et al. | none beyond common support for finite value |
| Lemma `classical`, span part | likelihood ratio | Binette; Cohen--Fausti | bounded log-likelihood span |
| Theorem `region` | Lemma `jeffreys`, both classical bounds/duality, binary construction | sharp lower-bound provenance | real-valued statistic for exact sufficiency |
| Theorem `pareto` | Theorem `region`, carbon TV duality | divergence--IPM precedent | declared nonzero carbon range |
| Theorem `domains` | span ceiling, factorization, additivity | no new theorem source | independent product domains, Cartesian support |
| Proposition `fixedend` | logistic form | classical linkage context | exact four-state cell |
| Theorem `product-law` | Proposition `fixedend` or channel factorization | linkage and projective-contraction antecedents | exact four-state cell, finite positive biases |
| Interaction corollary | product law, sign relation | none | same cell; multiwater substitution needs fixed stoichiometric gap |
| Lemma `nopump` | detailed-balanced rate representation, periodic conservation | Rahav et al.; Mandal--Jarzynski | fixed conductances |
| Theorem `nonidentifiability` | no-pump lemma, Duhamel bound, two-state relaxation, positive period map, mass balance | Rahav et al.; Chernyak--Sinitsyn for prior phenomenon | generic Markov ring only |
| Four-defect proposition | span ceiling proof identities | classical endpoint-chord geometry | positive actual span, with separate zero-span case |
| Fiban exclusion | span inversion/Pareto theorem | Guzzo et al. data | monotonicity, ideal activity, homogeneous two-charge domains, integer `W` |

## 3. Files carrying each dependency

| Function | Files |
|---|---|
| Main statements and proofs | `main.tex`, `equilibrium_architecture.tex` |
| Equilibrium implementation | `../src/water_carbon_bounds.py` |
| Kinetic implementation | `../src/stochastic_pump.py` |
| Figure generation | `../analysis/make_paper_data.py` |
| Tests | `../tests/test_water_carbon_bounds.py`, `../tests/test_stochastic_pump.py`, `../tests/test_paper_consistency.py` |
| Frozen figure inputs | `data/*.csv` |
| Exact reachable-region priority audit | `../REACHABLE_REGION_PRIORITY_AUDIT.md` |
| Four-state audit | `../INTERACTION_PRODUCT_AUDIT.md` |
| Kinetic audit | `../KINETIC_THEOREM_AUDIT.md` |
| Empirical audit | `../EMPIRICAL_DATA_AUDIT.md`, `../EMPIRICAL_APPLICABILITY.md` |
| Primary bibliography | `references.bib`, `../SOURCE_BIBLIOGRAPHY.md` |

## 4. Dependency cuts

The paper remains mathematically coherent if the empirical section is removed;
the empirical calculation is an application leaf. It also remains coherent if
the kinetic section is treated solely as a scope boundary. The central
candidate contribution is the equilibrium chain from the pure tilt through
Theorems `region`, `pareto`, and `product-law`.

The following removals would be fatal:

- removing fixed-support/pure-tilt assumptions invalidates the Jeffreys--water
  identity and all downstream hydration interpretations;
- removing the allowed span invalidates the finite ceiling and region;
- removing the declared carbon range makes `f` undefined;
- removing conductance information makes current unidentifiable rather than
  zero;
- removing the domain normalization destroys the integer-span empirical
  conclusion.

## 5. Open dependency boundary

No dependency in this graph establishes material formation, absolute uptake,
cycle work, rate, durability, atmospheric transport, regeneration, or
industrial feasibility. Those are outside the paper rather than silently
assumed.
