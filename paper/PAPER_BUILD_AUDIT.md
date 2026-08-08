# Paper build audit

**Audit date:** 2026-08-08  
**Manuscript:** *Equilibrium Reachability Diagnostics for Fixed-Support
Humidity-Responsive Carbon Sorption*

## Frozen build

Run from `paper/`:

```bash
/home/dakot/.local/bin/tectonic --keep-intermediates --keep-logs main.tex
```

Equivalent portable command when Tectonic is on `PATH`:

```bash
tectonic --keep-intermediates --keep-logs main.tex
```

Result:

- compiler: Tectonic 0.16.9;
- exit status: 0;
- PDF: `main.pdf`;
- page count from the TeX log: 16;
- bibliography entries in `main.bbl`: 23;
- undefined references: 0;
- undefined citations: 0;
- multiply defined labels: 0;
- overfull boxes: 0;
- underfull boxes: 0;
- matched warning/error diagnostics: 0.

The PGFPlots log line about its Lua backend is informational and does not
change output.

## Analysis environment

- Python 3.12.3
- NumPy 1.26.4
- SciPy 1.16.2

Commands:

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile src/*.py tests/*.py analysis/*.py
```

Result: 25 tests passed. One test specifically checks that every rounded row in
the manuscript's kinetic appendix agrees with the frozen plotted CSV.

## Clean-source build

A clean temporary directory was populated only with:

- `main.tex`;
- `equilibrium_architecture.tex`;
- `references.bib`; and
- the three files under `data/`.

The same Tectonic command rebuilt the paper successfully without using an
existing `.aux`, `.bbl`, `.log`, or PDF. This verifies that no private working
note, absolute path, or generated auxiliary file is required. `main.bbl` is
nevertheless included in the archive for arXiv portability.

The final `arxiv-source.zip` was also extracted into a second fresh temporary
directory and compiled directly. That extracted-archive build succeeded at 16
pages with zero matched diagnostics.

## Frozen source inventory

`arxiv-source.zip` contains exactly:

1. `main.tex`
2. `equilibrium_architecture.tex`
3. `main.bbl`
4. `references.bib`
5. `data/feasible_region_curve.csv`
6. `data/interaction_product_curves.csv`
7. `data/kinetic_counterexample_curve.csv`

No build artifact, private audit, spreadsheet, external figure, or absolute
path is included.

## SHA-256 manifest

```text
fba9fcab5e1b8ba13ec207cb38b8eb3df0a690528febccddabb1902b691f2e03  main.pdf
87de9544c740d27541cf5ea9baa8cf2c395691a5ad2a539b1daddad36cb3b498  arxiv-source.zip
767cfcf6ca8a27c695fe0d966194f44366b89eaea87993da91db5a5acfcf6160  main.tex
a06fc20306af8627961b11f4bceb1cbebf945cb7d52577f9a3510503b16af44c  equilibrium_architecture.tex
b9b10bbb1a8fd918fb740a04cf3d8849338e86f7c44e9267f5a9b8f8499161d5  references.bib
1b6b40a28656563f686f21990092a2e126f814dd2f9604ddb212997099793787  data/feasible_region_curve.csv
69479c5a544238b6efbf3381595416da88e78ab3119003ba1739de7133cd4ee1  data/interaction_product_curves.csv
69ff82c1fd9ccd47ffb4c66fe03e5df42b0eb76f1c4a8e23ea97863fa388dfb6  data/kinetic_counterexample_curve.csv
```

The archive and PDF hashes change whenever source timestamps or PDF metadata
are regenerated; the listed values identify the frozen 2026-08-08 build.
