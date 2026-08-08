# Hostile audit: four-state humidity--interaction product law

**Audit date:** 2026-08-08  
**Files audited:** `PROOF.md` (Theorems 3--4),
`src/water_carbon_bounds.py`, `tests/test_water_carbon_bounds.py`, and
`analysis/make_interaction_table.py`  
**Overall verdict:** **MATHEMATICALLY PROVED; PHYSICAL INTERPRETATION
CONDITIONAL; MATHEMATICAL NOVELTY NOT ESTABLISHED.**

The displayed product formula, optimizer, signs, and inverse threshold are
correct for the declared four-state equilibrium cell.  No algebraic
counterexample was found.  The result is, however, an exact specialization of
classical two-ligand linkage/ternary-complex mathematics combined with a
classical sharp binary logistic or total-variation contraction.  The checked
sources did not state the full finite-humidity product formula verbatim, but
that negative search is not a basis for claiming a new fundamental theorem.
At most, the formula and equality conditions are **PROVISIONALLY NOVEL AS A
CARBON--WATER DESIGN SPECIALIZATION** pending external priority review.

## 1. Exact model being audited

Let `C,W` be binary state coordinates and assign unnormalized weights

| state `(C,W)` | weight |
|---|---:|
| `(0,0)` | `1` |
| `(1,0)` | `x` |
| `(0,1)` | `y` |
| `(1,1)` | `kappa*x*y` |

with `x>0`, `y>0`, and `kappa>0`.  Then

`Z=1+x+y+kappa*x*y`

and the carbon occupancy is

`theta_C(x,y)=x(1+kappa*y)/Z`.

The theorem compares two water activities whose ratio multiplies the water
bias by `rho>1`, hence the endpoints are `y` and `rho*y`.  It claims

`sup_{x>0,y>0} |theta_C(x,rho*y)-theta_C(x,y)|`

`=tanh(log(rho)/4)*tanh(|log(kappa)|/4).`

For `kappa != 1`, the claimed unique optimizer is

`x_*=kappa^(-1/2)`, `y_*=(kappa*rho)^(-1/2)`.

This is the precise theorem that survives the audit.

## 2. Independent proof by binary-channel factorization

This proof is independent of the differentiation proof in `PROOF.md` and
exposes the theorem's classical structure.

The conditional carbon occupancies at fixed water state are

`u_0=P(C=1|W=0)=x/(1+x)`,

`u_1=P(C=1|W=1)=kappa*x/(1+kappa*x)`.

The marginal water odds are

`P(W=1)/P(W=0)=s:=y(1+kappa*x)/(1+x)`.

Writing `L(t)=(1+exp(-t))^(-1)`, the dry and wet water occupancies are
`L(log s)` and `L(log s+log rho)`.  Since conditioning on `W` gives a binary
channel,

`theta_C(x,rho*y)-theta_C(x,y)`

`=(u_1-u_0)[L(log s+log rho)-L(log s)].`

For fixed `x`, variation of `y` varies `s` through all positive values.  The
second factor has a unique maximum at `s=rho^(-1/2)` and

`max_s |L(log s+log rho)-L(log s)|`

`=(sqrt(rho)-1)/(sqrt(rho)+1)=tanh(log(rho)/4).`

The first factor is

`|u_1-u_0|=x*|kappa-1|/[(1+x)(1+kappa*x)].`

For `kappa != 1`, differentiation, or AM--GM in the denominator after dividing
by `x`, gives the unique maximum at `x=kappa^(-1/2)`, with value

`|sqrt(kappa)-1|/(sqrt(kappa)+1)`

`=tanh(|log(kappa)|/4).`

At this `x`, the condition `s=rho^(-1/2)` becomes

`y=(kappa*rho)^(-1/2)`.

Both positive factors have unique interior maximizers when `rho>1` and
`kappa!=1`, proving the product formula and optimizer uniqueness.  When
`kappa=1`, `u_0=u_1`, the response is identically zero, and every positive
`x,y` is an optimizer.  This agrees with the qualification in `PROOF.md`.

### Relation to contraction theory

`|u_1-u_0|` is the Dobrushin total-variation contraction coefficient of the
binary channel `W -> C`.  The two hyperbolic-tangent factors are also the
two-point form of the Birkhoff--Hopf projective contraction formula.  Thus the
product law is not detached from established mathematics: it is the equality
case obtained by composing a bounded input log-odds change with a binary
coupling channel and then optimizing the two baseline biases.

