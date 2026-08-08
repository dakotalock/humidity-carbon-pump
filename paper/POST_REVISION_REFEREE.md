# Post-revision hostile referee report

**Manuscript audited:** `paper/main.tex` together with
`paper/equilibrium_architecture.tex`  
**Title audited:** *Equilibrium Reachability Diagnostics for Fixed-Support
Humidity-Responsive Carbon Sorption*  
**Audit date:** 2026-08-08  
**Referee roles:** applied mathematics/probability, stochastic kinetics,
physical chemistry, carbon-capture scope, bibliography, and reproducible build

## Verdict

**MINOR REVISION; mathematically acceptable for external specialist review.**

I found no remaining fatal error in the exact reachable-region theorem, the
Pareto frontier, the factorized-domain consequence, the four-state interaction
product law, the finite-state kinetic construction, the conditional Fiban A1
arithmetic, or the clean LaTeX build. The earlier source-order failure, the
interaction-sign omission, the per-domain normalization gap, the projective
versus molecular water-coordinate ambiguity, the zero-actual-span defect case,
the coterminous bibliography errors, and the overstatement of the generic ring
current as a carbon pump have all been repaired.

The remaining risks are chiefly priority and editorial clarity, not proof
correctness. The only potentially submission-blocking dependency is the exact
priority status of the hydration--variation reachable region. If an existing
joint-range theorem already states the same if-and-only-if region with the same
binary attainability, the paper must be reframed as a carbon-sorption
specialization rather than a new mathematical synthesis. The manuscript's
present language is cautious enough for external review, but the priority
search should be completed before submission.

## 1. Proof audit

### 1.1 Exponential-tilt identity and classical bounds

**Status: correct.** For

\[
p_i=q_i e^{\lambda W_i}/Z,
\]

the cancellation of the normalization term gives

\[
J(p,q)=\lambda(\mathbb E_pW-\mathbb E_qW).
\]

The Jeffreys--total-variation bound and the likelihood-ratio-span ceiling are
classical and are no longer presented as new. The stated equality constants
are consistent with the manuscript's convention
`TV=(1/2)||p-q||_1`. The proof sketch of the likelihood-ratio ceiling omits the
one-variable differentiation of

\[
\frac{(M-1)(1-m)}{M-m},\qquad M/m=e^H,
\]

but the named-source reduction plus the correct equality pair is sufficient.
Displaying that one line would improve self-containment, but it is not a
correctness blocker.

### 1.2 Exact hydration--variation reachable region

**Status: proved as stated.** Necessity follows from

\[
a\delta=J(p,q)\ge 4v\operatorname{artanh}v,
\qquad \delta\le v.
\]

For sufficiency, the constructed gap

\[
d=a\delta/v
\]

satisfies `4 artanh(v) <= d <= a`. The two-state high-water probability
increment

\[
F_d(t)=\frac{e^dt}{1-t+e^dt}-t
\]

has maximum `tanh(d/4)` at
`t=(1+e^(d/2))^{-1}`, so every point in the declared region is attained.
The quantifier `osc(W) <= R`, rather than equality, is essential and is retained.
Exact sufficiency is correctly limited to real-valued water statistics; the
integer molecule-count restriction is separated.

### 1.3 Carbon--hydration Pareto frontier

**Status: proved as an attained maximum.** The `delta=0` endpoint is now handled
separately, and for `delta>0` the swapped binary pair realizes

\[
f_*=h^{-1}(a\delta),\qquad h(x)=4x\operatorname{artanh}x.
\]

The text correctly says that the inverse condition permits a swing **of at
least** the target. It does not claim exact realization of every smaller target
with a fixed payload range.

### 1.4 Factorized-domain ceiling

**Status: correct elementary consequence.** Product support, additive water and
carbon coordinates, and a product reference law make the tilted law factorize.
The range identity and triangle inequality then give the displayed bound. The
paper correctly treats this as a conditional small-domain model-exclusion
test, not a proof of molecular cooperativity.

### 1.5 Four-defect identity

**Status: correct after repair.** For positive actual span, the four terms are
the allowed-span slack, endpoint-imbalance slack, likelihood-ratio chord slack,
and payload-alignment slack. Direct numerical and algebraic checks confirm the
printed formula. The `a_*=0` case is now separated, avoiding the previous zero
denominators.

