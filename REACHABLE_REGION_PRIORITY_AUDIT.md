# Priority audit: the exact hydration--variation region and carbon Pareto frontier

**Audit date:** 2026-08-08  
**Objects audited:** `EXTREMAL_DESIGN_THEOREM.md`, especially the exact
feasible-region and carbon--hydration Pareto results, and the corresponding
theorems in `paper/main.tex`.  
**Status vocabulary used here:** `REDUCED TO NAMED SOURCE`, `PROVED
SPECIALIZATION`, and `PROVISIONALLY NOVEL SYNTHESIS`.

## 1. Executive verdict

The reachable-region theorem is mathematically correct as stated for the
declared finite-state, full-support, real-valued-statistic class.  It should
**not** be presented as a new sharp information-theoretic inequality.

Its necessity is the conjunction of three established or elementary facts:

1. the exponential-family identity
   \(J(P,Q)=\lambda(\mathbb E_PW-\mathbb E_QW)\);
2. the classical sharp Jeffreys--total-variation lower bound
   \(J(P,Q)\ge 4v\operatorname{artanh}v\); and
3. bounded-observable duality, equivalently the elementary oscillation bound
   \(J(P,Q)\le H(P,Q)v\), where
   \(H(P,Q)=\operatorname{osc}\log(dP/dQ)\).

Its sufficiency is a short, explicit binary construction.  Binary extremizers
and binary reductions are longstanding features of sharp \(f\)-divergence
theory.  The construction nevertheless does more than merely quote the two
boundary inequalities: it fills every point between them while respecting a
single likelihood-ratio-oscillation cap.

No checked primary source states the exact set

\[
 \{(v,J/a): H(P,Q)\le a\}
 =\{(0,0)\}\cup
 \left\{(v,\delta):0<v\le\tanh(a/4),\ 
 \frac{4v\operatorname{artanh}v}{a}\le\delta\le v\right\}
\]

and then interprets it as a humidity-statistic design region.  Because this
formula is a short synthesis of known extremal ingredients, the strongest
defensible priority language is:

> **PROVISIONALLY NOVEL SYNTHESIS:** an explicit constructive formulation of
> the capped-Hilbert reachable region and its humidity/carbon interpretation;
> not a claim of a new Pinsker, reverse-Pinsker, or \(f\)-divergence theorem.

The carbon--hydration Pareto frontier is even closer to established optimal
\(f\)-divergence versus integral-probability-metric theory.  Its likely new
content is the specialization to the equilibrium humidity-tilt variables and
the resulting carbon-design coordinates, not the underlying probability
optimization.

**Priority confidence:** low-to-moderate.  The exact packaged statement was not
located, but independent review by an information theorist is required before
any stronger claim.

## 2. Exact mathematical restatement

Let \(P\) and \(Q\) have common finite support and positive masses.  Every such
pair admits the exponential-tilt representation

\[
 \frac{dP}{dQ}=\frac{e^{\lambda W}}{Z}
\]

for any fixed \(\lambda>0\), by taking
\(W=\lambda^{-1}\log(dP/dQ)\) up to an additive constant.  Consequently,

\[
 \lambda\operatorname{osc}(W)
 =\operatorname{osc}\log\frac{dP}{dQ}
 =:H(P,Q),
\]

the Hilbert/projective likelihood-ratio distance.  Moreover,

\[
 J(P,Q):=D(P\Vert Q)+D(Q\Vert P)
 =\int\log\frac{dP}{dQ}\,d(P-Q)
 =\lambda\Delta W.
\]

For an allowed span \(R\), put \(a=\lambda R\) and
\(\delta=\Delta W/R\).  The manuscript theorem is therefore precisely a
joint-range theorem for

\[
 v=\operatorname{TV}(P,Q),\qquad \delta=J(P,Q)/a,
 \qquad H(P,Q)\le a.
\]

This equivalence matters for priority.  The exponential-tilt formulation is
not a narrower probability class; the substantive constraint is the bounded
log-likelihood-ratio oscillation.

## 3. Why the region follows from known boundaries

Write \(L=dP/dQ\), and let \(A=\{L>1\}\).  Then
\(P(A)-Q(A)=v\), while the negative part of \(P-Q\) also has mass \(v\).
For every bounded function \(g\),

\[
 \int g\,d(P-Q)\le v\,\operatorname{osc}(g).
\]

Taking \(g=\log L\) gives

\[
 J(P,Q)\le H(P,Q)v\le av.                       \tag{3.1}
\]

