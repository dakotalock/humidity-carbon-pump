# Prior-Art Design Audit: Humidity-Gated Carbon Pumping

**Audit date:** 2026-08-08  
**Status:** design-stage source audit; no theorem or priority claim is yet established  
**Scope:** primary literature on moisture/humidity-swing CO2 capture, coupled H2O–CO2 sorption and transport, thermodynamic carbon pumps, stochastic/geometric pumps, and no-pumping theorems.

## Executive conclusion

The broad idea **“use humidity or a water-activity gradient to pump, capture, or concentrate CO2” is established prior art**. In particular, Wade et al. already model and experimentally benchmark a continuous moisture-driven CO2 membrane pump. A paper claiming invention of a “humidity carbon pump” would therefore be false or seriously misleading.

A narrower mathematical project remains defensible:

> **Candidate contribution:** formulate an open, locally detailed-balanced H2O–CO2 sorption network and prove a carbon-specific no-pumping/design theorem separating (i) humidity-induced changes of equilibrium affinity from (ii) humidity-induced kinetic/contact gating. Derive an explicit geometric current for a minimal humid sorption network and show when a periodically driven device can or cannot pump carbon uphill.

The most valuable prospective result is a **screening principle**:

> Equilibrium moisture-swing capacity alone cannot certify a carbon pump. In a declared Markov/Arrhenius class, a closed humidity protocol that changes only sorption-state free energies, while leaving branching fractions and reservoir-contact topology fixed, has zero geometric carbon current; if every frozen-state current is downhill, it cannot reverse the total current. Uphill carbon pumping requires humidity-dependent kinetic branching, contact switching, a persistent spatial water chemical-potential gradient, or another mechanism outside the no-pumping hypotheses.

The general no-pumping and geometric-current machinery is not new. What may be **provisionally novel** is the exact open-system specialization to coupled H2O–CO2 adsorption, the explicit minimal-network curvature and direction theorem, the connection to measurable humid-sorption kinetics, and a falsifiable classification of how real moisture-swing devices evade the no-go result.

## Claim boundary

The following cannot be claimed as new:

1. Moisture-swing CO2 adsorption and desorption.
2. Water activity as a thermodynamic driver for CO2 separation.
3. A continuous moisture-gradient CO2 membrane pump.
4. Coupled H2O–CO2 equilibrium or reactive-transport modeling.
5. Geometric currents in periodically driven stochastic chemical systems.
6. The general no-pumping theorem for Arrhenius Markov networks.
7. The need to modulate both state energies and barriers in the standard stochastic-pump model.
8. General thermodynamic work, entropy-production, or water-consumption bounds.
9. General optimal-control results for stochastic pumps.

Any eventual manuscript must describe its contribution as a **new theorem/application at the intersection** of these established bodies of work, not as the invention of moisture-driven capture or stochastic pumping.

## Primary-source comparison matrix

