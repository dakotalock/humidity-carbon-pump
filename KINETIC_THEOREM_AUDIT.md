# Hostile audit of the equilibrium-data insufficiency theorem

## Executive verdict

| Question | Verdict |
|---|---|
| Does the three-state gated sequence have the claimed limit? | **YES, after replacing the present order-of-magnitude paragraph by the uniform estimates below.** |
| Is the orientation in `src/stochastic_pump.py` consistent with the prose? | **YES.** The positive edge order is `0->1`, `1->2`, `2->0`; the phases open `2->0`, then `0->1`, then `1->2`. |
| Does the fixed-conductance member have exactly zero periodic current? | **YES.** There is a short direct proof; calling this literally a “fixed-barrier” model is imprecise. |
| Does the code establish the theorem? | **NO.** It correctly illustrates and tests moderate parameter values, but the singular limit requires the analytic proof below. |
| Is “equilibrium data do not determine pumpability” novel? | **NO in substance.** Rahav--Horowitz--Jarzynski (2008) already used the same well-depth/equilibrium protocol with fixed barriers (zero current) and time-dependent barriers (nonzero current). |
| Is the particular asymptotically unit three-phase construction new? | **Possibly not written in this exact notation, but not a defensible principal novelty claim.** It is an elementary turnstile realization of the established stochastic-pump and low-temperature integer-pumping mechanisms. |
| Is the carbon-capture interpretation useful? | **YES, as a model-audit consequence:** equilibrium H2O--CO2 co-sorption data cannot identify kinetic gating. It is an application, not a new stochastic-pump theorem. |

**Overall status:** theorem correctness is **PROVED AFTER NONFATAL REPAIR**. The proposed novelty is **SOURCE-REDUCED / NOT NOVEL IN SUBSTANCE**. No code change is required.

## 1. Model conventions checked

`src/stochastic_pump.py` uses column probability vectors. For an oriented edge

\[
e=(i\to j)
\]

with symmetric conductance `g_e`, the code sets

\[
k_{j\leftarrow i}=\frac{g_e}{\pi_i},\qquad
k_{i\leftarrow j}=\frac{g_e}{\pi_j}.
\]

Consequently

\[
\pi_i k_{j\leftarrow i}=\pi_j k_{i\leftarrow j}=g_e,
\]

so the declared full-support law `pi` is reversible and stationary. The current row stored by the code is

\[
J_e(t)=\frac{g_e}{\pi_i}p_i(t)-\frac{g_e}{\pi_j}p_j(t),
\]

which is positive in the declared `tail -> head` direction. The edge tuple is

\[
(0\to1),\quad(1\to2),\quad(2\to0).
\]

The conductance tuples in `asymptotic_countermodels` therefore open, in order,

\[
2\to0,\qquad0\to1,\qquad1\to2.
\]

The sign of the reported limiting current `(+1,+1,+1)` is correct.

The block-exponential computation in `integrated_cycle_current` is also correct. For one phase it exponentiates

\[
\begin{pmatrix}Q&0\\C&0\end{pmatrix},
\]

so the upper block propagates the state and the lower block accumulates
\(\int C p(t)\,dt\). Retaining the accumulated lower block between phases gives the full-period integrated currents.

## 2. Corrected exact theorem

The theorem should be stated as follows.

**Theorem (same equilibrium protocol, zero versus asymptotically unit circulation).**
For `0<delta<1/3`, let a period consist of three unit-duration phases. In phase `j`, let

\[
\pi^{(j)}_j=1-2\delta,\qquad
\pi^{(j)}_i=\delta\quad(i\ne j).
\]

There are two irreducible, piecewise-constant, instantaneously reversible Markov protocols having exactly this same right-continuous equilibrium protocol:

1. a fixed-conductance protocol with all three conductances equal to one; and
2. a gated protocol in which the edge entering `j` has conductance one and the other two edges have conductance \(\varepsilon=\delta^3\).

In their unique periodic states, the fixed-conductance protocol has exactly zero integrated current on every edge. If \(I_e(\delta)\) denotes the gated protocol's full-period current in the consistent orientation

