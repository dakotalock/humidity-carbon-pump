# Initial theorem-design memorandum

## 1. Equilibrium finite-state model

Let `I` be a finite declared state set.  State `i` has intrinsic standard free
energy `g_i`, carbon occupancy `c_i`, and water occupancy `w_i`.  At fixed
temperature and reservoir chemical potentials `(mu_C, mu_W)`, define

`p_i(mu_C,mu_W) = Z^{-1} exp[-beta(g_i-c_i mu_C-w_i mu_W)]`.

This is an equilibrium model on a declared state set.  It does not represent
transport, pore blocking, nucleation, or hysteresis unless those variables are
added explicitly.

The exact response identities are

`d E[C]/d mu_W = beta Cov(C,W)`

and

`d E[W]/d mu_W = beta Var(W)`.

Therefore separable carbon and water state variables have zero equilibrium
humidity response.  Strong response requires statistical carbon--water
coupling, not merely simultaneous uptake.

## 2. Four-state molecular cell

Use states `0`, `C`, `W`, and `CW`, with weights

`1`, `x`, `y`, and `kappa*x*y`,

where

`x = exp[-beta(epsilon_C-mu_C)]`,

`y = exp[-beta(epsilon_W-mu_W)]`, and

`kappa = exp(-beta J)`.

The interaction nonadditivity is

`J = G_CW + G_0 - G_C - G_W`.

The carbon occupancy is exactly

`theta_C(x,y) = x(1+kappa*y)/[(1+y)+x(1+kappa*y)]`.

Thus humidity changes the effective carbon log-activity by

`delta(y) = log[(1+kappa*y)/(1+y)]`.

For two humidity endpoints `y_0,y_1`, optimization over the carbon bias `x`
should give

`max_x |theta_C(x,y_1)-theta_C(x,y_0)|
 = tanh(|delta(y_1)-delta(y_0)|/4)`.

This formula must be proved, its optimizer stated, and its relation to existing
logistic and projective-metric bounds fully audited.  It is not yet labeled
novel.

Immediate consequences to verify:

- `J=0` gives `kappa=1`, constant `delta`, and zero humidity response;
- the sign of `J` selects cooperative versus antagonistic water effects;
- in the limiting dry/wet saturation regime, the ceiling becomes
  `tanh(|J|/(4 k_B T))`;
- any claimed target swing gives a necessary interaction magnitude after all
  endpoint-saturation assumptions are made explicit.

## 3. Integrated susceptibility bound

Positive semidefiniteness of the covariance matrix gives

`Cov(C,W)^2 <= Var(C) Var(W)`.

Since `Var(C) <= (range C)^2/4`, integration over a water chemical-potential
interval suggests

`|Delta E[C]|^2 <= (range C)^2 beta Delta mu_W Delta E[W]/4`

for monotone integration at constant temperature.  The derivation, sign
conditions, sharpness, and equality cases must be checked.  In particular,
this is a bound on equilibrium water-occupancy change, not automatically on
net process water consumption.

A distinct exact range bound may follow by optimizing the exponential tilt
over the full state simplex.  That route overlaps the submitted payload-envelope
paper and can only be used if the new theorem and manuscript remain
self-contained and nonduplicative.

## 4. Nonequilibrium pump layer

A separate finite-state Markov jump model will contain carbon reservoirs `L`
and `H`, water reservoirs `d` and `w`, and rates satisfying local detailed
balance.  The entropy-production inequality implies

`N_C (mu_C^H-mu_C^L) <= N_W (mu_W^w-mu_W^d) + W_ext`

with signs fixed by the declared transport orientation.  This is expected to
be established thermodynamics, not a novelty claim.

The research question is whether graph topology plus bounded stoichiometric
coupling yields a sharper concentration-lift or water-throughput theorem.
Any result must be compared with stochastic no-pumping and pumping-restriction
theorems and with the existing moisture-driven membrane pump.

## 5. Required invariance and physical audits

- reference-state shifts in `g_i`, `mu_C`, and `mu_W`;
- dimensionless activities and standard states;
- carbon and water occupancy conventions;
- free energy versus electronic energy;
- equilibrium uptake versus process water loss;
- finite state-set completeness;
- cooperative clusters versus independent sites;
- quasistatic capacity versus finite-time productivity;
- passive environmental driving versus externally maintained humidity.

## Design-gate verdict

**CONDITIONAL GO.**  T1 is mathematically tractable.  T3 is potentially the
important result.  T4 is likely source-reduced.  No manuscript drafting should
begin until the exact novelty of T3 and the kinetic honesty of T5 survive
adversarial review.

