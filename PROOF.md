# Sharp pure-tilt equilibrium hydration-change theorem

## Status

The probability-theoretic theorem below is **PROVED**.  The inequality between
Jeffreys divergence and total variation is classical; the exact humidity-tilt
identity, carbon-capture interpretation, equality audit, and state-geometry
refinement require a priority audit before any novelty claim.

## Setup

Let `Omega` be one fixed finite state space. Each state `i` has one fixed
intrinsic free energy and degeneracy, carbon payload `c_i`, and water statistic
`w_i`. Fix the temperature and carbon chemical potential. Absorb every fixed
term into a strictly positive reference distribution `q`. Assume both endpoint
distributions are equilibrium states on the same support and that humidity
changes only the coefficient of `w_i`: changing the water chemical potential
by `Delta mu_W > 0` produces

`p_i = q_i exp(lambda w_i) / sum_j q_j exp(lambda w_j)`,

where `lambda = beta Delta mu_W`. In the molecular convention,
`beta=(k_B T)^(-1)`, chemical potentials are per molecule, and a literal
`w_i` is a molecule count. In the molar convention, `beta=(R T)^(-1)`,
chemical potentials are molar, and `w_i` is the corresponding stoichiometric
count. These conventions must not be mixed. For ideal water vapor at fixed
temperature and `0<a_0<a_1`, `lambda=log(a_1/a_0)`.

The hypotheses exclude humidity-induced changes of support, morphology,
intrinsic energies, degeneracies, temperature, carbon chemical potential, or
any second independent state statistic. They also exclude nonequilibrium or
hysteretic endpoint branches unless the displayed exponential-tilt relation
is independently verified.

Write

`Delta C = E_p[C]-E_q[C]`,

`Delta W = E_p[W]-E_q[W]`,

`R_C = max_i c_i-min_i c_i`, and

`v = TV(p,q) = (1/2) sum_i |p_i-q_i|`.

Assume throughout that `R_C>0`. The abstract state statistic `W` is allowed
to be real valued. If `W` is required to be a literal integer molecule count,
the inequality below remains valid, but its equality cases are arithmetically
restricted as noted after the sharpness construction.

## Lemma 1: exact divergence--hydration identity

Define Jeffreys divergence

`J(p,q)=D(p||q)+D(q||p)`.

Then

`J(p,q)=lambda Delta W`.

### Proof

Let `Z=sum_i q_i exp(lambda w_i)`.  Then

`log(p_i/q_i)=lambda w_i-log Z`.

Therefore

`J(p,q)=sum_i (p_i-q_i) log(p_i/q_i)`

`=lambda sum_i (p_i-q_i)w_i-log Z sum_i(p_i-q_i)`

`=lambda Delta W`,

because both distributions have total mass one.  In particular `Delta W` is
nonnegative.  QED.

## Lemma 2: sharp Jeffreys--variation inequality

For any mutually absolutely continuous probability distributions,

`J(p,q) >= 4 v artanh(v)`.

Equality is attained by the binary swapped pair

`p=((1+v)/2,(1-v)/2)`,

`q=((1-v)/2,(1+v)/2)`.

### Proof

Choose a measurable set `A` attaining total variation, so that
`p(A)-q(A)=v`.  Coarse-graining to `{A,A^c}` cannot increase either directed
Kullback--Leibler divergence.  It is therefore enough to minimize binary
Jeffreys divergence over `a=p(A)`, `b=q(A)` with `a-b=v`.

The binary expression is

`j_v(b)=v log[((b+v)(1-b))/(b(1-b-v))]`,

for `0<b<1-v`. Its derivative is

`j_v'(b)=v^2(2b+v-1)/[b(b+v)(1-b)(1-b-v)]`.

Thus the unique stationary point and global minimum is `b=(1-v)/2`.
Substitution yields

`j_v((1-v)/2)=2v log[(1+v)/(1-v)]`

`=4v artanh(v)`.

The displayed binary pair attains equality. More generally, equality after
coarse-graining permits several microstates in each sign block only when the
conditional distribution within each block is unchanged between `p` and `q`.
QED.

## Lemma 3: payload difference is bounded by total variation

`|Delta C| <= R_C v`.

### Proof

Subtract `min c` from `c` and divide by `R_C`.  The resulting function takes
values in `[0,1]`.  The dual characterization of total variation bounds its
expectation difference by `v`.  QED.

## Theorem 1: sharp pure-tilt equilibrium hydration-change lower bound

