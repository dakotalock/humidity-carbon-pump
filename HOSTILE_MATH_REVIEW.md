# Hostile mathematical review of `PROOF.md`

## Recommendation: **MAJOR REVISION**

I found no algebraic counterexample to Lemmas 1--3, Theorem 1, or Theorem 2 under the exact finite-state, full-support, fixed-temperature, single-statistic exponential-tilt model. The factor of four in Theorem 1 is correct, the equality construction has the correct sign and factor, and the pairwise secant decomposition is exact.

The manuscript is nevertheless not ready to present these statements as a physical water-displacement theorem. There is one missing mathematical hypothesis, one overbroad sharpness claim, several convention defects, and a serious coarse-graining/normalization limitation. The exact identity also fails—not merely becomes less sharp—when humidity changes anything other than the coefficient of one fixed water statistic.

Theorem 3 is algebraically correct after definitions are supplied, but its statement is formally incomplete.

---

## 1. Severity ledger

| Item | Severity | Verdict |
|---|---:|---|
| `R_C>0` is not assumed | Major formal defect | Repair theorem statement |
| Equality for every `f` uses arbitrary real water gaps | Major if `w_i` means literal occupancy | Restrict state class or weaken sharpness |
| Per-particle versus molar `beta` convention | Major physical/dimensional defect | Declare units consistently |
| State-space/Hamiltonian changes under humidity | Major scope defect | Put fixed-support pure-tilt hypothesis in theorem title and statement |
| Bound depends strongly on chosen aggregation/state range | Major interpretation defect | Do not call it an intensive water-per-carbon minimum |
| Equality construction not shown explicitly | Minor proof-exposition defect | Add the two-line calculation below |
| “Magnitude of most negative secant” is imprecise | Minor | Replace by a signed inequality |
| `theta_C`, positivity domains absent in Theorem 3 | Major formal defect for that theorem | Define all quantities |
| Novelty of secant decomposition | Priority risk, not correctness | Keep OPEN pending source audit |

---

## 2. Lemma 1: Jeffreys--hydration identity

### 2.1 Algebraic verdict

**CORRECT.** With

\[
p_i=\frac{q_i e^{\lambda w_i}}{Z},
\qquad Z=\sum_iq_i e^{\lambda w_i},
\]

one has

\[
\log\frac{p_i}{q_i}=\lambda w_i-\log Z
\]

and therefore

\[
D(p\|q)+D(q\|p)
=\sum_i(p_i-q_i)\log\frac{p_i}{q_i}
=\lambda(\mathbb E_pW-\mathbb E_qW).
\]

There is no sign error. For \(\lambda>0\), the right side is nonnegative. In fact, strict positivity holds exactly when \(W\) is nonconstant on the support of \(q\).

### 2.2 The model hypothesis is much stronger than the prose suggests

The identity requires all of the following:

1. one fixed finite state set at both endpoints;
2. full support, or at least identical support;
3. fixed temperature;
4. fixed carbon chemical potential;
5. fixed intrinsic state free energies and degeneracies;
6. humidity entering only as the linear term \(-\mu_W w_i\);
7. equilibrium at both endpoints on the same branch.

If humidity changes pore morphology, accessible states, protonation/speciation, dielectric stabilization, elastic free energy, state degeneracies, or an additional sufficient statistic, then generally

\[
\log(p_i/q_i)\ne \lambda w_i-\text{constant},
\]

and the identity is false. Hysteretic endpoint distributions do not satisfy it merely because both are measured at equilibrium-looking plateaus.

This is not a small correction term unless a perturbation theorem is separately proved. The result should be called a **pure water-exponential-tilt identity**, not a generic humidity identity.

### 2.3 Unit convention is incomplete

The proof uses

\[
\lambda=\beta\Delta\mu_W.
\]

Two consistent conventions are possible:

- molecular free energies and chemical potentials: \(\beta=(k_BT)^{-1}\), with \(w_i\) a molecule count;
- molar free energies and chemical potentials: \(\beta=(RT)^{-1}\), with \(w_i\) a molar stoichiometric count.

The manuscript currently uses \(k_B\) but later speaks in process-level water language. It must not mix molecular \(\mu\) with molar \(\mu\). The ideal-vapor relation also needs

\[
0<a_0<a_1,
\qquad
\Delta\mu_W=k_BT\log(a_1/a_0)
\]

per molecule, at the same temperature and standard state. Relative humidity may replace \(a_W\) only under the declared ideal-vapor convention.

---

## 3. Lemma 2: Jeffreys divergence versus total variation

### 3.1 Constant and convention audit

**CORRECT with the manuscript's convention**

\[
v=\frac12\sum_i|p_i-q_i|.
\]

The bound is

\[
J(p,q)\ge4v\operatorname{artanh}v
=2v\log\frac{1+v}{1-v}.
\]

