# Extremal equilibrium design theorem for humidity-driven carbon swing

## Executive status

The results in this file concern a **finite-state equilibrium exponential-tilt
model only**.  They do not bound transient uptake, cycle productivity, process
water loss, regeneration work, or absolute gravimetric capacity without
additional assumptions.

| Item | Status |
|---|---|
| Sharp total-variation bound in terms of bounded likelihood-ratio oscillation | **REDUCED TO NAMED SOURCES** (Binette; Cohen--Fausti, independently reproved below) |
| Fixed-reference subset-mass formula | **REDUCED TO NAMED SOURCE / PROVED SPECIALIZATION** (Cohen--Fausti Lemma 5.1; direct proof below) |
| Sharp Jeffreys--total-variation lower bound | **REDUCED TO NAMED SOURCE** (Sason; general provenance Gilardoni) |
| Maximum carbon working fraction at fixed humidity log-ratio and water-state range | **PROVED** |
| Exact feasible region for total variation and normalized hydration displacement | **PROVED** |
| Exact carbon--hydration Pareto frontier | **PROVED** |
| Four-defect equality and quantitative near-equality architecture | **PROVED** |
| Independent-module penalty and cooperative all-or-none benchmark | **PROVED** |
| Claim that any of these is a process-water or minimum-work theorem | **FALSE** |
| Priority of the carbon/water specialization and feasible-region synthesis | **PROVISIONALLY NOVEL** pending external review |
| Priority of the four-defect bookkeeping identity | **NOT CLAIMED**; exact but elementary |

The principal new design statement is simple to state.  If changing water
activity gives the natural-parameter increment `lambda > 0`, and the largest
water-occupancy difference between equilibrium states is `R_W`, then no fixed
bounded carbon observable can change by more than the fraction

`tanh(lambda R_W / 4)`

of its full state-space range.  This is sharp.  Exact equality requires an
effectively binary, all-or-none switch between the two extreme hydration
macrostates, with the dry and wet endpoint probabilities interchanged.

## 1. Declared model and notation

Let `Omega` be a finite state space.  Let `q_i > 0` be the equilibrium
probability of state `i` at the first humidity endpoint.  Hold temperature,
carbon chemical potential, the reference state energies, and the accessible
state space fixed.  Changing only the water chemical potential gives

`p_i = q_i exp(lambda w_i) / Z`,

where

`Z = sum_i q_i exp(lambda w_i)` and `lambda = beta Delta mu_W > 0`.

For ideal water vapor at fixed temperature,

`lambda = log(a_wet/a_dry)`.

Let `W(i)=w_i` be water occupancy and `C(i)=c_i` be a fixed carbon-payload
observable.  Write

`R_W = max_i w_i - min_i w_i > 0`,

`R_C = max_i c_i - min_i c_i > 0`,

`Delta W = E_p[W]-E_q[W]`,

`Delta C = E_p[C]-E_q[C]`,

`v = TV(p,q) = (1/2) sum_i |p_i-q_i|`,

`delta = Delta W/R_W`,

`f = |Delta C|/R_C`, and `a = lambda R_W`.

The assumptions that the state space and observables are the same at both
endpoints are essential.  Humidity-induced morphology changes, support changes,
proton-reservoir changes, temperature changes, or other conjugate forces are not
silently included in `lambda W`.

## 2. Classical probability lemmas, with conventions audited

### Lemma 2.1 (exact exponential-tilt identity)

Let

`J_full(p,q)=D(p||q)+D(q||p)`.

Then

`J_full(p,q)=lambda Delta W`.

#### Proof

Since `log(p_i/q_i)=lambda w_i-log Z`,

`J_full = sum_i (p_i-q_i) log(p_i/q_i)`

`= lambda sum_i (p_i-q_i)w_i - log Z sum_i(p_i-q_i)`

`= lambda Delta W`.

The last term vanishes because both distributions have total mass one.  QED.

