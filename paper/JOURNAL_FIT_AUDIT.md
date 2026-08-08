# Journal fit and current author-instruction audit

> **Post-revision compliance note (2026-08-08).** The current `main.tex` now
> includes the email, keywords, data/code statement, conflicts and funding
> declaration, CRediT-style contribution statement, and accountable AI-use
> disclosure requested below. The remaining nonmechanical risk is editorial
> significance and independent confirmation of provisional priority.

**Manuscript:** *Equilibrium Reachability Diagnostics for Fixed-Support
Humidity-Responsive Carbon Sorption*  
**Audit date:** 2026-08-08  
**Source rule:** current official publisher or journal pages only.

## Executive recommendation

| Rank | Journal and article type | Scope fit | Editorial risk | Recommendation |
|---|---|---:|---:|---|
| 1 | **Physical Chemistry Chemical Physics (PCCP), Full paper** | High | High | Primary target after the compliance repairs listed below |
| 2 | **Adsorption, Article** | Very high | Moderate--high | Best specialist fallback and probably the most natural readership |
| 3 | **The Journal of Chemical Physics (JCP), Article** | Moderate--high | Very high | Stronger aspirational alternate, not the acceptance-maximizing choice |

The manuscript does not need new experiments to be in scope at any of these
journals.  The controlling issue is significance, not article type.  PCCP is
the best first submission because its current scope expressly welcomes theory,
computation, statistical mechanics, thermodynamics, dynamics, kinetics,
materials, and interfaces.  Adsorption is the closest subject fit because it
expressly accepts theoretical concepts in adsorption thermodynamics and
kinetics.  JCP accepts rigorous theoretical chemical physics, but its demand
for work of long-lasting chemical-physics value makes the source-reduced
probability core and model-specific empirical illustration a serious desk-
rejection risk.

## 1. Physical Chemistry Chemical Physics

### Official scope

The official journal page describes PCCP as publishing original research in
physical chemistry, chemical physics, and biophysical chemistry.  It expressly
welcomes experiment, theory, computation, and data science, including
statistical mechanics, thermodynamics, dynamics, kinetics, materials, energy,
and surfaces/interfaces.  The controlling editorial criterion is significant
innovation and/or insight into physical chemistry.

This manuscript fits those subject areas through finite-state statistical
thermodynamics, adsorption linkage, and stochastic kinetics.  It should be
submitted as a **Full paper**, not a Communication.  The paper is not an urgent
experimental report, and its proofs and limitations are essential to the
claim.

### Current official submission requirements relevant here

- The journal's LaTeX template is optional for a Full paper.
- A LaTeX submission must include both native source files and a compiled PDF.
- Numbered figures may be embedded in or placed at the end of the article.
- A cover letter containing a statement of importance is required.
- Preferred reviewers are entered in the submission system.
- A conflict-of-interest statement is required; the official no-conflict
  wording is: “There are no conflicts to declare”.
- A data-availability statement is required for every article.
- Funding and use of AI tools should be declared in the acknowledgements.
- Submission is through the journal's ScholarOne system, reached from the
  official journal or author-guideline page; post or email submissions are not
  accepted.
- There is no submission fee and no charge for the traditional subscription
  route.  Optional gold open access is currently listed at GBP 3,100 plus any
  applicable tax.

### Current manuscript compliance

**Already suitable:** one-paragraph 233-word abstract; portable LaTeX; figures
embedded in the article; conservative title; explicit limitations; extensive
AI-use disclosure; numerical values and formulas sufficient to reconstruct the
reported curves.

**Repair before submission:**

1. add the corresponding author's active email to the title page;
2. add “There are no conflicts to declare”;
3. add an explicit data-availability statement;
4. add a funding statement, even if it states that no external funding was
   received;
5. place or cross-reference the AI declaration in an acknowledgements section,
   as requested by the RSC guidance;
6. revise the AI declaration so that it affirms the author's accountability
   for the scientific accuracy of the submitted version (see
   `EDITORIAL_RISK_MEMO.md`);
7. enter a defensible preferred-reviewer list separately in ScholarOne; and
8. upload `main.pdf` plus a ZIP containing the complete compilable LaTeX source,
   `main.bbl`, the input file, and the three plotted CSV files.

### Official pages checked

- Scope and publishing model:
  <https://www.rsc.org/publishing/journals/pccp>
- PCCP author guidelines:
  <https://www.rsc.org/publishing/publish-with-us/publish-a-journal-article/pccp>

Accessed 2026-08-08.

## 2. Adsorption

### Official scope

The journal states that it publishes novel experimental or theoretical ideas
covering fundamental and practical adsorption.  Its listed fundamental areas
include molecular simulation, thermodynamics, kinetics, chemistry, and physics
of adsorption; practical areas include processes, applications, and models.
It also warns that routine capacity, isotherm, or kinetic reports without
significant insight are unsuitable.

This is the closest specialist scope.  The manuscript is not a routine
isotherm study: its principal claims are exact reachable-region theorems, an
interaction bound, and a kinetic nonidentifiability construction.  Its main
editorial risk is that an adsorption editor may regard the mathematics as a
specialization of classical probability and linkage theory without sufficient
material validation.

### Current official submission requirements relevant here