Authors using the full \(L^1\) distance instead of half the \(L^1\) distance obtain different-looking constants. The paper must retain the definition next to every quoted external form.

### 3.2 Binary minimization audit

Let \(a=b+v\). The binary Jeffreys divergence is

\[
j_v(b)=v\log\frac{(b+v)(1-b)}{b(1-b-v)},
\qquad0<b<1-v.
\]

The derivative can be displayed explicitly:

\[
j_v'(b)
=\frac{v^2(2b+v-1)}
{b(b+v)(1-b)(1-b-v)}.
\]

Thus the unique stationary point and global minimum is

\[
b=(1-v)/2.
\]

This is cleaner than saying “direct differentiation again, or symmetry plus strict convexity.” The latter is true, but the exact derivative removes a possible referee objection.

### 3.3 Equality architecture is broader than the displayed binary example

Coarse-graining equality in both KL divergences requires \(p_i/q_i\) to be constant on the positive-variation block and constant on its complement. The block masses must be the swapped binary masses. Hence binary distributions are sufficient for equality, but not the only equality models: each block may contain several microstates with unchanged conditional distributions.

Under the exponential tilt, equality forces the water statistic to take only two values on the two active blocks. Equality in the payload-TV step also forces the carbon payload to take its maximum on one sign block and its minimum on the other. This should be stated if the paper interprets equality as a material architecture.

---

## 4. Lemma 3 and the normalization problem

### 4.1 Algebraic verdict

**CORRECT if \(R_C>0\).** The dual total-variation bound gives

\[
|\mathbb E_pC-\mathbb E_qC|\le R_C v.
\]

### 4.2 Missing hypothesis

The setup does not assume

\[
R_C=\max_i c_i-\min_i c_i>0.
\]

If all carbon payloads are equal, \(f=|\Delta C|/R_C\) is \(0/0\) and Theorem 1 is undefined. Add \(R_C>0\) explicitly.

With finite full support and \(R_C>0\), \(f<1\) is actually automatic; exact \(f=1\) would require the two distributions to be supported only on opposite payload endpoints, contradicting common full support.

### 4.3 The bound is not state-space-normalization invariant

The use of the global range \(R_C\) creates a major physical limitation:

- adding a physically irrelevant state with vanishingly small but positive reference weight and a very large carbon payload inflates \(R_C\), reduces \(f\), and weakens the bound almost arbitrarily;
- aggregating \(N\) independent sites into one product-state model makes \(R_C=O(N)\), while the right side of Theorem 1 remains \(O(1)\) at fixed fractional swing, even though the actual \(\Delta W\) is \(O(N)\);
- equality is realized by an all-or-none two-macrostate switch, not by a generic extensive sorbent.

The inequality remains true, but it is not an intensive lower bound on water molecules per captured CO2. A paper must declare the elementary unit or coarse graining to which \(C,W,R_C\) refer. The secant theorem is more directly relevant to carbon per water because it retains state geometry.

---

## 5. Theorem 1: bound and equality construction

### 5.1 Inequality verdict

**CORRECT after adding \(R_C>0\).** Since \(v\ge f\) and

\[
h(x)=4x\operatorname{artanh}x
\]

is strictly increasing on \([0,1)\),

\[
\lambda\Delta W
=J(p,q)
\ge4v\operatorname{artanh}v
\ge4f\operatorname{artanh}f.
\]

No factor-of-two error is present.

The small-swing expansion is

\[
4f\operatorname{artanh}f=4f^2+\frac43f^4+O(f^6),
\]

so it properly strengthens the quadratic covariance/range bound near zero.

### 5.2 Explicit equality check

For \(0<f<1\), put

\[
q=\left(\frac{1-f}{2},\frac{1+f}{2}\right),
\qquad
d=\frac{4\operatorname{artanh}f}{\lambda},
\qquad
(w_1,w_2)=(d,0).
\]

Then

\[
e^{\lambda d}
=\left(\frac{1+f}{1-f}\right)^2,
\qquad
Z=\frac{1+f}{1-f},
\]

and the tilt gives

\[
p=\left(\frac{1+f}{2},\frac{1-f}{2}\right).
\]

Taking \((c_1,c_2)=(c_{\max},c_{\min})\) yields

\[
\Delta C=fR_C,
\qquad
\Delta W=fd,
\qquad
\lambda\Delta W=4f\operatorname{artanh}f.
\]

Reversing which water state carries \(c_{\max}\) gives the negative carbon response. Thus the proposed construction is internally consistent.

### 5.3 The sharpness claim is overbroad if `w` is literal occupancy

The proof chooses

\[
w_1-w_2=\frac{4\operatorname{artanh}f}{\lambda},
\]

an arbitrary positive real number. If \(w_i\) is a literal count of bound water molecules, then \(w_i\in\mathbb Z_{\ge0}\), and exact equality at fixed \(\lambda\) requires

\[
4\operatorname{artanh}f=\lambda m,
\qquad m\in\mathbb N,
\]