This is the standard exponential-family Jeffreys identity, not new
mathematics.

### Lemma 2.2 (sharp Jeffreys lower bound)

For `0 <= v < 1`,

`J_full(p,q) >= h(v) := 4 v artanh(v)`.

Equality is attained by the swapped binary pair

`q=((1+v)/2,(1-v)/2)`,

`p=((1-v)/2,(1+v)/2)`,

up to relabeling.

#### Proof

Choose `A` with `p(A)-q(A)=v`; such a set exists on a finite state space.
Coarse-graining to `{A,A^c}` cannot increase either directed relative
entropy.  Write `q(A)=b`, so `p(A)=b+v`, with `0<b<1-v`.  The binary full
Jeffreys divergence is

`j_v(b)=v log[((b+v)(1-b))/(b(1-b-v))]`.

Differentiation gives its unique stationary point at
`b=(1-v)/2`.  The second derivative is positive because it is the sum of the
two positive differences

`v[1/b^2-1/(b+v)^2]`

and

`v[1/(1-b-v)^2-1/(1-b)^2]`.

Hence this point is the global minimum.  Substitution yields

`j_v((1-v)/2)=2v log[(1+v)/(1-v)]=4v artanh(v)`.

The displayed swapped binary pair attains equality.  QED.

#### Source and convention

This is I. Sason, *IEEE Transactions on Information Theory* **61** (2015),
701--707, Proposition 4, doi:10.1109/TIT.2014.2387065, after doubling
Sason's half-Jeffreys convention.  The general symmetric `f`-divergence
provenance is G. L. Gilardoni, *Comptes Rendus Mathematique* **343** (2006),
763--766, doi:10.1016/j.crma.2006.10.027, with corrigendum
doi:10.1016/j.crma.2010.02.006.  A self-contained binary coarse-graining proof
already appears in `PROOF.md`.

### Lemma 2.3 (sharp Hilbert--variation upper bound)

Let `L_i=p_i/q_i`, `m=min_i L_i`, and `M=max_i L_i`.  If

`log(M/m) <= a`,

then

`v <= tanh(a/4)`.

The constant is sharp.

#### Proof

Because `E_q[L]=1`, one has `m <= 1 <= M`.  Convexity of
`phi(x)=|x-1|` implies that its graph on `[m,M]` lies below the chord joining
its endpoint values.  Taking expectations and using `E_q[L]=1` gives

`v = (1/2)E_q|L-1|`

`<= (M-1)(1-m)/(M-m)`.                                      (2.1)

For a fixed ratio `M/m=e^a`, write

`m=e^(-b)`, `M=e^(a-b)`, with `0 <= b <= a`.

The right side of (2.1) is

`V_a(b) = (e^b-1)(e^(a-b)-1)/(e^a-1)`.

The identity

`tanh(a/4) - V_a(b)`

`= [e^b + e^(a-b) - 2e^(a/2)]/(e^a-1)`

`= 2e^(a/2)[cosh(b-a/2)-1]/(e^a-1)`                         (2.2)

shows that the maximum is uniquely attained at `b=a/2` and is
`tanh(a/4)`.

To attain the bound, take a binary likelihood ratio with values
`e^(-a/2)` and `e^(a/2)`, and choose the `q`-mass of the second value to be

`t_* = 1/(1+e^(a/2))`.

Then `E_q[L]=1` and direct substitution gives
`v=tanh(a/4)`.  QED.

The fixed-`m,M` chord inequality (2.1) appears as Corollary 5 in O. Binette,
"A Note on Reverse Pinsker Inequalities," *IEEE Transactions on Information
Theory* **65** (2019), 4094--4096, doi:10.1109/TIT.2019.2896192.  Optimizing
that expression at fixed `M/m` gives the displayed hyperbolic-tangent bound.
The same sharp result is stated explicitly in Hilbert-projective language by
S. N. Cohen and E. Fausti, *Hyperbolic contractivity and the Hilbert metric on
probability measures*, arXiv:2309.02413v2 (2024), Theorem 5.1 and Corollary
5.2.1.  Their displayed total-variation norm is the full `L^1` norm, hence
their factor `2` becomes the bound above for `v`.  The probability inequality
is therefore not claimed as new here, and its priority should not be assigned
solely to the later Hilbert-metric formulation.

