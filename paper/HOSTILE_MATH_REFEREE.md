# Hostile applied-mathematics and probability referee report

**Manuscript audited:** `paper/main.tex`  
**Snapshot audited:** 2026-08-08, approximately 15:52 America/Denver  
**Provisional title:** *Exact Equilibrium Reachability and Kinetic Nonidentifiability in Humidity-Driven Carbon Sorption*  
**Verdict on the present source:** **REJECT**  
**Verdict on the underlying mathematical package:** **MAJOR REVISION; potentially refereeable after the repairs below**

## 1. Executive assessment

The principal equilibrium calculations are substantially sound. I independently
checked the exponential-tilt identity, the exact `(v,delta)` reachable region,
the attained Pareto maximum, the hidden-log-weight lower bound, the four-defect
algebra away from its degenerate case, and the four-state product law. I also
found no fatal error in the three-state kinetic counterconstruction or its
Duhamel estimate.

The current LaTeX source is nevertheless unpublishable. It places
`\end{document}` before the sections on architecture/hidden physics and the
four-state product law. TeX therefore discards those sections. The compiled PDF
advertises a product-law theorem that it does not contain, and it has undefined
references to `thm:product-law` and `sec:hidden`. This is a rejection-level
source-integrity failure, even though it should be easy to repair.

After that structural error is fixed, several quantifier, endpoint, and
attribution repairs remain. None presently destroys the main theorem package,
but the four-defect statement is undefined when the actual water span is zero,
the hidden-certificate sharpness paragraph needs an exact-span correction, and
the Pareto ``permits'' language must say whether the target means an exact swing
or a swing of at least the target size.

## 2. Claim-by-claim verdict

| Claim | Referee status | Required action |
|---|---|---|
| `J(p,q)=lambda Delta W` | **PROVED** | Retain. |
| Sharp Jeffreys--TV lower bound | **REDUCED TO NAMED SOURCES / correctly specialized** | Retain Sason/Gilardoni attribution; show the binary derivative or cite the exact proposition at the proof step. |
| Sharp Hilbert/likelihood-span TV ceiling | **REDUCED TO NAMED SOURCES / correctly specialized** | Retain Binette and Cohen--Fausti attribution; display the one-variable endpoint optimization for self-containment. |
| Exact hydration--variation reachable region | **PROVED** | Retain after clarifying that `R` is an allowed span and exact sufficiency uses real-valued `W`. |
| Carbon--hydration Pareto frontier | **PROVED AS AN ATTAINED MAXIMUM**, not merely a supremum | Repair the `delta=0` proof sentence and the ambiguous ``permits'' wording. |
| Factorized-domain ceiling | **PROVED elementary specialization** | Retain only with application-level novelty language. |
| Hidden log-weight certificate | **PROVED**, with edge-case/wording repairs | Fix typo, state `0<=f<1`, and use the full declared span in the zero-residual sharpness construction. |
| Four-defect identity | **PROVED FOR positive actual likelihood span** | Add a separate `a_*=0` case or define all quotient terms by continuous extension. |
| Four-state humidity--interaction product law | **PROVED AS A JOINT MAXIMUM for finite positive parameters** | Retain; distinguish the finite-parameter maximum from the infinite-interaction supremum. |
| Three-state kinetic nonidentifiability | **PROVED within the declared piecewise-constant CTMC class** | Retain after making the generator convention and phase propagators explicit. |
| Novelty of sharp TV inequalities or four-state architecture | **FALSE** | Current source-reduced wording is appropriately conservative. |
| Novelty of reachable-region/carbon synthesis and product-law specialization | **PROVISIONAL ONLY** | Keep negative-search and external-review qualification; do not call either a new general probability/allostery theorem. |

## 3. Fatal source and build defect

### 3.1 Substantive mathematics after `\end{document}`

In the audited snapshot, `\end{document}` appears around line 695. The section
`Architecture and omitted-physics certificates` begins after it, followed by
the complete four-state section and its figure. Those lines are ignored by TeX.
The resulting build reports at least these undefined references:

- `thm:product-law` in the Introduction;
- `sec:hidden` in the model section.

The abstract and conclusion nevertheless claim the four-state result. Thus the
compiled paper is not logically self-contained.

**Mandatory repair:** move both substantive sections before the discussion,
appendices, bibliography, and unique final `\end{document}`. Rebuild twice and
require zero undefined references/citations. Do not merely duplicate the
sections; there must be exactly one theorem label for each result.