or

\[
f=\tanh(\lambda m/4).
\]

Therefore equality is not available for every \(f\) at a fixed humidity ratio in the literal finite-occupancy class.

Choose one repair:

1. declare \(w_i\in\mathbb R\) to be an effective water-coupling statistic rather than a molecule count;
2. state sharpness over the enlarged real-statistic class;
3. for integer occupancies, state equality only at the compatible discrete values and leave the exact integer-constrained envelope as a separate problem.

Calling \(w_i\) “water occupancy” while silently using arbitrary real values is not acceptable.

### 5.4 What Theorem 1 does not bound

Even after repair, \(\Delta W\) is only an equilibrium endpoint difference. It is not:

- gross water sorption during a cycle;
- net water transported from wet to dry reservoirs;
- evaporation or purge loss;
- water make-up;
- humidity-generation exergy;
- a finite-time productivity constraint.

The existing interpretation paragraph acknowledges much of this, but the theorem title “water-displacement lower bound” remains easy to misread. “Equilibrium hydration-change lower bound” is safer.

---

## 6. Theorem 2: exact pairwise secant decomposition

### 6.1 Algebraic verdict

**CORRECT.** The identities

\[
\operatorname{Cov}_q(x,r)
=\sum_{i<j}q_iq_j(x_i-x_j)(r_i-r_j)
\]

and

\[
\mathbb E_pX-\mathbb E_qX
=\frac{\operatorname{Cov}_q(X,r)}{\mathbb E_qr}
\]

are exact. For \(r_i=e^{\lambda w_i}\) and \(\lambda>0\),

\[
\alpha_{ij}=q_iq_j(w_i-w_j)(r_i-r_j)>0
\]

exactly when \(q_iq_j>0\) and \(w_i\ne w_j\). Hence

\[
\frac{\Delta C}{\Delta W}
=\sum_{i<j}\omega_{ij}
\frac{c_i-c_j}{w_i-w_j}
\]

with nonnegative weights summing to one.

Under the setup's strict positivity of \(q\), the extra assumption \(\Delta W>0\) is equivalent to saying that \(w\) is nonconstant. The proof should state this.

### 6.2 Correct signed corollary

Let

\[
s_{\min}=\min_{i<j:\,w_i\ne w_j}
\frac{c_i-c_j}{w_i-w_j},
\qquad
s_{\max}=\max_{i<j:\,w_i\ne w_j}
\frac{c_i-c_j}{w_i-w_j}.
\]

Then

\[
s_{\min}\le\frac{\Delta C}{\Delta W}\le s_{\max}.
\]

For wet-release behavior, \(\Delta W>0\) and \(\Delta C<0\), so the useful statement is

\[
\frac{-\Delta C}{\Delta W}\le -s_{\min},
\]

provided \(s_{\min}<0\). “Magnitude of the most negative secant” should be replaced by this formula; it is not generally the same wording as the largest absolute secant if positive slopes are also present.

### 6.3 Equality and attainability caveat

Because \(q_i>0\), every pair with distinct water occupancies receives positive weight. The ratio equals \(s_{\max}\) only if every active pair with positive weight has slope \(s_{\max}\); equivalently, all active state points lie on the relevant affine line, apart from duplicate water levels. Otherwise the bound is strict, although it may be approached by sending unwanted reference weights toward zero.

Thus the “steepest secant” is an exclusion bound, not automatically an attainable material response.

### 6.4 Scope failure outside one scalar tilt

If

\[
p_i\propto q_i\exp[\lambda w_i+\eta u_i]
\]

with humidity also changing another statistic \(u_i\), the ratio need not be a convex combination of carbon--water secants. The same is true if the support or baseline energies change. The theorem is exact but narrow.

### 6.5 Novelty risk

Theorem 2 is an immediate covariance pair-sum identity followed by a ratio of two such sums. It may already exist as a weighted secant-slope, covariance-ratio, Chebyshev-sum, or divided-difference theorem. It should not be advertised as new mathematics until those literatures are searched explicitly.

---

## 7. Theorem 3: four-state interaction ceiling

### 7.1 Algebraic verdict

The logistic maximization is **CORRECT** if the intended definitions are

\[
Z=1+x+y+\kappa xy,
\qquad
\theta_C(x,y)=\frac{x+\kappa xy}{Z},
\]

with

\[
x>0,\qquad y_0>0,\qquad y_1>0,\qquad\kappa>0.
\]

Then

\[
\theta_C(x,y)
=L\!\left(\log x+\log\frac{1+\kappa y}{1+y}\right),
\]

and centering the two logistic arguments proves the stated maximum.

### 7.2 Formal defects

`PROOF.md` never defines \(\theta_C\), does not write the partition function, and does not explicitly require positive \(y\) and \(\kappa\). Consequently Theorem 3 is not self-contained as written.