In the humidity tilt,

`log(max_i(p_i/q_i)/min_i(p_i/q_i)) = lambda R_W = a`,

so the lemma applies with equality in its distance parameter.

## 3. Maximum working-fraction theorem

### Theorem 3.1 (sharp fixed-range carbon-swing ceiling)

Under the model of Section 1,

`f <= v <= tanh(lambda R_W/4)`.                              (3.1)

Consequently,

`|Delta C| <= R_C tanh(lambda R_W/4)`.                       (3.2)

The bound is sharp over the declared finite-state class for every
`lambda R_W > 0`.

#### Proof

Normalize the carbon payload as

`U=(C-min C)/R_C`, so `0 <= U <= 1`.

Total-variation duality gives

`f=|E_p[U]-E_q[U]| <= v`.

The humidity tilt has likelihood-ratio oscillation exactly `lambda R_W`.
Lemma 2.3 gives the second inequality in (3.1).

For sharpness, use two macrostates with

`(W,C)=(w_min,c_min)` and `(w_max,c_max)`

for a positive humidity response, or reverse the carbon labels for dry
capture/wet release.  Let the high-water macrostate have dry-endpoint mass

`q_high = 1/(1+e^(lambda R_W/2))`.

After the tilt,

`p_high = e^(lambda R_W/2)/(1+e^(lambda R_W/2)) = 1-q_high`.

Thus both the carbon-observable inequality and Lemma 2.3 are equalities.
QED.

### Corollary 3.2 (target feasibility and inversion)

A target working fraction `0 < f_target < 1` can occur in the declared class
only if

`lambda R_W >= 4 artanh(f_target)`                           (3.3)

or equivalently

`R_W >= 4 artanh(f_target)/lambda`.                          (3.4)

These conditions are sufficient in the abstract finite-state class because
the two-macrostate construction attains equality.

For ideal vapor with humidity/activity ratio `rho=a_wet/a_dry > 1`,

`rho^(R_W) >= ((1+f_target)/(1-f_target))^2`.                (3.5)

#### Design-scale illustration, not material validation

For `rho=4`, the maximum range fraction is

`f_max = (2^(R_W)-1)/(2^(R_W)+1)`.

Thus `R_W=1,2,3,4,5` give maxima `1/3`, `3/5`, `7/9`, `15/17`, and
`31/33`, respectively.  A 90% working fraction requires
`R_W >= 4.2479` in the occupancy units used by the state model.  These numbers
do not establish that a real material possesses such equilibrium macrostates.

### Theorem 3.3 (exact fixed-reference partition formula)

Suppose the dry-endpoint distribution `q` is fixed, while `W` and `C` may be
assigned subject to `osc(W) <= R` and `osc(C) <= R_C`.  Put `a=lambda R` and

`F_a(t) = t(1-t)(e^a-1)/[1+t(e^a-1)]`, `0 <= t <= 1`.

Then the largest attainable normalized carbon swing is

`max_(A subset Omega) F_a(q(A))`.                            (3.6)

It is attained by assigning `W=R` and one carbon endpoint on `A`, and
`W=0` and the other carbon endpoint on its complement, with the carbon labels
oriented to the desired sign.

#### Proof

For an arbitrary assignment, let `A={i:p_i>q_i}`.  Then

`v=p(A)-q(A)`.

Write `t=q(A)` and

`r_A=E_q[e^(lambda W)|A]`,

`r_B=E_q[e^(lambda W)|A^c]`.