Under every hypothesis in the setup, if `0 <= f=|Delta C|/R_C < 1`, then

`lambda Delta W >= 4 f artanh(f)`.

Equivalently,

`Delta W >= 4 f artanh(f)/(beta Delta mu_W)`.

For ideal water vapor,

`Delta W >= 4 f artanh(f)/log(a_1/a_0)`.

### Proof

By Lemma 3, `v>=f`.  The function `x -> 4x artanh(x)` is strictly increasing
on `[0,1)`.  Lemmas 1 and 2 therefore give

`lambda Delta W=J(p,q)>=4v artanh(v)>=4f artanh(f)`.

QED.

### Sharpness

For every `0<f<1`, choose two states with carbon payloads at the endpoints of
the carbon range and choose the water-occupancy gap

`Delta w = 4 artanh(f)/lambda`.

Choose the reference weights so that the endpoint distributions are the
binary swapped pair in Lemma 2 and align the high-carbon state with the sign of
the desired response.  Then `v=f`, `|Delta C|=R_C f`, and every inequality in
the proof is an equality.  Thus the theorem is sharp over the declared class.

If every `w_i` must be an integer, the two-state construction requires
`Delta w=m` for some positive integer `m`. Exact equality at a prescribed
`lambda` is then possible only for `f=tanh(lambda*m/4)`. Thus sharpness for
every real `f` refers to the broader class of real-valued hydration
statistics; the universal inequality itself does not require that relaxation.

### Interpretation boundary

`Delta W` is the change in equilibrium mean water statistic of the declared
elementary sorbent unit. It is not automatically gross water sorption, net
water transport, water consumption, evaporative loss, or process make-up
water. A cyclic device may recover water. Conversely, transport and purge
losses can greatly exceed this bound.

The normalization is coarse-graining dependent. Aggregating `N` independent
sites into one macrostate scales `Delta C`, `Delta W`, and `R_C` with `N`, but
does not make the range-normalized lower bound extensive. Likewise, adding a
negligibly populated state with an extreme carbon payload enlarges `R_C` and
weakens the result. Numerical interpretations therefore require a declared,
physically fixed elementary unit; the theorem is not an intensive universal
kilograms-of-water-per-kilogram-of-carbon limit.

## Theorem 1B: sharp hydration-span ceiling on carbon working fraction

Let `R_W=max_i w_i-min_i w_i`. Under the same pure-tilt hypotheses,

`f <= TV(p,q) <= tanh(lambda*R_W/4)`.

Equivalently, every target fraction `0<f<1` requires

`R_W >= 4 artanh(f)/lambda`.

This bound is sharp for every positive real `R_W`: equality is attained by two
states at the water and carbon endpoints with reciprocal endpoint
probabilities. If water occupancies are nonnegative integers and `R_W=m`, the
same two-state construction gives the exact ceiling `tanh(lambda*m/4)`.

### Proof

Put `l_i=p_i/q_i`. Then `E_q[l]=1`, and

`max_i l_i/min_i l_i <= exp(lambda*R_W)=K`.

For fixed endpoints `0<a<=1<=b` containing all `l_i`, convexity of
`|l-1|` shows that its expectation at fixed mean is maximized by a distribution
supported on `a` and `b`. Hence

`TV(p,q) <= (b-1)(1-a)/(b-a)`.

For fixed ratio bound `b/a<=K`, enlarging the interval cannot reduce the
right-hand side, so it suffices to put `b=K*a`. Maximizing over
`1/K<=a<=1` gives `a=K^(-1/2)`, `b=K^(1/2)`, and

`TV(p,q) <= (sqrt(K)-1)/(sqrt(K)+1)=tanh(log(K)/4)`.

Because `f<=TV(p,q)` by Lemma 3 and `log(K)=lambda*R_W`, the result follows.
The stated binary swapped construction makes each inequality an equality.
QED.

### Interpretation

Unlike `Delta W`, `R_W` is the span of hydration states available to the
declared elementary unit, not the mean water change between endpoints. It is
still state-model and coarse-graining dependent, and it is not process water
consumption. Its use is as a falsification criterion for a proposed finite
state architecture: a model with too little hydration span cannot deliver a
declared range-normalized carbon swing under a pure humidity tilt.

## Theorem 1C: factorized-domain ceiling and cooperativity diagnostic

Suppose the state space and reference law factorize into `B` domains,

`Omega=product_b Omega_b`, `q=product_b q_b`,

and the observables are additive,

`W=sum_b W_b`, `C=sum_b C_b`.