If \(\delta(y_1)=\delta(y_0)\), the maximum is zero and every \(x>0\) is an optimizer. The existing uniqueness qualification handles this, but the zero-score case should be stated explicitly.

The result is a two-logistic-curve identity and may overlap elementary logistic or Hilbert/projective-metric bounds. Its novelty requires a source audit.

---

## 8. Counterexample program

The following examples do not refute the mathematics; they refute broader interpretations.

### 8.1 Humidity changes a second state statistic

Let

\[
p_i\propto q_i e^{\lambda w_i+\eta u_i}
\]

with \(u\) not affine in \(w\). Then

\[
J(p,q)=\lambda\Delta W+\eta\Delta U,
\]

so Lemma 1's claimed water identity fails. A swelling or protonation coordinate provides a physical realization.

### 8.2 Support change

If a wet-only state has \(q_i=0\) but \(p_i>0\), Jeffreys divergence is infinite and the finite exponential-tilt construction is invalid. Treating an opening pore as merely a large finite \(w_i\) is a modeling approximation, not an identity.

### 8.3 Extensive independent sites

For \(N\) independent identical sites, \(\Delta C,\Delta W,R_C\) all scale as \(N\), but Theorem 1's right side at fixed \(f\) does not. The bound becomes increasingly nonsharp with aggregation. This prevents interpreting it as a universal per-mole water cost.

### 8.4 Integer occupancy incompatibility

Fix \(\lambda=1\) and request \(f=1/2\). Equality would require

\[
w_1-w_2=4\operatorname{artanh}(1/2)\approx2.1972,
\]

which is impossible for literal integer water counts. The inequality survives; the every-\(f\) equality assertion does not.

### 8.5 Changing carbon pressure simultaneously

If both \(\mu_W\) and \(\mu_C\) change, then

\[
\log(p_i/q_i)
=\beta\Delta\mu_W w_i+\beta\Delta\mu_C c_i-\log Z,
\]

and

\[
J(p,q)
=\beta\Delta\mu_W\Delta W
+\beta\Delta\mu_C\Delta C.
\]

Theorem 1 cannot attribute the divergence entirely to water.

---

## 9. Mandatory repairs before external review

1. Add \(R_C>0\) to the setup and Theorem 1.
2. State whether \(w_i\) is an integer molecule count, a molar stoichiometry, or an arbitrary real effective coupling statistic.
3. Restrict the sharpness claim accordingly; do not claim equality for every \(f\) in the literal integer-occupancy class.
4. Declare molecular versus molar free-energy units and use \(k_B\) or \(R\) consistently.
5. Put “fixed state space, fixed intrinsic free energies, fixed temperature, fixed carbon chemical potential, equilibrium endpoints, pure water exponential tilt” directly into the theorem statement.
6. Rename the result an equilibrium hydration-change bound, or place the non-process interpretation in the theorem title.
7. Add a coarse-graining/aggregation warning and fix the elementary sorbent unit before giving numerical water-per-carbon interpretations.
8. State Theorem 2's signed secant corollary precisely and distinguish exclusion from attainability.
9. Define \(Z\), \(\theta_C\), and positivity domains in Theorem 3.
10. Keep all novelty labels provisional until the covariance-ratio/divided-difference literature is audited.

---

## 10. Final hostile verdict

- **Lemma 1:** mathematically correct, physically narrow.
- **Lemma 2:** correct constant and equality pair.
- **Lemma 3:** correct after adding \(R_C>0\).
- **Theorem 1 inequality:** correct.
- **Theorem 1 equality construction:** algebraically correct; overbroad for literal integer water occupancy.
- **Theorem 1 physical interpretation:** currently too easy to read as an intensive or process-water requirement.
- **Theorem 2:** exact and correct; signed corollary and attainability need clarification.
- **Theorem 3:** correct calculation but formally incomplete statement.

No theorem needs retraction. The package needs a **major precision revision**, principally to distinguish a sharp theorem over arbitrary real-valued state statistics from a physically literal finite hydration-occupancy model.

---

## Addendum — 2026-08-08: focused audit of Theorem 1B and Theorem 5.2

### A. Executive verdict

Theorem 1B's inequality, inversion, and binary equality construction are
**mathematically correct** under the declared finite, common-support,
single-statistic exponential-tilt assumptions. No factor-of-two or sign error
was found. Its central probability inequality is, however, **not a new
theorem**: it is the sharp total-variation/Hilbert-projective-metric bound of
Samuel N. Cohen and Eliana Fausti, specialized to the likelihood ratio of a
pure exponential tilt. The hydration-span and carbon-working-fraction
interpretation may remain a useful and possibly new application, but the
mathematical status should be changed to **REDUCED TO NAMED SOURCE** (with the
elementary specialization proved for completeness), not advertised as a new
sharp TV theorem.

The corrected factor in Theorem 5.2 is also **correct**: under
`0 <= x_i(t) <= X_max`, one has
`|x_head(t)-x_tail(t)| <= X_max`, not `2 X_max`.