The occupancy-span bound gives `r_A/r_B <= e^a`.  Also

`p(A)=t r_A/[t r_A+(1-t)r_B]`.

At fixed `t`, this expression is increasing in `r_A/r_B`, so

`v <= F_a(t) <= max_B F_a(q(B))`.

Since `f<=v`, this proves the upper bound.  Conversely, for any subset `A`,
the endpoint assignment stated in the theorem has `r_A/r_B=e^a`, gives
`v=F_a(q(A))`, and saturates the payload bound.  Maximizing over `A` proves
(3.6).  QED.

The continuous maximizer of `F_a` is
`t_*=1/(1+e^(a/2))`, which recovers Theorem 3.1.  Thus a fixed material whose
reference-state probabilities cannot aggregate into a macrostate with mass
near `t_*` has an additional discrete partition penalty even before kinetics
is considered.

The probability formula behind (3.6) is the positive-tilt specialization of
the reference-measure-resolved Hilbert-ball estimate in Cohen--Fausti Lemma
5.1.  The carbon/hydration interpretation is an application, not a new
probability inequality.

### Why this is stronger than the existing water-displacement bound

Combining `lambda Delta W >= 4f artanh(f)` with only the crude bound
`Delta W <= R_W` yields `4f artanh(f) <= a`.  The sharp fixed-range result is
`4 artanh(f) <= a`, which is strictly stronger for `0<f<1`.  For example,
at `a=1`, `f=0.4` passes the former necessary test because
`4f artanh(f) approximately 0.678 < 1`, but is impossible by Theorem 3.1,
which gives `f <= tanh(1/4) approximately 0.2449`.

## 4. Exact hydration--variation feasible region

The next theorem uses an **allowed occupancy span** rather than requiring that
every model use both bounding values.  Fix `R>0`, assume `osc(W) <= R`, and
put

`a=lambda R`, `delta=Delta W/R`.

### Theorem 4.1 (exact feasible region)

A pair `(v,delta)` is realized by some finite-state exponential water tilt
with `osc(W) <= R` if and only if either

`v=delta=0`,

or

`0 < v <= tanh(a/4)` and

`4v artanh(v)/a <= delta <= v`.                              (4.1)

Every nonzero feasible pair is realized by a two-state model.

#### Proof: necessity

Lemmas 2.1 and 2.2 give

`a delta = lambda Delta W >= 4v artanh(v)`.

Because `(W-min W)/R` takes values in `[0,1]`, total-variation duality gives

`delta=Delta W/R <= v`.

Combining these inequalities yields

`4 artanh(v) <= a`,

and hence `v <= tanh(a/4)`.

#### Proof: sufficiency

Take a nonzero pair satisfying (4.1) and define

`d = a delta/v`.

Then

`4 artanh(v) <= d <= a`.                                    (4.2)

Use two states with water occupancies `0` and `d/lambda`, so their span is at
most `R`.  If the high-water state has reference probability `t`, its change
under the tilt is

`F_d(t) = e^d t/(1-t+e^d t) - t`.

This continuous function vanishes at `t=0,1` and has maximum
`tanh(d/4)` at `t=1/(1+e^(d/2))`.  Condition (4.2) is equivalent to
`v <= tanh(d/4)`, so some `t in (0,1)` satisfies `F_d(t)=v`.

Equivalently, one may use either root

`t = [(1-v) +/- sqrt((1-v)^2-4v/(e^d-1))]/2`;                (4.3)

the discriminant is nonnegative precisely under the same condition.

For this binary model,

`Delta W = (d/lambda)v = R delta`.

It therefore realizes the prescribed pair.  QED.

### Exact-range qualification

Theorem 4.1 is exact for the class `osc(W) <= R`.  If one insists that
`osc(W)=R` exactly and that every extreme state have strictly positive mass,
the same set is the closure of the feasible region: unused endpoint states can
be added with masses tending to zero.  Exact attainment of every interior pair
under that stronger convention is not claimed here.

