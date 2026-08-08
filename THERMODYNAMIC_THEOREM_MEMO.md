# Thermodynamic theorem-design memorandum

## Humidity-driven direct-air capture as a finite-state chemical pump

**Date:** 2026-08-08  
**Purpose:** theorem design and adversarial falsification, not a novelty or materials-performance claim  
**Recommended paper-level question:** *What energetic, kinetic, and network-topological coupling is mathematically necessary for a humidity gradient or humidity cycle to pump carbon dioxide uphill in chemical potential?*

---

## 1. Executive verdict

1. **FALSE AS INITIALLY PHRASED:** separability of the internal CO2/H2O free energy, by itself, is not a no-pumping condition. A four-state, reservoir-gated square network with an additive internal free energy pumps CO2 uphill by consuming a water chemical-potential drop. The coupling is then topological/kinetic rather than energetic.

2. **PROVED (corrected no-pumping statement):** if the state space is a Cartesian product and the full Markov generator is dynamically separable,
   \[
   L(t)=L_C\otimes I+I\otimes L_W(t),
   \]
   with humidity acting only on the water factor, then the carbon marginal is autonomous. Humidity cannot alter or induce a carbon current. Additive equilibrium free energy is a useful diagnostic, but the generator-level hypothesis is the actual theorem.

3. **PROVED (equilibrium version):** on a Cartesian state space, additive free energy makes the grand-canonical equilibrium distribution factorize. Hence equilibrium carbon loading is independent of water activity. Static moisture-swing working capacity is exactly zero in this class.

4. **REDUCED TO NAMED SOURCES, WITH A SHORT PROOF INCLUDED:** for a detailed-balance Arrhenius network with fixed barriers, periodic modulation of well energies cannot generate an integrated probability current. This is the no-pumping theorem of Rahav--Horowitz--Jarzynski and Mandal--Jarzynski. It gives a second, logically independent obstruction: humidity-sensitive equilibrium energies are not enough if the transition-state barriers are humidity invariant.

5. **PROVED:** every integrated periodic current lies in the graph cycle space. A tree cannot pump. A chemically explicit pump in which each elementary jump exchanges only one of two binary species requires at least a four-edge productive cycle: two carbon exchange events and two water exchange events. The four-state square is minimal under those restrictions.

6. **PROVED:** for an isothermal autonomous device with no unaccounted work or chemical inputs,
   \[
   J_C\,\Delta\mu_C\le J_W\,\Delta\mu_W.
   \]
   Here carbon is pumped from low to high chemical potential, while water flows from high to low chemical potential. Under tight coupling, \(J_W=\nu J_C\),
   \[
   \Delta\mu_C\le \nu\Delta\mu_W.
   \]
   For ideal gases at one temperature,
   \[
   \frac{p_{C,H}}{p_{C,L}}
   \le
   \left(\frac{a_{W,H}}{a_{W,L}}\right)^\nu,
   \]
   with \(a_W=\mathrm{RH}\) for ideal water vapor referenced to saturation. At positive stationary throughput the inequality is strict for a finite irreducible Markov chain with finite positive rates. The bound is sharp as a zero-power supremum.

7. **PROVED (quantitative near-no-pumping theorem):** when humidity perturbs fixed reference edge conductances by at most a relative amount \(\varepsilon\), the integrated cycle current is the cycle-space projection of a barrier-perturbation forcing and is bounded explicitly by \(O(\varepsilon)\). Large equilibrium swings with almost humidity-invariant barriers therefore cannot produce large circulation in this model class.

8. **PROVED (exact leakage criterion):** universal tight coupling \(W(\Phi)=\nu C(\Phi)\) for every cycle current holds if and only if the edge cochain \(w-\nu c\) is a vertex gradient. This is an exact graph test for water-only slip cycles.

9. **PROVISIONALLY NOVEL:** the potentially publishable contribution is not the second-law bound or the generic no-pumping theorem. It is their carbon-capture-specific synthesis through a **cycle-stoichiometry map**, the quantitative conductance-perturbation bound, and the exact no-slip criterion. Together they separate energetic, kinetic, and contact-topological coupling and turn the four-state cycle into a falsifiable molecular/material design rule. No checked source states this exact finite-state classification for humidity-driven DAC. Independent database searching and specialist review remain necessary.

The strongest honest working title is:

> **Topological and Thermodynamic Design Rules for Humidity-Driven Carbon Pumps**

---

## 2. Two distinct physical realizations must not be conflated

### 2.1 Temporally cycled sorbent

A material is alternately exposed to low and high water activities. It captures CO2 from a source reservoir \(C_L\) and releases it to a product reservoir \(C_H\). The controller may also switch valves or chambers. Any such switching can perform work and must be included in the balance.