### B. Exact reduction to the Hilbert-metric theorem

For the pure tilt,

\[
 \ell_i:=\frac{p_i}{q_i}=\frac{e^{\lambda w_i}}{Z}.
\]

Because every `q_i` is positive and the finite support contains states
attaining both extrema of `w`, the likelihood-ratio oscillation is exactly

\[
 \log\frac{\max_i\ell_i}{\min_i\ell_i}
 =\lambda(\max_iw_i-\min_iw_i)=\lambda R_W.
\]

Thus the `<=` in the proof's displayed likelihood-ratio spread may be
strengthened to equality. This oscillation is precisely the Hilbert
projective distance `H(p,q)` on the positive probability simplex. Cohen and
Fausti, *Hyperbolic contractivity and the Hilbert metric on probability
measures*, arXiv:2309.02413, Section 5, prove the sharp bound

\[
 \|p-q\|_1\le 2\tanh\!\left(\frac{H(p,q)}4\right),
\]

and its general-measure corollary, with attainability. Their total-variation
norm convention is the full `L^1` norm; with the convention in `PROOF.md`,
`TV=(1/2)||p-q||_1`, their result becomes exactly

\[
 TV(p,q)\le\tanh\!\left(\frac{\lambda R_W}{4}\right).
\]

Lemma 3 then gives `f <= TV`. Consequently the carbon/hydration statement is
a direct corollary of that source plus the elementary payload-range duality
bound. A self-contained proof is appropriate, but the source and the
convention conversion must be stated where Theorem 1B appears.

### C. Direct proof and equality cases

The endpoint argument in `PROOF.md` is valid. More explicitly, if
`a <= ell <= b` and `E_q ell=1`, with `0<a<=1<=b`, convexity gives

\[
 TV(p,q)=\frac12E_q|\ell-1|
 \le \frac{(b-1)(1-a)}{b-a}.
\]

The right-hand side increases with `b` at fixed `a` and decreases with `a`
at fixed `b`; hence a ratio constraint `b/a <= K` is saturated at the
maximum. Writing `b=Ka`, optimization over `a in [1/K,1]` gives

\[
 a=K^{-1/2},\qquad b=K^{1/2},\qquad
 TV_{\max}=\frac{\sqrt K-1}{\sqrt K+1}.
\]

For nonzero span, equality in the complete Theorem 1B chain requires all of
the following:

1. the likelihood ratio takes only the two values `K^{-1/2}` and
   `K^{1/2}`; equivalently, under the pure tilt every positive-probability
   state has `w=w_min` or `w=w_max`;
2. under `q`, the total mass of the high-likelihood block is
   `1/(sqrt(K)+1)` and that of the low-likelihood block is
   `sqrt(K)/(sqrt(K)+1)`; `p` swaps these two block masses;
3. to have `f=TV`, the normalized carbon payload is one on the block where
   `p-q` has the desired positive sign and zero on the other block (up to
   reversing the desired response).

Several microstates may occur inside either endpoint block, but the
conditional distribution within each block must be unchanged between `p`
and `q`. The phrase "reciprocal endpoint probabilities" is therefore
directionally right but should be replaced by this explicit characterization.

### D. Integer water occupancy

The integer-occupancy sentence in Theorem 1B is correct and does not suffer
from the earlier Theorem 1 sharpness defect. If literal occupancies are
nonnegative integers and the allowed span is the fixed integer `R_W=m`, choose
two states with occupancies `0` and `m` and the reference weights stated
above. This attains

\[
 TV=\tanh(\lambda m/4)
\]

for every `lambda>0`. What becomes discrete is the set of ceilings available
as `m` varies, or equivalently the set of target fractions for which equality
is possible when `lambda` is fixed and one prescribes `f` first:

\[
 f=\tanh(\lambda m/4),\qquad m\in\mathbb N.
\]

Accordingly, the inversion

\[
 R_W\ge \frac{4\operatorname{artanh}(f)}{\lambda}
\]

becomes the exact integer requirement

\[
 R_W\ge
 \left\lceil\frac{4\operatorname{artanh}(f)}{\lambda}\right\rceil
\]

when `R_W` is a literal integer span. Equality in the real-valued lower bound
need not be attainable after taking the ceiling.

### E. Bounded likelihood ratios, differential privacy, and parameter meaning

The binary extremizer is the familiar extremizer for bounded likelihood-ratio
problems. The most exact prior-art equivalence is the Hilbert-metric one:
Theorem 1B controls the **oscillation**

\[
 H=\sup_i\log\ell_i-\inf_i\log\ell_i,
\]

not an independently centered absolute log-likelihood bound.

There is also a differential-privacy analogy, but it must be stated with care.
If two laws satisfy the symmetric pure-privacy inequalities

\[
 e^{-\epsilon}\le p_i/q_i\le e^{\epsilon},
\]

