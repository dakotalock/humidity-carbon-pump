# Editorial risk memorandum

> **Post-revision update (2026-08-08).** The corresponding email, data and
> code statement, conflicts/funding declaration, CRediT-style contribution
> statement, and accountable AI disclosure identified below have been added to
> `main.tex`. The focused priority audit found no exact published equivalent,
> but classified the main result only as a provisionally novel short synthesis.
> The post-revision referee verdict is **MINOR REVISION / acceptable for
> external specialist review**. The historical assessment below is retained as
> an audit trail.

**Date:** 2026-08-08  
**Primary target assessed:** Physical Chemistry Chemical Physics, Full paper

## Verdict

**MAJOR REVISION BEFORE SUBMISSION.**  The manuscript is within the official
scope of PCCP, Adsorption, and JCP, but it is not yet administratively or
editorially ready.  The remaining problems are repairable without changing the
proved mathematics.  The most important risk is not formatting; it is whether
the exact reachable-region result is sufficiently distinct from the classical
joint-range and sharp-divergence literature.

## Submission blockers

### 1. Author-accountability wording

The current disclosure says that the author “does not claim to have
independently derived or personally verified every intermediate calculation.”
That transparency is valuable, but the sentence can be read as declining the
scientific accountability required by all three publishers.  RSC requires
responsible authorship; Springer states that there must be human accountability
for the final version; AIP states that AI-assisted content must be critically
analyzed by the author, who remains responsible for integrity, accuracy, and
originality.

**Required repair:** retain the full disclosure of ChatGPT and Codex use, but
replace the disclaimer with an affirmative statement that the author reviewed
the submitted manuscript, verified its citations and reproducible calculations
to the best of the author's ability, and accepts responsibility for the final
scientific content.  Independent expert verification may still be invited.

### 2. Missing mandatory declarations

The current manuscript lacks an explicit conflict-of-interest statement, data-
availability statement, funding statement, corresponding-author email, and
CRediT statement.  PCCP requires the first two; Adsorption requires statements
and declarations; JCP requires conflict, CRediT, and data availability.

**Required repair:** add these statements before any submission.  For PCCP,
also place the AI statement in or explicitly cross-reference it from
Acknowledgements.

### 3. Priority risk for the main theorem

The exact feasible region is assembled from an exponential-tilt identity,
sharp Jeffreys--total-variation and Hilbert--total-variation inequalities, and
binary extremizers.  The manuscript correctly credits those components, but an
editor may still view the joint region as an immediate corollary or an existing
joint-range theorem.

**Required repair:** retain a concise documented priority paragraph and make
the novelty claim only this: the exact reachable-region and carbon-observable
diagnostic synthesis was not found in the checked literature.  Do not call the
underlying information inequalities new.  If the focused priority audit finds
an equivalent theorem, reposition the paper as an adsorption specialization or
do not submit to PCCP/JCP.

## Major editorial risks

### 4. The four-state law may appear elementary

The hyperbolic-tangent product is an exact and useful result, but the four-state
linkage cell and each logistic contraction factor have classical antecedents.
Its value is the simultaneous finite-humidity/carbon-interaction optimization
and inverse design interpretation, not discovery of cooperativity.

**Mitigation:** keep the theorem, optimizer, sign convention, and inverse test;
describe novelty as a carbon--humidity specialization only.

### 5. The kinetic theorem is close prior art

Fixed-conductance no pumping and barrier-gated near-integer pumping are known.
The manuscript now frames the construction as a source-grounded boundary on
what equilibrium data identify.  Any stronger novelty language would be
vulnerable.

**Mitigation:** retain the citations and present the theorem as a self-contained
identifiability counterexample, not a new stochastic-pump principle.

### 6. The empirical section is not validation

The Fiban A1 calculation depends on a declared carbon-range normalization, a
pure fixed-support equilibrium tilt, and a switching-domain interpretation.
The source also reports history/order dependence.  The current text states
these limitations, which must remain adjacent to the numerical conclusion.