### 2.2 Steady moisture-gradient membrane

The dry face contacts \((C_L,W_L)\), and the wet face contacts \((C_H,W_H)\). A stationary water flux from high to low chemical potential supplies free energy for a counterflow of carbon from low to high chemical potential. This is the setting most naturally represented by an autonomous open Markov network.

The 2023 membrane study of Wade *et al.* already models a continuous moisture-driven CO2 pump and explicitly relates the minimum water use to the CO2 and water free-energy changes. Therefore neither “a humidity gradient can pump CO2” nor the raw chemical-potential inequality is a novelty claim here.

---

## 3. Finite-state framework

Let \(V\) be a finite set of internal sorbent states. A state \(i\in V\) has Helmholtz/Gibbs free energy \(F_i\) at fixed temperature \(T\), carbon occupancy \(n_C(i)\), and water occupancy \(n_W(i)\). Multiple microscopic states with the same occupancies are allowed.

An oriented transition channel \(e=(i\to j,\rho)\) has reverse \(\bar e\), rate \(k_e>0\), and exchanges molecules with reservoirs. Let \(d_{s,r}(e)\) be the number of molecules of species \(s\in\{C,W\}\) taken **from reservoir \(r\) into the system** during the jump. Local detailed balance is

\[
\log\frac{k_e}{k_{\bar e}}
=-\beta\left[F_j-F_i-\sum_{s,r}\mu_{s,r}d_{s,r}(e)\right],
\qquad \beta=(k_BT)^{-1}.
\tag{3.1}
\]

The convention is important: an absorption jump has positive \(d\), and a release jump has negative \(d\).

For a periodic nonautonomous model, rates \(k_e(t)\) have period \(\tau\), and the periodic steady state satisfies \(p(t+\tau)=p(t)\). For an autonomous open model, \(p\) is stationary.

The oriented edge current is

\[
j_e(t)=k_e(t)p_{\mathrm{tail}(e)}(t)
-k_{\bar e}(t)p_{\mathrm{head}(e)}(t),
\quad j_{\bar e}=-j_e.
\tag{3.2}
\]

The integrated periodic current is \(\Phi_e=\int_0^\tau j_e(t)\,dt\). Let \(B\) be the vertex-edge incidence matrix. Periodicity or stationarity implies

\[
B\Phi=0.
\tag{3.3}
\]

Thus \(\Phi\) belongs to the cycle space \(Z_1(G;\mathbb R)=\ker B\).

---

## 4. Corrected separability theorems

### Theorem 4.1 — equilibrium separability

**Status: PROVED.** Let the state space be a full Cartesian product \(V=V_C\times V_W\), with

\[
F(c,w)=F_C(c)+F_W(w),\qquad
n_C(c,w)=n_C(c),\qquad n_W(c,w)=n_W(w).
\tag{4.1}
\]

At equilibrium with carbon and water chemical potentials \(\mu_C,\mu_W\), the probability distribution factorizes:

\[
\pi_{\mu_C,\mu_W}(c,w)=\pi^C_{\mu_C}(c)\,\pi^W_{\mu_W}(w).
\tag{4.2}
\]

Consequently every carbon-only observable, including mean carbon loading, is independent of \(\mu_W\). A quasistatic humidity swing at fixed \(\mu_C\) has zero carbon working capacity.

**Proof.** The grand weight is

\[
e^{-\beta[F_C(c)-\mu_Cn_C(c)]}
e^{-\beta[F_W(w)-\mu_Wn_W(w)]}.
\]

The partition function is the product of the two factor partition functions, proving (4.2). Marginalizing over \(w\) gives \(\pi^C_{\mu_C}\), independent of \(\mu_W\). \(\square\)

**Hidden hypotheses.** A humidity-dependent accessible state set, an exclusion constraint, electroneutrality constraint, or water-dependent degeneracy can destroy the Cartesian product and constitutes thermodynamic/topological coupling even if the displayed energetic terms look additive.

### Theorem 4.2 — dynamical separability

**Status: PROVED.** Let the probability vector on \(V_C\times V_W\) evolve under

\[
L(t)=L_C\otimes I+I\otimes L_W(t),
\tag{4.3}
\]

where humidity affects only \(L_W(t)\), and carbon reservoir contacts and carbon transition rates in \(L_C\) are humidity independent. Then the carbon marginal \(p_C(c,t)=\sum_w p(c,w,t)\) obeys

\[
\dot p_C=L_Cp_C
\tag{4.4}
\]

for every initial distribution, including correlated initial distributions. Every carbon-channel current is independent of the humidity protocol once expressed through \(p_C\). If \(L_C\) describes one equilibrium carbon reservoir and is irreducible, the unique periodic state has zero carbon current.