then `H <= 2 epsilon`, and the Hilbert bound yields the standard estimate

\[
 TV(p,q)\le\tanh(\epsilon/2)
 =\frac{e^\epsilon-1}{e^\epsilon+1}.
\]

The sharp binary pair is the same reciprocal-likelihood/randomized-response
geometry that appears in differential-privacy extremal mechanisms; compare
Kairouz, Oh, and Viswanath, *Extremal Mechanisms for Local Differential
Privacy*, JMLR 17(17), 2016. But an oscillation bound `H` alone does **not**
generally imply the centered inequalities with `epsilon=H/2`. That centering
occurs at the TV extremizer. Therefore Theorem 1B should not be described as
"the epsilon-DP bound with epsilon=lambda R_W/2" for every tilted pair.

### F. Scope counterexamples remain decisive

The formula fails as an identity for the intended physical system, rather
than merely becoming nonsharp, if humidity changes the state support,
intrinsic energies, degeneracies, morphology, temperature, carbon chemical
potential, or a second independent sufficient statistic. Likewise, a
metastable or hysteretic humidity branch need not be an equilibrium
exponential tilt. The theorem is therefore a falsification bound for a fixed
finite-state pure-tilt architecture, not a universal humidity-swing material
limit.

### G. Recheck of Theorem 5.2's corrected factor

In Theorem 5.2 of `THERMODYNAMIC_THEOREM_MEMO.md`, the hypotheses give

\[
 0\le x_i(t)\le X_{\max}.
\]

Hence, for every oriented edge,

\[
 |x_{\mathrm{head}(e)}-x_{\mathrm{tail}(e)}|\le X_{\max}.
\]

Together with `|Delta g_e| <= epsilon g_e^0`, this proves

\[
 |R_e|\le\tau\epsilon g_e^0X_{\max}
\]

and therefore

\[
 \|\Phi\|_{G_0^{-1}}
 \le\tau\epsilon X_{\max}
       \left(\sum_e g_e^0\right)^{1/2}.
\]

The factor one is correct. A factor two would apply under the weaker signed
hypothesis `|x_i| <= X_max`; it is unnecessary here because `x_i` is
nonnegative. The projection formula and norm-contraction step also recheck.
The final graph-level bound need not be globally sharp, because projection
can discard much of `R` and simultaneous saturation on all edges may be
incompatible with vertex values. The manuscript should claim correctness,
not universal sharpness, for (5.7).

### H. Required revision and final status

1. Cite Cohen--Fausti directly in Theorem 1B and identify
   `H(p,q)=lambda R_W`.
2. Relabel the mathematical TV ceiling as **REDUCED TO NAMED SOURCE**; retain
   only the hydration/carbon specialization as a candidate application-level
   contribution.
3. State the full equality architecture, including the carbon-payload
   saturation needed for `f=TV`.
4. Add the exact ceiling formula for literal integer occupancy.
5. Distinguish Hilbert oscillation from a symmetrically centered
   differential-privacy parameter.
6. Keep Theorem 5.2's corrected factor one and avoid calling the complete
   graph bound sharp without an attainability proof.

**Final hostile verdict:** Theorem 1B survives mathematically but its core
novelty claim does not. It is a correct, sharp, physically interpretable
specialization of known TV--Hilbert geometry. Theorem 5.2's corrected constant
survives unchanged.

---

## Addendum — 2026-08-08: extremal-design Sections 4--7 and Theorems 1C--1E

### A. Overall verdict: MAJOR REPAIR, NONFATAL

The exact feasible-region theorem, the carbon--hydration Pareto frontier, and
the independent-module ceiling survive hostile review. The principal defect
is in Section 6 of `EXTREMAL_DESIGN_THEOREM.md`: the three-defect identity
silently substitutes the **allowed** hydration span for the **actual**
likelihood-ratio span. It is false in that scope. The theorem is correct after
either imposing exact span saturation or adding a fourth, nonnegative
span-slack defect. This is a material theorem-statement error, but it does not
invalidate Sections 4, 5, or 7.

Theorems 1C and 1E in `PROOF.md` are correct, subject to sharper scope and
equality wording. Theorem 1D's inequalities are correct, but the first
unbounded-large-domain bound is attained only as a supremum, not by a finite
binary equality architecture.

### B. Theorem 4.1: exact feasible region

The declared region is correct for the optimization class
`osc(W) <= R`, with real-valued `W` and freely chosen finite-state model data:

\[
 (v,\delta)=(0,0)
\]

or

\[
 0<v\le \tanh(a/4),\qquad
 \frac{4v\operatorname{artanh}v}{a}\le\delta\le v,
 \qquad a=\lambda R.
\]

The necessity proof is valid. The lower bound follows from
`lambda Delta W=J(p,q)` and the sharp Jeffreys--TV inequality; the upper bound
is TV duality applied to `(W-min W)/R`. For `v>0`, combining the two delta
bounds already implies `v <= tanh(a/4)`, so the separately displayed ceiling
is redundant but useful.