- Submit as an **Article** through the official online submission link.
- Complete editable source files are required at initial submission and every
  revision; LaTeX and a compiled PDF are accepted.
- The Springer Nature LaTeX template with the `[iicol]` option is recommended.
- The abstract must contain 150--250 words.  The current abstract has 233.
- Provide four to six keywords.
- The title page must identify the author, affiliation or residence, and an
  active corresponding-author email; ORCID should be included if available.
- Include a “Statements and Declarations” section, including competing
  interests and a research-data availability statement.
- The journal's displayed reference style is author--year with an alphabetized
  bibliography.
- A graphical abstract is optional.
- LLMs cannot be authors.  Non-copy-editing use must be documented in a Methods
  section or another suitable part of the manuscript, with human
  accountability for the final text.
- Adsorption is hybrid.  The subscription route has no APC.  The optional
  open-access APC is currently GBP 2,790 / USD 4,290 / EUR 3,190, subject to
  tax.

### Journal-specific conversion needed

In addition to the general declarations listed for PCCP, an Adsorption
submission should add four to six keywords, convert citations and the reference
list to the journal's author--year style, and preferably migrate the source to
the Springer Nature template.  The current AI disclosure satisfies the
disclosure principle but should state the exact tools/versions used and affirm
human accountability for the submitted scientific content.

### Official pages checked

- Aims and scope: <https://link.springer.com/journal/10450/aims-and-scope>
- Submission guidelines:
  <https://link.springer.com/journal/10450/submission-guidelines>
- Publishing options and current APC:
  <https://link.springer.com/journal/10450/how-to-publish-with-us>
- Submission portal: use “Submit your manuscript” from the official journal
  page above; it currently resolves to Springer Nature's submission system.

Accessed 2026-08-08.

## 3. The Journal of Chemical Physics

### Official scope

The official JCP page states that the journal publishes quantitative and
rigorous science of long-lasting value in methods and applications of chemical
physics.  AIP's current journal directory includes chemical physics, materials
science, and related theoretical areas, and the publisher's chemical-physics
portfolio explicitly includes theoretical and computational research.

The paper is technically within scope as statistical thermodynamics and
stochastic chemical kinetics.  JCP is nevertheless an aspirational alternate:
the manuscript currently has a narrower adsorption-diagnostics application,
and editors may judge its central inequalities too close to classical
probability results for JCP's significance threshold.  If submitted, use the
regular **Article** type, not a Communication.

### Current official submission requirements relevant here

- Initial submission is a single compiled manuscript PDF; supplementary
  material, if any, is supplied as a separate PDF.
- Word or LaTeX is accepted, and the AIP Publishing LaTeX template is
  recommended.
- The abstract should be a single paragraph of no more than about 250 words and
  contain no equations, references, tables, or graphics.  The current 233-word
  abstract complies in substance.
- The manuscript order includes conclusion, acknowledgements, author
  declarations, data-availability statement, appendices, and references.
- A conflict-of-interest declaration is mandatory even when there is no
  conflict.
- A CRediT author-contribution statement is required for all submissions.
- A data-availability statement is mandatory; data may be presented within the
  article.
- AIP requires alt text for figures and tables for publication and asks for it
  as a separate text or Word file upon revision.
- AIP's current AI policy requires disclosure in Methods when AI affects
  analysis, data, experiments, or information synthesis.  It asks for tool
  name, version, manufacturer, task, and reason.  AI cannot be an author, and
  the human author remains responsible for accuracy and originality.

### Journal-specific conversion needed

For JCP, add the mandatory declarations and CRediT statement, provide exact AI
tool/version information in a methods or reproducibility subsection, prepare
figure and table alt text, use Roman table numbering in a journal-formatted
revision, and preferably migrate to the AIP template.  The current generic
article PDF is acceptable for initial upload, but a JCP-focused version should
foreground the general finite-state statistical-physics result rather than the
single conditional carbon-sorbent example.

### Official pages checked

- JCP scope statement and current collections:
  <https://publishing.aip.org/publications/journals/special-topics/jcp/>
- AIP author instructions, including JCP-specific instructions:
  <https://publishing.aip.org/resources/researchers/author-instructions/>
- AIP chemical-physics journal portfolio:
  <https://publishing.aip.org/resources/topical-portfolios/explore-chemical-physics-with-aip-publishing/>
- AIP AI policy:
  <https://publishing.aip.org/resources/researchers/policies-and-ethics/ai-policy/>

Accessed 2026-08-08.

## Final ranking rationale

1. **Submit first to PCCP** if the final independent priority review does not
   locate the exact reachable-region theorem and if the accountability and
   declaration defects are repaired.  It offers the broadest readership for
   the combined equilibrium/kinetic message.
2. **Transfer or resubmit to Adsorption** if PCCP rejects for breadth or
   significance.  Adsorption is the closest technical readership and the best
   venue for the model-diagnostic interpretation.
3. **Use JCP only as an aspirational alternative**, preferably after a stronger
   general statistical-mechanics framing or an independent specialist confirms
   that the exact feasible region is not already implicit in the f-divergence
   literature.

No journal fit assessment changes the manuscript's claim boundary: it does not
discover a material, validate a device, determine process water or energy, or
establish finite-time carbon productivity.