### 3.2 Current build result

Tectonic returned success only because text after `\end{document}` is legally
ignored. The log still reports undefined references and an overfull box near the
kinetic proof. A zero exit status is therefore not a passed paper build.

## 4. Exact reachable-region theorem

### 4.1 Necessity is correct

With `a=lambda R` and `delta=Delta W/R`, the identities

`a delta = J(p,q) >= 4 v artanh(v)`

and

`delta <= v`

are correct. The second follows by applying TV duality to
`(W-min W)/R`, whose range lies in `[0,1]` because `R` is an allowed, not
necessarily attained, span. Combining the inequalities indeed gives
`v<=tanh(a/4)`.

### 4.2 Sufficiency is correct

For a feasible nonzero pair, `d=a delta/v` lies in
`[4 artanh(v),a]`. A two-state gap `d/lambda` is admissible. The high-state
probability change

`F_d(t)=e^d t/(1-t+e^d t)-t`

is continuous, vanishes at both endpoints, and has attained maximum
`tanh(d/4)` at `t=(1+e^(d/2))^{-1}`. Hence every required `v` is attained.
The proof is valid for real-valued water statistics. The integer-occupancy
caveat is correctly separated.

### 4.3 Quantifier wording to retain

The theorem must continue to say `osc(W)<=R`; replacing this by
`osc(W)=R` would make the stated feasible region false. The phrase ``normalized
hydration displacement'' should always be accompanied by ``normalized by the
allowed span budget'' to prevent readers from mistaking `delta` for
`Delta W/osc(W)`.

## 5. Pareto theorem: maximum, not supremum

The formula

`f_max(delta)=h^{-1}(a delta)`, `h(x)=4x artanh(x)`,

is correct on `0<=delta<=tanh(a/4)`, and the extremizer is attained in the
declared real-statistic class. The word **maximum** is therefore justified.

Two repairs are needed.

1. At `delta=0`, the proof's swapped-binary language degenerates: `f_*=0` and
   `d=0`. Handle this endpoint separately with `p=q`; then treat `delta>0` by
   the displayed binary construction.
2. The sentence that a target `f` ``requires and permits delta>=delta_min(f)''
   is ambiguous. The theorem proves that the *maximum attainable* swing is at
   least `f` iff `delta>=delta_min(f)` (within the allowed `delta` interval).
   If an exact swing equal to `f` is intended, either prove exact interpolation
   of the carbon observable while maintaining its declared range or replace
   the sentence by ``permits a swing of at least `f`.''

## 6. Hidden-log-weight certificate

The lower bound

`osc(r) >= max{0, 4 artanh(f)-lambda R_W}`

is correct for the stated nonnegative `lambda`. It follows from
`f<=TV<=tanh(H/4)`, where `H=osc log(p/q)`, and oscillation subadditivity.
Its probability-geometric core is source-reduced to the Cohen--Fausti
Hilbert--TV theorem plus a quotient-seminorm triangle inequality. The manuscript
must not present it as a new information inequality.

Required repairs:

- Correct the literal typo `max{0,,...}`.
- State explicitly that full support on a finite common state space implies
  `0<=f<1`, so `artanh(f)` is finite.
- On the zero-residual branch, the sharpness proof should use the **full actual
  declared water gap `R_W`** and vary the nonsymmetric reference mass. Saying
  ``a gap no larger than `R_W`'' silently changes the quantity defined as
  `osc(W)`. For any `0<f<=tanh(lambda R_W/4)`, the full-gap binary response
  continuously realizes `f` as the reference mass varies.
- Qualify the exact endpoint `f=0`: with `lambda R_W>0`, a full-support
  two-state model with nonconstant carbon payload cannot have both actual span
  `R_W` and exactly zero response. Either state sharpness for `0<f<1`, use a
  three-state cancellation construction at `f=0`, or interpret sharpness in
  the usual limiting sense there.
- If a later version allows signed `lambda`, replace it by `|lambda|` throughout.

The physical residual interpretation must remain conditional: `r` is an
aggregate omitted log-weight field, not an identified chemical mechanism or a
cycle-work quantity.

## 7. Four-defect identity

For `a_*>0`, the algebra is correct. The endpoint chord gap satisfies

`V_{a_*}(b)-v=E_q G_{mM}(L)`,

the imbalance term satisfies

`tanh(a_*/4)-V_{a_*}(b)=B_{a_*}(b)`,

and the payload identity is

`v-f=P(U,L)`.