The binary sufficiency construction also checks. With

\[
 d=\frac{a\delta}{v},
\]

the conditions give `4 artanh(v) <= d <= a`, and the equation

\[
 F_d(t)=v
\]

has the stated roots

\[
 t=\frac{(1-v)\pm
 \sqrt{(1-v)^2-4v/(e^d-1)}}{2}.
\]

The discriminant condition is exactly `d >= 4 artanh(v)`. The constructed
gap `d/lambda` is at most `R` and gives `Delta W/R=delta`.

Two scope qualifications are essential:

1. for literal integer occupancies, the region remains necessary but is not
   generally sufficient;
2. if one requires `osc(W)=R` exactly with positive mass at both declared
   extrema, the file currently asserts a closure result. That assertion is
   credible by adding vanishing-mass endpoint states, but a short convergence
   proof should replace the present informal sentence.

### C. Theorem 5.1 and Corollary 5.2: Pareto frontier

The frontier

\[
 \max f=h^{-1}(a\delta),
 \qquad h(x)=4x\operatorname{artanh}x,
\]

for `0 <= delta <= tanh(a/4)` is correct over the same freely designed,
real-valued, allowed-span class. The swapped binary construction with

\[
 d=4\operatorname{artanh}(f_*)
\]

attains the upper bound and has gap `d/lambda <= R`. The inverse formulas and
the target-conditioned response ratio

\[
 \frac{|\Delta C|}{\Delta W}
 \le \frac{R_C\lambda}{4\operatorname{artanh}f}
\]

also check.

The statement must say explicitly that the maximum ranges over the reference
law, water statistic, and payload assignment. It is not generally attainable
for a fixed material, a fixed `q`, integer occupancies, or a chemically fixed
map between `C` and `W`. In those settings it is only an upper bound.

### D. Fatal counterexample to the three-defect identity in its present scope

Sections 4--5 set `a=lambda R` for an **allowed** bound `osc(W)<=R`. Section 6
then writes

\[
 m=\min L=e^{-b},\qquad M=\max L=e^{a-b},
\]

which presupposes

\[
 \log(M/m)=a.
\]

That equality holds only if the actual span saturates the allowance.

An explicit counterexample is:

\[
 \lambda=1,quad R=2,quad a=2,quad
 q=(1/2,1/2),\quad W=(0,1),\quad U=(0,1).
\]

Then

\[
 p=\left(\frac1{1+e},\frac e{1+e}\right),
\]

so

\[
 m=\frac2{1+e},\qquad M=\frac{2e}{1+e},\qquad
 \log(M/m)=1<a.
\]

The payload is perfectly aligned and the likelihood ratio uses both of its
actual endpoints, hence `P=0` and `E_q G=0`. Numerically,

\[
 v=f=0.23105858,qquad
 \tanh(a/4)-f=0.23105858.
\]

Putting `b=-log m` into the stated balance term gives
`B_a(b)=0.06214122`, not `0.23105858`; moreover the asserted identity
`M=e^(a-b)` is itself false. Thus (6.1) is not an identity over the class
declared in Sections 4--5.

### E. Exact repair: a four-defect identity

Let

\[
 a_*:=\log(M/m)=\lambda\operatorname{osc}(W)\le a,
 \qquad b:=-\log m,
\]

and define `B_{a_*}` using the actual span. Then the correct allowed-span
identity is

\[
\begin{aligned}
 \tanh(a/4)-f
 ={}&\underbrace{\left[\tanh(a/4)-\tanh(a_*/4)\right]}_{
       \text{unused-span defect}}\\
 &+B_{a_*}(b)
 +E_q[G_{mM}(L)]
 +P(U,L).
\end{aligned}
\]

Every term is nonnegative. Alternatively, Section 6 may explicitly return to
the exact-span convention `a=a_*`; then the existing three-defect formula is
algebraically correct.

Under the four-defect formulation, complete equality additionally requires
`a_*=a`. Corollary 6.3 must also control the new defect. Its balance estimate
uses `a_*`, not the allowed `a`, while the new term separately bounds how far
the actual span is from saturation. Without this repair, Corollaries 6.2 and
6.3 do not follow in the allowed-span scope.

Under the exact-span convention, the remaining Section 6 calculations check:

- `V_a(b)-v=E_q G` is exact;
- `v-f=P(U,L)` is exact;
- the balance term and its `arcosh` inversion have the correct constants;
- the Markov bound (6.5) is correct;
- equality requires reciprocal endpoint likelihood ratios, support on the
  two hydration endpoint blocks, carbon-payload sign alignment, and the stated
  aggregate block masses.

### F. Theorem 7.1 and Corollary 7.2

The product theorem is correct. Full Cartesian support and additivity imply

\[
 \operatorname{range}\!\left(\sum_jC_j\right)=\sum_jR_{Cj},
\]

