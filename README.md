# Humidity--carbon equilibrium limits

This repository is a proof, computation, and source-audit package for the
manuscript in `paper/`. It does **not** claim a new sorbent, a new moisture-swing
process, or experimental validation.

The main mathematical results are:

- an exact binary-realizable region for total variation and normalized mean
  hydration displacement under a fixed-support water-chemical-potential tilt;
- the resulting range-normalized carbon endpoint-swing frontier;
- an exact humidity--interaction product envelope for the classical four-state
  carbon--water linkage cell; and
- a source-grounded finite-state counterexample showing that an equilibrium
  path does not identify a driven Markov current.

The sharp divergence and Hilbert-metric inequalities used as boundaries are
classical and are credited in the manuscript. Novelty is claimed only
provisionally for the exact capped-span synthesis and carbon-sorption
interpretation.

## Fiban A1 carbon-capture study

A companion study uses the published Fiban A1 measurements identified in the empirical audit to predict how chamber volume affects CO₂ recovery and to test whether humidity drift can explain an apparent water gain. It includes the source data, Python analysis, and a proposed bench experiment.

[Research note, data, and reproduction instructions](studies/fiban-a1/)

## Fluidized-bed prototype drying trade-off

A second study uses a published 30- versus 60-minute drying comparison to compute when the fan-energy ranking reverses after charging for heat and normalizing to retained CO₂.

[Technical note, inputs, sensitivity analysis and tests](studies/fluidized-drying/)

## A500-OH working-capacity screen

[Reproducible bounds and a falsifiable material comparison](studies/a500-working-capacity/) use the published uptake table without assuming an isotherm shape.

## Wet-release measurement budget

[Direct laboratory precedents and an A500-OH transfer calibration budget](studies/wet-release-metrology/) separate outlet release from wetting and gas-inventory artifacts.

## Run tests

From this directory:

```bash
python3 -m unittest discover -s tests -v
python3 -m py_compile src/*.py tests/*.py analysis/*.py
```

The audited environment uses Python 3.12, NumPy 1.26, and SciPy 1.16.

## Regenerate numerical data

```bash
python3 analysis/make_paper_data.py
cp results/feasible_region_curve.csv paper/data/
cp results/interaction_product_curves.csv paper/data/
cp results/kinetic_counterexample_curve.csv paper/data/
```

## Build the paper

```bash
cd paper
tectonic --keep-intermediates --keep-logs main.tex
```

The exact binary is not required, but the audited build used Tectonic 0.16.9.
See `paper/README.md` and `paper/PAPER_BUILD_AUDIT.md` for the frozen
submission package and reproducibility record.
