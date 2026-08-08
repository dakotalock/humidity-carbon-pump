# Equilibrium data do not determine pumpability

## Claim

Within a finite-state continuous-time Markov class satisfying instantaneous
detailed balance, complete knowledge of the instantaneous equilibrium
distribution throughout a humidity protocol does not determine the integrated
cycle current.

## Construction

For a three-state ring, declare the same three piecewise-constant equilibrium
distributions in two models.  Write each rate on edge `i--j` as

`k_ij(t)=g_ij(t)/pi_i(t)`,

with symmetric positive conductance `g_ij=g_ji`.  Both models therefore obey

`pi_i k_ij=pi_j k_ji=g_ij`

and have identical instantaneous equilibrium surfaces.

Model A holds all three conductances fixed.  The classical fixed-barrier
no-pumping theorem makes every integrated periodic edge current zero.

Model B sequentially opens edges `3--1`, `1--2`, and `2--3` while the preferred
equilibrium state advances `1`, `2`, `3`.  All nominally closed conductances
remain strictly positive.  Direct matrix-exponential propagation to the unique
periodic state produces a positive common circulation on all three oriented
edges.

The audited implementation is in `src/stochastic_pump.py`; the equality of the
equilibrium protocols, zero current in Model A, positive current in Model B,
and periodic current conservation are unit tested.

## Logical conclusion

Equilibrium H2O--CO2 co-sorption surfaces determine well-depth changes but not
humidity-dependent conductances, transition barriers, or reservoir-contact
gating.  Therefore equilibrium measurements alone cannot certify whether a
humidity-responsive material can function as a finite-time carbon pump in this
model class.

At least one kinetic observable sensitive to branching or barrier modulation
is required.  Candidate observables include humidity-resolved directional
relaxation rates, exchange-current ratios, state-resolved transition rates, or
phase-lag data under a small cyclic perturbation.

## Rigorous separation theorem

The preceding contrast is not merely a floating-point example.

**Theorem.** On a three-state ring there is a sequence of pairs of
piecewise-constant, instantaneously detailed-balanced periodic Markov models
with identical full-support instantaneous equilibrium laws such that:

1. the fixed-conductance member of every pair has exactly zero integrated
   current on every edge; and
2. the sequentially gated member has integrated current on each consistently
   oriented edge converging to one probability unit per period.

**Proof.** Label the oriented ring edges `2->0`, `0->1`, and `1->2`. Use three
phases. In phase `j`, choose a full-support equilibrium law that assigns mass
`1-2*delta` to state `j` and mass `delta` to each other state. In the gated
model, give the edge entering `j` conductance one and the other two edges
conductance `epsilon>0`; let each phase last time `T`. Rates are
`k_ij=g_ij/pi_i`, so every phase obeys detailed balance with the declared
equilibrium law.

Choose a sequence `delta_n->0`, set `epsilon_n=delta_n^3`, and keep
`T=1`. On an open edge, the relaxation rate is of order `1/delta_n`, while
every nominally closed-edge rate is at most of order
`epsilon_n/delta_n=delta_n^2`. Thus the open pair equilibrates and leakage
through the other edges vanishes over the unit phase interval. During phase 0,
the only limiting communicating pair is `{2,0}`
and all of its probability relaxes to state 0, while state 1 is temporarily
trapped. The limiting phase map is therefore

`P_0(x_0,x_1,x_2)=(x_0+x_2,x_1,0)`.

Similarly,

`P_1(x_0,x_1,x_2)=(0,x_0+x_1,x_2)` and

`P_2(x_0,x_1,x_2)=(x_0,0,x_1+x_2)`.

Their composition maps every probability vector to `(0,0,1)`. Hence the
limiting periodic launch state is state 2, and the three phases transfer one
unit successively along `2->0`, `0->1`, and `1->2`. Each integrated oriented
edge current is one.

For every positive `delta,epsilon`, each phase generator is
irreducible, its exponential is strictly positive, and the one-period
propagator has a unique periodic probability vector. Matrix exponentials,
that vector, and integrated currents depend continuously on the positive
parameters. The displayed scaling makes the finite phase propagators converge
uniformly to `P_0,P_1,P_2`. Their product converges to the constant map onto
state 2, so the unique finite-model periodic launch states converge to state
2. During each phase, the magnitude of every closed-edge rate is at most of
order `delta_n^2`; hence its integrated current vanishes. Statewise mass
balance then makes the open-edge integrated current converge to the unit
probability transfer in the limiting phase map. Thus all three oriented
currents converge to one.

For the paired fixed-conductance models, retain the identical three
equilibrium laws and phase durations but hold all symmetric conductances
fixed. The fixed-barrier no-pumping theorem makes every integrated edge
current exactly zero for every parameter value. QED.

This theorem proves structural nonidentifiability: even perfect knowledge of
the complete time-indexed equilibrium distribution does not bound the pumped
current away from either zero or an order-one circulation in the declared
class.

## Scope

This is a structural nonidentifiability result for a declared Markov class.  It
does not say equilibrium isotherms are unimportant, and it does not show that a
particular real sorbent follows either countermodel.
