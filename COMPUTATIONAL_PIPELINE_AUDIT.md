# Computational pipeline audit

## Available environment

The existing environment at
`/home/dakot/record-carbon-capture-material-discovery/.chem-env` contains:

- Python 3.12;
- NumPy 1.26.4 and SciPy 1.16.2;
- ASE 3.29.0;
- `tblite` with GFN2-xTB through its ASE calculator;
- RDKit 2026.03.4;
- PySCF 2.14.0;
- pandas 2.3.3 and Matplotlib 3.11.1.

The prior molecular pipeline already performs deterministic conformer
generation, GFN2-xTB optimization in gas and ALPB water, connectivity audits,
and explicit rejection of geometrically broken products.

## Proposed descriptor screen

For a declared molecular host `S`, compute four consistently treated states:

- `S`;
- `S.CO2`;
- `S.H2O_n`;
- `S.CO2.H2O_n`.

The electronic interaction-cycle quantity is

`DeltaDeltaE_n = E(S.CO2.H2O_n)+E(S)-E(S.CO2)-E(S.H2O_n)`.

This is only a qualitative proxy for the free-energy nonadditivity `J` in the
four-state theorem.  It omits solid packing, standard-state entropy, proton
transfer equilibria, long-range electrostatics, water-cluster populations, and
kinetic accessibility.

## Candidate motif classes

The first screen should be deliberately small and mechanistically diverse:

1. amidines and guanidines with water-sensitive proton transfer;
2. quaternary-ammonium hydroxide/carbonate ion-pair clusters;
3. vicinal diamines capable of carbamate formation;
4. sterically constrained bifunctional bases;
5. one negative-control host with nearly independent water and carbon sites.

The screen should compare explicit hydration numbers rather than treating a
single water molecule as humidity.

## Required controls

- conformer convergence and replicate seeds;
- fragment connectivity and proton-location audit;
- counterpoise or at least method-consistent fragment accounting;
- gas versus implicit environment;
- GFN1-xTB/GFN2-xTB sensitivity where available;
- selected PySCF single-point checks on the smallest neutral systems;
- sign stability rather than false-precision ranking;
- negative controls with geometrically separated binding sites.

## Stop criteria

The molecular screen must be removed from the evidentiary chain if:

- the sign of `DeltaDeltaE_n` changes across conformers or modest method
  choices;
- proton-transfer states cannot be compared with balanced stoichiometry and
  charge;
- the selected cluster state is arbitrary relative to published spectroscopy;
- electronic interaction energy is presented as an adsorption free energy;
- no motif produces a result distinguishable from the negative control.

## Current status

**PIPELINE AVAILABLE; DESCRIPTOR NOT YET VALIDATED.**