The printed proposition is nevertheless not defined over its whole stated
domain. If the actual span `R_*` is zero, then `a_*=0`, `m=M=1`, and both
`B_{a_*}` and `G_{mM}` contain zero denominators. This case is allowed by the
preceding setup (`R_*<=R`).

**Mandatory repair:** either assume `R_*>0` in the proposition and add the
trivial `R_*=0` case separately, or define `B=0` and `E G=0` by a rigorously
stated continuous extension. In that degenerate case `p=q`, `f=v=0`, and the
whole gap is the unused-span term `S(a,0)=tanh(a/4)`.

The equality characterization is correct for positive actual span and
full-support `q`. The paper may infer qualitative near-rigidity because every
defect is nonnegative, but it should not claim a norm-rate stability theorem
unless it states explicit estimates converting small defects into distances.

## 8. Four-state product law

The theorem is algebraically correct. Writing

`u_0=x/(1+x)`, `u_1=kappa x/(1+kappa x)`

and marginal water odds

`s=y(1+kappa x)/(1+x)`

gives the exact factorization

`Delta theta_C=(u_1-u_0)[L(log s+log rho)-L(log s)]`.

For each fixed `x`, positive `y` ranges over every positive `s`. The two factors
have unique interior maxima (for `rho>1`, `kappa!=1`) at

`s=rho^(-1/2)` and `x=kappa^(-1/2)`,

and the corresponding `y` is `(kappa rho)^(-1/2)`. Therefore the joint
**maximum**, not merely a supremum, is the displayed product for every finite
positive `rho,kappa`.

Required wording repairs:

- State the response sign: `kappa>1` (`J<0` under the manuscript convention)
  is wet-enhanced carbon binding; `kappa<1` (`J>0`) is wet-suppressed binding.
- In the inverse corollary, say that the threshold permits a swing **at least
  `f` after joint tuning of both baseline biases**. It is not sufficient for a
  fixed material with untuned `x,y`.
- Distinguish finite-parameter attainment from the value
  `h_rho=tanh(log rho/4)`, which is only a supremum as `|J|->infinity`.
- The replacement `rho->rho^m` is conditional on a fixed-temperature activity
  ratio, an exact `m`-water macrostate difference, and unchanged standard-state
  terms. It is not a generic statement about clustered water.

The source attribution is acceptably cautious. The four-state binding
polynomial, each logistic extremum, and the projective/Dobrushin contraction
mechanism are classical. At most the joint carbon--humidity formulation and
inverse interpretation are provisionally new specializations. The manuscript
should cite the more direct Dobrushin/channel or Bushell contraction source if
it continues to call the first factor a contraction coefficient; citing only
Birkhoff and an effect-size paper is serviceable but incomplete.

## 9. Kinetic nonidentifiability theorem

### 9.1 Fixed-conductance lemma

The direct proof is correct. With column-vector probabilities and
`k_{i->j}=g_ij/pi_i`, the current is

`j_e=g_e(p_i/pi_i-p_j/pi_j)`.

When `g_e` is time independent,
`Phi_e=g_e(X_i-X_j)`. Integrated conservation and summation against `X`
give `sum_e Phi_e^2/g_e=0`.

The manuscript should define the incidence/orientation sign once. It should
also avoid equating ``fixed conductance'' with literally fixed absolute
Arrhenius barriers without the common normalization/time-reparameterization
qualification already noted in the prose.

### 9.2 Duhamel estimate

The scaling is consistent. Each closed-edge rate is at most `delta^2`; with
two closed edges the induced column `l^1` norm of the generator perturbation is
at most `4 delta^2`. Since both Markov semigroups are `l^1` contractions over a
unit phase, Duhamel gives the printed `4 delta^2` propagator bound.

The open-pair equilibrium differs from the limiting one-state projection by at
most `2 delta/(1-delta)` in induced column norm, and the transient contributes
at most `2 exp(-1/delta)`. Thus the displayed phase-map error is valid.

### 9.3 Periodic-state and current limit

The composition of limiting phase maps is indeed the constant map to state 2.
Uniform operator convergence then forces the unique finite-model periodic
launch state to approach state 2. Closed-edge currents vanish uniformly, and
statewise mass conservation gives unit current on each successive open edge.

Required repairs/clarifications:

- State explicitly that `Q` is the column-probability generator and that
  `A_{j,delta}=exp(Q_{j,delta})`.
- Define the induced `l^1` operator norm before using it.
- At phase-boundary discontinuities, define `pi(t)` by a fixed right- or
  left-continuous convention; equality of the two models' paths is then literal.