The sharp symmetric-divergence lower bound gives

\[
 J(P,Q)\ge h(v):=4v\operatorname{artanh}v.       \tag{3.2}
\]

After division by \(a\), (3.1)--(3.2) are exactly

\[
 \frac{h(v)}a\le\delta\le v.
\]

They also imply \(4\operatorname{artanh}v\le a\), hence
\(v\le\tanh(a/4)\).  Thus the entire necessity argument is source-reduced or
elementary.

For sufficiency, prescribe \(J=a\delta\) and set
\(d=J/v=a\delta/v\).  Feasibility gives
\(4\operatorname{artanh}v\le d\le a\).  On two states, choose a likelihood
ratio with log-oscillation \(d\); varying the reference mass continuously
makes its total variation range from zero to the sharp maximum
\(\tanh(d/4)\), which is at least \(v\).  Choosing the reference mass that
gives exactly \(v\) then yields \(J=dv=a\delta\).  This is a valid constructive
completion of the boundary inequalities.

This completion is concise and useful, but it is close to corollary-level once
the sharp boundaries are known.

## 4. Ingredient-by-ingredient source map

| Manuscript ingredient | Closest checked primary result | Priority status |
|---|---|---|
| \(J=\lambda\Delta W\) for an exponential tilt | Direct exponential-family calculation; also a standard mean-parameter/natural-parameter identity | `PROVED SPECIALIZATION`; no novelty claim |
| \(J\ge4v\operatorname{artanh}v\) | Gilardoni (2006, corrected 2010); Sason (2015), Proposition 4, after convention conversion; Guntuboyina--Saha--Schiebinger (2014), Corollaries 5.3--5.4 | `REDUCED TO NAMED SOURCE` |
| \(v\le\tanh(H/4)\) | Binette (2019), Corollary 5, followed by optimization at fixed likelihood-ratio ratio; Cohen--Fausti (2024), Theorem 5.1 and Corollary 5.2.1 in Hilbert-metric form | `REDUCED TO NAMED SOURCE` |
| \(J\le Hv\) | Signed-measure duality with \(g=\log(dP/dQ)\) | `PROVED`; elementary, no priority claim |
| Binary extremizers/reductions | Harremoës--Vajda (2011), Theorems 6 and 8; Guntuboyina--Saha--Schiebinger (2014), Theorem 2.1 | Established structural precedent |
| Every interior point of the capped-Hilbert region has a binary realization | Not found verbatim; follows by the displayed one-parameter binary construction | `PROVED SPECIALIZATION`; `PROVISIONALLY NOVEL SYNTHESIS` only |
| \(f\le v\) for a normalized bounded carbon observable | Defining dual characterization of total variation / bounded-observable IPM | Established |
| \(f_{\max}(\delta)=h^{-1}(a\delta)\) | Sharp Jeffreys--TV theory plus bounded-observable duality; within the general divergence--IPM program of Agrawal--Horel (2020, 2021) | `PROVED SPECIALIZATION`; only application-level provisional novelty |

## 5. Closest primary literature

### 5.1 Sharp divergence bounds at fixed total variation