The sufficiency construction also treats `W` as a real-valued state statistic.
If `W` is required to be an integer molecule count, (4.1) remains necessary
but exact sufficiency can fail because `d/lambda` need not be an allowed
occupancy gap.  The chemically admissible state-geometry bound in `PROOF.md`
must then be imposed as an additional discrete constraint.

## 5. Exact carbon--hydration Pareto frontier

Let

`h(x)=4x artanh(x)`, `0 <= x < 1`.

It is continuous and strictly increasing.

### Theorem 5.1 (maximum carbon swing at prescribed hydration displacement)

Fix `a=lambda R>0` and prescribe

`0 <= delta <= tanh(a/4)`.

Among all finite-state models with `osc(W) <= R` and normalized hydration
displacement `delta`,

`sup f = h^(-1)(a delta)`.                                   (5.1)

The supremum is attained by a binary swapped pair and is therefore a maximum.

Equivalently, the minimum normalized hydration displacement required for a
target fraction `f <= tanh(a/4)` is

`delta_min(f) = 4f artanh(f)/a`.                             (5.2)

In dimensional occupancy units,

`Delta W_min(f) = 4f artanh(f)/lambda`.                      (5.3)

#### Proof

For every model, `f <= v`.  Since `h` is increasing, Theorem 4.1 gives

`h(f) <= h(v) <= a delta`,

which proves the upper bound in (5.1).

If `delta=0`, then Theorem 4.1 forces `v=f=0`, so equality holds in (5.1).
Assume henceforth that `delta>0`.

Let `f_* = h^(-1)(a delta)`.  Then `f_* <= tanh(a/4)`.  Set

`d=4 artanh(f_*) <= a`

and use the swapped binary construction on water states separated by
`d/lambda`.  It has `v=f_*`, carbon payload at the two range endpoints, and

`delta = d f_*/a = h(f_*)/a`.

Thus it attains (5.1).  Equation (5.2) is the inverse statement, and (5.3)
follows by multiplying by `R`.  QED.

### Corollary 5.2 (target-conditioned response-efficiency ceiling)

For any nonzero target fraction `f`,

`|Delta C|/Delta W <= R_C lambda/[4 artanh(f)]`.              (5.4)

This universal target-conditioned bound should be intersected with the
state-geometry secant bound in `PROOF.md`, which may be much tighter when
allowed water occupancies are discrete or chemically constrained.

Equation (5.4) is an equilibrium occupancy-response ratio.  Calling it water
efficiency of a process would be incorrect without water recovery, purge,
evaporation, and cycle accounting.

## 6. Equality and quantitative near-equality architecture

The exact equality construction is not merely one convenient example.  The
following decomposition identifies all ways to lose performance from the
sharp ceiling.

Normalize the payload and orient it so the response is positive:

`U=(C-min C)/R_C` if `Delta C >= 0`,

`U=1-(C-min C)/R_C` if `Delta C < 0`.

Then `0 <= U <= 1` and `f=E_p[U]-E_q[U]`.

Let the declared span budget be `R>0`, let the actual statistic span be
`R_*=osc(W)<=R`, and put `a=lambda R`, `a_*=lambda R_*`. Let

`L=p/q`, `m=min L=e^(-b)`, `M=max L=e^(a_*-b)`,

where `0 <= b <= a_*`. Define the endpoint-interiority penalty

`G_mM(x) = (M-1)(x-m)/(M-m)` for `m <= x <= 1`,

`G_mM(x) = (1-m)(M-x)/(M-m)` for `1 <= x <= M`.

### Theorem 6.1 (exact four-defect decomposition)

Let `v_max=tanh(a/4)`.  Then

`v_max - f = S(a,a_*) + B_(a_*)(b)`

`                 + E_q[G_mM(L)] + P(U,L)`,                 (6.1)

where the span-slack defect is

