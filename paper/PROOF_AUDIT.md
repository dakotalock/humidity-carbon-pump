# Proof Audit

**Verdict:** the main displayed results are mathematically correct under their
declared hypotheses. The sharp metric inequalities and no-pumping principle
are source-reduced; the exact reachable-region completion, product-law
optimization, and explicit kinetic sequence are proved in the manuscript.

## 1. Model consistency

The equilibrium model uses one finite support, a full-support reference law
`q`, fixed observables `W,C`, and a single scalar tilt

`p_i/q_i = exp(lambda W_i)/Z`, with `lambda>0`.

Consequences used later are valid only under this exact model. In particular,
`osc(log(p/q)) = lambda osc(W)` and `p,q` are mutually absolutely continuous.
The manuscript correctly separates a literal integer water count from a
general real-valued hydration coordinate.

## 2. Lemma `jeffreys`

From `log(p_i/q_i)=lambda W_i-log Z`,

`D(p||q)+D(q||p) = sum_i (p_i-q_i) log(p_i/q_i)`

and normalization removes `log Z`, yielding `J=lambda Delta W`.

**Status:** **PROVED**. No hidden regularity or limiting argument is used.

## 3. Lemma `classical`

### Jeffreys lower bound

The paper uses half-`L1` total variation. With that convention the sharp bound
is `J >= 4 v artanh(v)`. Coarse-graining to a TV-attaining binary partition
cannot increase either directed KL divergence; binary minimization gives the
swapped pair. The constant agrees with Sason's half-Jeffreys convention after
doubling.

**Status:** **REDUCED TO NAMED SOURCE**, with a valid proof sketch.

### Likelihood-span ceiling

For `L=p/q`, `E_q L=1`, and endpoint likelihood ratios with fixed ratio
`exp(H)`, convexity of `|L-1|` puts the maximizer on the endpoints. Optimizing
their placement gives reciprocal endpoints `exp(+-H/2)` and
`v=tanh(H/4)`.

**Status:** **REDUCED TO NAMED SOURCE**, with a valid endpoint-chord outline.

## 4. Exact reachable region, Theorem `region`

### Necessity

1. `a delta = lambda Delta W = J` by Lemma `jeffreys`.
2. `J >= h(v)=4v artanh(v)` gives `delta >= h(v)/a`.
3. Since `(W-min W)/R` has oscillation at most one, TV duality gives
   `delta <= v`.
4. Combining the last two inequalities gives `4 artanh(v)<=a`, hence
   `v<=tanh(a/4)`.

### Sufficiency

For a feasible nonzero pair set `d=a delta/v`. Then
`4 artanh(v)<=d<=a`. On two states with water values `0,d/lambda`, the high
state's probability increase under a `d`-tilt is the continuous function

`F_d(t)=exp(d)t/(1-t+exp(d)t)-t`.

It vanishes at both endpoints and has maximum `tanh(d/4)` at
`t=(1+exp(d/2))^{-1}`. Feasibility gives `v<=tanh(d/4)`, so an interior `t`
with `F_d(t)=v` exists. The constructed span is `d/lambda<=R` and its mean
change is `(d/lambda)v=R delta`.

**Status:** **PROVED**. The result uses an allowed span, not necessarily the
exact used span. Exact sufficiency is for a real-valued statistic; integer
occupancies add a discrete obstruction.

## 5. Pareto frontier, Theorem `pareto`

For every carbon observable, `f<=v`; monotonicity of `h` and Theorem `region`
give `h(f)<=a delta`. Thus `f<=h^{-1}(a delta)`. Conversely, the swapped binary
Jeffreys extremizer at `f_*=h^{-1}(a delta)` uses log span
`d=4 artanh(f_*)<=a`, attains `v=f_*`, and aligning the normalized carbon
payload with the variation sign attains the same carbon fraction.

**Status:** **PROVED AS AN ATTAINED MAXIMUM**. It is not merely a supremum.

## 6. Factorized-domain theorem

The product reference law and additive `W` make the tilt factorize. Applying
the single-domain span ceiling to each marginal, using
`osc(sum_b C_b)=sum_b osc(C_b)` on the full Cartesian support, and then the
triangle inequality proves the result. Inverting the common-domain ceiling
gives the displayed size exclusion.

**Status:** **PROVED SPECIALIZATION**. The theorem assumes independence,
Cartesian support, and additive observables.

## 7. Four-state linkage results

Write the carbon occupancy as a logistic function with score
`log x+d(y)`. At fixed endpoints, translating `log x` maximizes the absolute
difference when the two scores are opposite, giving Proposition `fixedend`.

