# Project charter: molecular limits of humidity-driven carbon capture

## Working title

**Interaction-Energy and Water-Use Limits for Humidity-Driven Direct Air
Capture**

## Ambition

The project seeks a universal, experimentally interpretable design law for
humidity-driven carbon capture.  The desired contribution is not another
process simulation and not the already established moisture-swing device
concept.  It is a theorem connecting microscopic carbon--water coupling,
humidity range, water uptake, cooperative state architecture, and maximum
reversible carbon working capacity.

If correct and experimentally useful, such a law could replace trial-and-error
screening with a quantitative molecular target.  A paper alone cannot establish
transformative technology; experimental validation would still be required.

## Prior-art boundary established at project start

The following are prior art and will not be claimed as discoveries:

- moisture-swing capture by anion-exchange sorbents;
- thermodynamic models of coupled water--carbon dioxide--resin equilibria;
- continuous moisture-gradient carbon-dioxide pumping;
- chemical-potential and water-consumption accounting for moisture swings;
- no-pumping and pumping-restriction theorems for periodically driven Markov
  networks;
- cooperative lattice models for humid carbon-dioxide adsorption.

Controlling examples include Wang, Lackner, and Wright (PCCP 2013,
doi:10.1039/C2CP43124F); Wade et al. (Journal of Membrane Science 685, 121954,
2023, doi:10.1016/j.memsci.2023.121954); Rahav, Horowitz, and Jarzynski
(Physical Review Letters 101, 140602, 2008,
doi:10.1103/PhysRevLett.101.140602); Chernyak and Sinitsyn (Physical Review
Letters 101, 160601, 2008, doi:10.1103/PhysRevLett.101.160601); and Marshall et
al. (Journal of Chemical Physics, doi:10.1063/5.0228985).

## Central mathematical questions

1. For a grand-canonical sorbent with carbon occupancy `C` and water occupancy
   `W`, what sharp bound relates a humidity-induced change in `E[C]` to the
   water chemical-potential interval and the admissible joint state set?
2. Can the bound be written in terms of a molecular nonadditivity free energy
   that can be estimated computationally and measured experimentally?
3. What minimum water-occupancy range or water uptake is required to obtain a
   prescribed carbon working fraction?
4. Which finite-state architectures attain equality or approach it?
5. Can cooperative clusters amplify a modest molecular coupling without an
   unavoidable kinetic or hysteretic penalty?
6. Which conclusions survive multicomponent states, uncertain energies,
   nonideal activities, and finite cycle times?

## Theorem ladder

### T1. Four-state interaction theorem

For states `0`, `C`, `W`, and `CW`, derive the exact humidity-gated carbon
working capacity in terms of the carbon bias, water activity, and interaction
nonadditivity

`J = G_CW + G_0 - G_C - G_W`.

Optimize over carbon bias and classify equality.  Status target: **PROVED**.

### T2. Separable-energy no-response theorem

Prove that a separable joint free energy gives zero equilibrium cross-response,
and state precisely which kinetic or reservoir-switching mechanisms fall
outside that conclusion.  Status target: **PROVED**, with classical
fluctuation-response dependencies identified.

### T3. Water--carbon response bound

Use the covariance susceptibility matrix and/or an exact finite-state extremal
argument to derive a sharp bound on carbon swing from the humidity interval and
water-state range or water uptake.  Include equality conditions and a minimum
water requirement for a target swing.  Status target: **PROVED OR CORRECTED**.

### T4. Passive-pump resource bound

For a locally detailed-balanced network exchanging carbon and water with two
reservoir pairs, derive the exact entropy-production bound and determine
whether any stronger graph-dependent concentration-lift theorem is genuinely
new.  Status target: **REDUCED TO NAMED SOURCE** unless a strict improvement is
proved.

### T5. Cooperative amplification theorem

Determine whether a declared cooperative cluster can approach unit working
fraction with bounded per-site molecular coupling, and quantify the minimum
state range, barrier, or switching-time penalty.  Status target:
**PROVED IN A RESTRICTED MODEL**, otherwise **OPEN**.

### T6. Computable molecular descriptor

Define a thermodynamic-cycle interaction descriptor whose sign and magnitude
map to T1 without pretending that isolated-molecule electronic energies are
solid-state free energies.  Status target: **COMPUTATIONAL HYPOTHESIS ONLY**.

## Transformative success criterion

The strongest successful outcome would be a sharp, non-tautological theorem of
the form

> a target humidity-driven carbon swing requires at least this much
> carbon--water interaction and/or water-state displacement, and this explicit
> cooperative architecture is the unique or minimal way to attain the bound.

The result must generate quantitative, falsifiable targets for material
chemists.  Merely fitting another isotherm is not success.

## Stop and pivot conditions

The project will not force a paper if:

- the claimed bound is a direct restatement of a checked classical inequality
  with no new sharp physical consequence;
- the descriptor cannot be related to measurable quantities;
- the molecular calculations are dominated by unsupported state choices;
- the result duplicates the submitted payload-envelope manuscript;
- the cooperative claim ignores kinetics or hysteresis;
- the passive-pump claim merely renames established moisture-pump theory.

## Status vocabulary

`PROVED`, `REDUCED TO NAMED SOURCE`, `NUMERICALLY VERIFIED`, `EMPIRICALLY
CONSTRAINED`, `ASSUMED`, `CONDITIONAL`, `OPEN`, `FALSE`, and `PROVISIONALLY
NOVEL`.