**Proof.** Sum the master equation over \(w\). The \(L_W\) contribution vanishes because every Markov generator conserves probability, while the \(L_C\) term commutes with the sum. This gives (4.4). Carbon-channel currents use only carbon rates and \(p_C\). For a single detailed-balanced reservoir, the stationary marginal is the equilibrium marginal and every channel current vanishes. \(\square\)

### Corollary 4.3 — coupling trichotomy

**Status: PROVED as a logical necessity relative to Theorem 4.2, not as a claim that every listed mechanism is sufficient.** If changing humidity changes or induces the carbon current, at least one assumption of dynamical separability fails. The failure can be classified as:

1. **energetic coupling:** \(F(c,w)\neq F_C(c)+F_W(w)\), so hydration changes carbon affinity;
2. **kinetic coupling:** carbon transition barriers or prefactors depend on the water state or humidity;
3. **contact/topological coupling:** accessible states, edges, or reservoir contacts depend on water state, spatial face, or phase of the protocol;
4. **external control coupling:** valves, pressure changes, electrical work, or other controls are synchronized with humidity.

This list is not mutually exclusive. A detected moisture swing does not by itself identify which mechanism operates.

---

## 5. Fixed-barrier no-pumping theorem

### Theorem 5.1 — well modulation alone does not pump

**Status: REDUCED TO NAMED SOURCES; proof reproduced.** Consider a connected finite graph with detailed-balanced Arrhenius rates

\[
k_{i\to j}(t)=\alpha(t)g_{ij}e^{\beta E_i(t)},
\qquad g_{ij}=g_{ji}>0,
\tag{5.1}
\]

where \(\alpha(t)>0\) is an arbitrary common periodic clock factor, all relative effective barriers represented by \(g_{ij}\) are constant, and the well energies \(E_i(t)\) are periodic. In the periodic steady state every integrated edge current is zero.

**Proof.** Put \(r_i(t)=e^{\beta E_i(t)}p_i(t)\). Then

\[
j_{i\to j}(t)=\alpha(t)g_{ij}[r_i(t)-r_j(t)].
\]

After integration,

\[
\Phi_{i\to j}=g_{ij}(R_i-R_j),\qquad
R_i=\int_0^\tau \alpha(t)r_i(t)\,dt.
\]

Periodic mass balance gives the weighted graph-Laplacian equation

\[
\sum_jg_{ij}(R_i-R_j)=0.
\]

On a connected graph its kernel consists of constant vectors, so all \(R_i\) are equal and every \(\Phi_{i\to j}=0\). \(\square\)

**Interpretation for humidity cycling.** If humidity changes only state free energies and not effective transition-state barriers, a closed finite-state stochastic pump cannot generate a directed cycle current. A functioning pump must change both wells and barriers, change the contact topology, use multiple chemical reservoirs, or use another work source. Whether real hydration leaves effective barriers fixed is an empirical question; it should not be assumed.

### Theorem 5.2 — quantitative near-no-pumping bound

**Status: PROVED for the declared finite-state conductance model; PROVISIONALLY NOVEL as a humidity-DAC specialization.** Fix one orientation of the \(m\) undirected edges. Suppose

\[
j(t)=-G(t)B^\top x(t),
\qquad
G(t)=G_0+\Delta G(t),
\tag{5.2}
\]

where \(G_0=\operatorname{diag}(g_e^0)\) has strictly positive entries, \(G(t)\) is diagonal and positive, and \(x_i(t)=e^{\beta E_i(t)}p_i(t)\). Let \(\Phi=\int_0^\tau j(t)\,dt\) in a periodic steady state and define

\[
R=-\int_0^\tau \Delta G(t)B^\top x(t)\,dt.
\tag{5.3}
\]

Then

\[
\Phi=P_{\rm cyc}R,
\qquad
P_{\rm cyc}
=I-G_0B^\top(BG_0B^\top)^+B,
\tag{5.4}
\]

where \((\cdot)^+\) is the Moore--Penrose pseudoinverse. The map \(P_{\rm cyc}\) is the orthogonal projection onto \(\ker B\) in the inner product

\[
\langle u,v\rangle_{G_0^{-1}}=u^\top G_0^{-1}v.
\]

Consequently

\[
\boxed{
\|\Phi\|_{G_0^{-1}}
\le \|R\|_{G_0^{-1}}.
}
\tag{5.5}
\]

If, for all \(e,t\),

\[
|\Delta g_e(t)|\le\varepsilon g_e^0,
\qquad 0\le x_i(t)\le X_{\max},
\tag{5.6}
\]

then

\[
\boxed{
\|\Phi\|_{G_0^{-1}}
\le
\tau\varepsilon X_{\max}
\left(\sum_eg_e^0\right)^{1/2}.
}
\tag{5.7}
\]