## 3. Audit of the proof printed in `PROOF.md`

### 3.1 Logistic reduction

**Status: PROVED.**  With

`delta(y)=log[(1+kappa*y)/(1+y)]`,

one has exactly

`theta_C(x,y)=L(log x+delta(y))`.

Theorem 3's fixed-endpoint maximum is the classical extreme risk difference
between two Bernoulli laws with fixed odds ratio
`exp(delta(y_1)-delta(y_0))`.

### 3.2 Derivative and critical point

**Status: PROVED.**  For

`D_-(y)=log[(1+rho*y)(1+kappa*y)/((1+y)(1+kappa*rho*y))]`,

direct differentiation gives exactly

`D_-'(y)=(1-kappa)(rho-1)(1-kappa*rho*y^2)`

`/[(1+y)(1+kappa*y)(1+rho*y)(1+kappa*rho*y)].`

For `kappa<1`, `D_-` starts at zero, increases to a unique positive maximum at
`y=(kappa*rho)^(-1/2)`, and returns to zero as `y -> infinity`.  For
`kappa>1`, it has a unique negative minimum at the same point, so its absolute
value has the same unique maximum.  There is no missing boundary maximizer.

### 3.3 Value at the critical point

**Status: PROVED, with a readability repair recommended.**  Put
`a=sqrt(rho)>1` and `b=sqrt(kappa)>0`.  At the critical point,

`exp(D_-/2)=(a+b)/(1+a*b)`.

This ratio exceeds one if `b<1` and is below one if `b>1`.  Therefore the
absolute-value step in the current proof is correct.  To avoid a reader
mistaking a subunit ratio for `exp(|D|/2)`, replace the prose by the single
unambiguous formula

`exp(|D|/2)=max{(a+b)/(1+a*b),(1+a*b)/(a+b)}.`

Then

`tanh(|D|/4)=|(a-1)(b-1)|/[(a+1)(b+1)]`,

which is the asserted product.

### 3.4 Carbon-bias optimizer

**Status: PROVED.**  At `y=(kappa*rho)^(-1/2)`,

`delta(y)+delta(rho*y)=log(kappa)`.

The centered-logistic condition from Theorem 3 gives
`log x=-log(kappa)/2`, hence `x=kappa^(-1/2)`.

### 3.5 Signs

**Status: PROVED.**  Direct differentiation gives

`partial theta_C/partial y = x(kappa-1)/Z^2`.

Consequently:

- `kappa>1`, equivalently `J<0` under `kappa=exp(-beta J)`, gives wet-enhanced
  carbon binding;
- `kappa<1`, equivalently `J>0`, gives wet-suppressed carbon binding;
- `kappa=1` gives no humidity response.

The manuscript should state this sign map explicitly.  Calling `J` simply
“cooperative” without fixing the sign convention invites reversal errors.

## 4. Interaction-free-energy mapping

**Status: CONDITIONAL but internally consistent.**  If the four state standard
free energies are `G_0,G_C,G_W,G_CW` and the two reservoirs contribute the
usual chemical-potential terms, division by the empty-state weight gives

`kappa=exp[-beta(G_CW+G_0-G_C-G_W)]`.

Thus the manuscript's

`J=G_CW+G_0-G_C-G_W`

is correct.  The convention must remain explicit:

- for molecular free energies, `beta=(k_B T)^(-1)`;
- for molar free energies, `beta=(R T)^(-1)`.

The value inferred from the inverse formula is an **equilibrium standard
free-energy nonadditivity for the declared four macrostates**.  It is not an
electronic interaction energy, activation barrier, regeneration work, or
stability metric.  If degeneracy or solvent contributions are not already
included in the `G` values, the mapping is incomplete.

## 5. Water-activity and multiwater mapping

**Status: CONDITIONAL.**  At fixed temperature, if the water-bound macrostate
differs by exactly `m` water molecules and all other standard-state terms are
unchanged, then

`y_1/y_0=(a_{W,1}/a_{W,0})^m=rho^m`.

The replacement `rho -> rho^m` is therefore correct for an integer `m>=1`.
For ideal water vapor at fixed temperature, the ratio of water activities is
the relative-humidity ratio.  It is not generally the RH ratio when
temperature changes, nonideal activities matter, or sorbed-water cluster
free energies change with humidity.

