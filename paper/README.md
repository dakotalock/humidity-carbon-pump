# Manuscript build and review package

## Manuscript

**Title:** *Equilibrium Reachability Diagnostics for Fixed-Support
Humidity-Responsive Carbon Sorption*

**Author:** Dakota Rain Lock, Independent Researcher, Denver, Colorado, USA

The paper is a theoretical and computational model-diagnostic study. It does
not report a new material, an experimentally validated process, or a practical
humidity-driven carbon pump.

Public repository:
<https://github.com/dakotalock/humidity-carbon-pump>

## Build

From this directory:

```bash
tectonic --keep-intermediates --keep-logs main.tex
```

Audited toolchain:

- Tectonic 0.16.9
- Python 3.12.3
- NumPy 1.26.4
- SciPy 1.16.2

Expected output: `main.pdf` (16 pages in the current audited build).

## Numerical reproduction

From the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile src/*.py tests/*.py analysis/*.py
python3 analysis/make_paper_data.py
```

The current suite contains 25 passing tests. The three CSV files in `data/`
are frozen copies used by the LaTeX figures. The two smooth equilibrium plots
are evaluations of formulas printed in the paper. The complete ten-row kinetic
curve is also printed in the appendix.

## arXiv source

`arxiv-source.zip` contains only:

- `main.tex`
- `equilibrium_architecture.tex`
- `main.bbl`
- `references.bib`
- `data/feasible_region_curve.csv`
- `data/interaction_product_curves.csv`
- `data/kinetic_counterexample_curve.csv`

The recommended arXiv category is `physics.chem-ph`, with `cond-mat.stat-mech`
as a possible cross-list if the stochastic-kinetics emphasis is retained.

## Review status

The first hostile mathematical and physical-chemistry reviews both returned
major revision. The manuscript was narrowed and repaired in response. See the
review files and `REVISION_LOG.md`. Provisional novelty is limited to the exact
capped-span reachable-region synthesis, its carbon-sorption interpretation,
and the exact joint optimization of the four-state humidity/linkage cell.
Independent specialist priority and proof review remain necessary.