One sentence in the discussion remains qualitative: “near the span ceiling”
the architecture “must approach” a balanced all-or-none switch. The
nonnegative defect sum justifies defect-wise convergence at fixed positive
span budget, but no norm-rate stability theorem is stated. I recommend adding
“in the defect quantities of Appendix A” to prevent a reader from inferring a
stronger topology.

## 2. Four-state physical-chemistry audit

### 2.1 Partition function and product law

**Status: correct.** The weights

\[
1,\quad x,\quad y,\quad \kappa xy
\]

give

\[
\theta_C(x,y)=\frac{x(1+\kappa y)}{1+x+y+\kappa xy}.
\]

Writing

\[
u_0=\frac{x}{1+x},\quad
u_1=\frac{\kappa x}{1+\kappa x},\quad
s=y\frac{1+\kappa x}{1+x}
\]

produces the exact channel factorization used in the proof. Because positive
`y` ranges `s` over all positive values for every fixed `x`, the two
optimizations genuinely separate. Independent recomputation gives

\[
\max_{x,y>0}|\theta_C(x,\rho y)-\theta_C(x,y)|
=\tanh\!\frac{\log\rho}{4}
 \tanh\!\frac{|\log\kappa|}{4},
\]

with the stated unique optimizer for `kappa != 1`.

### 2.2 Interaction sign

**Status: repaired and correct.** The manuscript now states

\[
\operatorname{sign}[\theta_C(x,\rho y)-\theta_C(x,y)]
=\operatorname{sign}(\kappa-1)
=-\operatorname{sign}(\Delta G_{\rm int}).
\]

Thus positive interaction nonadditivity is required for wet release under the
chosen convention, while negative nonadditivity gives wet-enhanced uptake. The
paper no longer presents an absolute interaction threshold as a directional
capture criterion.

### 2.3 Remaining wording issue in the inverse corollary

The corollary says that a target magnitude is “permitted” when the interaction
inequality holds. At strict inequality, the displayed optimizer produces a
maximum larger than the target. This is harmless if “target” means “at least
the target,” and continuity can also realize intermediate magnitudes, but the
wording should explicitly say one of those two things. This is a minor
clarification, not a mathematical flaw.

### 2.4 Physical scope

The interaction is now correctly identified as effective standard-state
macrostate nonadditivity, not an activation barrier, electronic interaction,
cycle work, or coarse-graining-independent pair energy. The `rho -> rho^m`
extension is restricted to an exact fixed integer water difference with
unchanged standard-state terms and no added hydration states. The cell is not
presented as a speciation model of Fiban A1.

## 3. Kinetic theorem audit

### 3.1 Fixed-conductance no-pumping lemma

**Status: correct.** With column-vector probabilities and

\[
k_{i\to j}=g_{ij}/\pi_i,
\]

the oriented current is

\[
j_{i\to j}=g_{ij}(p_i/\pi_i-p_j/\pi_j).
\]

For time-independent conductances, integrated conservation and summation
against `X_i=int p_i/pi_i` give

\[
0=\sum_e \Phi_e(X_i-X_j)=\sum_e\Phi_e^2/g_e,
\]

so all integrated currents vanish. The manuscript now correctly uses
“fixed conductance/fixed branching” rather than claiming literally fixed
absolute Arrhenius barriers.

### 3.2 Near-unit gated sequence

**Status: correct.** The perturbation norm `||E_delta||_1 <= 4 delta^2`, the
Duhamel estimate, the open-pair relaxation bound, and the limiting phase maps
are mutually consistent. Their composition is the constant map to state 2,
which forces the finite-`delta` periodic launch state to converge to state 2.
Closed-edge currents vanish, and phasewise mass balance yields one unit on each
successively opened oriented edge. The right-continuous switch convention is
declared.

The final associated test suite passes all 25 cases. The numerical curve is illustrative
and is not used as proof.

### 3.3 Generic-current boundary