`S(a,a_*)=tanh(a/4)-tanh(a_*/4)`,                           (6.2)

the balance defect is

`B_(a_*)(b)=2e^(a_*/2)[cosh(b-a_*/2)-1]/(e^(a_*)-1)`,      (6.3)

and

`P(U,L)`

`= E_q[(L-1)_+(1-U)] + E_q[(1-L)_+ U]`.                    (6.4)

Every term on the right is nonnegative.

#### Proof

The allowed-span ceiling first splits exactly as

`tanh(a/4)-f=S(a,a_*)+[tanh(a_*/4)-f]`.

The chord proof of Lemma 2.3, applied at the actual likelihood span `a_*`,
is exact enough to give

`V_(a_*)(b)-v = E_q[G_mM(L)]`.

Identity (2.2), with `a_*` in place of `a`, gives

`tanh(a_*/4)-V_(a_*)(b)=B_(a_*)(b)`.

Finally, because `E_q[L-1]=0`,

`v=E_q[(L-1)_+]=E_q[(1-L)_+]`,

and direct subtraction gives

`v-f=E_q[(L-1)_+(1-U)] + E_q[(1-L)_+U]`.

Adding the four exact differences proves (6.1). QED.

### Corollary 6.2 (complete equality characterization)

For `a>0`, equality `f=tanh(a/4)` holds if and only if, up to states whose
probability is zero and up to reversing the carbon labels:

1. the actual statistic uses the full declared span, `a_*=a`;
2. `b=a/2`, equivalently the endpoint likelihood ratios are
   `e^(-a/2)` and `e^(a/2)`;
3. every positive-mass state lies in one of the two extreme hydration
   macrostates `W=w_min` or `W=w_max`;
4. `C` equals one endpoint of its range on the low-water macrostate and the
   opposite endpoint on the high-water macrostate;
5. the aggregate dry-endpoint high-water mass is
   `1/(1+e^(a/2))`, and the wet tilt interchanges the two aggregate masses.

Thus arbitrarily complicated microstates may exist *within* either endpoint
macrostate, but an intermediate-water macrostate with positive probability
makes the inequality strict.

#### Proof

All terms in (6.1) must vanish. The span term vanishes only at `a_*=a`.
The balance term then vanishes only at `b=a/2`.
The function `G_mM` is strictly positive on `(m,M)`, so its expectation
vanishes only when `L` takes endpoint values; the strict monotonicity of
`L` in `W` converts this into item 3. The two integrands in (6.4) vanish
only when the oriented payload is one on `L>1` and zero on `L<1`, proving
item 4. Normalization `E_q[L]=1` then fixes the aggregate masses in item 5.
The converse follows by substitution.  QED.

### Corollary 6.3 (quantitative near-equality consequences)

If

`f >= tanh(a/4)-epsilon`,

then each of the four defects in (6.1) is at most `epsilon`. In particular,

`tanh(a/4)-tanh(a_*/4) <= epsilon`,                          (6.5)

and

`|b-a_*/2| <= arcosh(1+epsilon sinh(a_*/2))`.                (6.6)

Also, for any

`0 < eta <= min(1-m,M-1)`,

`q{dist(L,{m,M}) >= eta}`

`<= epsilon (M-m)/[eta min(M-1,1-m)]`.                      (6.7)

The payload-misalignment integral (6.4) is at most `epsilon`.

#### Proof

Equation (6.6) is (6.3) inverted. On the event in (6.7), the explicit
piecewise formula for `G_mM` gives

`G_mM(L) >= eta min(M-1,1-m)/(M-m)`.

Markov's inequality and `E_q[G_mM(L)] <= epsilon` prove (6.7). The final
claim is the fourth nonnegative defect in (6.1). QED.

The near-equality result says that a nearly extremal material must be close,
in a precise probability-weighted sense, to a balanced two-macrostate switch.
It does not prove that such a cooperative switch is kinetically fast or
reversible.