**Proof.** Integrating (5.2) gives

\[
\Phi=-G_0B^\top X+R,
\qquad X=\int_0^\tau x(t)\,dt.
\]

Since \(B\Phi=0\),

\[
BG_0B^\top X=BR.
\]

Substitution of the pseudoinverse solution (the undetermined additive constant is annihilated by \(B^\top\)) yields (5.4). Direct multiplication shows that \(P_{\rm cyc}^2=P_{\rm cyc}\), its range is \(\ker B\), and it is self-adjoint in the \(G_0^{-1}\) inner product. Projection is therefore norm nonincreasing, proving (5.5). Under (5.6), each edge satisfies

\[
|R_e|
\le\int_0^\tau\varepsilon g_e^0
|x_{\mathrm{head}(e)}-x_{\mathrm{tail}(e)}|\,dt
\le\tau\varepsilon g_e^0X_{\max}.
\]

Therefore

\[
\|R\|_{G_0^{-1}}^2
=\sum_e\frac{R_e^2}{g_e^0}
\le\tau^2\varepsilon^2X_{\max}^2\sum_eg_e^0,
\]

which proves (5.7). \(\square\)

**Sharp scope.** This is a bound on integrated edge circulation in a closed periodically driven conductance model. It is not automatically a molar-flux bound for an open membrane; a reservoir-channel model and a coarse-graining error estimate are required for that use. The bound can also be loose when the forcing \(R\) lies mostly outside the cycle space. The Arrhenius energy gauge and reference matrix \(G_0\) are part of the declared representation; numerical values of the norm bound must not be compared across gauge changes unless all represented quantities are transformed consistently.

---

## 6. Cycle-space and minimum-topology results

### Theorem 6.1 — tree obstruction

**Status: PROVED.** A finite-state periodic Markov pump on a tree has \(\Phi=0\), even if its rates are arbitrary periodic functions and detailed balance fails instantaneously.

**Proof.** Remove an edge \(e\). The tree splits into vertex sets \(A\) and \(A^c\). The time integral of the current through \(e\) equals the change over one period of the total probability in \(A\). Periodicity makes this change zero. Apply this to every edge. \(\square\)

Hence a cycle is necessary for finite-state pumping. The minimal simple graph with a cycle has three states. A claim of “at least four states” needs additional chemical elementarity assumptions.

### Definition 6.2 — cycle-stoichiometry map

For an integrated cycle current \(\Phi\in\ker B\), define net carbon and water transports

\[
\mathcal T(\Phi)
=\bigl(C(\Phi),W(\Phi)\bigr)
=\left(\sum_e c_e\Phi_e,\ \sum_e w_e\Phi_e\right),
\tag{6.1}
\]

where \(c_e\) counts carbon moved from \(C_L\) toward \(C_H\), and \(w_e\) counts water moved from \(W_H\) toward \(W_L\). These edge labels are antisymmetric. The linear map

\[
\mathcal T:\ker B\longrightarrow\mathbb R^2
\tag{6.2}
\]

encodes transport topology independently of rate magnitudes.

- \(\operatorname{rank}\mathcal T=0\): no reservoir-to-reservoir transport is possible.
- \(\operatorname{rank}\mathcal T=1\) with mixed image \(\mathrm{span}(1,\nu)\): every possible steady or integrated current is tightly coupled, \(W=\nu C\).
- \(\operatorname{rank}\mathcal T=2\): carbon pumping and water leakage/slippage can vary independently; the operational ratio \(J_W/J_C\) is kinetic, not purely stoichiometric.

This rank statement is immediate linear algebra. Its value is as a design and falsification tool: gross equilibrium water uptake is not the \(\nu\) entering a chemical-potential bound unless it corresponds to net water transport in the productive cycle.

### Theorem 6.3 — four-state minimum under single-species binary jumps

**Status: PROVED under the displayed restrictions.** Suppose:

1. states have occupancies \((n_C,n_W)\in\{0,1\}^2\);
2. every elementary transition changes exactly one coordinate;
3. a productive simple cycle absorbs carbon from \(C_L\), releases it to \(C_H\), absorbs water from \(W_H\), and releases it to \(W_L\);
4. no parallel transition channels or self-loop reaction channels are admitted.

Then every productive simple cycle has at least four edges and four distinct states. The bound is attained by the square

\[
(0,0)\to(1,0)\to(1,1)\to(0,1)\to(0,0).
\tag{6.3}
\]

**Proof.** Returning the carbon occupancy to its initial value while moving one carbon between distinct reservoirs requires at least one carbon-increasing and one carbon-decreasing edge. The same argument requires at least one water-increasing and one water-decreasing edge. Since an edge changes only one coordinate, these are four distinct edges. A simple cycle has as many distinct vertices as edges. The square realizes all four events. \(\square\)