**Status: repaired and appropriately narrow.** The paper explicitly says that
the ring has no carbon stoichiometry or reservoir exchange and that probability
circulation is not capture, transfer, release, or productive carbon flux. It
also identifies Rahav--Horowitz--Jarzynski and Chernyak--Sinitsyn as prior art
for the essential nonidentifiability and near-integer pumping mechanisms. The
theorem is now a source-grounded boundary on what equilibrium measurements can
certify, not a claimed carbon-pump construction.

## 4. Fiban A1 empirical audit

### 4.1 Arithmetic

**Status: independently verified.** From the three printed SI values and their
reported `errqCO2` entries,

\[
0.80451\le q_L(148\,\mathrm{ppm})\le0.81340,
\qquad
0.16308\le q_H(148\,\mathrm{ppm})\le0.16320,
\]

conditional on monotonicity of the low-humidity isotherm between 123 and
233 ppm. Dividing the worst-case swing by 0.84 mmol g\(^{-1}\) gives

\[
0.763464\ldots\le f\le0.774190\ldots.
\]

The nominal 15--80% RH calculation gives

\[
\lambda=\log(80/15)=1.673976\ldots,
\qquad R_W\ge2.400196\ldots.
\]

The separately digitized RH intervals give

\[
1.681923\ldots\le\lambda\le1.823258\ldots,
\]

and the weakest bound is `R_W >= 2.203677...`. All printed rounded values are
correct.

### 4.2 Domain normalization

**Status: repaired and chemically explicit.** The manuscript now assumes
equivalent two-charge domains of density 0.84 mmol g\(^{-1}\), one incremental
gas-derived carbon-equivalent range per domain relative to the
carbonate-preloaded reference, and a common per-domain occupancy whose bulk
mean reproduces the measured loading. Only after that explicit mapping does it
interpret `R_C=1` and conditionally infer that an integer water-coordinate span
must be at least three.

The paper repeatedly states that this is exclusion of the conjunction of
assumptions, not identification of a three-water complex, a correlation-domain
size, or the failing assumption. It also shows that doubling the declared
carbon range removes the integer-span exclusion.

### 4.3 Equilibrium and humidity qualifications

**Status: adequate.** Water fugacity is the exact thermodynamic control, while
the RH log-ratio is presented only as a fixed-temperature, effectively ideal
vapor approximation. The manuscript highlights the source's protocol/order
dependence as evidence against a single pure-tilt equilibrium branch. The
digitized points are labeled a separate protocol and their intervals are
explicitly reading uncertainty, not experimental error bars.

One sentence still says that the reported loading uncertainties are
“propagated.” No statistical propagation model is used; the calculation forms
a conservative endpoint interval. Replace this by “forming a conservative
interval from the reported loading-error bounds.” This is an editorial repair.

### 4.4 Empirical conclusion

The example is properly described as conditional model rejection, not
validation. It does not rank sorbents, identify molecular cooperativity, give a
water footprint, or support practical performance. Its placement as a short
standalone section is acceptable, though an especially chemistry-focused
journal might prefer it in an appendix.

## 5. Bibliography audit

The three concrete metadata errors identified in the first chemistry review
are fixed:

- Wang--Lackner--Wright (2011) now has the correct primary title;
- Wade et al. (2023) now lists Winston Wang; and
- Rahlfs--Zimmermann (2019) now has the correct author names.

The manuscript's important source relationships are also accurately stated:

- sharp divergence/variation inequalities are source-reduced;
- the four-state linkage architecture and logistic/projective factors are
  classical;
- moisture-swing capture and a continuous humidity-gradient carbon pump are
  prior art; and
- no-pumping and near-integer stochastic pumping are prior art.

Two minor bibliography improvements remain:

1. `Mandal2011` should include the DOI
   `10.1088/1742-5468/2011/10/P10006`, volume/year designation, and issue 10.
2. `Rahlfs2019` is no longer cited in the manuscript and may be removed from
   the source bibliography. It does not appear in the generated bibliography,
   so it causes no PDF defect.

I found no undefined citation and no known false attribution in the current
compiled manuscript.

## 6. Scope and novelty audit

The scope language is unusually disciplined. The paper does **not** claim:

- discovery of a carbon-capture material;
- an absolute gravimetric capacity bound;
- process-water or regeneration-work minima;
- finite-time carbon pumping from equilibrium data;
- a carbon-current interpretation of the abstract Markov ring;
- validation of the Fiban pure-tilt mechanism; or
- novelty of the classical inequalities, linkage cell, or stochastic-pump
  machinery.