Required wording repair: define `rho=a_{W,1}/a_{W,0}` first and describe an RH
ratio only as the fixed-temperature ideal-vapor specialization.

## 6. Inverse interaction threshold

Put

`h_rho=tanh(log(rho)/4)`.

The envelope is

`f_max=h_rho*tanh(beta*|J|/4)`.

Therefore, for `0<f<h_rho`, the existence of biases producing a swing of at
least `f` requires and, after optimizing `x,y`, permits

`beta*|J| >= 4*artanh(f/h_rho)`.

**Status: PROVED AS AN OPTIMIZED ENVELOPE.**  The present word “requires” is
correct as a necessary condition.  The paper should add that it is sufficient
only when the baseline carbon and water biases can be tuned to their optimizer
values.  A fixed material with a larger `|J|` can still have a much smaller
swing if `x` or `y` is badly placed.

For finite `|J|`, `f<h_rho` strictly.  The value `h_rho` is approached only as
`|J| -> infinity`; values above it are impossible in this cell.  At a fixed
temperature and ideal 20%--80% RH swing, `rho=4` and

`h_rho=tanh(log(4)/4)=1/3`.

That one-third statement is correct only for a one-carbon/one-water binary
cell and for a swing normalized to that cell's unit carbon occupancy range.
It must not be compared directly with gravimetric working capacity unless a
defensible cell/domain normalization is supplied.

## 7. Limiting cases

| limit | exact behavior | audit |
|---|---|---|
| `rho -> 1` | response ceiling tends to zero; at `rho=1` all `x,y` maximize zero | Correct; theorem assumes `rho>1` |
| `kappa -> 1` | response is identically zero; optimizer is nonunique | Correctly qualified in prose; add a unit test |
| `kappa -> 0` or `infinity` | interaction factor tends to one and the supremum tends to `h_rho`; optimal biases become extreme | Correct; limiting parameter values are not finite physical cells |
| `y -> 0` or `infinity` | response tends to zero | Confirms interior optimum |
| `x -> 0` or `infinity` | response tends to zero | Confirms interior optimum |
| `m -> infinity` at fixed `rho>1` | humidity factor tends to one | Mathematical macrostate limit only; says nothing about kinetics |

## 8. Implementation and tests

### 8.1 Moderate parameter range

**Status: NUMERICALLY VERIFIED.**  The complete test suite passed:

`python3 -m unittest discover -s tests -v`

with 22 tests.  An independent audit with pseudorandom seed `20260808` sampled
200 `(rho,kappa)` pairs and 80,000 broad random perturbations around the
analytic optimizers; no value above the theorem ceiling was found.  The largest
relative discrepancy between the formula and evaluation at the optimizer in
that run was approximately `5.3e-14` (the absolute error was about `6.2e-17`).

### 8.2 Extreme floating-point range

**Status: REPAIR REQUIRED FOR NUMERICAL ROBUSTNESS, NOT FOR THE THEOREM.**
`four_state_global_optimum` currently computes

`1/sqrt(kappa*humidity_ratio)`.

The product can overflow even when the mathematically correct optimum is a
representable positive float.  For example, with
`rho=kappa=1e300`, the current function returns `y=0.0` instead of `1e-300`.
Compute in the log domain instead:

```python
log_rho = math.log(humidity_ratio)
log_kappa = math.log(kappa)
optimum_x = math.exp(-0.5 * log_kappa)
optimum_y = math.exp(-0.5 * (log_kappa + log_rho))
```

The direct occupancy expression can also overflow in `kappa*y` or
`x*(1+kappa*y)`.  A publication implementation should evaluate

```python
logit_theta = (
    math.log(x)
    + logaddexp(0.0, math.log(kappa) + math.log(y))
    - logaddexp(0.0, math.log(y))
)
theta_C = expit(logit_theta)
```

with a tested stable `expit/logaddexp` implementation, or declare a safe input
range.

### 8.3 Missing tests

Add tests for:

1. `kappa=1` degeneracy and nonunique zero response;
2. the response sign for `kappa<1` and `kappa>1`;
3. exact multiwater substitution `rho -> rho**m`;
4. both interaction signs in the inverse threshold;
5. strict rejection of `f=h_rho` at finite interaction;
6. log-domain behavior near floating-point extremes;
7. a systematic optimizer check using the independent channel factorization.