Write `R_Cb=range(C_b)>0` and `R_Wb=range(W_b)`. Then the tilted law also
factorizes and the total range-normalized carbon swing satisfies

`f_total <= [sum_b R_Cb*tanh(lambda*R_Wb/4)]/[sum_b R_Cb]`.

In particular, if every independent domain has `R_Wb<=m`, then

`f_total <= tanh(lambda*m/4)`.

Therefore an observed fractional swing larger than this ceiling rules out
every such product-of-small-domains pure-tilt model. At least one of the
following must occur: a larger correlated switching domain, a larger
within-domain water-statistic span, or failure of a pure fixed-support water
tilt.

### Proof

Because both `q` and the tilt factor `exp(lambda*sum_b W_b)` factorize, so does
`p`. Apply Theorem 1B to each marginal:

`|Delta C_b| <= R_Cb*tanh(lambda*R_Wb/4)`.

Cartesian support and additivity give `range(C)=sum_b R_Cb`. The triangle
inequality now gives

`|Delta C| <= sum_b |Delta C_b|`

`<=sum_b R_Cb*tanh(lambda*R_Wb/4)`.

Divide by the total carbon range. Monotonicity of `tanh` gives the uniform
domain-span corollary. QED.

### Corollary: lower bound on a cooperative domain size

Suppose each elementary site contributes at most `m_0>0` to the water-statistic
span and every independent switching domain contains at most `n_max` such
sites. Then `R_Wb<=n_max*m_0`, so

`f_total <= tanh(lambda*n_max*m_0/4)`.

Consequently, a target or measured `0<f_total<1` requires at least one domain
with maximum domain size satisfying

`n_max >= 4 artanh(f_total)/(lambda*m_0)`.

For integer site counts, the right-hand side is rounded upward. This is a
model-rejection statement, not direct evidence of a particular microscopic
correlation mechanism.

## Theorem 1D: minimum carbon-capacity fraction in large domains

Keep the factorized-domain hypotheses of Theorem 1C. Fix a threshold `m>0`,
and let

`rho=[sum_{b:R_Wb>m} R_Cb]/[sum_b R_Cb]`

be the fraction of total carbon range carried by domains whose water-statistic
span exceeds `m`. Put `a=tanh(lambda*m/4)`. Then

`f_total <= (1-rho)*a+rho`.

Consequently, whenever `f_total>a`,

`rho >= (f_total-a)/(1-a)`.

If the large domains also obey `R_Wb<=M`, put
`b=tanh(lambda*M/4)`; then the sharper result is

`f_total <= (1-rho)*a+rho*b`,

and, for `a<f_total<=b`,

`rho >= (f_total-a)/(b-a)`.

### Proof

Theorem 1C bounds each domain's absolute response fraction by
`tanh(lambda*R_Wb/4)`. Domains with `R_Wb<=m` are therefore bounded by `a`,
whereas every remaining domain is bounded by one, or by `b` when the upper
span `M` is known. Weight these bounds by `R_Cb/sum_j R_Cj`, sum, and use the
triangle inequality as in Theorem 1C. Rearranging proves both lower bounds on
`rho`. QED.

For the first bound, in which large domains are capped only by one, sharpness
means a supremum: binary large-domain blocks approach response fraction one as
their spans tend to infinity. If a finite upper span `M>m` is imposed, the
refined bound is attained by small and large binary blocks at spans `m` and
`M`, with all carbon responses aligned. The result certifies a minimum capacity fraction
outside a proposed small-domain model; it does not identify the chemical
origin or spatial geometry of the larger domains.

## Theorem 1E: quantitative hidden-reweighting certificate

Let `p` and `q` be arbitrary full-support probability laws on the same finite
state space. Let `C` have range `R_C>0`, let `W` have span `R_W`, choose a
declared water-field change `lambda>=0`, and write the log-likelihood ratio as

`log(p_i/q_i)=lambda*w_i+r_i-constant`.

Only differences in the residual `r` matter. If

`f=|E_p[C]-E_q[C]|/R_C`,

then

`osc(r) >= max(0, 4 artanh(f)-lambda*R_W)`.

Thus a carbon swing beyond the pure-water span ceiling quantitatively requires
additional state reweighting. The residual may encode a second thermodynamic
field, humidity-dependent intrinsic energies or degeneracies, morphology,
speciation, or model error; the theorem does not identify which.

### Proof

The Hilbert projective distance between the endpoint laws is the oscillation

`H(p,q)=osc_i log(p_i/q_i)`.