| Primary source | Exact system/result checked | Overlap with proposed project | What it does **not** appear to establish |
|---|---|---|---|
| Wang, Lackner & Wright, *Environ. Sci. Technol.* **45** (2011) 6670–6675, [doi:10.1021/es201180v](https://doi.org/10.1021/es201180v) | Quaternary-ammonium anion-exchange resin captures CO2 when dry and releases it when wet; Langmuir description; equilibrium CO2 pressure shifts by about two orders of magnitude. | Establishes the physical moisture-swing effect. | No stochastic-network no-go theorem, geometric current, or necessary kinetic-gating criterion. |
| Wang, Lackner & Wright, *Phys. Chem. Chem. Phys.* **15** (2013) 504–514, [doi:10.1039/C2CP43124F](https://doi.org/10.1039/C2CP43124F) | Coupled phase/chemical-equilibrium model for the H2O–CO2–resin system; hydration energy and water activity explain swing behavior. | Establishes coupled thermodynamics and explicitly treats water as the driving resource. | Does not formulate a periodically driven Markov pump or a barrier/branching no-go condition. |
| Lackner, *Energy* **50** (2013) 38–46, [doi:10.1016/j.energy.2012.09.012](https://doi.org/10.1016/j.energy.2012.09.012) | Thermodynamic limits for DAC; analyzes moisture swing driven by water evaporation. | Preempts a generic claim that the water-work bound is new. | Does not give a graph-theoretic kinetic-gating criterion or geometric pump curvature. |
| Wang et al., *Energy Procedia* **37** (2013) 6096–6104, [doi:10.1016/j.egypro.2013.06.538](https://doi.org/10.1016/j.egypro.2013.06.538) | Moisture-swing thermodynamics and desorption kinetics for resin sheets. | Supplies physical scales and kinetic precedent. | No general pumping theorem. |
| Wang et al., *Greenhouse Gases: Sci. Technol.* **6** (2016) 138–149, [doi:10.1002/ghg.1535](https://doi.org/10.1002/ghg.1535) | Modified shrinking-core kinetics; humidity changes both equilibrium and kinetics; reports a transition between diffusion and reaction control. | Extremely important: experimentally supports the distinction between affinity modulation and kinetic modulation. | Does not prove that kinetic/branching modulation is necessary for pumping in a declared network class. |
| Yang, Singh & Schaefer, *Chem. Commun.* **54** (2018) 4915–4918, [doi:10.1039/C8CC02109K](https://doi.org/10.1039/C8CC02109K) | Solid-state NMR identifies bicarbonate at low humidity and hydrated hydroxide replacement at high humidity. | Constrains physically meaningful network states and stoichiometry. | No directed-current or protocol theorem. |
| Shi et al., *Joule* **4** (2020) 1823–1837, [doi:10.1016/j.joule.2020.07.005](https://doi.org/10.1016/j.joule.2020.07.005) | Quantum-mechanical, materials-design, and experimental analysis of moisture-driven carbonate sorbents; studies confinement, cation spacing, pore size, and hydrophobicity. | Shows that geometry and hydration alter free energies; possible source for state-energy parametrization. | Does not present a stochastic no-pumping theorem or geometric protocol design rule. |
| Young et al., *Energy Environ. Sci.* **14** (2021) 5377–5394, [doi:10.1039/D1EE01272J](https://doi.org/10.1039/D1EE01272J) | Demonstrates that binary H2O–CO2 isotherm choice materially changes optimized DAC process predictions. | Strongly supports the need for coupled sorption data. | Equilibrium/process optimization, not a theorem distinguishing thermodynamic and kinetic controls. |
| Wade et al., *J. Membr. Sci.* **685** (2023) 121954, [doi:10.1016/j.memsci.2023.121954](https://doi.org/10.1016/j.memsci.2023.121954) | Reactive diffusion–migration–reaction model plus measured transport/equilibrium inputs for a continuous membrane exposed to a water-vapor gradient; predicts and benchmarks continuous CO2 pumping against an external CO2 gradient. | **Closest carbon-capture prior art. It already establishes the moisture-driven CO2-pump concept.** | The checked paper/model does not state a finite-state local-detailed-balance no-pumping theorem, an adiabatic geometric curvature formula, or a universal necessity classification for affinity versus kinetic/contact modulation. Its steady spatial-gradient device is not the same object as a closed temporal stochastic pump. |
| Wang et al., *Int. J. Heat Mass Transfer* **216** (2023) 124551, [doi:10.1016/j.ijheatmasstransfer.2023.124551](https://doi.org/10.1016/j.ijheatmasstransfer.2023.124551) | Diffusion-reaction multi-ion model and Fourier moisture-swing frequency response; a water-vapor gradient generates an opposing CO2 gradient; bicarbonate diffusivity controls response. | Very close to the proposed measurement implications; explicitly connects humidity to transport coefficients. | No exact no-pumping/curvature theorem or protocol-topology classification. |
| Xie et al., *Chem. Eng. Sci.* **287** (2024) 119809, [doi:10.1016/j.ces.2024.119809](https://doi.org/10.1016/j.ces.2024.119809) | Establishes and evaluates a six-step moisture-swing thermodynamic cycle and its efficiency. | Preempts novelty for a moisture-swing thermodynamic cycle. | No stochastic geometric current or barrier-gating theorem. |
| Guzzo, Wade & Schulze, *Chem. Eng. J.* **514** (2025) 163024, [doi:10.1016/j.cej.2025.163024](https://doi.org/10.1016/j.cej.2025.163024) | Experimental dynamic breakthrough and CO2–water co-sorption modeling for a fibrous moisture-swing sorbent. | Provides recent coupled-isotherm/process evidence and potential calibration data. | Does not establish the proposed no-go/design theorem. |
| Lopez-Marques et al., *Environ. Sci. Technol.* **60** (2026), [doi:10.1021/acs.est.5c11862](https://doi.org/10.1021/acs.est.5c11862) | Recent experimental determination/modeling of CO2 sorption in moisture-swing anion-exchange resins. | Important current isotherm baseline; must be checked in full before a paper is drafted. | No evidence located in the checked record of a stochastic pump theorem. |
| Sinyangwe et al., “Vacuum Moisture Swing Direct Air Capture,” arXiv:2606.26438 (2026), [arXiv record](https://arxiv.org/abs/2606.26438) | Cyclic VMS process model using measured water/CO2 sorption kinetics; optimization reports productivity, electrical energy, and water loss. **Preprint at audit date.** | Closest recent process-level optimization; any “first comprehensive process evaluation” claim belongs to that work, not ours. | Does not, from the checked preprint record, state the carbon-specific geometric/no-pumping theorem proposed here. |

## Mathematical pump literature

### Results that directly constrain novelty

1. **Geometric chemical pumping already exists.** Sinitsyn and Nemenman derived a Berry-phase/geometric contribution to pump current and full counting statistics in stochastic chemical kinetics: *EPL* **77** (2007) 58001, [doi:10.1209/0295-5075/77/58001](https://doi.org/10.1209/0295-5075/77/58001). Their later universal formulation is *Phys. Rev. Lett.* **99** (2007) 220408, [doi:10.1103/PhysRevLett.99.220408](https://doi.org/10.1103/PhysRevLett.99.220408).

2. **The standard no-pumping theorem already exists.** Rahav, Horowitz and Jarzynski prove for Arrhenius Markov networks that cyclic variation of well depths with fixed barriers gives zero integrated pumped current, as does varying barriers with fixed well depths; both must vary to obtain directed current: *Phys. Rev. Lett.* **101** (2008) 140602, [doi:10.1103/PhysRevLett.101.140602](https://doi.org/10.1103/PhysRevLett.101.140602).

3. **Network-topological restrictions already exist.** Chernyak and Sinitsyn give a nonperturbative pumping-restriction theorem for detailed-balanced networks: *Phys. Rev. Lett.* **101** (2008) 160601, [doi:10.1103/PhysRevLett.101.160601](https://doi.org/10.1103/PhysRevLett.101.160601).

4. **The no-go result extends beyond the simplest Markov setting.** Maes, Netočný and Thomas give general no-go results, including non-Markovian and diffusion limits: *J. Chem. Phys.* **132** (2010) 234116, [doi:10.1063/1.3446811](https://doi.org/10.1063/1.3446811).

5. **Graphical proofs and open/multispecies extensions already exist.** Mandal and Jarzynski, *J. Stat. Mech.* (2011) P10006, [arXiv:1109.2871](https://arxiv.org/abs/1109.2871); Mandal, *EPL* **108** (2014) 50001, [doi:10.1209/0295-5075/108/50001](https://doi.org/10.1209/0295-5075/108/50001). The latter treats open structures/reservoirs and multiple interacting species, so an eventual paper cannot claim that merely adding CO2 and H2O reservoirs generalizes the theorem for the first time.

6. **Thermodynamic and optimal-control analyses are established.** Examples include Rosas, Van den Broeck and Lindenberg, *Phys. Rev. E* **96** (2017) 052135, [doi:10.1103/PhysRevE.96.052135](https://doi.org/10.1103/PhysRevE.96.052135), and Bogod and Rahav, *Phys. Rev. Research* **4** (2022) 023204, [doi:10.1103/PhysRevResearch.4.023204](https://doi.org/10.1103/PhysRevResearch.4.023204). A generic efficiency calculation or “optimal cyclic protocol” is not novel without a carbon-specific theorem or new constraint class.

### Consequence for paper design

The paper must not present the general identity

\[
Q=\oint \mathcal A(\lambda)\cdot d\lambda
  =\iint \mathcal F(\lambda)\,d\lambda_1d\lambda_2
\]

or the generic statement “vary wells and barriers” as new mathematics. The contribution must lie in proving that a physically declared humid-carbon network reduces to this structure, deriving its exact carbon current/curvature and sign, and obtaining a new experimentally actionable corollary not already contained in the general theory.

## The theorem package most likely to remain defensible

### T1. Humid-carbon no-pumping theorem — source-reduced core plus new mapping

Define a finite sorption-state network whose states record CO2 occupancy, hydration class, and optionally ionic state. Let two carbon reservoirs have chemical potentials \(\mu_L\leq\mu_R\). Let transitions obey local detailed balance, with Arrhenius rates whose state free energies depend on water activity \(a_w(t)\). Work in the unique periodic state.

Target conclusions:

1. At equal carbon chemical potentials, if humidity changes only state free energies while all branching fractions/barriers and reservoir-contact edges remain fixed, the integrated carbon current per period is zero.
2. With unequal carbon chemical potentials, decompose the current into frozen bias and driven excess. Under fixed branching fractions, the integrated excess is zero. If every frozen current points from high to low carbon chemical potential, periodic humidity modulation cannot reverse the total current.
3. Therefore uphill carbon pumping requires at least one of: humidity-dependent branching/barriers, time-dependent reservoir contact, a persistent spatial water chemical-potential gradient, non-Arrhenius kinetics outside the theorem, or broken local detailed balance supplied by another work source.

Items 1–2 must be proved carefully for the exact open network; they cannot be asserted merely by citing the closed-pump theorem. The abstract mathematical mechanism is source-reduced; the H2O–CO2 mapping and carbon-current corollary are the candidate new content.

### T2. Minimal two-control geometric carbon-pump theorem — strongest plausible new theorem

Construct the smallest physically meaningful network with:

- two carbon reservoirs;
- empty, carbonated, and hydration/ionic states;
- water activity controlling a binding free-energy coordinate \(x\);
- a second control \(y\) controlling a kinetic barrier, ionic mobility, or reservoir-contact gate;
- local detailed balance and explicit carbon/water stoichiometric increments.

For slow periodic driving, derive an explicit curvature \(\mathcal F_C(x,y)\) such that

\[
Q_C^{\rm geom}=\iint_{\Sigma(\Gamma)}\mathcal F_C(x,y)\,dx\,dy+O(\tau^{-1}).
\]

The desired nontrivial result is stronger than Stokes' theorem:

1. give a closed formula for \(\mathcal F_C\);
2. identify a physical parameter region where its sign is fixed;
3. prove that reversing protocol orientation reverses carbon transport;
4. prove that zero enclosed control area or loss of kinetic gating forces zero leading-order current;
5. characterize when the geometric current can overcome the downhill frozen current and hence pump CO2 uphill.

No checked carbon-capture source states this result. The general geometry is known, so novelty depends on the explicit humid-carbon network, the sign theorem, and the uphill threshold.

### T3. Measurement sufficiency/insufficiency corollary — high practical value

Prove within the declared network class that binary equilibrium isotherms determine state-energy changes but not the branching/barrier changes needed to decide whether geometric pumping is possible. Construct two locally detailed-balanced kinetic models with identical H2O–CO2 equilibrium surfaces but different pumped currents (one zero, one nonzero).

This would yield a strong and falsifiable design conclusion:

> Equilibrium co-sorption data alone are insufficient to certify a humidity carbon pump; at least one humidity-resolved kinetic branching observable is required.

Wang et al. (2016, 2023) provide physically relevant kinetic observables, but no checked source proves this inverse/nonidentifiability statement for humid carbon pumping. This may be the cleanest standalone new mathematical result.

### T4. Water-work inequality — include only as a source-grounded consistency check

For a cycle returning the sorbent to its initial state, local detailed balance should give an entropy-production inequality schematically of the form

\[
N_C(\mu_R-\mu_L)
\leq N_W(\mu_{W,\mathrm{high}}-\mu_{W,\mathrm{low}})+W_{\rm other}-T\Sigma.
\]

The exact sign convention and accounting must be derived. General second-law bounds and moisture-swing minimum-water arguments are prior art; this is not a novelty claim. Its role is to prevent an unphysical pump model and quantify how the water gradient pays for carbon concentration.

## How existing devices evade the proposed no-go theorem

An eventual paper should classify, not criticize, existing processes:

| Device/process | Why the no-pumping hypotheses do not apply |
|---|---|
| Dry-capture/wet-release batch moisture swing | The device alternates gas environments or product removal/contact conditions; humidity is not the only effective control. |
| Wade et al. continuous membrane pump | Maintains a spatial water chemical-potential gradient and open boundary reservoirs; it is a nonequilibrium steady reactive-transport system, not a closed one-parameter periodic equilibrium pump. |
| Vacuum moisture swing | Adds vacuum, vapor flow, condensation, and contact/process switching; external work and boundary protocols are explicit. |
| Materials whose ionic diffusivity changes with humidity | Humidity modulates kinetic barriers/branching fractions, directly evading the fixed-branching no-go hypothesis. |
| Non-Arrhenius cooperative or hysteretic sorbents | May fall outside the declared Markov/Arrhenius theorem and require a separate analysis. |

This table is essential: without it, the theorem could be misread as contradicting demonstrated moisture-swing capture.

## Novelty risk assessment

| Candidate claim | Risk | Audit judgment |
|---|---:|---|
| “A humidity gradient can pump CO2” | Certain prior art | **FALSE as novelty claim**; Wade et al. 2023. |
| “Humidity can drive a CO2 adsorption cycle” | Certain prior art | **FALSE as novelty claim**; 2011–2026 literature. |
| “Cyclic chemical systems can have geometric pump currents” | Certain prior art | **FALSE as novelty claim**; Sinitsyn–Nemenman and successors. |
| “Varying only well depths gives no stochastic pumping” | Certain prior art | **FALSE as novelty claim**; Rahav–Horowitz–Jarzynski and Maes–Netočný–Thomas. |
| Carbon-specific open-network no-pumping theorem with full humid-sorption mapping | Medium | **Potentially new specialization**, but Mandal's open/multispecies theorem is a major priority threat. |
| Closed-form humid-carbon curvature and sign/uphill threshold for a minimal physical network | Medium-low after exact search | **Best candidate for provisionally novel mathematics.** |
| Identical H2O–CO2 equilibrium surfaces but different pumpability; minimal kinetic measurement theorem | Medium-low | **Best candidate for a publishable inverse-problem result.** |
| Generic water-work/efficiency bound | High | Primarily standard thermodynamics and moisture-swing prior art. |
| Generic optimal protocol | High | Existing stochastic-pump and thermodynamic-control literature is extensive. |

## Required falsification work before any novelty statement

1. Read the complete Wade et al. 2023 article and supplement, not only the abstract/accessible record, and identify whether it contains a reduced network or a necessary control criterion.
2. Read Mandal 2014 in full and explicitly instantiate its open/multispecies theorem for the proposed carbon network. If T1 is a one-line corollary, claim only the physical mapping, not new mathematics.
3. Search citations to Wade et al. using “no-pumping,” “geometric phase,” “Berry curvature,” “stochastic pump,” “kinetic gating,” and “detailed balance.”
4. Search patents separately; a patent may destroy process novelty even if it does not destroy theorem novelty.
5. Test whether T2's curvature formula is merely the Sinitsyn–Nemenman two-state enzyme formula under renamed rates. If so, enlarge or alter the network until the carbon/water stoichiometry and two-reservoir threshold create genuinely new content—or abandon the claim.
6. Construct explicit countermodels with cooperative sorption, hysteresis, non-Markovian diffusion, and time-dependent reservoir coupling.
7. Audit whether relative humidity is an adequate thermodynamic control; water activity or vapor chemical potential is the invariant variable.
8. Verify that any “uphill” statement compares complete carbon chemical potentials and includes pressure, composition, and product removal.

## Recommended research direction

**Proceed, but retitle and narrow the project.** Recommended working title:

> **Kinetic Gating and Geometric Currents in Humidity-Driven Carbon Pumps**

Recommended paper spine:

1. Source-reduced humid-carbon no-pumping theorem.
2. Explicit minimal network with a new curvature/sign/uphill-threshold theorem.
3. Equilibrium-data insufficiency theorem and minimum kinetic measurement set.
4. Reactive-transport simulations using parameters bounded by published moisture-swing measurements.
5. Classification of existing devices as spatial-affinity, contact-gated, barrier-gated, or externally powered pumps.

This is ambitious and could be scientifically useful because it would turn a mature physical concept into a falsifiable **material and process design law**. It is not yet Nobel-level work, and it is not yet proven novel. The transformative possibility is that the theorem could reveal that the field is screening the wrong observables: maximum swing capacity may matter less than the coupled humidity response of binding energies **and** kinetic branching.

## Search record

Primary-source searches were conducted through publisher pages, APS, ACS, RSC, ScienceDirect metadata, arXiv, OSTI, and institutional repositories. Search phrases included combinations of:

- `moisture swing CO2 pump direct air capture`
- `humidity swing CO2 coupled water adsorption`
- `moisture-driven CO2 membrane pump`
- `water CO2 co-sorption isotherm kinetics`
- `thermodynamic carbon pump adsorption`
- `stochastic pump no-pumping theorem`
- `geometric phase stochastic chemical kinetics`
- `open stochastic pump reservoirs multiple species`
- `optimal cyclic stochastic pump`
- `humidity carbon pump geometric phase`

A negative keyword search is not evidence of priority. The only defensible wording at this stage is:

> “No checked primary source states the exact proposed humid-carbon curvature/sign theorem or the equilibrium-data insufficiency theorem. Both are provisionally novel pending complete source review and external specialist assessment.”

## Addendum: sharp equilibrium humidity-tilt bound for carbon swing

### Candidate statement and convention audit

Let \((\Omega,\mathcal F,\nu)\) be a common equilibrium state space, let
\(W:\Omega\to\mathbb R\) be the water-occupancy observable, and hold temperature,
carbon chemical potential, the reference Hamiltonian, and the state space fixed.  Consider
the one-parameter equilibrium family

\[
 p_\mu(x)=\frac{1}{Z(\mu)}
 \exp\!\left[-\beta E_0(x)+\beta\mu W(x)\right]
\]

with respect to \(\nu\).  This is the grand-potential sign convention in which the
Hamiltonian contains \(-\mu W\).  Write \(P_i=P_{\mu_i}\),
\(\Delta\mu_W=\mu_1-\mu_0\), and
\(\Delta\langle W\rangle=\mathbb E_{P_1}W-\mathbb E_{P_0}W\).  Define the **full**
Jeffreys divergence by

\[
 J_{\mathrm{full}}(P_1,P_0)
 =D(P_1\Vert P_0)+D(P_0\Vert P_1).
\]

Direct substitution gives

\[
 \log\frac{p_1(x)}{p_0(x)}
 =\beta\Delta\mu_W W(x)-\log\frac{Z(\mu_1)}{Z(\mu_0)},
\]

and therefore the normalization terms cancel on symmetrization:

\[
 \boxed{\;
 J_{\mathrm{full}}(P_1,P_0)
 =\beta\Delta\mu_W\,\Delta\langle W\rangle .
 \;}
\tag{A1}
\]

Thus the product on the right is automatically nonnegative.  In particular,
\(\langle W\rangle_\mu\) is nondecreasing in \(\mu\); when differentiation under the
integral is justified,
\(d\langle W\rangle_\mu/d(\beta\mu)=\operatorname{Var}_\mu(W)\ge0\).

Equation (A1) is **not new mathematics**.  It is the one-dimensional specialization
of the standard exponential-family identity

\[
 D(P_\theta\Vert P_{\theta'})+D(P_{\theta'}\Vert P_\theta)
 =(\theta-\theta')^{\!T}(\eta-\eta'),
\]

where \(\theta\) and \(\eta\) are natural and expectation parameters.  An explicit
published formula appears, for example, as Eq. (7) in Nielsen,
“Fast Approximations of the Jeffreys Divergence between Univariate Gaussian Mixture
Models via Mixture Conversions to Exponential-Polynomial Distributions,”
*Entropy* **23** (2021) 1417,
[doi:10.3390/e23111417](https://doi.org/10.3390/e23111417).  The identity has also long
been part of the Bregman/exponential-family literature; the present derivation is included
to make the sign and normalization independent of that literature.

### Exact provenance of the sharp Jeffreys--total-variation inequality

Use the probability-theory convention

\[
 d_{\rm TV}(P,Q)=\sup_A|P(A)-Q(A)|
 =\frac12\int|dP-dQ|.
\]

The exact inequality needed here is

\[
 \boxed{\;
 J_{\mathrm{full}}(P,Q)
 \ge 2v\log\frac{1+v}{1-v}
 =4v\operatorname{artanh}v,
 \qquad v=d_{\rm TV}(P,Q)<1.
 \;}
\tag{A2}
\]

This bound is existing information theory, not a new result of this project.  The
cleanest directly checked primary statement is I. Sason, “Tight Bounds for Symmetric
Divergence Measures and a Refined Bound for Lossless Source Coding,” *IEEE
Transactions on Information Theory* **61** (2015) 701--707,
[doi:10.1109/TIT.2014.2387065](https://doi.org/10.1109/TIT.2014.2387065), Definition 7
and Proposition 4, Eqs. (17)--(19).  Sason defines “Jeffreys' divergence” with an
extra factor \(1/2\),

\[
 J_{\rm Sason}(P,Q)=\tfrac12[D(P\Vert Q)+D(Q\Vert P)],
\]

and proves the sharp minimum

\[
 J_{\rm Sason}(P,Q)\ge v\log\frac{1+v}{1-v}.
\]

Doubling that statement gives (A2).  This factor-of-two convention must be displayed
wherever the carbon-swing inequality is used; otherwise the advertised constant is
ambiguous.

Sason's result specializes the general sharp minimization of a symmetric
\(f\)-divergence at fixed variation distance due to G. L. Gilardoni, “On the minimum
\(f\)-divergence for given total variation,” *Comptes Rendus Mathématique* **343**
(2006) 763--766,
[doi:10.1016/j.crma.2006.10.027](https://doi.org/10.1016/j.crma.2006.10.027), with
[corrigendum](https://doi.org/10.1016/j.crma.2010.02.006).  Gilardoni uses
\(V(P,Q)=\int|dP-dQ|=2d_{\rm TV}(P,Q)\), another normalization difference.  For a
future paper, citing Sason Proposition 4 as the immediate source and Gilardoni as the
general provenance is the least error-prone choice.

The bound is attained, for every \(v\in[0,1)\), by the swapped binary distributions

\[
 P=\left(\frac{1-v}{2},\frac{1+v}{2}\right),\qquad
 Q=\left(\frac{1+v}{2},\frac{1-v}{2}\right).
\tag{A3}
\]

### Carbon-observable corollary

Let \(C:\Omega\to\mathbb R\) be a bounded carbon-loading observable and let
\(R_C=\operatorname*{ess\,sup}C-\operatorname*{ess\,inf}C>0\).  Centering \(C\) at
the midpoint of its essential range gives the elementary sharp estimate

\[
 |\mathbb E_{P_1}C-\mathbb E_{P_0}C|
 \le R_C d_{\rm TV}(P_1,P_0).
\tag{A4}
\]

Indeed, if \(m=(\operatorname*{ess\,sup}C+
\operatorname*{ess\,inf}C)/2\), then

\[
 \left|\int(C-m)(dP_1-dP_0)\right|
 \le \frac{R_C}{2}\int|dP_1-dP_0|
 =R_Cd_{\rm TV}(P_1,P_0).
\]

Define the normalized equilibrium carbon swing

\[
 f_C=\frac{|\Delta\langle C\rangle|}{R_C}\in[0,1].
\]

Since \(v\mapsto4v\operatorname{artanh}v\) is strictly increasing on \([0,1)\),
Eqs. (A1)--(A4) yield

\[
 \boxed{\;
 \beta\Delta\mu_W\,\Delta\langle W\rangle
 \ge 4f_C\operatorname{artanh}(f_C).
 \;}
\tag{A5}
\]

At small swing, the right side is
\(4f_C^2+\tfrac43f_C^4+O(f_C^6)\); it is strictly stronger than retaining only the
quadratic Pinsker term.  If \(f_C=1\), the right side diverges.  This agrees with the
fact that finite exponential tilts on a common support cannot produce the mutually
singular endpoint measures required for a full-range swing.

The combined bound is sharp in the **abstract finite-state equilibrium-tilt class**.
Take the two-state distributions (A3), choose \(C\) to take the two endpoints of its
range, and choose a two-valued water statistic \(W\) and natural-parameter change
satisfying

\[
 \beta\Delta\mu_W\,[W(1)-W(0)]
 =2\log\frac{1+f_C}{1-f_C}.
\]

Then both (A2) and (A4) are equalities, so (A5) is an equality.  This does **not**
show that equality can be attained by a specified resin, membrane, or porous solid,
whose water occupancies, state multiplicities, and admissible humidity interval are
constrained.

### Physical meaning and non-meaning

At fixed temperature and ideal vapor activity,
\(\beta\Delta\mu_W=\log(a_{w,1}/a_{w,0})\) per molecule (or
\(\Delta\mu_W/(RT)\) on a molar convention).  Accordingly, (A5) is a lower bound on
the equilibrium water-chemical-potential response required for a declared fraction of
the available carbon-loading range.  It is potentially useful as a material-screening
consistency check.

It is **not** by itself:

1. a bound on liquid-water consumption, evaporative loss, or water throughput;
2. a complete minimum-work bound for a capture process;
3. a kinetic, productivity, membrane-flux, or cycle-time bound;
4. evidence that the observed carbon swing is usable against a specified carbon
   chemical-potential gradient;
5. a statement about nonequilibrium hysteretic endpoints;
6. valid when humidity also changes the reference Hamiltonian, accessible state space,
   temperature, carbon chemical potential, or material morphology unless those changes
   are included as additional sufficient statistics and conjugate forces.

The water observable is an equilibrium occupancy.  Calling
\(\Delta\langle W\rangle\) “water displacement” is defensible only if the state model
specifies what counts as bound, hydration, or pore water.  It must not be relabeled as
water consumed per mole of CO2.  Likewise, \(C\) is a carbon-loading observable only
after the state stoichiometry has been specified.

### Adsorption/moisture-swing prior-art search

The exact combination (A5) was searched under adsorption, co-sorption, moisture-swing,
humidity-swing, information-theoretic, total-variation, Jeffreys-divergence,
water-displacement, hydration-water, and carbon-swing terminology.  **No checked
primary adsorption or moisture-swing source states (A5), an equivalent sharp
total-variation inequality, or its binary equality characterization.**  This is a
negative search result, not proof of priority.

The closest physical sources are:

- Wang, Lackner, and Wright, *Phys. Chem. Chem. Phys.* **15** (2013) 504--514,
  [doi:10.1039/C2CP43124F](https://doi.org/10.1039/C2CP43124F), which develops a
  coupled H2O--CO2--resin equilibrium model and predicts rearrangement of hydration
  water upon CO2 sorption as humidity changes, but gives no Jeffreys/total-variation
  bound.
- Yang, Singh, and Schaefer, *Chem. Commun.* **54** (2018) 4915--4918,
  [doi:10.1039/C8CC02109K](https://doi.org/10.1039/C8CC02109K), which experimentally
  identifies replacement of bicarbonate by hydrated hydroxide at high humidity, but
  does not derive a distribution-independent swing inequality.
- Guzzo, Wade, and Schulze, *Chem. Eng. J.* **514** (2025) 163024,
  [doi:10.1016/j.cej.2025.163024](https://doi.org/10.1016/j.cej.2025.163024), which
  models measured CO2--water co-sorption and reports coupled uptake behavior, but does
  not use an information-divergence limit.
- The general fluctuation-response literature, for example Dechant and Sasa,
  “Fluctuation-response inequality out of equilibrium,” *Proceedings of the National
  Academy of Sciences* **117** (2020) 6430--6436,
  [doi:10.1073/pnas.1918386117](https://doi.org/10.1073/pnas.1918386117), bounds
  observable response using relative entropy and fluctuations.  This is a serious
  conceptual-priority neighbor, but it is not the sharp range/total-variation result
  (A5) and is not specialized there to humidity-driven carbon sorption.

### Novelty classification and recommendation

| Component | Audit status |
|---|---|
| Exponential-tilt identity (A1) | **Existing standard result; REDUCED TO NAMED SOURCE and independently derived here.** |
| Sharp Jeffreys--TV inequality (A2) | **Existing theorem; Sason 2015 Proposition 4, with general provenance in Gilardoni 2006/2010.** |
| Bounded-observable estimate (A4) | **Elementary standard TV duality; complete proof supplied here.** |
| Sharp abstract combination (A5) | **Apparently unrecorded carbon/water specialization; PROVISIONALLY NOVEL only.** |
| Claim that (A5) is a process-energy or water-consumption limit | **FALSE without substantial additional thermodynamic accounting.** |

The defensible candidate contribution is therefore not a new information inequality.
It is a **sharp, material-independent corollary for an explicitly declared equilibrium
humidity-tilt model**, together with a chemically interpretable equality/near-equality
analysis and tests against co-sorption data.  Before publication, the exact statement
should be circulated to specialists in information geometry and adsorption
thermodynamics, and searches should be repeated in thermodynamic perturbation,
uncertainty-quantification, and molecular-recognition literature.  The strongest honest
current wording is:

> “Combining established exponential-family and sharp divergence inequalities yields
> a bound that, to our knowledge after the documented search, has not previously been
> formulated as a water-occupancy requirement for an equilibrium humidity-driven
> carbon-loading swing.”

## Addendum: novelty audit of Theorems 1C--1E

**Audit date:** 2026-08-08  
**Objects audited:** the factorized-domain ceiling and domain-size corollary
(Theorem 1C), the minimum large-domain carbon-capacity fraction (Theorem 1D), and
the hidden log-weight/free-energy residual certificate (Theorem 1E) in
`PROOF.md`.

### Executive priority verdict

The three results are useful, sharp within their declared abstract classes, and
potentially publishable as a carbon-sorption **model-audit framework**.  They do
not constitute three new general mathematical inequalities.

| Repository result | Mathematical priority status | Narrow contribution that may remain |
|---|---|---|
| Theorem 1C, factorized-domain ceiling | **REDUCED TO NAMED SOURCE plus elementary product and range arguments.**  Its core is the Cohen--Fausti sharp TV--Hilbert inequality applied blockwise. | **PROVISIONALLY NOVEL APPLICATION/SYNTHESIS:** a finite-humidity, cross-observable, carbon-range-weighted rejection test for a product-of-small-hydration-domains model. |
| Theorem 1C, inferred minimum domain size | The general structure--sensitivity idea is **NOT NOVEL**; it is very close to equilibrium Hill/site-number bounds and Owen--Horowitz's support bound. | The exact finite-endpoint humidity/carbon formulation may be **PROVISIONALLY NOVEL**, but it must be presented as a corollary, not a new cooperativity principle. |
| Theorem 1D, minimum large-domain capacity fraction | **Elementary sharp mixture/partial-identification bound; not new general mathematics.** | **PROVISIONALLY NOVEL APPLICATION:** a lower certificate on the carbon-range weight outside a declared small-domain class. |
| Theorem 1E, hidden-reweighting certificate | **REDUCED TO NAMED SOURCE:** Cohen--Fausti's quotient-norm representation and sharp TV--Hilbert bound, followed by the reverse triangle inequality. | **PROVISIONALLY NOVEL APPLICATION/SYNTHESIS:** an omitted-log-weight span certificate for a declared humidity-only sorption model. |
| Theorem 1E, hidden-free-energy interpretation | **CONDITIONAL.** | Potentially useful only when the residual has independently been identified as a statewise equilibrium free-energy change on the same support. |

The strongest honest global characterization is therefore:

> Theorems 1C--1E translate established sharp probability geometry and elementary
> convex-mixture reasoning into a hierarchy of falsification certificates for
> equilibrium humidity-driven carbon-sorption models.  No checked source states
> this exact carbon/hydration hierarchy, but its abstract mathematical engine is
> not new.

### Theorem 1C: exact mathematical ancestry

For one block, the bound

\[
 \frac{|\Delta\langle C_b\rangle|}{R_{C_b}}
 \leq \tanh\!\left(\frac{\lambda R_{W_b}}4\right)
\]

is exactly the repository's specialization of the sharp Hilbert-distance bound
of Samuel N. Cohen and Eliana Fausti, “Hyperbolic contractivity and the Hilbert
metric on probability measures,” arXiv:2309.02413v2 (2024),
[arXiv:2309.02413](https://arxiv.org/abs/2309.02413).  Cohen--Fausti Proposition
3.6 identifies the Hilbert distance with the quotient/variation norm

\[
 \mathcal H(P,Q)=\operatorname{ess\,osc}\log\frac{dP}{dQ},
\]

and Theorem 5.1 and Corollary 5.2.1 prove the sharp comparison

\[
 d_{\rm TV}(P,Q)\leq \tanh\!\left(\frac{\mathcal H(P,Q)}4\right)
\]

in the conventional half-\(L^1\) normalization.  Under a pure exponential tilt,
\(\mathcal H(P_b,Q_b)=|\lambda|R_{W_b}\).  Bounded-observable TV duality supplies
the carbon-response inequality.  The rest of Theorem 1C uses only:

1. preservation of product structure under an additive exponential tilt;
2. additivity of expectations;
3. additivity of ranges on a Cartesian support; and
4. the triangle inequality across block responses.

No separate theorem was located that states the precise weighted formula

\[
 f_{\rm total}\leq
 \frac{\sum_bR_{C_b}\tanh(\lambda R_{W_b}/4)}{\sum_bR_{C_b}}
\]

for a cross-observable carbon response.  Nevertheless, because it follows in a
few lines from the cited sharp bound, it should be labelled a **new
specialization/corollary**, not a new probability inequality.

### Cooperativity and molecular-recognition overlap

The lower-domain-size interpretation has a close, mathematically substantive
precedent in ligand-binding and allostery.  Jeremy A. Owen and Jordan M.
Horowitz, “Size limits the sensitivity of kinetic schemes,” *Nature
Communications* **14** (2023) 1280,
[doi:10.1038/s41467-023-36705-8](https://doi.org/10.1038/s41467-023-36705-8),
prove that the effective Hill coefficient is bounded by a structural support
size.  In their equilibrium binding formula, Eq. (10),

\[
 \frac{d\log\pi_X}{d\log x}
 =\big(\langle n_b\rangle_X-\langle n_b\rangle_{X^c}\big)(1-\pi_X),
\]

or equivalently

\[
 \left|\frac{d}{d\log x}\operatorname{logit}\pi_X\right|\leq n
\]

when at most \(n\) ligands can bind.  Integrating over two activities gives a
finite logit displacement at most \(n|\log(x_1/x_0)|\).  Maximizing the difference
of two Bernoulli probabilities subject to a logit displacement \(d\) gives
\(\tanh(d/4)\).  Thus, for a binary response, the same finite-endpoint hyperbolic
tangent ceiling follows from the classical Hill/site-number structure after
integration and sharp endpoint optimization.

This overlap is important.  An eventual paper must not claim to introduce the
idea that measured sensitivity lower-bounds a cooperative unit size.  What differs
in Theorem 1C is the combination of:

- a finite rather than differential perturbation;
- an arbitrary bounded carbon observable rather than an indicator response;
- an explicitly factorized heterogeneous collection of domains; and
- carbon-range weighting of the blockwise limits.

Adsorption thermodynamics contains still closer physical architecture.  Seishi
Shimizu and Nobuyuki Matubayasi, “Cooperative Sorption on Porous Materials,”
*Langmuir* **37** (2021) 10279--10290,
[doi:10.1021/acs.langmuir.1c01236](https://doi.org/10.1021/acs.langmuir.1c01236),
derive a cooperative isotherm from sorbate-number distributions and statistically
independent interfacial units, and infer a cooperative number and transfer free
energy.  Dalby *et al.*, “Cooperative Sorption on Heterogeneous Surfaces,”
*Langmuir* **38** (2022) 13084--13092,
[doi:10.1021/acs.langmuir.2c01750](https://doi.org/10.1021/acs.langmuir.2c01750),
extend the construction to heterogeneous components.  These sources do not state
the humidity-to-carbon cross-observable ceiling in Theorem 1C, but they preclude
novelty claims based merely on independent sorption patches, cooperative numbers,
or extracting a domain size from isotherm shape.

Finally, a violation of Theorem 1C does **not** establish physical cooperativity by
itself.  It rejects the full conjunction of fixed support, pure water tilt,
factorized reference law, additive observables, and the declared per-domain water
span.  Larger hydration spans, a humidity-dependent reference Hamiltonian,
morphological change, or an incorrect coarse graining can produce the same
violation without a unique correlated switching domain.

### Theorem 1D: a sharp application of generic mixture bounds

Theorem 1D has the algebraic form

\[
 f\leq (1-\rho)a+\rho b,
 \qquad
 \rho\geq\frac{f-a}{b-a}.
\]

Once the response is written as a convex combination of block capacities, this is
the endpoint solution of a one-constraint linear program.  It is the same generic
bounding device used throughout partial-identification and mixture-contamination
theory: bound an unobserved subgroup at the endpoints of its admissible outcome
range and solve for its minimum possible weight.  A foundational primary source
for this style of worst-case bounded-outcome reasoning is Charles F. Manski,
“Nonparametric Bounds on Treatment Effects,” *American Economic Review* **80**
(1990) 319--323,
[bibliographic record](https://ideas.repec.org/a/aea/aecrev/v80y1990i2p319-23.html).
Manski does not state the carbon-domain formula, and the present theorem is not a
treatment-effect theorem; the point is that its convex-mixture mathematics is
well-established and elementary.

No checked sorption source gives the exact lower certificate
\((f-a)/(b-a)\) for the fraction of total carbon range carried by domains above a
hydration-span threshold.  That physical interpretation may therefore be retained
as **provisionally novel**, provided the paper calls it a sharp corollary or
partial-identification certificate rather than a new general theorem.  Its
sharpness is only in the abstract block class and requires aligned response signs
and saturation of the small- and large-domain endpoint bounds.

### Theorem 1E: exact reduction to Hilbert probability geometry

For comparable probability measures, Cohen--Fausti Proposition 3.6 places
log-densities in the quotient space \(L^\infty/\mathbb R\) with variation norm
\(\|[h]\|=\operatorname{ess\,osc}h\).  If

\[
 \left[\log\frac{dP}{dQ}\right]=\lambda[W]+[r],
\]

then the reverse triangle inequality in that quotient norm gives

\[
 \operatorname{ess\,osc}r
 \geq \mathcal H(P,Q)-|\lambda|\operatorname{ess\,osc}W.
\]

Cohen--Fausti Corollary 5.2.1 and bounded-observable duality give

\[
 \mathcal H(P,Q)
 \geq 4\operatorname{artanh}d_{\rm TV}(P,Q)
 \geq 4\operatorname{artanh}f.
\]

Therefore Theorem 1E is exactly a named-source inequality plus a norm triangle
inequality:

\[
 \operatorname{ess\,osc}r
 \geq
 \max\{0,4\operatorname{artanh}f-|\lambda|R_W\}.
\]

The appropriate status is **REDUCED TO NAMED SOURCE**, not “new sharp
information inequality.”  The potentially new content is the interpretation:
carbon response beyond the declared water-field Hilbert budget certifies a minimum
span of omitted state reweighting.

Several adjacent literatures reinforce this conservative classification:

- In differential privacy, \(\log(dP/dQ)\) is the privacy-loss variable and
  symmetric likelihood-ratio budgets control total variation.  Kairouz, Oh, and
  Viswanath, “Extremal Mechanisms for Local Differential Privacy,” *Journal of
  Machine Learning Research* **17**(17) (2016) 1--51,
  [article](https://jmlr.org/papers/v17/15-135.html), derive binary/staircase
  extremizers for broad privacy--utility problems.  A symmetric
  \(\varepsilon\)-likelihood-ratio bound implies
  \(\mathcal H\leq2\varepsilon\) and hence
  \(d_{\rm TV}\leq\tanh(\varepsilon/2)\).  This is a close analogy, not an exact
  source for the repository's decomposition of a known water statistic plus a
  residual.
- In Bayesian inverse problems, Philipp Sprungk, “On the Local Lipschitz Stability
  of Bayesian Inverse Problems,” *Inverse Problems* **36** (2020) 055015,
  [doi:10.1088/1361-6420/ab6f43](https://doi.org/10.1088/1361-6420/ab6f43),
  studies posterior stability under log-likelihood/potential perturbations.  Those
  are local upper stability estimates, not the sharp inverse residual-span
  certificate here.
- In statistical mechanics, bounded-potential perturbations measured by an
  oscillation seminorm are classical; for example, Holley and Stroock,
  “Logarithmic Sobolev inequalities and stochastic Ising models,” *Journal of
  Statistical Physics* **46** (1987) 1159--1194,
  [doi:10.1007/BF01011161](https://doi.org/10.1007/BF01011161), use bounded
  perturbations for functional-inequality comparison.  The conclusion is different,
  but the use of an energy oscillation as a perturbation budget is not new.
- Wyman's thermodynamic-linkage theory already relates ligand chemical potentials,
  occupancies, and free energies; see J. Wyman, “A group of thermodynamic potentials
  applicable to ligand binding by a polyfunctional macromolecule,” *Proceedings of
  the National Academy of Sciences USA* **72** (1975) 1464--1468,
  [doi:10.1073/pnas.72.4.1464](https://doi.org/10.1073/pnas.72.4.1464).  Hence a
  generic claim that a second ligand's population shift reveals energetic coupling
  would not be new.

No checked source states the exact carbon/humidity **omitted-reweighting span**
certificate.  That negative search supports only provisional application novelty.
The residual is not uniquely mechanistic: it can combine additional fields,
humidity-dependent degeneracies, morphology, speciation, support error, and model
misspecification.

### Required correction to the stated sharpness of Theorem 1E

The swapped-binary construction currently described in `PROOF.md` directly covers
the positive branch

\[
 |\lambda|R_W\leq4\operatorname{artanh}f,
\]

for which a nonzero residual budget remains.  When
\(|\lambda|R_W>4\operatorname{artanh}f\), the displayed lower bound is zero.  That
branch is also attainable, but the construction should instead take \(r=0\) and
choose a nonsymmetric binary reference law under the declared tilt so that the
resulting response is the requested
\(0\leq f\leq\tanh(|\lambda|R_W/4)\).  Continuity of the binary response as the
reference mass varies supplies all intermediate values.  The proof should also:

1. use essential oscillations and comparable measures in the general statement;
2. replace \(\lambda\) by \(|\lambda|\) if its sign is not fixed; and
3. note that \(f=1\) requires infinite Hilbert distance and is impossible for
   bounded, mutually full-support endpoint laws.

This is a repair to the sharpness paragraph, not to the residual lower bound.

### Search record and publication language

The audit searched combinations of:

- `factorized Gibbs domains response ceiling`, `finite Hill bound`, `support size
  sensitivity`, `cooperative domain size`, and `molecular recognition response`;
- `cooperative adsorption independent patches`, `sorption cooperative number`,
  `heterogeneous sorption domains`, and `adsorption fluctuation theory`;
- `mixture weight lower bound`, `partial identification bounded outcome`, and
  `contamination proportion response bound`;
- `Hilbert metric total variation likelihood ratio oscillation`, `privacy loss
  total variation tanh`, `bounded log likelihood misspecification`, `Gibbs
  potential oscillation`, and `hidden free energy response bound`.

No checked primary source states the combined sequence of carbon-sorption
certificates in Theorems 1C--1E.  A manuscript may therefore say:

> “Using the sharp TV--Hilbert comparison of Cohen and Fausti, we derive
> block-factorization, capacity-fraction, and omitted-log-weight certificates for a
> declared equilibrium humidity-tilt model.  To the author's knowledge after the
> documented search, these carbon/hydration specializations have not previously
> been formulated in this form.”

It should not say:

- “we prove a new sharp total-variation inequality”;
- “we discover that cooperativity is bounded by domain size”;
- “a large carbon swing proves cooperative hydration”;
- “the residual bound identifies a hidden chemical mechanism”; or
- “the free-energy span is regeneration work or process energy.”