The CSV values generated for the moderate declared grid are consistent with
the theorem.  The column `minimum_abs_J_kJ_per_mol_at_298_15K` correctly uses
`R*T*(beta|J|)` in the molar convention.

## 9. Prior-art audit

### 9.1 The four-state thermodynamic architecture is established

The weights `1,x,y,kappa*x*y` are the binding polynomial of the classical
two-ligand, four-state linkage or allosteric ternary-complex model.  This
architecture and the interpretation of `kappa` as reciprocal coupling are not
new.  Relevant primary sources include:

- J. Wyman, “Linked Functions and Reciprocal Effects in Hemoglobin: A Second
  Look,” *Advances in Protein Chemistry* **19** (1964), 223--286,
  [doi:10.1016/S0065-3233(08)60190-4](https://doi.org/10.1016/S0065-3233(08)60190-4).
- G. Weber, “Ligand Binding and Internal Equilibria in Proteins,”
  *Biochemistry* **11** (1972), 864--878,
  [doi:10.1021/bi00755a028](https://doi.org/10.1021/bi00755a028).
- F. J. Ehlert, “Estimation of the Affinities of Allosteric Ligands Using
  Radioligand Binding and Pharmacological Null Methods,” *Molecular
  Pharmacology* **33** (1988), 187--194,
  [PMID 2828914](https://pubmed.ncbi.nlm.nih.gov/2828914/).
- D. Sigg, “A Linkage Analysis Toolkit for Studying Allosteric Networks in Ion
  Channels,” *Journal of General Physiology* **141** (2013), 29--60,
  [doi:10.1085/jgp.201210859](https://doi.org/10.1085/jgp.201210859).

Ehlert's model uses the same four receptor populations and a reciprocal
cooperativity factor.  Renaming the orthosteric and allosteric ligands as
carbon and water does not create a new partition function.

### 9.2 Each hyperbolic-tangent factor is classical

The exact maximum difference of two logistic probabilities with fixed odds
ratio `beta` is

`(sqrt(beta)-1)/(sqrt(beta)+1)=tanh(log(beta)/4)`.

It appears explicitly as the extreme risk difference in V. Rahlfs and H.
Zimmermann, “Effect Size Measures and Their Benchmark Values for Quantifying
Benefit or Risk of Medicinal Products,” *Biometrical Journal* **61** (2019),
973--982,
[doi:10.1002/bimj.201800107](https://doi.org/10.1002/bimj.201800107).

The more general projective contraction coefficient `tanh(Delta/4)` is
classical:

- G. Birkhoff, “Extensions of Jentzsch's Theorem,” *Transactions of the
  American Mathematical Society* **85** (1957), 219--227,
  [doi:10.1090/S0002-9947-1957-0087058-6](https://doi.org/10.1090/S0002-9947-1957-0087058-6).
- P. J. Bushell, “On the Projective Contraction Ratio for Positive Linear
  Mappings,” *Journal of the London Mathematical Society* s2-**6** (1973),
  256--258,
  [doi:10.1112/jlms/s2-6.2.256](https://doi.org/10.1112/jlms/s2-6.2.256).

The total-variation channel interpretation is likewise rooted in R. L.
Dobrushin, “Central Limit Theorem for Nonstationary Markov Chains. I,”
*Theory of Probability and Its Applications* **1** (1956), 65--80.

### 9.3 Carbon-capture literature checked

The source search also checked moisture-swing and coupled H2O--CO2 modeling,
including T. Wang, K. S. Lackner, and A. B. Wright, “Moisture-Swing Sorption
for Carbon Dioxide Capture from Ambient Air: A Thermodynamic Analysis,”
*Physical Chemistry Chemical Physics* **15** (2013), 504--514,
[doi:10.1039/C2CP43124F](https://doi.org/10.1039/C2CP43124F), and subsequent
moisture-controlled isotherm work.  Those papers establish humidity-driven
carbon capture and coupled water--carbon thermodynamics.  No checked source
stated the exact optimized finite-humidity product formula in the present
four-state notation.

### 9.4 Search conclusion

Search terms included combinations of:

- `four-state binding polynomial`, `allosteric ternary complex`, `linkage`;
- `maximum allosteric response`, `coupling free energy`, `cooperativity`;
- `two-spin Ising response`, `binary logistic interaction`;
- `fixed odds ratio maximum risk difference`;
- `Dobrushin coefficient`, `Birkhoff contraction`, `tanh log odds / 4`;
- `CO2 H2O coadsorption interaction`, `moisture-swing thermodynamics`.

**Novelty verdict:** the underlying model, the single-factor extremum, and the
contraction mechanism are **REDUCED TO NAMED SOURCES**.  The exact simultaneous
optimization and its carbon--humidity equality conditions were not located
verbatim and may be described only as a **PROVISIONALLY NOVEL
SPECIALIZATION/SYNTHESIS**.  It should not be advertised as a new general law
of allostery, adsorption, logistic response, or information geometry.

## 10. Required manuscript repairs

1. **Add the prior-art reduction.**  Introduce the cell as the classical
   two-ligand four-state binding polynomial and cite Wyman, Weber, Ehlert, and
   Sigg.
2. **Do not claim fundamental mathematical novelty.**  Describe the result as
   an exact carbon--water specialization with a documented negative search.
3. **Add the binary-channel proof or interpretation.**  It makes the product
   structure transparent and prevents novelty inflation.
4. **Clarify the optimizer scope.**  The maximum is jointly over baseline
   carbon affinity `x` and dry water affinity `y`; it is not the response of a
   fixed untuned material.
5. **Clarify the inverse.**  It is a sharp necessary and optimally attainable
   equilibrium envelope, not a sufficient material-design criterion at fixed
   biases.
6. **State the sign convention.**  `J<0` (`kappa>1`) is wet-enhanced binding;
   `J>0` (`kappa<1`) is wet-suppressed binding.
7. **Define humidity invariantly.**  Use the water-activity ratio; specialize
   to an RH ratio only at fixed temperature under the ideal-vapor convention.
8. **Restrict experimental comparisons.**  A measured gravimetric swing is not
   automatically the unit-cell fraction `f`; the active-domain carbon range
   must be justified.
9. **Expand the failure list.**  Larger swings may reflect multiple water
   states, cooperative domains, changing support, humidity-dependent standard
   free energies or `kappa`, morphology, nonequilibrium, or hysteresis.
10. **Repair extreme-range numerics** and add the missing tests in Section 8.
11. **Add a claim-ledger row** specifically for the product law; the current
    `CLAIM_LEDGER.md` records only the fixed-endpoint four-state ceiling.

## 11. Final claim ledger

| Claim | Final status | Qualification |
|---|---|---|
| Four-state product formula | **PROVED** | Exact equilibrium cell, joint optimization over `x,y` |
| Unique optimizer | **PROVED** | Unique only for `rho>1`, `kappa!=1` |
| Interaction sign | **PROVED** | Under the declared `J` convention |
| Multiwater replacement `rho -> rho^m` | **CONDITIONAL** | Fixed T, exact `m`-water state gap, unchanged standard terms |
| Inverse interaction threshold | **PROVED** | Necessary and optimally attainable envelope; not sufficient for a fixed material |
| 20%--80% one-water ceiling `1/3` | **PROVED** | Ideal fixed-T activity ratio and unit carbon-range normalization |
| Current implementation over moderate grid | **NUMERICALLY VERIFIED** | Tests pass; formula matches random checks |
| Current implementation for extreme floats | **DISPROVED** | Product overflow can return `y=0`; log-domain repair needed |
| Four-state thermodynamic architecture is new | **DISPROVED** | Classical linkage/ATCM prior art |
| Single `tanh(log odds/4)` extremum is new | **DISPROVED** | Classical logistic/projective contraction result |
| Exact carbon--humidity product specialization is new | **PROVISIONALLY NOVEL** | No checked source states it verbatim; priority remains open |
| Formula predicts a real material's capacity | **CONDITIONAL** | Requires validated four-state mapping and domain normalization |
| Formula bounds kinetics, work, stability, or process water | **DISPROVED** | Equilibrium occupancy theorem only |

## 12. Referee recommendation

**MAJOR REVISION, NOT REJECTION.**  The mathematics is correct and useful as a
clean exact benchmark.  It is not credible as a standalone claim of new
fundamental mathematics.  It can support a paper if embedded in the broader
package of exact feasible-region results, near-equality diagnostics, and
kinetic nonidentifiability, with the source-reduced core and physical scope
made explicit.