The sharp total-variation--Hilbert inequality gives

`TV(p,q)<=tanh(H(p,q)/4)`.

Lemma 3 gives `f<=TV(p,q)`, hence `H(p,q)>=4 artanh(f)`. On the other hand,
subadditivity of oscillation gives

`H(p,q)=osc(lambda*W+r)<=lambda*R_W+osc(r)`.

Combining the two inequalities and using `osc(r)>=0` proves the result. QED.

### Sharpness and energy interpretation

The bound is sharp over the two-state real-statistic class, with two cases.
If `4 artanh(f)>lambda R_W`, put the carbon payload at its two extrema, choose
swapped binary endpoint laws with `H=4 artanh(f)`, and align the water and
residual differences so their spans are `lambda R_W` and
`H-lambda R_W`. If `4 artanh(f)<=lambda R_W`, set `r=0` and use a generally
nonsymmetric binary reference law and a water gap no larger than `R_W` to
realize the target `f`; the zero lower bound is then attained. Thus the first
construction proves sharpness on the positive-residual branch and the second
proves it on the zero branch.

If the residual is represented by a humidity-induced intrinsic free-energy
change, `r_i=-beta*Delta G_i^hidden`, the theorem becomes

`osc(Delta G^hidden) >= k_B*T*max(0,4 artanh(f)-lambda*R_W)`

in the molecular convention, or the corresponding `R*T` molar expression.
This is a lower bound on a state-energy modulation span, not on regeneration
work or cycle energy consumption.

## Theorem 2: exact pairwise secant decomposition

Assume the finite-state model above and `lambda>0`.  Put
`r_i=exp(lambda w_i)` and suppose `Delta W>0`.  Then

`Delta C/Delta W`

is a convex combination of the pairwise secant slopes

`(c_i-c_j)/(w_i-w_j)`

over pairs with `w_i != w_j` and positive reference mass.

More precisely, define

`alpha_ij=q_i q_j (w_i-w_j)(r_i-r_j)>=0`

for `i<j`.  Then

`Delta C/Delta W = sum_{i<j} omega_ij
                    (c_i-c_j)/(w_i-w_j)`,

where `omega_ij=alpha_ij/sum_{k<l}alpha_kl`; pairs with equal water occupancy
have zero weight.

Pairs with `alpha_ij>0` will be called active pairs.

### Proof

For arbitrary vectors `x` and `r`, the pairwise covariance identity is

`Cov_q(x,r)=sum_{i<j}q_iq_j(x_i-x_j)(r_i-r_j)`.

The exponential tilt gives

`Delta E[X]=Cov_q(x,r)/E_q[r]`.

Taking the ratio for `X=C` and `X=W` cancels `E_q[r]`.  Since `r` is strictly
increasing in `w`, every `alpha_ij` is nonnegative.  Factoring
`(c_i-c_j)(r_i-r_j)` as
`[(c_i-c_j)/(w_i-w_j)](w_i-w_j)(r_i-r_j)` proves the result.  QED.

### Corollary: signed state-geometry exclusion bound

Define

`s_min=min_active (c_i-c_j)/(w_i-w_j)` and

`s_max=max_active (c_i-c_j)/(w_i-w_j)`.

Then

`s_min <= Delta C/Delta W <= s_max`.

Consequently, a declared state diagram cannot exceed its steepest signed
carbon--water secant, regardless of baseline energies. For wet-release
behavior, where `Delta W>0` and `Delta C<0`, the precise bound is

`-Delta C/Delta W <= -s_min`,

provided `s_min<0`.

Because `q` has full support, equality with an extreme secant requires every
active pair to have that same slope; otherwise the bound is strict, although
it may be approached by sending unwanted reference weights toward zero. The
result is therefore an exclusion bound, not an automatic attainability claim.

## Theorem 3: four-state interaction ceiling

For four states with partition function

`Z=1+x+y+kappa*x*y`,

where `x>0`, `y>=0`, and `kappa>0`, define the mean carbon occupancy

`theta_C(x,y)=x(1+kappa*y)/Z`

and

`delta(y)=log[(1+kappa*y)/(1+y)]`.

At fixed humidity endpoints `y_0,y_1`, the maximum over positive carbon bias
`x` is

`max_x |theta_C(x,y_1)-theta_C(x,y_0)|
 = tanh(|delta(y_1)-delta(y_0)|/4)`.

The unique finite optimizer, when the endpoint scores differ, satisfies