\[
0\to1\to2\to0,
\]

then

\[
I_e(\delta)\longrightarrow1
\quad\text{for every edge }e
\]

as \(\delta\downarrow0\).

Equivalently, for every \(\eta>0\), a single full-support equilibrium protocol can be accompanied either by reversible kinetics with zero current or by reversible kinetics with current greater than \(1-\eta\) on every oriented edge.

At the two phase-switching instants the generator and its stationary law jump. “Instantaneously reversible” therefore means at every time away from those finitely many instants, or everywhere after adopting one fixed right-continuous convention.

## 3. Exact zero-current proof for the fixed member

This part need not be left solely to a named no-pumping theorem.

Let the symmetric edge conductances \(g_e>0\) be independent of time and set

\[
r_i(t)=\frac{p_i(t)}{\pi_i(t)},\qquad
R_i=\int_0^3r_i(t)\,dt.
\]

For an oriented edge \(e=(i\to j)\),

\[
I_e=\int_0^3J_e(t)\,dt
=g_e(R_i-R_j).
\tag{3.1}
\]

Because the state is periodic, integrated probability conservation says that the current vector \(I\) is divergence free. Multiply that conservation equation by the vertex potential \(R_i\), sum over vertices, and use (3.1). This gives

\[
0=\sum_e I_e(R_i-R_j)
=\sum_e\frac{I_e^2}{g_e}.
\]

Every term is nonnegative, hence every \(I_e=0\).

This proof remains valid for the piecewise-constant equilibrium protocol because the finitely many jumps have measure zero and the probability vector itself remains continuous.

### Terminology repair

The dossier calls the fixed-conductance member a “fixed-barrier” model. That is not literally exact under the usual Arrhenius parametrization

\[
k_{j\leftarrow i}=\exp[-\beta(B_{ij}-E_i)].
\]

With \(\pi_i=e^{-\beta E_i}/Z\), the equilibrium conductance is \(e^{-\beta B_{ij}}/Z\). Holding the code's \(g_{ij}\) fixed corresponds to fixed branching fractions (or fixed relative barriers) together with a common time-dependent rate factor, not necessarily fixed absolute barrier energies. The no-pumping conclusion is still exact. The manuscript should say **fixed conductances / fixed branching matrix**, and then note that this lies within the classical no-pumping mechanism after an allowed common time reparameterization.

## 4. Uniform phase-map convergence

The current proof says that the finite phase maps converge uniformly, but it does not prove that assertion. Ordinary continuity of a matrix exponential at positive parameters is insufficient because the generators become singular as \(\delta\to0\). The following estimate repairs the gap.

Fix one phase. Write

\[
Q_\delta=Q_\delta^{\mathrm{o}}+E_\delta,
\]

where \(Q_\delta^{\mathrm{o}}\) contains only the open edge and \(E_\delta\) contains the two closed edges. For all sufficiently small \(\delta\), the induced column \(\ell^1\) norm satisfies

\[
\|E_\delta\|_1\le4\delta^2.
\tag{4.1}
\]

Indeed, every closed-edge rate is at most

\[
\frac{\delta^3}{\min_i\pi_i}=\delta^2,
\]

and the column norm of a Markov edge generator is twice its exit rate. The state not incident to the open edge has two closed exits, which produces the factor four.

Both \(e^{Q_\delta t}\) and \(e^{Q_\delta^{\mathrm{o}}t}\) are column-stochastic contractions in \(\ell^1\). Duhamel's formula therefore gives, at unit time,

\[
\left\|e^{Q_\delta}-e^{Q_\delta^{\mathrm{o}}}\right\|_1
\le\int_0^1
\|e^{Q_\delta(1-s)}\|_1\,
\|E_\delta\|_1\,
\|e^{Q_\delta^{\mathrm{o}}s}\|_1\,ds
\le4\delta^2.
\tag{4.2}
\]

On the open pair, the two rates are

\[
\frac1\delta,
\qquad
\frac1{1-2\delta},
\]

so the nonzero relaxation rate is

\[
\gamma_\delta=\frac1\delta+\frac1{1-2\delta}
\ge\frac1\delta.
\]