**Mitigation:** call it “conditional model exclusion” throughout.  Do not put a
material-validation claim in the title, abstract, cover letter, or highlights.

### 7. Fixed-support and coarse-graining restrictions

Real humidity-responsive sorbents can change morphology, support, speciation,
degeneracy, or accessible states.  The ranges `R_W` and `R_C` depend on the
declared switching domain.  These restrictions limit universality.

**Mitigation:** retain “fixed-support” in the title and abstract, and keep the
coarse-graining warning in the main text.

## Journal-specific desk-rejection risks

### PCCP

- **Risk:** insufficient “significant innovation and/or insight” because the
  probability ingredients and linkage architecture are classical.
- **Counterargument:** the exact joint reachable region, carbon Pareto
  diagnostic, and explicit equilibrium-versus-pumpability separation form a
  coherent physical-chemistry audit framework.
- **Assessment:** plausible but high-risk first submission.

### Adsorption

- **Risk:** limited material calibration and a conditional empirical example
  may make the work appear too abstract.
- **Counterargument:** the journal explicitly accepts novel theoretical
  concepts in adsorption thermodynamics and kinetics.
- **Assessment:** strongest subject fit and best fallback.

### JCP

- **Risk:** insufficient general chemical-physics significance and too much
  application-specific discussion for a flagship theory venue.
- **Counterargument:** exact finite-state statistical-thermodynamic geometry
  and kinetic nonidentifiability are genuinely chemical-physics questions.
- **Assessment:** very high risk; do not prefer over PCCP or Adsorption without
  stronger external validation of mathematical priority.

## Ethical and presentation risks

- Do not imply an affiliation with Western Colorado University merely because
  an alumni email address is used.  Keep “Independent Researcher, Denver,
  Colorado, USA.”
- Do not list an AI system as an author.
- Do not conceal AI involvement; provide exact tools/versions where required.
- Do not state that the openly reported measurement example validates the
  model.
- Do not describe equilibrium water occupancy as process-water use.
- Do not describe normalized carbon swing as absolute uptake capacity.
- Do not describe the gated Markov current as a demonstrated carbon pump.

## Minimum go/no-go checklist

Proceed to PCCP only if all boxes can be checked:

- [ ] focused priority audit still finds no exact equivalent of the reachable
      region;
- [ ] corresponding email, conflicts, funding, and data availability added;
- [ ] AI wording affirms human accountability and meets RSC disclosure rules;
- [ ] complete clean-build source ZIP prepared;
- [ ] preferred reviewers selected without conflicts;
- [ ] every citation and DOI in the final PDF rechecked;
- [ ] hostile mathematical and physical-chemistry reviews have no unresolved
      fatal objection; and
- [ ] the cover letter uses only the restricted significance statement below.

## Restricted significance statement

> The manuscript gives exact, attainable finite-state limits on how far a
> fixed-support sorbent's equilibrium state distribution and bounded carbon
> observable can move under a finite water-chemical-potential change.  It also
> separates those equilibrium limits from finite-time pumpability by an
> explicit kinetic nonidentifiability construction.  The result is a model-
> audit framework, not a material discovery or device validation.

## Official policies controlling this memo

- PCCP scope and guidelines:
  <https://www.rsc.org/publishing/journals/pccp> and
  <https://www.rsc.org/publishing/publish-with-us/publish-a-journal-article/pccp>
- Adsorption scope and guidelines:
  <https://link.springer.com/journal/10450/aims-and-scope> and
  <https://link.springer.com/journal/10450/submission-guidelines>
- JCP/AIP instructions and AI policy:
  <https://publishing.aip.org/resources/researchers/author-instructions/> and
  <https://publishing.aip.org/resources/researchers/policies-and-ethics/ai-policy/>

All accessed 2026-08-08.