## 7. Independent-module penalty and cooperative benchmark

The full-span bound can be very loose for a material made of independent local
sites.  This yields a useful architecture theorem.

### Theorem 7.1 (sharp independent-module ceiling)

Let the state space be a Cartesian product of `N` independent modules at the
reference endpoint,

`q = product_j q^(j)`.

Assume additive observables

`W=sum_j W_j`, `C=sum_j C_j`,

with module ranges `R_Wj` and `R_Cj > 0`.  Under the water tilt, the modules
remain independent.  Then

`|Delta C|/(sum_j R_Cj)`

`<= [sum_j R_Cj tanh(lambda R_Wj/4)]/(sum_j R_Cj)`.          (7.1)

The bound is sharp over product modules: each module can independently use
its binary equality architecture with the same response orientation.

#### Proof

The exponential factor factorizes:

`q exp(lambda sum_j W_j) = product_j [q^(j) exp(lambda W_j)]`.

Theorem 3.1 applied to each module gives

`|Delta C_j| <= R_Cj tanh(lambda R_Wj/4)`.

Since `Delta C=sum_j Delta C_j`, the triangle inequality proves (7.1).
Choosing the sharp binary construction in each factor, all with the same sign,
attains equality.  QED.

### Corollary 7.2 (all-or-none cooperative gain)

For `N` identical independent modules with `R_Wj=r` and equal carbon ranges,

`f_ind,max = tanh(lambda r/4)`,                              (7.2)

independent of `N`.

An unconstrained all-or-none macrostate using the same total ranges
`R_W=Nr` and `R_C=sum_j R_Cj` can attain

`f_coll,max = tanh(lambda N r/4)`.                           (7.3)

For `N>1` and finite positive `lambda r`, (7.3) is strictly larger.  In the
small-driving regime, the ratio approaches `N`.

This does not say that cooperativity is always desirable: barriers,
hysteresis, slow relaxation, and incomplete regeneration can erase the
equilibrium advantage.  It says only that independent microscopic hydration
steps cannot exploit their *sum* as the likelihood-ratio span of one sharp
population switch.

## 8. Counterexample and scope audit

### 8.1 Pure water tilt is essential

Take two states with identical declared water occupancy, so `R_W=0`, and let
an unmodeled humidity-dependent Hamiltonian term swap their probabilities.
The carbon working fraction can approach one although Theorem 3.1 would give
zero.  This is not a contradiction: the endpoint measures are not related by
`p proportional to q exp(lambda W)`.

### 8.2 Common support is essential

If a humidity change creates or destroys accessible states, endpoint measures
can be mutually singular and have `f=1` under a finite humidity ratio.  The
finite Hilbert distance and finite exponential tilt then fail.

### 8.3 Bounded occupancy span is essential

With unbounded `W`, the Hilbert distance may be infinite and no nontrivial
universal ceiling below one follows from Lemma 2.3.

### 8.4 A steep carbon--water secant is not enough

Two states may have a very large payload difference across a tiny occupancy
gap.  The secant ratio in `PROOF.md` is then large, but a finite humidity tilt
may barely move their probabilities.  The state-geometry slope bound and the
likelihood-ratio range bound constrain different failure modes; neither
subsumes the other.

### 8.5 More equilibrium states cannot beat the binary ceiling

Intermediate states can improve robustness, kinetics, or absolute capacity,
but cannot increase the normalized equilibrium swing beyond Theorem 3.1.
Exact equality excludes positive-mass intermediate hydration states.  This is
an extremal statement, not a recommendation to eliminate intermediates from a
real kinetic design.

### 8.6 Working fraction is not absolute uptake

The bound controls `|Delta C|/R_C`.  A material with a much larger `R_C` can
have a smaller working fraction and still capture more carbon per mass or
volume.  The theorem therefore cannot rank record-capacity materials without
an independent capacity model.