the exponential tilt preserves factorization, and applying the one-module
bound followed by the triangle inequality proves (7.1). Equality is attained
when every independently chosen module uses its binary optimum and all carbon
responses share a sign.

The comparison

\[
 f_{\rm ind,max}=\tanh(\lambda r/4),\qquad
 f_{\rm coll,max}=\tanh(\lambda Nr/4)
\]

and the small-driving ratio tending to `N` are also correct. This is an
extremal comparison between two architecture classes, not a theorem that an
arbitrary interacting or cooperative material outperforms an independent
one. A correlated architecture with nonoptimal reference masses, hysteresis,
or slow relaxation may perform worse.

The product conclusion fails if the reference law is correlated, if `W` or
`C` is nonadditive, or if humidity changes the support or Hamiltonian outside
the declared tilt. Those are indispensable hypotheses, not technicalities.

### G. `PROOF.md` Theorem 1C

The factorized-domain inequality is correct for a finite full Cartesian
product with factorized `q` and additive observables. The range identity,
factorization of `p`, and triangle inequality all check.

The site-count corollary should replace its reused symbol `n` by a declared
maximum domain size `n_max`. The logical conclusion is that an observed
fraction `f_total` forces at least one domain to have site count

\[
 n_b\ge
 \left\lceil
 \frac{4\operatorname{artanh}(f_{\rm total})}
      {\lambda m_0}
 \right\rceil,
\]

provided each site's contribution to span is at most `m_0`. This remains a
model-rejection statement. Exceeding the ceiling could instead signal failed
factorization, nonadditive observables, support changes, or a non-pure tilt;
it does not uniquely diagnose cooperativity.

### H. `PROOF.md` Theorem 1D

Both capacity-fraction inequalities are correct convex-mixture bounds. The
first sharpness sentence is not.

For domains with `R_Wb>m` but no finite upper span, their response fractions
are strictly below one for every finite full-support exponential tilt. Thus

\[
 f_{\rm total}\le(1-\rho)a+\rho
\]

has the best possible uniform constant, but equality with `rho>0` is not
attained by any finite-span binary architecture. It is approached only as the
large-domain spans tend to infinity. The first bound is **sharp as a
supremum**, not as a maximum.

The refined bound

\[
 f_{\rm total}\le(1-\rho)a+\rho b
\]

is genuinely attainable in the abstract block class when `M>m`, small and
large domains use spans `m` and `M`, respectively, their binary equality
architectures are available, and all response signs align. These assumptions
should accompany the sharpness claim.

### I. `PROOF.md` Theorem 1E

The hidden-reweighting certificate

\[
 \operatorname{osc}(r)
 \ge \max\{0,4\operatorname{artanh}(f)-\lambda R_W\}
\]

is correct. It follows from the sharp TV--Hilbert inequality, payload duality,
and subadditivity of oscillation. It is relative to the declared `W` and
`lambda`; it does not identify a unique physical hidden coordinate.

The written equality construction proves sharpness only in the positive-bound
branch `lambda R_W <= 4 artanh(f)`. To complete the proof, split the cases:

1. if `lambda R_W <= 4 artanh(f)`, use the swapped binary pair with
   Hilbert span `4 artanh(f)` and align the water and residual differences;
2. if `lambda R_W >= 4 artanh(f)`, set the binary Hilbert span to
   `lambda R_W`, take `r` constant, and choose the reference mass `t` solving
   `F_{lambda R_W}(t)=f`. Such a solution exists exactly because
   `f <= tanh(lambda R_W/4)`.

This supplies equality for `0<f<1` over the declared real-statistic class.
The energy-span interpretation is dimensionally and algebraically correct,
but remains a lower bound on state-energy modulation, not on work or energy
consumption.

### J. Novelty and scope verdict

- Sections 4--5 appear to be a useful exact joint-range synthesis of known
  sharp Jeffreys--TV and Hilbert--TV inequalities with a binary realization.
  Mathematical priority remains uncertain; use **PROVISIONALLY NOVEL** only
  for the carbon/hydration specialization after a joint-divergence search.
- Section 6 is elementary exact defect bookkeeping once the span convention is
  repaired; do not portray it as a deep new rigidity theory.
- Section 7 is elementary tensorization, and the contrast between independent
  and concerted switching has close conceptual ancestry in classical
  cooperative/allosteric binding models. Its mineral-capture interpretation
  may be useful, but broad mathematical novelty language is unwarranted.
- Theorem 1D is an elementary mixture/capacity-fraction consequence, and
  Theorem 1E is an elementary Hilbert-oscillation residual certificate.

**Final classification:** **MAJOR REPAIR** because Theorem 6.1 is false under
the immediately preceding allowed-span convention. **NONFATAL** because the
repair is explicit and the feasible-region, Pareto-frontier, factorized-domain,
capacity-fraction, and hidden-residual inequalities survive.