- The theorem is existential: for each tolerance there exists a shared
  equilibrium protocol compatible with zero and near-unit currents. It does
  not say that every prescribed equilibrium path admits both extremes.
- Call the result a self-contained specialization/counterexample, not a new
  stochastic-pump phenomenon. The present prose mostly does this correctly.

## 10. Figure and numerical audit

- `feasible_region_curve.csv` contains 241 points from `v=0` to
  `tanh(1)` for `a=4`. Its columns agree with `delta=v` and
  `delta=4v artanh(v)/4`; the endpoint equality is correct.
- `interaction_product_curves.csv` contains 241 values for each of
  `rho=2,4,9` and agrees with
  `tanh(log rho/4)tanh(beta|J|/4)` on the declared grid.
- `kinetic_counterexample_curve.csv` agrees with the matrix-exponential model;
  the edge-current spread is at floating-point roundoff scale.
- The equilibrium smooth curves are reconstructible from formulas, but the
  interaction figure is absent from the compiled PDF because it lies after
  `\end{document}`.
- The statement that all manuscript-source CSVs are included is true for the
  audited directory, but the final source archive must be checked after file
  reordering.

No numerical plot is being used in place of a proof, which is appropriate.

## 11. Empirical arithmetic and notation

The conservative carbon interval arithmetic is correct:

`(.80451-.16320)/.84 = .763464...`,

and the nominal span inversion gives approximately `2.40020` when evaluated
with the unrounded fraction. The wider digitized humidity interval can produce
the stated weaker lower bound `2.20368` by using the largest admissible log
activity ratio.

Repairs:

- Fix the malformed LaTeX text `,qquad` in the monotonic bracket.
- Replace ``propagating uncertainties'' by ``forming a conservative interval
  from reported uncertainty bounds'' unless a probabilistic propagation model
  is actually supplied.
- Print the digitized RH interval used to obtain `2.20368`; otherwise that
  number is not PDF-reconstructible.
- Keep the domain-normalization caveat prominent. The calculation is a
  conditional rejection of a declared state model, not evidence for a literal
  three-water molecular complex.

## 12. Attribution and novelty language

The manuscript correctly disclaims novelty for:

- moisture-swing capture and continuous moisture-gradient pumping;
- the Jeffreys--TV and Hilbert--TV inequalities;
- the four-state two-ligand architecture;
- the no-pumping/barrier-gating phenomenon;
- near-integer stochastic pumping.

The remaining defensible language is:

1. an exact reachable-region and carbon-design **synthesis** within a declared
   pure-tilt finite-state class;
2. a provisionally new carbon--humidity specialization of a classical
   four-state/channel calculation; and
3. a carbon-sorption specialization of established kinetic
   nonidentifiability.

The phrase ``candidate mathematical contributions'' in the Introduction is
properly cautious. The abstract's ``the contribution is their exact
reachable-region and carbon-design synthesis'' should be retained only if the
documented exact-search audit remains in the submission package or is summarized
in the paper. A negative search is not proof of priority.

## 13. Required repair checklist

### Rejection-level

1. Move all substantive text before the unique `\end{document}`.
2. Rebuild with zero undefined theorem/section references and zero undefined
   citations.
3. Ensure the abstract, theorem body, discussion, and conclusion all describe
   the same included results.

### Major mathematical/editorial

4. Repair the `a_*=0` four-defect case.
5. Clarify the Pareto target as an attained maximum / ``at least target''
   statement.
6. Repair hidden-certificate sharpness wording and the `f=0` endpoint.
7. Define the kinetic generator convention, propagators, and operator norm.
8. Keep product-law maximum versus infinite-interaction supremum explicit.

### Minor but mandatory

9. Fix `max{0,,...}` and `,qquad`.
10. Display the one-variable optimizations in the two classical metric lemmas
    or cite exact numbered source results directly at the omitted algebra.
11. Print the RH digitization interval needed for the empirical bound.
12. Resolve the reported overfull box and rerun the final source/PDF inventory.

## 14. Final recommendation

**REJECT in its current compiled form.** A PDF that omits one of the two
advertised main theorems is not suitable for external review.

**Invitation to resubmit after major revision.** The core equilibrium region,
the four-state product calculation, and the kinetic counterconstruction appear
mathematically defensible after the localized repairs above. My rejection is
therefore procedural and scope-protective rather than a conclusion that the
project's mathematics is unsalvageable.