### 8.7 Equilibrium endpoints do not determine a pump

The stochastic countermodel in `EQUILIBRIUM_DATA_INSUFFICIENCY.md` has the
same instantaneous equilibrium distributions under two kinetic protocols but
different integrated currents.  None of the theorems here supplies kinetic
branching, cycle time, membrane directionality, or concentration lift.

### 8.8 Occupancy displacement is not process water consumption

`Delta W` is a difference in equilibrium mean occupancy.  A cyclic device may
recover most of this water, or may lose far more through evaporation and
purging.  Equations (5.2)--(5.4) are not water-footprint results.

## 9. Prior-art and novelty audit

### Checked mathematical ancestry

1. **Jeffreys versus total variation.** Sason 2015 Proposition 4 gives the
   sharp bound used in Lemma 2.2, with a half-Jeffreys convention.  Gilardoni
   2006/2010 gives the general symmetric `f`-divergence provenance.
2. **Bounded likelihood ratios and total variation.** Binette, *IEEE
   Transactions on Information Theory* **65** (2019), 4094--4096,
   doi:10.1109/TIT.2019.2896192, Corollary 5, gives the sharp fixed-`m,M`
   chord bound used in (2.1).  Cohen--Fausti arXiv:2309.02413v2, Theorem 5.1
   and Corollary 5.2.1, gives the optimized sharp `tanh(H/4)` statement in
   Hilbert-projective language.  Their Lemma 5.1 also contains the
   reference-measure-resolved subset-mass formula underlying Theorem 3.3.
3. **Exponential-family identity.** The Jeffreys/natural-parameter identity is
   standard information geometry.
4. **Cooperative adsorption.** Cooperative lattice and allosteric adsorption
   ideas long predate this project.  Theorem 7.1 is a sharp specialization of
   the probability bound, not a claim to have invented cooperative sorption.

### What may be new

No checked humidity-swing or adsorption source states the exact combination

`f_max=tanh[(beta Delta mu_W)R_W/4]`,

its inverted state-range criterion, the exact feasible region (4.1), the
four-defect architecture decomposition (6.1), or the independent-module
comparison (7.1)--(7.3) as carbon/water material-design statements.  These are
therefore **PROVISIONALLY NOVEL** specializations/syntheses only.  A negative
search is not proof of priority, and the underlying inequalities are classical
or already published.

### Closest physical sources already identified in the project audit

- Wang, Lackner, and Wright, *Physical Chemistry Chemical Physics* **15**
  (2013), 504--514, doi:10.1039/C2CP43124F, develops coupled water--carbon
  moisture-swing equilibrium but no information-distance ceiling.
- Guzzo, Wade, and Schulze, *Chemical Engineering Journal* **514** (2025),
  163024, doi:10.1016/j.cej.2025.163024, models measured CO2--water co-sorption
  but does not state these bounds.
- Dechant and Sasa, *Proceedings of the National Academy of Sciences* **117**
  (2020), 6430--6436, doi:10.1073/pnas.1918386117, is a conceptual neighbor on
  response inequalities but not the sharp bounded-range humidity result.

## 10. Strongest honest materials-design conclusion

Within a fixed-support equilibrium humidity tilt, the dimensionless product

`(humidity log-ratio) x (available water-occupancy range)`

sets a sharp ceiling on the fraction of any bounded carbon-payload range that
humidity alone can switch.  The optimal abstract architecture is a balanced,
all-or-none exchange of endpoint hydration/carbon macrostates.  Independent
local modules generally cannot exploit their summed hydration range as one
collective switch.

This is a falsification and screening principle, not a discovered sorbent.  A
candidate whose declared equilibrium swing exceeds the ceiling must violate at
least one model assumption, contain an accounting inconsistency, or involve an
additional thermodynamic driver.  A candidate below the ceiling may still fail
because of kinetics, hysteresis, transport, degradation, incomplete carbon
release, or process-water losses.
