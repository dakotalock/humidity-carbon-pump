"""Finite-state detailed-balance pump calculations used for counterexamples."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.linalg import expm


EDGES = ((0, 1), (1, 2), (2, 0))


@dataclass(frozen=True)
class PumpPhase:
    equilibrium: tuple[float, float, float]
    conductances: tuple[float, float, float]
    duration: float


def generator_and_current_matrix(phase: PumpPhase) -> tuple[np.ndarray, np.ndarray]:
    """Build a column-probability generator and oriented current matrix."""
    equilibrium = np.asarray(phase.equilibrium, dtype=float)
    conductances = np.asarray(phase.conductances, dtype=float)
    if equilibrium.shape != (3,) or conductances.shape != (3,):
        raise ValueError("the audited countermodel has three states and three edges")
    if np.any(equilibrium <= 0.0) or not np.isclose(equilibrium.sum(), 1.0):
        raise ValueError("equilibrium must be a full-support probability vector")
    if np.any(conductances <= 0.0) or phase.duration <= 0.0:
        raise ValueError("conductances and duration must be positive")

    generator = np.zeros((3, 3), dtype=float)
    current = np.zeros((3, 3), dtype=float)
    for edge_index, ((tail, head), conductance) in enumerate(
        zip(EDGES, conductances)
    ):
        forward = conductance / equilibrium[tail]
        reverse = conductance / equilibrium[head]
        generator[head, tail] += forward
        generator[tail, tail] -= forward
        generator[tail, head] += reverse
        generator[head, head] -= reverse
        current[edge_index, tail] = forward
        current[edge_index, head] = -reverse
    return generator, current


def periodic_state(phases: tuple[PumpPhase, ...]) -> np.ndarray:
    propagator = np.eye(3)
    for phase in phases:
        generator, _ = generator_and_current_matrix(phase)
        propagator = expm(generator * phase.duration) @ propagator
    eigenvalues, eigenvectors = np.linalg.eig(propagator)
    index = int(np.argmin(np.abs(eigenvalues - 1.0)))
    state = np.real(eigenvectors[:, index])
    if state.sum() < 0.0:
        state = -state
    state /= state.sum()
    if np.any(state <= 0.0):
        raise ArithmeticError("failed to obtain a positive periodic state")
    return state


def integrated_cycle_current(phases: tuple[PumpPhase, ...]) -> tuple[np.ndarray, np.ndarray]:
    """Return periodic launch state and the three oriented integrated currents."""
    state = periodic_state(phases)
    augmented = np.concatenate((state, np.zeros(3, dtype=float)))
    for phase in phases:
        generator, current = generator_and_current_matrix(phase)
        matrix = np.zeros((6, 6), dtype=float)
        matrix[:3, :3] = generator
        matrix[3:, :3] = current
        augmented = expm(matrix * phase.duration) @ augmented
    return state, augmented[3:]


def standard_countermodels(
    *, duration: float = 1.0, open_conductance: float = 1.0, closed_conductance: float = 0.01
) -> tuple[tuple[PumpPhase, ...], tuple[PumpPhase, ...]]:
    """Return identical-equilibrium fixed-barrier and gated protocols."""
    equilibria = (
        (0.85, 0.10, 0.05),
        (0.05, 0.85, 0.10),
        (0.10, 0.05, 0.85),
    )
    fixed = tuple(
        PumpPhase(equilibrium, (1.0, 1.0, 1.0), duration)
        for equilibrium in equilibria
    )
    gated_conductances = (
        (closed_conductance, closed_conductance, open_conductance),
        (open_conductance, closed_conductance, closed_conductance),
        (closed_conductance, open_conductance, closed_conductance),
    )
    gated = tuple(
        PumpPhase(equilibrium, conductances, duration)
        for equilibrium, conductances in zip(equilibria, gated_conductances)
    )
    return fixed, gated


def asymptotic_countermodels(
    delta: float,
) -> tuple[tuple[PumpPhase, ...], tuple[PumpPhase, ...]]:
    """Countermodel sequence whose gated circulation converges to one."""
    if not 0.0 < delta < 0.5:
        raise ValueError("delta must lie in (0,1/2)")
    epsilon = delta**3
    equilibria = (
        (1.0 - 2.0 * delta, delta, delta),
        (delta, 1.0 - 2.0 * delta, delta),
        (delta, delta, 1.0 - 2.0 * delta),
    )
    fixed = tuple(PumpPhase(pi, (1.0, 1.0, 1.0), 1.0) for pi in equilibria)
    gated_conductances = (
        (epsilon, epsilon, 1.0),
        (1.0, epsilon, epsilon),
        (epsilon, 1.0, epsilon),
    )
    gated = tuple(
        PumpPhase(pi, conductance, 1.0)
        for pi, conductance in zip(equilibria, gated_conductances)
    )
    return fixed, gated