The exact reachable-region/carbon diagnostic synthesis and the simultaneous
four-state carbon--humidity optimization remain only **provisionally novel**.
The product-law result is correct but elementary once the binary channel
factorization is written. Its publication value is the exact model-diagnostic
interpretation and inverse exclusion condition, not new general allostery or
projective-contraction mathematics.

The reachable-region theorem is the principal priority risk. The manuscript
already cites the closest joint-range and binary-reduction literature and calls
its contributions “model-specific syntheses.” Before submission, the focused
priority search should answer whether a prior source states the same complete
region

\[
4v\operatorname{artanh}v/a\le\delta\le v,
\qquad v\le\tanh(a/4),
\]

with the same if-and-only-if binary realization. A negative search supports
only provisional priority; external expert review remains necessary.

## 7. Reproducibility and build audit

### 7.1 Tests

Command:

```bash
python3 -m unittest discover -s tests -v
```

Result after adding the manuscript--CSV consistency test: **25 tests passed**.

### 7.2 Repository build

Command from `paper/`:

```bash
/home/dakot/.local/bin/tectonic --keep-intermediates --keep-logs main.tex
```

Result after the final declarations and audit repairs: successful PDF,
**16 pages**, no undefined references, undefined
citations, multiply defined labels, overfull boxes, underfull boxes, or logged
warnings.

### 7.3 Clean minimal-source build

I copied only

- `main.tex`;
- `equilibrium_architecture.tex`;
- `references.bib`; and
- the three CSV files in `data/`

to a fresh temporary directory and rebuilt with the same Tectonic command. The
clean build succeeded with the same 16-page output and zero diagnostic matches.
The earlier text-after-`end{document}` defect is fully repaired: there is one
terminal `end{document}`, and the architecture and product-law sections are in
the compiled source.

Every smooth equilibrium figure is reconstructible from its displayed formula;
the complete kinetic numerical series is printed in the appendix. The source
package, rather than the PDF alone, remains needed to compile the PGFPlots
figures, but no hidden dataset is logically needed to evaluate the claims.

## 8. Exact remaining blockers and repairs

### Submission blocker

1. **Focused priority disposition for Theorem 3.3 / the exact reachable
   region.** If an exact prior theorem is located, rewrite the contribution as
   a carbon-sorption specialization/application and reassess whether the
   remaining paper is sufficiently substantial for the selected journal.

### Minor pre-submission repairs

2. In the product-law corollary, replace “permits” by “permits a magnitude at
   least `f`,” or add the one-sentence continuity argument for exact target
   attainment.
3. In the Fiban paragraph, replace “propagating uncertainties” by “forming a
   conservative interval from reported loading-error bounds.”
4. Qualify the near-ceiling architectural statement with “in the defect
   quantities of Appendix A.”
5. Replace the abstract's broad uncited “usually evaluated” by “often
   characterized” or provide a representative source.
6. Complete the `Mandal2011` BibTeX metadata.
7. In the final submission files, include a precise data/reuse statement for
   the Guzzo article/SI and preserve the declaration that digitization
   intervals are not experimental confidence intervals.

None of items 2--7 changes a theorem.

## Final recommendation

**The revised manuscript is acceptable for external specialist review after
the focused priority search and minor wording repairs above.** I would not
recommend rejection for mathematical or physical-chemistry incorrectness. I
would recommend rejection only if the exact reachable-region theorem is found
to be already published in equivalent form and the paper is not correspondingly
reframed, or if the selected journal requires a validated material prediction
rather than a rigorous model-diagnostic contribution.

## Author resolution note after this report

All seven minor repairs in Section 8 were applied. A subsequent numerical
audit detected three stale rounded entries in the printed kinetic table; they
were synchronized with the frozen CSV and a dedicated manuscript--CSV
consistency test was added. The final suite now reports 25 passing tests. The
final clean build and extracted arXiv-archive build both succeed at 16 pages
with no matched warning, undefined-reference, undefined-citation, or box
diagnostics. The focused priority audit remains negative but nonconclusive, so
the manuscript retains only provisional novelty language.