**Design interpretation.** A minimal chemically resolved humidity pump needs four functional states: dry/empty, dry/carbon-loaded, wet/carbon-loaded, and wet/empty. A useful material must not merely bind both species; its transition kinetics or contact geometry must bias traversal around this square rather than allow equal forward and reverse leakage.

### Theorem 6.4 — exact universal tight-coupling criterion

**Status: PROVED; PROVISIONALLY NOVEL as a humidity-DAC network-screening criterion.** Let \(c,w\in\mathbb R^E\) be the carbon- and water-transport edge cochains from Definition 6.2. Fix \(\nu\in\mathbb R\). Then the identity

\[
W(\Phi)=\nu C(\Phi)
\quad\text{for every }\Phi\in\ker B
\tag{6.4}
\]

holds if and only if there exists a vertex potential \(\psi\in\mathbb R^V\) such that

\[
\boxed{w-\nu c=B^\top\psi.}
\tag{6.5}
\]

**Proof.** Condition (6.4) is

\[
(w-\nu c)^\top\Phi=0
\quad\text{for every }\Phi\in\ker B.
\]

In a finite-dimensional Euclidean edge space,

\[
(\ker B)^\perp=\operatorname{im}B^\top.
\]

This is exactly (6.5). \(\square\)

**Interpretation.** Equation (6.5) says that the water-minus-\(\nu\)-carbon discrepancy is a state-function difference, so it integrates to zero around every cycle. Failure of (6.5) certifies at least one stoichiometric slip cycle. This is a topology-level statement: it does not say that every allowed slip cycle carries appreciable current at the rates of a particular material.

---

## 7. Sharp chemical-potential lift bound

### Theorem 7.1 — autonomous isothermal lift bound

**Status: PROVED; the underlying second-law principle and moisture-swing water-cost relation are prior art.** Consider an isothermal autonomous finite-state Markov device satisfying local detailed balance. Assume:

- carbon is taken from \(C_L\) at chemical potential \(\mu_{C,L}\) and delivered to \(C_H\) at \(\mu_{C,H}>\mu_{C,L}\);
- water is taken from \(W_H\) at \(\mu_{W,H}\) and delivered to \(W_L\) at \(\mu_{W,L}<\mu_{W,H}\);
- the stationary molar currents are \(J_C>0\) and \(J_W>0\), respectively;
- there is no electrical, mechanical, photochemical, thermal-gradient, or additional chemical free-energy input.

Then

\[
J_C(\mu_{C,H}-\mu_{C,L})
\le
J_W(\mu_{W,H}-\mu_{W,L}).
\tag{7.1}
\]

**Proof.** In steady state the internal-state free-energy contribution telescopes. The chemical work supplied to the device and dissipated as \(T\dot S_{\rm tot}\) is

\[
T\dot S_{\rm tot}
=J_W(\mu_{W,H}-\mu_{W,L})
-J_C(\mu_{C,H}-\mu_{C,L})\ge0.
\tag{7.2}
\]

Rearranging gives (7.1). At the Markov-edge level this is the nonnegative sum

\[
\dot S_{\rm tot}
=\frac{k_B}{2}\sum_{i,j}
j_{ij}\log\frac{k_{ij}p_i}{k_{ji}p_j}\ge0,
\]

because \((x-y)\log(x/y)\ge0\). \(\square\)

### Corollary 7.2 — tight-coupling concentration ceiling

If \(J_W=\nu J_C\), then

\[
\Delta\mu_C\le\nu\Delta\mu_W.
\tag{7.3}
\]

For ideal CO2 gas and ideal water vapor at the same temperature,

\[
RT\log\frac{p_{C,H}}{p_{C,L}}
\le
\nu RT\log\frac{a_{W,H}}{a_{W,L}},
\]

so

\[
\boxed{
\frac{p_{C,H}}{p_{C,L}}
\le
\left(\frac{a_{W,H}}{a_{W,L}}\right)^\nu
}
\tag{7.4}
\]

and \(a_W=\mathrm{RH}\) when relative humidity is an appropriate ideal-vapor activity. For nonideal phases, fugacities/activities replace partial pressures and RH.

### Proposition 7.3 — equality and sharpness

**Status: PROVED.** In a finite irreducible Markov network with finite positive rates, equality in (7.1) implies edgewise detailed balance and therefore \(J_C=J_W=0\). At positive throughput the inequality is strict.

Nevertheless, the bound is sharp as a supremum. In the four-state unicyclic model below, the forward cycle affinity is

\[
\mathcal A
=\beta(\nu\Delta\mu_W-\Delta\mu_C).
\tag{7.5}
\]

