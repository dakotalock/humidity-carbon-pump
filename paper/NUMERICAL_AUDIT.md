# Numerical Audit

**Audit date:** 2026-08-08  
**Verdict:** **PASS for theorem illustration and internal reproducibility.**
The numerical calculations support the manuscript but are not used as proofs.

## 1. Reproduction commands

From the repository root:

```bash
python3 -m py_compile src/*.py tests/*.py analysis/*.py
python3 -m unittest discover -s tests -v
python3 analysis/make_paper_data.py
```

From `paper/`:

```bash
/home/dakot/.local/bin/tectonic --keep-intermediates --keep-logs main.tex
```

The independent audit run completed with **25 tests passed**, successful
byte-code compilation, and a clean Tectonic build. The build log reports 16
pages. No undefined references, undefined citations, overfull boxes, or TeX
errors were found in the final audit run.

## 2. Generated figure data

| File | Data rows | Generating formula/method | SHA-256 |
|---|---:|---|---|
| `data/feasible_region_curve.csv` | 241 | `delta_upper=v`, `delta_lower=4v artanh(v)/4`, uniform `v` grid through `tanh(1)` | `1b6b40a28656563f686f21990092a2e126f814dd2f9604ddb212997099793787` |
| `data/interaction_product_curves.csv` | 723 | `tanh(log(rho)/4)tanh(beta_abs_interaction/4)` for `rho=2,4,9`, 241 interaction values | `69479c5a544238b6efbf3381595416da88e78ab3119003ba1739de7133cd4ee1` |
| `data/kinetic_counterexample_curve.csv` | 10 | exact matrix exponentials and periodic states for the three-phase ring | `69ff82c1fd9ccd47ffb4c66fe03e5df42b0eb76f1c4a8e23ea97863fa388dfb6` |

Fresh generation in a temporary directory matched all three frozen paper CSVs
byte for byte.

## 3. Test coverage

### Equilibrium bounds

- exponential-tilt/Jeffreys identity;
- sharp binary Jeffreys equality cases;
- random finite-state lower-bound checks;
- random water-span ceiling checks;
- exact feasible-region necessity on random tilts;
- exact binary witnesses for random feasible pairs;
- boundary and rejection cases;
- Pareto frontier/inverse consistency;
- exact four-defect equality and random decompositions;
- factorized-domain and hidden-reweighting helper calculations;
- pairwise secant decomposition helper.

### Four-state cell

- fixed-water closed-form optimum;
- global humidity--interaction product law;
- inverse interaction threshold;
- zero-coupling, response-sign, and multiwater substitutions;
- log-domain stability at parameters as large as `1e300`.

### Stochastic ring

- same equilibrium protocol with different pumpability;
- equality of the three cycle currents in the periodic state;
- monotone approach of the gated current toward one;
- exact zero current to numerical tolerance for the fixed-conductance protocol.

### Paper consistency

- the printed kinetic appendix table is checked against the frozen kinetic CSV
  to its declared rounding precision.

## 4. Independent numerical checks

The audit independently recomputed the empirical transformations:

```text
carbon swing interval              0.64131--0.65032 mmol g^-1
normalized fraction (range 0.84)  0.7634642857--0.7741904762
log(80/15)                         1.6739764336
nominal minimum span               2.4001966204
digitized-RH conservative span     2.2036773063
water-loading difference           12.61 [11.96,13.26] mmol g^-1
```

These agree with `results/empirical_applicability.csv` and the rounded values
printed in the manuscript.

## 5. Numerical method audit

`src/stochastic_pump.py` uses column probability vectors, SciPy matrix
exponentials, and an eigenvector of the positive one-period propagator for the
periodic state. Integrated currents are obtained by augmenting the generator
with current rows and exponentiating the block matrix, which is exact up to
floating-point and matrix-exponential error. Current spread in the frozen
sequence is at `10^-15` scale, consistent with periodic conservation.

The equilibrium curves are direct scalar formula evaluations; no optimizer or
fit is involved. The product-law code uses log-domain logistic arithmetic for
extreme parameters.

## 6. Limitations

- The random tests are falsification aids, not proofs.
- No interval arithmetic or formal proof assistant is used.
- The empirical CSV is a documented machine-readable mirror, not an
  independently licensed raw dataset or a calibrated model fit.
- SciPy/NumPy versions should be frozen in the release environment for exact
  bitwise reproduction, although the printed conclusions are insensitive to
  last-bit variation.
- There is no experimental model calibration, cross-validation, parameter
  estimation, or uncertainty distribution because the manuscript makes no
  validation claim.

## 7. Final numerical status

| Item | Status |
|---|---|
| Analytic curves reproduce displayed formulas | **NUMERICALLY VERIFIED** |
| Frozen CSVs reproduce from the current generator | **NUMERICALLY VERIFIED, BYTE-IDENTICAL** |
| Kinetic table matches frozen CSV | **NUMERICALLY VERIFIED BY TEST** |
| Unit suite | **25/25 PASS** |
| Numerical evidence establishes any theorem | **FALSE; proofs are independent** |
| Numerical evidence validates a material | **FALSE** |