Conditional on the mass in this pair, its stationary weights are

\[
\frac{\delta}{1-\delta},
\qquad
\frac{1-2\delta}{1-\delta}.
\]

Let \(P_j\) be the limiting map that sends all mass on the open pair to target state `j` and leaves the third state fixed. The exact two-state solution gives

\[
\left\|e^{Q_\delta^{\mathrm{o}}}-P_j\right\|_1
\le
\frac{2\delta}{1-\delta}+2e^{-1/\delta}.
\tag{4.3}
\]

Combining (4.2)--(4.3), every full phase propagator \(A_{j,\delta}\) obeys

\[
\|A_{j,\delta}-P_j\|_1
\le r_\delta,
\qquad
r_\delta:=4\delta^2+rac{2\delta}{1-\delta}+2e^{-1/\delta}
\longrightarrow0.
\tag{4.4}
\]

This is uniform over the probability simplex.

The limiting maps are exactly

\[
P_0(x_0,x_1,x_2)=(x_0+x_2,x_1,0),
\]

\[
P_1(x_0,x_1,x_2)=(0,x_0+x_1,x_2),
\]

\[
P_2(x_0,x_1,x_2)=(x_0,0,x_1+x_2).
\]

Their ordered composition is

\[
P_2P_1P_0x=(0,0,1)
\]

for every probability vector \(x\).

## 5. Periodic-state convergence

For each positive \(\delta\), every phase generator is irreducible and every unit-time exponential is strictly positive. Their product

\[
K_\delta=A_{2,\delta}A_{1,\delta}A_{0,\delta}
\]

is therefore a positive stochastic matrix and has a unique positive stationary vector \(x_\delta\).

Using (4.4) and stochastic contraction,

\[
\|K_\delta-P_2P_1P_0\|_1\le3r_\delta.
\]

Since \(P_2P_1P_0\) maps every probability vector to \(e_2=(0,0,1)\),

\[
\|x_\delta-e_2\|_1
=\|K_\delta x_\delta-(P_2P_1P_0)x_\delta\|_1
\le3r_\delta\longrightarrow0.
\tag{5.1}
\]

Applying the individual phase estimates also shows convergence of the boundary states:

\[
x_\delta\to e_2,
\qquad
A_{0,\delta}x_\delta\to e_0,
\qquad
A_{1,\delta}A_{0,\delta}x_\delta\to e_1.
\tag{5.2}
\]

This proves the launch-state assertion without appealing to a continuity theorem at a singular boundary point.

## 6. Integrated-current convergence

When an edge is closed, its conductance is \(\delta^3\). For the declared range \(0<\delta<1/3\), every state probability is at most one and every equilibrium weight is at least \(\delta\), so

\[
|J_e(t)|
\le\delta^3
\left(\frac{p_i(t)}{\pi_i}+
      \frac{p_j(t)}{\pi_j}\right)
\le2\delta^2.
\tag{6.1}
\]

Thus every closed-edge contribution over a unit phase is \(O(\delta^2)\), uniformly in the trajectory.

During phase 0, conservation at state 0 gives

\[
p_0(1)-p_0(0)
=I_{2\to0}^{(0)}-I_{0\to1}^{(0)}.
\]

The second term is a closed-edge contribution and tends to zero by (6.1). Equation (5.2) makes the left side tend to one. Hence the open-edge contribution satisfies

\[
I_{2\to0}^{(0)}\to1.
\]

The same argument gives

\[
I_{0\to1}^{(1)}\to1,
\qquad
I_{1\to2}^{(2)}\to1.
\]

Each of these edges is closed during the other two phases, whose combined contribution vanishes by (6.1). Therefore the complete-period currents converge with the claimed positive orientation:

\[
(I_{0\to1},I_{1\to2},I_{2\to0})\to(1,1,1).
\]

As an independent check, periodic conservation on a single three-edge ring forces the three complete-period oriented currents to be exactly equal for every positive \(\delta\), not merely in the limit.

## 7. Repairs required in `EQUILIBRIUM_DATA_INSUFFICIENCY.md`

### Major but nonfatal proof repair