For \(\mathcal A>0\) the net cycle current is forward; as \(\mathcal A\downarrow0\), the efficiency \(\Delta\mu_C/(\nu\Delta\mu_W)\to1\) while the current tends to zero for fixed finite kinetic prefactors. Thus reversible lift is a zero-power limit.

### Periodically driven extension

**Status: CONDITIONAL on complete work accounting.** For a temporal humidity protocol, the appropriate one-cycle statement is

\[
N_C\Delta\mu_C
\le W_{W,\mathrm{chem}}+W_{\mathrm{control}}+W_{\mathrm{other}},
\tag{7.6}
\]

where

\[
W_{W,\mathrm{chem}}
=\int_0^\tau \mu_W(t)I_W(t)\,dt.
\]

Valve actuation, vacuum work, pressure work, temperature differences, electrical inputs, and the free energy required to restore humid and dry reservoirs must not be omitted. Equation (7.4) is not valid for a protocol with hidden work inputs unless those inputs vanish.

---

## 8. Explicit counterexample to the naive separable-energy conjecture

### Proposition 8.1 — additive free energy can pump

**Status: PROVED counterexample.** Use four states

\[
A=(0,0),\quad B=(1,0),\quad C=(1,1),\quad D=(0,1),
\]

with completely additive internal free energy \(F(n_C,n_W)=F_C(n_C)+F_W(n_W)\). Assign reservoir-specific edges:

- \(A\leftrightarrow B\): carbon exchange with \(C_L\);
- \(B\leftrightarrow C\): water exchange with \(W_H\);
- \(C\leftrightarrow D\): carbon exchange with \(C_H\);
- \(D\leftrightarrow A\): water exchange with \(W_L\).

The forward cycle \(A\to B\to C\to D\to A\) moves one carbon from \(C_L\) to \(C_H\) and one water from \(W_H\) to \(W_L\). Local detailed balance gives

\[
\log\frac{k_{AB}k_{BC}k_{CD}k_{DA}}
{k_{BA}k_{CB}k_{DC}k_{AD}}
=\beta(\Delta\mu_W-\Delta\mu_C).
\tag{8.1}
\]

In a unicyclic network the stationary current has the sign of the forward-rate product minus the reverse-rate product. Hence if \(\Delta\mu_W>\Delta\mu_C\), carbon is pumped uphill despite additive internal free energy.

The coupling is supplied by **state-dependent reservoir access**: carbon exchanges with the low reservoir only in the dry layer of the square and with the high reservoir only in the wet layer. This violates the Kronecker-sum hypothesis of Theorem 4.2.

---

## 9. Adversarial counterexamples and failure ledger

| Proposed claim | Status | Counterexample or missing hypothesis |
|---|---|---|
| “Separable CO2/H2O free energy forbids pumping.” | **FALSE** | Four-state reservoir-gated square, Proposition 8.1. |
| “A nonseparable free energy guarantees pumping.” | **FALSE** | A tree has no periodic integrated current; fixed-barrier well modulation also has none. |
| “Any cyclic humidity change pumps.” | **FALSE** | Fixed-barrier no-pumping theorem; a quasistatic one-parameter retraced protocol can have zero geometric current. |
| “At least four states are universally necessary.” | **FALSE** | A three-state simple ring can pump under general periodic rate modulation. Two states with parallel concerted transition channels form a multigraph cycle. Four is minimal only under Theorem 6.3. |
| “Gross water uptake gives the lift exponent \(\nu\).” | **FALSE** | Water can sorb and desorb at the same chemical potential or traverse leakage cycles. Only net productive water transport enters (7.3). |
| “The lift bound can be attained at finite rate.” | **FALSE for regular finite CTMCs** | Equality forces zero entropy production and edgewise detailed balance. Singular hidden-pump/coarse-grained limits require full microscopic accounting. |
| “A 500-fold equilibrium swing proves a 500-fold continuous pump.” | **FALSE** | Kinetic barriers, water leakage, diffusion, and back-permeation determine stationary current and attainable load. |
| “Water is free energy-free because humidity is ambient.” | **FALSE** | Water moving from high to low chemical potential supplies exergy; regenerating the humidity gradient has a cost. Natural gradients may supply it, but they are still consumed. |
| “RH may always replace water activity.” | **FALSE** | Nonideal sorbed water, capillary condensation, liquid phases, and temperature gradients require chemical potentials or fugacities. |
| “The two-reservoir bound survives added vacuum/electric work unchanged.” | **FALSE** | Other work terms enlarge the right-hand side of (7.6). |
| “Internal precursor depletion is permanent carbon removal.” | **FALSE** | The theorem concerns separation only. Storage, leakage, compression, and mineralization are outside the state network unless explicitly added. |

---

## 10. What could be transformative rather than merely publishable