Gustavo L. Gilardoni, “On the minimum \(f\)-divergence for given total
variation,” *Comptes Rendus Mathématique* **343** (2006), 763--766,
[doi:10.1016/j.crma.2006.10.027](https://doi.org/10.1016/j.crma.2006.10.027),
with corrigendum **348** (2010), 299,
[doi:10.1016/j.crma.2010.02.006](https://doi.org/10.1016/j.crma.2010.02.006).
Gilardoni solves the minimum-\(f\)-divergence problem at fixed total
variation, including the symmetric case that yields the Jeffreys boundary.

Igal Sason, “Tight Bounds for Symmetric Divergence Measures and a Refined
Bound for Lossless Source Coding,” *IEEE Transactions on Information Theory*
**61** (2015), 701--707,
[doi:10.1109/TIT.2014.2387065](https://doi.org/10.1109/TIT.2014.2387065),
Proposition 4.  After doubling Sason's half-Jeffreys convention, the result is
exactly \(J\ge4v\operatorname{artanh}v\), with a swapped binary equality
case.

Adityanand Guntuboyina, Sujayam Saha, and Geoffrey Schiebinger, “Sharp
Inequalities for \(f\)-Divergences,” *IEEE Transactions on Information Theory*
**60** (2014), 104--121,
[doi:10.1109/TIT.2013.2288674](https://doi.org/10.1109/TIT.2013.2288674),
[arXiv:1302.0336](https://arxiv.org/abs/1302.0336).  Theorem 2.1 gives a
general finite-support reduction for constrained \(f\)-divergence
optimization; Corollaries 5.3 and 5.4 recover Gilardoni's exact fixed-TV
minimum and the sharp symmetric formula.  This is a close structural source
for both the lower boundary and the use of small supports.

### 5.2 Joint ranges and binary experiments

Peter Harremoës and Igor Vajda, “On Pairs of \(f\)-Divergences and Their Joint
Range,” *IEEE Transactions on Information Theory* **57** (2011), 3230--3235,
[doi:10.1109/TIT.2011.2137353](https://doi.org/10.1109/TIT.2011.2137353),
[arXiv:1007.0097](https://arxiv.org/abs/1007.0097).  Their Theorem 6 proves
convexity of an arbitrary pair's achievable range; Theorem 8 shows that every
achievable point is a convex combination of two points attained on two-element
spaces, and hence is four-achievable.  This does not directly give the present
region because Hilbert distance is not an \(f\)-divergence and the present
constraint is a likelihood-ratio oscillation cap.  It does show that joint
ranges and binary reductions are established information-theoretic methods.

Alexander A. Fedotov, Peter Harremoës, and Flemming Topsøe, “Refinements of
Pinsker's Inequality,” *IEEE Transactions on Information Theory* **49**
(2003), 1491--1498,
[doi:10.1109/TIT.2003.811927](https://doi.org/10.1109/TIT.2003.811927), gives
the exact KL--variation refinement that later joint-range papers use as a
canonical example.  It is not the symmetric-KL/Hilbert-capped theorem here,
but it is important prior art against broad claims about exact divergence--TV
regions.

Igal Sason, “On the Rényi Divergence, Joint Range of Relative Entropies, and a
Channel Coding Theorem,” *IEEE Transactions on Information Theory* **62**
(2016), 23--34,
[doi:10.1109/TIT.2015.2504100](https://doi.org/10.1109/TIT.2015.2504100),
[arXiv:1501.03616](https://arxiv.org/abs/1501.03616), Theorem 1, gives an
exact binary-attained locus for a different joint relative-entropy problem
under a total-variation separation.  It does not imply the audited theorem,
but it further weakens any priority claim based merely on “exact joint range”
or “binary attainment.”

### 5.3 Bounded likelihood ratios and Hilbert distance

Olivier Binette, “A Note on Reverse Pinsker Inequalities,” *IEEE Transactions
on Information Theory* **65** (2019), 4094--4096,
[doi:10.1109/TIT.2019.2896192](https://doi.org/10.1109/TIT.2019.2896192),
Corollary 5, supplies the sharp fixed-endpoint likelihood-ratio chord bound.
Optimizing it with the ratio of the endpoints fixed gives
\(v\le\tanh(H/4)\).

Samuel N. Cohen and Eliana Fausti, “Hyperbolic contractivity and the Hilbert
metric on probability measures,” [arXiv:2309.02413v2](https://arxiv.org/abs/2309.02413)
(2024), Theorem 5.1 and Corollary 5.2.1, state the same sharp
Hilbert--total-variation relation in projective-metric language.  Their total
variation norm uses the full \(L^1\) convention, so a factor-of-two conversion
is required.

Igal Sason and Sergio Verdú, “\(f\)-Divergence Inequalities,” *IEEE
Transactions on Information Theory* **62** (2016), 5973--6006,
[doi:10.1109/TIT.2016.2603151](https://doi.org/10.1109/TIT.2016.2603151),
[arXiv:1508.00335](https://arxiv.org/abs/1508.00335).  Their bounded-relative-
information framework gives sharp functional-domination comparisons and
reverse-Pinsker inequalities under separate upper and lower likelihood-ratio
bounds.  It does not state the exact three-quantity region under only the
oscillation \(H\), but it establishes that bounded likelihood ratios combined
with divergence/variation bounds are substantial prior art.

### 5.4 Divergence versus bounded-observable displacement

Rohit Agrawal and Thibaut Horel, “Optimal Bounds between \(f\)-Divergences and
Integral Probability Metrics,” *Proceedings of Machine Learning Research*
**119** (2020), 115--124,
[paper page](https://proceedings.mlr.press/v119/agrawal20a.html), with the
full version in *Journal of Machine Learning Research* **22** (2021), 1--59,
[JMLR paper](https://www.jmlr.org/papers/volume22/20-867/20-867.pdf).  They
systematically characterize best lower bounds of an \(f\)-divergence in terms
of an integral probability metric and explicitly identify fixed total
variation as Vajda's problem.  The carbon observable in the manuscript is a
bounded-function IPM specialization.  Therefore the Pareto frontier should be
described as a carbon/humidity application of sharp divergence--IPM theory,
not as a new general probability principle.

### 5.5 Distributionally robust optimization

The audit also searched likelihood-ratio bands, density-ratio ambiguity sets,
\(f\)-divergence balls, and bounded-density ambiguity sets in distributionally
robust optimization.  This literature confirms that worst-case expectations
over constrained probability laws are standard, but no checked primary source
was found that states the exact \((v,J/a)\) region under the single oscillation
cap \(H\le a\).  DRO terminology did not produce a closer theorem than the
information-theoretic sources above.  This negative search result is not a
priority proof.

## 6. Pareto frontier: what is and is not new

For a carbon observable \(C\), normalize
\(U=(C-\min C)/\operatorname{osc}(C)\), so \(0\le U\le1\).  Then

\[
 f=|\mathbb E_PU-\mathbb E_QU|\le v.
\]

At prescribed \(J=a\delta\), the sharp Jeffreys lower bound implies
\(h(f)\le h(v)\le a\delta\).  Thus

\[
 f\le h^{-1}(a\delta).
\]

The swapped binary Jeffreys extremizer, with \(U\) equal to the indicator of
one state, attains equality; its Hilbert distance is
\(4\operatorname{artanh}f\le a\) on the declared domain.  The Pareto formula
is therefore exact.

This proof is a direct specialization of two established optimal objects:

- total variation as the extremal expectation displacement of a bounded
  observable; and
- the sharp Jeffreys lower envelope at fixed total variation.

The appropriate novelty claim is the **equilibrium humidity/carbon design
interpretation and explicit normalization**, not discovery of a new Pareto law
between generic statistical distances.

## 7. Search protocol and limitations

The search used exact and broadened combinations of:

- “joint range Jeffreys divergence total variation”;
- “symmetric KL total variation sharp”;
- “bounded likelihood ratio Jeffreys total variation”;
- “Hilbert metric probability Jeffreys divergence”;
- “mean log likelihood ratio oscillation”;
- “binary experiments likelihood ratio total variation”;
- “exponential tilt mean shift total variation”;
- “\(f\)-divergence integral probability metric optimal bound”;
- “distributionally robust optimization density-ratio band”; and
- “likelihood-ratio ambiguity set.”

Searches were followed to primary journal, proceedings, arXiv, IEEE, PMLR, and
JMLR sources where available.  The audit compared theorem content rather than
keyword overlap.  It did not exhaust every monograph, non-English source,
thesis, or unpublished manuscript, and it cannot establish priority.

Two terminology risks remain:

1. the region may appear implicitly in robust Bayes theory under “density
   ratio class,” “bounded relative information,” or “contamination band”; and
2. it may be a routine exercise in binary-experiment geometry that was not
   separately named as a theorem.

These risks justify conservative language and specialist review.

## 8. Recommended manuscript claim language

Recommended:

> Combining the classical sharp Jeffreys--variation lower bound, the sharp
> Hilbert--variation ceiling, bounded-observable duality, and the
> exponential-family identity, we obtain an explicit constructive reachable
> region for the humidity-tilt variables.  Every feasible point is realized by
> a binary model.  We did not locate this exact capped-Hilbert formulation in
> the checked sources; because it is a short synthesis of established
> extremal inequalities, we claim only provisional novelty for the formulation
> and its carbon-capture interpretation.

Also acceptable:

- “we derive an exact reachable region in the declared model”;
- “the binary construction shows sufficiency of the combined classical
  boundaries”;
- “a model-specific exact synthesis”; and
- “a carbon/hydration specialization of sharp divergence--IPM bounds.”

Avoid:

- “a new sharp information-theoretic inequality”;
- “the first exact joint range of total variation and Jeffreys divergence”;
- “a previously unknown reverse-Pinsker theorem”;
- “a new Hilbert-metric contraction theorem”;
- “binary extremizers are newly discovered here”; or
- “the Pareto frontier is independent of prior divergence--IPM theory.”

## 9. Final claim ledger

| Claim | Final assessment |
|---|---|
| Sharp Jeffreys lower boundary | `REDUCED TO NAMED SOURCE` |
| Sharp Hilbert/likelihood-ratio-oscillation TV cap | `REDUCED TO NAMED SOURCE` |
| Upper line \(J\le Hv\) | `PROVED`; elementary duality |
| Exponential-family identity | `PROVED SPECIALIZATION`; standard |
| Exact necessary region | Direct consequence of established/elementary bounds |
| Binary realization of every feasible point | `PROVED SPECIALIZATION` |
| Whole capped-Hilbert reachable-region packaging | `PROVISIONALLY NOVEL SYNTHESIS` with low-to-moderate confidence |
| Exact carbon Pareto frontier | `PROVED SPECIALIZATION`; direct sharp divergence--IPM application |
| Carbon/humidity interpretation | `PROVISIONALLY NOVEL APPLICATION` pending physical and priority review |
| Claim of a new generic information-theoretic inequality | Unsupported and should not be made |

## 10. Bibliography additions recommended for `paper/main.tex`

The current paper already cites Gilardoni, Sason, Binette, and Cohen--Fausti.
Before submission, its prior-art paragraph should also cite at least:

1. Harremoës--Vajda (2011), for joint ranges and binary reductions;
2. Guntuboyina--Saha--Schiebinger (2014), for general sharp constrained
   \(f\)-divergence optimization and the Gilardoni specialization;
3. Sason--Verdú (2016), for bounded-relative-information divergence
   inequalities; and
4. Agrawal--Horel (2020/2021), for the optimal divergence--IPM framework.

Fedotov--Harremoës--Topsøe (2003) and Sason (2016) are useful additional
context if the manuscript retains broad “joint range” language.

## 11. Verified BibTeX-ready records and exact source locations

The following records were checked against the primary article, official
publisher metadata, or the authors' archival version.  The source-location
notes identify the specific results relevant to the reachable-region audit.

### 11.1 Harremoës--Vajda: joint ranges and binary reduction

```bibtex
@article{HarremoesVajda2011,
  author  = {Harremo{\"e}s, Peter and Vajda, Igor},
  title   = {On Pairs of {$f$}-Divergences and Their Joint Range},
  journal = {IEEE Transactions on Information Theory},
  year    = {2011},
  volume  = {57},
  number  = {6},
  pages   = {3230--3235},
  doi     = {10.1109/TIT.2011.2137353},
  eprint  = {1007.0097},
  archivePrefix = {arXiv},
  primaryClass  = {cs.IT}
}
```

**Exact locations.** Section II, Definition 4 defines
\((f,g)\)-achievable and \(d\)-achievable points.  Theorem 6 proves that the
set of achievable \((f,g)\)-divergence pairs is convex.  Theorem 8 proves that
every achievable point is a convex combination of two points achieved on
two-element spaces, and consequently is achievable on a four-element space.
The abstract summarizes the result as equality of the full joint range with
the convex hull of the binary range.  These theorems establish the closest
general joint-range and binary-reduction precedent.  They do not directly
include the present Hilbert-distance constraint, because likelihood-ratio
oscillation is not an \(f\)-divergence.

### 11.2 Guntuboyina--Saha--Schiebinger: constrained divergence optimization

```bibtex
@article{GuntuboyinaSahaSchiebinger2014,
  author  = {Guntuboyina, Adityanand and Saha, Sujayam and
             Schiebinger, Geoffrey},
  title   = {Sharp Inequalities for {$f$}-Divergences},
  journal = {IEEE Transactions on Information Theory},
  year    = {2014},
  volume  = {60},
  number  = {1},
  pages   = {104--121},
  doi     = {10.1109/TIT.2013.2288674},
  eprint  = {1302.0336},
  archivePrefix = {arXiv},
  primaryClass  = {math.ST}
}
```

**Exact locations.** Theorem 2.1 reduces optimization of one
\(f\)-divergence under finitely many constraints on other
\(f\)-divergences to a finite-support optimization problem.  In Section 5,
Corollary 5.3 states Gilardoni's exact minimum of an arbitrary
\(f\)-divergence at fixed total variation.  Corollary 5.4 states the sharp
formula for symmetric \(f\)-divergences; specialization to the Jeffreys
generator yields \(J\ge4v\operatorname{artanh}v\) in the manuscript's
half-\(L^1\) convention.  These results source the lower boundary and show
that small-support extremal reductions are established theory.  They do not
impose the additional Hilbert-distance cap or fill the entire region between
the Jeffreys lower boundary and \(J=Hv\).

### 11.3 Sason--Verdú: bounded relative information

```bibtex
@article{SasonVerdu2016,
  author  = {Sason, Igal and Verd{\'u}, Sergio},
  title   = {{$f$}-Divergence Inequalities},
  journal = {IEEE Transactions on Information Theory},
  year    = {2016},
  volume  = {62},
  number  = {11},
  pages   = {5973--6006},
  doi     = {10.1109/TIT.2016.2603151},
  eprint  = {1508.00335},
  archivePrefix = {arXiv},
  primaryClass  = {cs.IT}
}
```

**Exact locations.** Section IV defines the lower and upper relative-density
bounds \(\beta_1\) and \(\beta_2\).  Section IV-B, Theorem 6, gives the
sharp functional-domination comparison
\(D_f(P\Vert Q)\le\kappa^\star D_g(P\Vert Q)\) when the likelihood ratio is
confined between the corresponding endpoints; the following tightness remark
states when the constant is best possible for fixed \((\beta_1,\beta_2)\).
Section VI-A, Theorem 26, gives a reverse-Pinsker upper bound on directed
relative entropy in terms of variational distance and both likelihood-ratio
endpoints.  Their \(|P-Q|\) denotes the full \(L^1\) variation, so it equals
\(2v\) under the manuscript convention.  These results demonstrate extensive
prior work on divergence inequalities under bounded relative information, but
they do not state the exact symmetric-Jeffreys/TV region under only the ratio
of the two endpoint likelihood bounds.

### 11.4 Agrawal--Horel: optimal divergence--IPM bounds

```bibtex
@article{AgrawalHorel2021,
  author  = {Agrawal, Rohit and Horel, Thibaut},
  title   = {Optimal Bounds between {$f$}-Divergences and Integral
             Probability Metrics},
  journal = {Journal of Machine Learning Research},
  year    = {2021},
  volume  = {22},
  number  = {128},
  pages   = {1--59},
  eprint  = {2006.05973},
  archivePrefix = {arXiv},
  primaryClass  = {math.ST},
  url     = {https://www.jmlr.org/papers/v22/20-867.html}
}
```

The shorter conference version is:

```bibtex
@inproceedings{AgrawalHorel2020,
  author    = {Agrawal, Rohit and Horel, Thibaut},
  title     = {Optimal Bounds between {$f$}-Divergences and Integral
               Probability Metrics},
  booktitle = {Proceedings of the 37th International Conference on Machine
               Learning},
  series    = {Proceedings of Machine Learning Research},
  volume    = {119},
  pages     = {115--124},
  year      = {2020},
  publisher = {PMLR},
  url       = {https://proceedings.mlr.press/v119/agrawal20a.html}
}
```

**Exact locations in the full JMLR article.** Definition 68 defines the
optimal lower-bound function for an \(f\)-divergence at prescribed IPM
displacement.  Theorem 79 gives the principal convex-duality characterization,
and Theorem 83 specializes it to bounds holding uniformly over all probability
measures and test functions.  Section 6.3 applies the framework to bounded
functions and total variation.  Lemmas 86 and 87 reduce the optimal TV problem
to two-point laws and compute the conjugate; Corollary 88 states the exact
optimal \(f\)-divergence lower bound at fixed TV.  The paper explicitly says
that Section 6.3 rederives the already-known solution of Vajda's problem.  Its
TV convention uses test functions in \([-1,1]\) and therefore gives the full
\(L^1\) quantity, twice the manuscript's \(v\).  This is the most direct
framework-level precedent for the carbon Pareto step \(f\le v\) followed by
inversion of the sharp Jeffreys lower envelope.

## 12. Manuscript-ready attribution sentences

The following three sentences can be inserted nearly verbatim in the prior-art
paragraph of `paper/main.tex`:

> The lower boundary of our reachable region is not a new divergence
> inequality: it is the Jeffreys specialization of the sharp
> \(f\)-divergence--total-variation theory of Gilardoni, Sason, and
> Guntuboyina, Saha, and Schiebinger.  Joint ranges and binary reductions for
> pairs of \(f\)-divergences were developed systematically by Harremoës and
> Vajda, while Sason and Verdú treated sharp comparisons under bounded relative
> information and Agrawal and Horel characterized optimal
> \(f\)-divergence--IPM bounds.  Our contribution is the explicit binary
> sufficiency construction that combines these classical boundaries with a
> single Hilbert likelihood-ratio-oscillation cap, together with its
> humidity/carbon design interpretation; we claim only provisional novelty for
> this synthesis.