Replace the sentences beginning “On an open edge, the relaxation rate...” through the continuity argument with the explicit estimates in Sections 4--6 above. The current text asserts uniform convergence but only gives scaling heuristics. The theorem is true, but the existing paragraph is not a referee-proof proof of the singular limit.

### Terminology repair

Replace:

> The classical fixed-barrier no-pumping theorem makes every integrated periodic edge current zero.

with:

> Fixed symmetric conductances make the branching matrix time independent. The classical no-pumping theorem therefore gives zero integrated periodic current; an elementary proof is included below.

The current code model is not literally a fixed-absolute-barrier Arrhenius model unless a common time reparameterization is made.

### Quantifier repair

Replace:

> complete knowledge of the instantaneous equilibrium distribution throughout a humidity protocol does not bound the pumped current away from either zero or an order-one circulation

with:

> no inference rule based only on the equilibrium protocol can, over this model class, distinguish zero circulation from order-one circulation: for every `eta>0` there exists one full-support equilibrium protocol compatible with both a zero-current model and a model whose current exceeds `1-eta` on every oriented edge.

The existing construction does **not** prove unbounded current for one fixed equilibrium protocol, and “unbounded pumpability” must not be used.

### Observable wording repair

The statement that “at least one kinetic observable ... is required” is correct as a necessity claim. The listed measurements are only **candidates**. The construction does not prove that any single listed observable is sufficient to identify a real material's pumped current.

### Physical-scope repair

Explicitly distinguish:

1. the externally prescribed instantaneous equilibrium law \(\pi(t)\);
2. the actual periodic occupation law \(p(t)\); and
3. an experimentally measured equilibrium isotherm.

The theorem holds for item 1. It does not say that the driven material remains at instantaneous equilibrium, and it does not establish that a three-state Markov representation is adequate for a specific sorbent.

## 8. Code audit

### Correct components

- `generator_and_current_matrix` implements the declared reversible rates and current orientation correctly.
- `integrated_cycle_current` uses the correct augmented matrix exponential.
- `asymptotic_countermodels` implements \(\varepsilon=\delta^3\) and the intended sequential edge opening.
- The reported numerical sequence is consistent with the theorem; for example, the mean gated current increases from about `0.393` at `delta=0.2` to about `0.970` at `delta=0.01`.
- The equality of the three full-period currents is correctly tested.

### Limitations

- `periodic_state` extracts an eigenvector numerically. It is adequate at the tested values but is not a proof and becomes ill-conditioned in the singular regime.
- The monotonicity test over five selected values does not prove monotonicity for all \(\delta\), nor is global monotonicity needed by the theorem.
- Floating-point cancellation in the fixed model worsens for very small \(\delta\). The exact zero follows from the proof, not from the tolerance test.
- No code change is needed for the stated theorem. If the project later reports extremely small \(\delta\), a linear solve with an explicit normalization row or higher precision would be safer than raw eigenvector selection.

## 9. Primary-source novelty audit

### 9.1 Exact prior overlap: same equilibrium path, different pump current

S. Rahav, J. Horowitz, and C. Jarzynski, “Directed Flow in Nonadiabatic Stochastic Pumps,” *Physical Review Letters* **101**, 140602 (2008), doi:10.1103/PhysRevLett.101.140602, already establish the essential nonidentifiability mechanism.

Their equilibrium distribution depends on the well depths \(E_j(t)\), while the branching fractions depend on the barrier energies \(B_{ij}(t)\) (their Eq. (3), p. 140602-1). They then use the **same** cyclic well-depth protocol (their Eq. (13)) in two cases:

1. fixed barriers, for which the integrated current returns to zero; and
2. synchronously varied barriers, for which the integrated current approaches approximately `0.1`.

This comparison is stated and plotted on pp. 140602-3--140602-4, Fig. 2. Because changing barriers does not change the instantaneous equilibrium law, their two models have the same time-indexed equilibrium distribution and different integrated currents. That is the central logical content of the repository's “equilibrium data do not determine pumpability” claim.

The no-pumping half is further formalized by:

- D. Mandal and C. Jarzynski, “A proof by graphical construction of the no-pumping theorem of stochastic pumps,” *Journal of Statistical Mechanics: Theory and Experiment* (2011) P10006, arXiv:1109.2871; and
- V. Y. Chernyak and N. A. Sinitsyn, “Pumping-Restriction Theorem for Stochastic Networks,” *Physical Review Letters* **101**, 160601 (2008), doi:10.1103/PhysRevLett.101.160601.

### 9.2 Exact prior overlap: near-integer circulation

V. Y. Chernyak and N. A. Sinitsyn, “Robust quantization of a molecular motor motion in a stochastic environment,” *Journal of Chemical Physics* **131**, 181101 (2009), doi:10.1063/1.3263821, prove an integer pumping-quantization theorem and explicitly exhibit one rotation per driving cycle in an appropriate low-temperature, adiabatic limit.

The repository's limit is not identical: it uses a three-state, piecewise-constant, fixed-duration turnstile with diverging open-edge relaxation and vanishing leakage. Nevertheless, its limiting current `1` is the same established stochastic-turnstile phenomenon. The particular elementary construction may be useful pedagogically, but it should not be promoted as a new general pumping theorem.

### 9.3 What remains potentially original

The following narrower synthesis is **PROVISIONALLY NOVEL AS AN APPLICATION**, not as mathematics:

> In a humidity-driven carbon-capture model, complete equilibrium H2O--CO2 co-sorption data identify state preferences but not humidity-dependent branching/conductance gating; therefore those data alone cannot certify finite-time carbon circulation.

This is a direct specialization of established stochastic-pump theory. Its value would have to come from a chemically faithful state mapping and from identifying a practically measurable minimal kinetic augmentation. The present theorem alone does not supply either.

### 9.4 Search boundary

The focused search used combinations of `same instantaneous equilibrium distribution`, `time-dependent barriers`, `stochastic pump`, `three-state ring`, `no-pumping theorem`, `integer current per cycle`, `pumping quantization`, and `inverse kinetics`. Primary works checked included Rahav--Horowitz--Jarzynski (2008), Chernyak--Sinitsyn (2008, 2009), Mandal--Jarzynski (2011), and Raz--Subasi--Jarzynski (2016). No checked source was found that states an **unbounded-current** theorem for one fixed equilibrium path. That absence cannot rescue such a claim here: the repository construction itself proves only `0` versus a current approaching `1`, not unbounded current.

## 10. Final claim ledger

| Claim | Final status | Reason |
|---|---|---|
| Code rates satisfy instantaneous detailed balance | **PROVED** | Direct calculation \(\pi_i k_{j\leftarrow i}=g_{ij}\) |
| Fixed-conductance member has exactly zero periodic current | **PROVED / SOURCE-REDUCED** | Direct gradient-current proof; classical no-pumping theorem |
| Gated phase propagators converge uniformly to the stated maps | **PROVED AFTER REPAIR** | Duhamel plus exact two-state relaxation estimate |
| Periodic launch state converges to state 2 | **PROVED AFTER REPAIR** | Uniform monodromy convergence to a constant stochastic map |
| Three consistently oriented currents converge to `+1` | **PROVED AFTER REPAIR** | Boundary-state convergence, closed-edge bound, and mass balance |
| Equilibrium protocol alone does not determine current | **REDUCED TO NAMED SOURCE** | Already explicit in Rahav--Horowitz--Jarzynski (2008) |
| Current can be unbounded for the same equilibrium path | **NOT PROVED** | The construction gives zero versus a value approaching one |
| Near-unit circulation is a new stochastic-pump phenomenon | **FALSE AS A BROAD NOVELTY CLAIM** | Integer stochastic pumping is established prior art |
| Carbon-specific measurement warning | **PROVISIONALLY NOVEL APPLICATION** | Useful specialization, but chemically unvalidated |

## 11. Exact filesystem changes made by this audit

1. Added `KINETIC_THEOREM_AUDIT.md`.
2. Made **no changes** to `src/stochastic_pump.py`, tests, or existing theorem files.
3. Recommended the prose and proof replacements listed in Section 7 for the parent manuscript pass.