The theorem program points to a different material-screening target from equilibrium capacity alone:

> **Search for a humidity-gated four-state molecular cycle with high productive cycle current, low water-only slippage, and a large but efficiently used water chemical-potential drop.**

The four target functions are:

1. dry/empty state exposes a high-affinity carbon uptake path from air;
2. carbon loading promotes a hydration transition;
3. hydration opens a low-barrier carbon release path on the product side while suppressing backflow;
4. the empty hydrated state dehydrates without carrying carbon backward.

This is a molecular-machine design problem, not merely a search for the largest difference between two equilibrium isotherms. The computational program should therefore estimate both state free energies **and transition-state barriers**, construct the cycle-stoichiometry map, and quantify productive versus slip cycles.

A genuinely major result would be a material family in which:

- the four metastable states and humidity-dependent barriers are calculable and experimentally identifiable;
- the productive cycle is tight or nearly tight;
- the observed stall pressure follows (7.4) using independently measured net water transport;
- predicted barrier modifications increase carbon flux without proportionally increasing water leakage;
- the full humidification/dehumidification exergy and downstream storage costs remain favorable.

This memo proves only the mathematical screening logic, not the existence of such a material.

---

## 11. Recommended computational theorem-to-material pipeline

1. **Network enumeration.** Enumerate chemically admissible graphs with 3--8 states, occupancy labels, and reservoir-labeled edges. Compute \(\ker B\), the cycle-stoichiometry map \(\mathcal T\), its rank, and all simple productive/slip cycles.

2. **Symbolic certification.** Automatically certify tree obstructions, tight coupling, minimum cycle length, cycle affinities, and the exact stall condition.

3. **Rate-model audit.** Use transition-state theory with humidity-dependent state and barrier free energies. Reject models that impose humidity-dependent wells while silently fixing barriers if they predict pumping contrary to Theorem 5.1.

4. **Robust optimization.** Maximize worst-case carbon current subject to local detailed balance, bounds on rates/barriers, water-throughput limits, and a required chemical-potential lift. Include water-only and carbon-backflow cycles.

5. **Material mapping.** Map quantum-chemical or molecular-dynamics free-energy landscapes onto states and transition rates. The smallest meaningful calculation is not a single binding energy but a four-state free-energy/barrier diagram.

6. **Falsifiable prediction.** For a selected material, predict a stall curve
   \[
   p_{C,H}^{\rm stall}(a_{W,L},a_{W,H})
   \]
   and the net water/carbon transport ratio. Failure of the measured stall curve or current reversal invalidates the network closure.

---

## 12. Proof dependency graph

```text
finite-state Markov master equation
├── periodic/stationary conservation B Phi = 0
│   ├── tree obstruction
│   ├── cycle-stoichiometry map
│   ├── exact no-slip/tight-coupling criterion
│   └── four-state minimum (plus elementarity assumptions)
├── Cartesian product + additive energy
│   └── equilibrium factorization
├── Kronecker-sum generator
│   └── autonomous carbon marginal -> corrected no-pumping theorem
├── detailed balance + fixed barriers
│   ├── weighted-Laplacian proof -> known no-pumping theorem
│   └── cycle projection -> quantitative near-no-pumping bound
└── local detailed balance + complete resource accounting
    ├── entropy-production inequality
    ├── chemical-potential lift bound
    ├── ideal-activity concentration ceiling
    └── equality iff zero current; unicyclic sharpness limit
```

No theorem above requires a specific sorbent chemistry. Mapping the abstract states and rates to a material is an additional, currently open layer.

---

## 13. Source and novelty audit (targeted, not exhaustive)

### Checked primary sources

