# Revision log

**Manuscript:** *Equilibrium Reachability Diagnostics for Fixed-Support
Humidity-Responsive Carbon Sorption*  
**Audit date:** 2026-08-08

## Draft 0: theorem-selection stage

- Rejected the broad claim that a humidity-driven carbon pump or staged
  capture architecture was new; both are established prior art.
- Selected the fixed-support equilibrium-tilt problem because it supports an
  exact if-and-only-if region rather than a fitted empirical curve.
- Separated the equilibrium result from a generic kinetic-identifiability
  boundary.

## Draft 1: first complete manuscript

The first hostile mathematical and physical-chemistry reports returned
**MAJOR REVISION**. One mathematical report also identified a stale source
snapshot in which substantive text followed `\end{document}`. The live source
was reconstructed with a single terminal `\end{document}` and the omitted
section moved to `equilibrium_architecture.tex` before the final appendices.

### Mathematical repairs

- Replaced a false three-defect identity by the exact four-defect identity,
  adding unused allowed-span slack.
- Separated the zero-actual-span case to avoid undefined quotient terms.
- Clarified that the exact feasible region uses an **allowed** water span and
  real-valued statistics; integer molecule counts impose an extra discrete
  restriction.
- Handled the zero-displacement endpoint in the Pareto theorem.
- Changed inverse claims from ambiguous exact-target language to “a magnitude
  of at least the target.”
- Defined the column-generator convention, induced `l1` operator norm, and
  right-continuous phase convention for the kinetic construction.
- Added a uniform Duhamel estimate, exact open-edge phase-map bound, periodic-
  state convergence, and current convergence.
- Added a separate zero-span explanation to the four-defect appendix and made
  its endpoint-supported variation explicit.

### Numerical repairs

- Reimplemented the four-state optimum in log space to avoid overflow for
  extreme positive interaction and humidity parameters.
- Added tests for sign, the uncoupled case, multiwater substitution, extreme
  log-domain inputs, exact binary witnesses, all four defect classes, and the
  asymptotic gated-current sequence.
- Regenerated all plotted CSV files after renaming the interaction column.
- Added a manuscript--CSV consistency test after the numerical auditor caught
  three stale rounded appendix rows; the repaired final suite has 25 tests.

### Physical-chemistry repairs

- Distinguished literal molecular water counts from effective real hydration
  coordinates.
- Replaced an exact RH identity by the water-fugacity relation and an explicitly
  conditional ideal-vapor, fixed-temperature RH approximation.
- Renamed the four-state interaction from `J` to
  `Delta G_int` to avoid collision with Jeffreys divergence.
- Added the response-direction law: positive `Delta G_int` gives wet release;
  negative `Delta G_int` gives humidity-enhanced uptake.
- Defined the four-state biases as effective linkage parameters and restricted
  the `rho^m` extension to a fixed stoichiometric water gap.
- Demoted the three-state ring from a carbon-pump claim to a generic Markov-
  current nonidentifiability counterexample.
- Rebuilt the Fiban A1 illustration around an explicit conditional two-charge-
  domain map and emphasized conjunction rejection rather than molecular
  identification.
- Distinguished source-reported loading-error entries, monotonic bracketing,
  digitization reading intervals, and protocol dependence.

### Source and novelty repairs

- Corrected bibliographic metadata for Wang (2011), Wade et al. (2023), and
  Mandal--Jarzynski (2011).
- Added Harremoës--Vajda, Guntuboyina--Saha--Schiebinger, Sason--Verdú, and
  Agrawal--Horel as close joint-range/divergence--IPM precedents.
- Explicitly classified the sharp Jeffreys and Hilbert bounds as source-reduced.
- Limited novelty language to a provisionally novel capped-span constructive
  synthesis and carbon-sorption interpretation.
- Classified the four-state linkage architecture and each logistic factor as
  classical; only their exact simultaneous carbon--humidity optimization is a
  provisional specialization.
- Classified the kinetic mechanism as prior art used to establish scope.

## Draft 2: post-revision review

The post-revision hostile report returned **MINOR REVISION; acceptable for
external specialist review**. It found no fatal proof, chemistry, empirical,
or build error. Its remaining wording repairs were completed:

- “usually evaluated” became “often characterized”;
- the interaction corollary now says “at least the target”;
- empirical uncertainty language now says “conservative interval” rather than
  statistical propagation;
- near-extremal architecture is qualified in the appendix's defect variables;
- the Mandal--Jarzynski DOI, volume, and issue were added; and
- the reuse statement distinguishes cited numerical facts from source figures.

The focused priority audit did not locate the exact if-and-only-if capped-span
region, but assessed it as a short synthesis of established ingredients with
low-to-moderate priority confidence. The final manuscript preserves this
uncertainty and invites independent verification.

## Administrative revision

- Added corresponding email, keywords, data/code availability, CRediT-style
  author contribution, conflicts, funding, and accountable AI-use statements.
- Retained extensive disclosure of ChatGPT and Codex use without listing an AI
  system as an author.
- Selected PCCP as a high-risk primary target, Adsorption as the best specialist
  fallback, and JCP as an aspirational alternate.