For the joint theorem, conditioning on water gives carbon probabilities
`u_0=x/(1+x)` and `u_1=kappa x/(1+kappa x)`. The carbon change factors into

`(u_1-u_0) [L(log s+log rho)-L(log s)]`.

The water-bias variable ranges `s` over all positive values. The second factor
has unique maximum magnitude `tanh(log rho/4)` at `s=rho^{-1/2}`. The first
has unique maximum magnitude `tanh(|log kappa|/4)` at
`x=kappa^{-1/2}` when `kappa!=1`. Substitution gives
`y=(kappa rho)^{-1/2}`. The sign is `sign(kappa-1)`.

**Status:** **PROVED**. For finite positive parameters the maximum is attained;
the limiting ceiling as interaction magnitude tends to infinity is a
supremum, not a finite-parameter maximum. The inverse threshold follows by
strict monotonicity of `tanh`.

## 8. Fixed-conductance no-pumping lemma

With `x_i=p_i/pi_i`, current on an oriented edge is
`j_e=g_e(x_i-x_j)`. Fixed conductances allow integration to
`Phi_e=g_e(X_i-X_j)`. Periodic conservation makes `Phi` divergence-free.
Multiplying vertex balance by `X_i` and summing yields a sum of nonnegative
terms `sum_e Phi_e^2/g_e=0`, hence all integrated currents vanish.

**Status:** **PROVED / REDUCED TO NAMED SOURCE**. It is the fixed-branching
classical no-pumping case.

## 9. Structural kinetic nonidentifiability theorem

The construction has three unit phases and full-support equilibria
`pi_j=1-2delta`, `pi_i=delta`. In each phase the entering edge has conductance
one and the other edges have conductance `epsilon=delta^3`.

### Uniform phase-map bound

- Each closed-edge rate is at most `delta^2`.
- The column `l1` norm of the closed-edge perturbation is at most
  `4 delta^2`.
- Markov semigroups are `l1` contractions, so Duhamel gives the stated bound.
- The open two-state pair relaxes at rate at least `1/delta`; the remaining
  equilibrium leakage and transient contribute at most
  `2delta/(1-delta)+2exp(-1/delta)`.

Thus the three phase maps converge uniformly to the deterministic transfer
maps `P_0,P_1,P_2`, whose composition sends every probability vector to state
2. Positivity of the finite-`delta` period propagator gives a unique periodic
state; the uniform estimate forces it and the successive phase-boundary states
to converge to states 2, 0, and 1.

### Current limit

Closed-edge instantaneous currents are bounded by `2 delta^2`; their
unit-phase contributions vanish. Statewise mass balance then makes the current
on the active incoming edge tend to one in each phase. Periodic conservation
makes the three full-period oriented currents equal. The paired protocol with
the same equilibria and fixed conductances has exactly zero current by the
previous lemma.

**Status:** **PROVED AFTER EXPLICIT UNIFORM ESTIMATES**. The qualitative
phenomenon is **SOURCE-GROUNDED**, not novel stochastic-pump theory.

## 10. Four-defect identity

For positive actual span, the allowed ceiling gap is split into:

1. declared-span slack;
2. imbalance of the endpoint likelihood values;
3. loss from likelihood mass at interior values; and
4. loss from carbon payload not aligned with the variation sign.

Each step is an exact algebraic identity and each term is nonnegative. If the
actual span is zero, `p=q` and the entire gap is the unused-span term; the
quotient formulas are correctly not invoked.

**Status:** **PROVED**. It is not a quantitative norm-stability theorem.

## 11. Conditional empirical arithmetic

Independent recomputation gives:

- carbon swing interval `0.64131--0.65032 mmol g^-1`;
- normalized fraction `0.7634642857--0.7741904762` under the `0.84` range;
- `lambda=log(80/15)=1.6739764336`;
- nominal minimum span `2.4001966204`;
- digitization-conservative minimum span `2.2036773063`;
- digitized water-loading difference `12.61` with interval `11.96--13.26`.

**Status:** **NUMERICALLY VERIFIED, PHYSICALLY CONDITIONAL**.

## 12. Open or external dependencies

1. Priority of the exact reachable-region packaging remains externally
   unverified.
2. The empirical endpoints are not shown to lie on one equilibrium pure-tilt
   branch; reported order dependence points the other way.
3. The domain normalization is assumed, not inferred.
4. The stochastic ring has no carbon stoichiometry or reservoir embedding.
5. No theorem connects these diagnostics to material capacity, cycle work,
   rate, stability, or industrial performance.