1. **T. Wang, K. S. Lackner, and A. B. Wright**, “Moisture-swing sorption for carbon dioxide capture from ambient air: a thermodynamic analysis,” *Physical Chemistry Chemical Physics* **15** (2013), 504--514. DOI: [10.1039/C2CP43124F](https://doi.org/10.1039/C2CP43124F).  
   Establishes thermodynamic moisture-swing chemistry, hydration-water rearrangement, and water-as-driving-resource analysis. It prevents claiming the basic moisture free-energy mechanism as new.

2. **J. L. Wade, H. Lopez Marques, W. Wang, J. Flory, and B. Freeman**, “Moisture-driven CO2 pump for direct air capture,” *Journal of Membrane Science* **685** (2023), 121954. DOI: [10.1016/j.memsci.2023.121954](https://doi.org/10.1016/j.memsci.2023.121954).  
   Constructs a reactive-transport membrane pump driven by a water-vapor gradient and explicitly states that minimum evaporated water is set by the ratio of CO2 and water free-energy changes. It is the closest physical prior art.

3. **S. Rahav, J. Horowitz, and C. Jarzynski**, “Directed flow in nonadiabatic stochastic pumps,” *Physical Review Letters* **101** (2008), 140602. DOI: [10.1103/PhysRevLett.101.140602](https://doi.org/10.1103/PhysRevLett.101.140602).  
   Gives the fixed-well/fixed-barrier no-pumping result and nonadiabatic stochastic-pump framework.

4. **D. Mandal and C. Jarzynski**, “A proof by graphical construction of the no-pumping theorem of stochastic pumps,” *Journal of Statistical Mechanics: Theory and Experiment* (2011), P10006. Preprint: [arXiv:1109.2871](https://arxiv.org/abs/1109.2871).  
   Gives a graph-theoretic proof and explicitly links nonzero integrated flow to directed cycles.

5. **V. Y. Chernyak and N. A. Sinitsyn**, “Pumping restriction theorem for stochastic networks,” *Physical Review Letters* **101** (2008), 160601. DOI: [10.1103/PhysRevLett.101.160601](https://doi.org/10.1103/PhysRevLett.101.160601).  
   Develops topological restrictions on stochastic pumping; any novelty claim about cycle-space restrictions must be compared carefully against it.

6. **J. Schnakenberg**, “Network theory of microscopic and macroscopic behavior of master equation systems,” *Reviews of Modern Physics* **48** (1976), 571--585. DOI: [10.1103/RevModPhys.48.571](https://doi.org/10.1103/RevModPhys.48.571).  
   Standard source for cycle affinities and entropy production in Markov networks.

7. **C. Maes, K. Netočný, and S. R. Thomas**, “General no-go condition for stochastic pumping,” *Journal of Chemical Physics* **132** (2010), 234116. DOI: [10.1063/1.3446811](https://doi.org/10.1063/1.3446811).  
   Extends no-pumping/no-go statements beyond the narrow original finite-state presentation. It raises priority risk for any claim that a modified no-pumping proof is new.

8. **D. Mandal**, “Unification and new extensions of the no-pumping theorems of stochastic pumps,” *EPL* **108** (2014), 50001. DOI: [10.1209/0295-5075/108/50001](https://doi.org/10.1209/0295-5075/108/50001).  
   Treats open and multispecies stochastic pumps; it must be checked in full before claiming the carbon/water specialization or its graph criterion as original.

### Provisional novelty judgment

- **Not novel:** humidity-driven CO2 pumping; the water/CO2 free-energy tradeoff; stochastic no-pumping theorems; cycle decompositions; the second law for chemical machines.
- **Potentially new specialization/synthesis:** the exact corrected separability counterexample; the energetic/kinetic/contact-coupling classification; the cycle-stoichiometry-rank formulation; the exact gradient criterion for absence of water-slip cycles; the quantitative conductance-perturbation bound; and the restricted four-state minimum interpreted as a molecular design requirement for humidity-driven DAC.
- **Priority risk: high to moderate.** Molecular-machine and membrane-transport literatures are large. A paper must search Crossref, Web of Science/Scopus if available, SciFinder/Reaxys where accessible, MathSciNet, and citing literature of the eight sources above before using “provisionally novel.”

---

## 14. Required next lemmas before a paper claim

1. **OPEN:** extend the exact universal tight-coupling criterion to a sharp sign criterion for when water-driven cycles can or cannot reverse a carbon current in multicyclic networks with shared edges and slip cycles.
2. **OPEN:** derive finite-rate power/efficiency bounds under physically measurable upper bounds on transition rates or barrier heights. The reversible bound alone is a zero-power statement.
3. **OPEN:** prove robustness of the productive current and stall pressure to bounded uncertainty in state and barrier free energies.
4. **OPEN:** determine structural identifiability of a four-state model from joint CO2 flux, water flux, and transient sorption measurements.
5. **OPEN:** connect finite-state coarse graining to a spatial reactive-transport membrane without hiding entropy production or creating artificial Markovian rates.
6. **OPEN:** identify a chemically plausible state/barrier landscape whose productive cycle dominates all slip cycles. This is the material-discovery step.

---

## 15. Go/no-go recommendation

**GO, with a corrected objective.** Do not pursue “separable free energies imply no pumping”; it is false. Pursue:

> a graph-homological and stochastic-thermodynamic classification of humidity-driven carbon pumps, with a corrected generator-level no-pumping theorem, a restricted four-state minimum, exact resource bounds, and computational enumeration of productive and slip cycles.

This is ambitious but bounded. The mathematics is independently checkable in the current Ubuntu pipeline. The physical contribution is a shift from equilibrium-capacity screening toward full state-and-barrier-cycle design. A transformative outcome would still require subsequent material calculations and laboratory validation; the paper should state that limitation prominently.