`log x = -[delta(y_0)+delta(y_1)]/2`.

If the endpoint scores are equal, the maximum is zero and every `x>0` is an
optimizer.

### Proof

Write `L(t)=1/(1+exp(-t))`.  Direct algebra gives

`theta_C(x,y)=L(log x+delta(y))`.

Let `d=delta(y_1)-delta(y_0)` and center the two logistic arguments by varying
`log x`.  The absolute difference is maximized when the arguments are
`-d/2` and `d/2`.  Their logistic difference is

`L(d/2)-L(-d/2)=tanh(d/4)`

for `d>0`; absolute values give the general formula.  Differentiation shows
the centered point is the unique finite maximizer.  QED.

## Theorem 4: exact humidity--interaction product law

Retain the four-state cell of Theorem 3. Let the water activity change multiply
the water bias by `rho>1`, so the endpoints are `y` and `rho*y`. Then, for
every `kappa>0`,

`max_{x>0,y>0} |theta_C(x,rho*y)-theta_C(x,y)|`

`=tanh(log(rho)/4)*tanh(|log(kappa)|/4)`.

If `kappa!=1`, the unique maximizing biases are

`y=(kappa*rho)^(-1/2)` and `x=kappa^(-1/2)`.

If `kappa=exp(-beta*J)`, where

`J=G_CW+G_0-G_C-G_W`

is the carbon--water interaction nonadditivity, the interaction factor is
`tanh(beta*|J|/4)`. For a water-state gap of `m` molecules, replace `rho` by
`rho^m` and the humidity factor becomes `tanh(m*log(rho)/4)`.

### Proof

Theorem 3 first optimizes over `x` and reduces the problem to maximizing

`|D(y)|=|delta(rho*y)-delta(y)|`.

For `kappa<1`, reverse the sign and write

`D_-(y)=log[(1+rho*y)(1+kappa*y)/((1+y)(1+kappa*rho*y))]`.

Direct differentiation gives

`D_-'(y)=(1-kappa)(rho-1)(1-kappa*rho*y^2)`

`/[(1+y)(1+kappa*y)(1+rho*y)(1+kappa*rho*y)]`.

Thus the unique maximum occurs at `y=(kappa*rho)^(-1/2)`. The same critical
point maximizes the absolute value for `kappa>1`, with the response direction
reversed. Put `a=sqrt(rho)` and `b=sqrt(kappa)`. At the critical point,

`exp(|D|/2)` is `(a+b)/(1+a*b)` for `kappa<1` and its reciprocal for
`kappa>1`. Therefore

`tanh(|D|/4)=|(a-1)(1-b)|/[(a+1)(1+b)]`

`=tanh(log(rho)/4)*tanh(|log(kappa)|/4)`.

Finally, at the same `y`, direct multiplication gives

`delta(y)+delta(rho*y)=log(kappa)`.

Theorem 3 therefore sets `log(x)=-log(kappa)/2`, proving the optimizer and the
claim. QED.

### Corollary: interaction-energy target and impossibility test

Put `h_rho=tanh(log(rho)/4)`. A target fraction `0<f<h_rho` in this
four-state cell requires

`beta*|J| >= 4 artanh(f/h_rho)`.

No finite interaction can produce `f>=h_rho`; `h_rho` itself is only the
infinite-coupling supremum. For a 20%--80% ideal-vapor swing, `rho=4` and
`h_rho=1/3`. Hence a one-water-state four-state cell cannot switch more than
one third of its carbon range, regardless of interaction strength. Larger
reported swings require a larger water-state gap, cooperative domains,
additional humidity-dependent coordinates, or departure from this cell model.

The energy target is an equilibrium interaction-free-energy requirement. It
does not bound activation barriers, cycle time, process work, or stability.

## Open extensions

1. Determine whether Theorem 2 has appeared under covariance-ratio or secant
   inequalities in a form mathematically equivalent to the stated result.
2. Extend Theorem 1 to simultaneous temperature and humidity changes without
   hiding energy-state changes in an effective water occupancy.
3. Add concentration lift and locally detailed-balanced transport; the second
   law then supplies an independent water-resource bound.
4. Quantify how cooperative macrostate switching changes kinetics and
hysteresis while approaching the equilibrium equality architecture.
5. Derive the exact integer-occupancy envelope at fixed humidity ratio rather
than importing sharpness from the larger real-statistic class.
6. Determine whether the humidity--interaction product law has appeared in
equivalent two-spin, allosteric, molecular-recognition, or adsorption form.
