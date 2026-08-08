"""Certified calculations for equilibrium humidity-driven carbon bounds."""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class BinaryFeasibleWitness:
    """Two-state realization of a feasible variation--hydration pair."""

    reference: tuple[float, float]
    tilted: tuple[float, float]
    water: tuple[float, float]
    variation: float
    normalized_displacement: float


@dataclass(frozen=True)
class ExtremalDefects:
    """Exact nonnegative defects from an allowed carbon-swing ceiling."""

    maximum_fraction: float
    carbon_fraction: float
    variation: float
    humidity_span: float
    allowed_humidity_span: float
    span_slack: float
    likelihood_balance: float
    endpoint_interiority: float
    payload_misalignment: float

    @property
    def total_defect(self) -> float:
        return self.maximum_fraction - self.carbon_fraction

    @property
    def decomposed_defect(self) -> float:
        return (
            self.span_slack
            + self.likelihood_balance
            + self.endpoint_interiority
            + self.payload_misalignment
        )


def _normalize(values: Sequence[float]) -> list[float]:
    total = math.fsum(values)
    if total <= 0.0:
        raise ValueError("weights must have positive total")
    result = [value / total for value in values]
    if any(value <= 0.0 for value in result):
        raise ValueError("the audited implementation requires full support")
    return result


def exponential_tilt(
    reference: Sequence[float], water: Sequence[float], lambda_: float
) -> list[float]:
    """Return the normalized endpoint after a water-occupancy tilt."""
    if len(reference) != len(water) or not reference:
        raise ValueError("reference and water arrays must have equal nonzero length")
    q = _normalize(reference)
    scores = [lambda_ * value for value in water]
    shift = max(scores)
    unnormalized = [weight * math.exp(score - shift) for weight, score in zip(q, scores)]
    return _normalize(unnormalized)


def expectation(probability: Sequence[float], values: Sequence[float]) -> float:
    if len(probability) != len(values):
        raise ValueError("arrays must have equal length")
    return math.fsum(p * value for p, value in zip(probability, values))


def total_variation(p: Sequence[float], q: Sequence[float]) -> float:
    if len(p) != len(q):
        raise ValueError("arrays must have equal length")
    return 0.5 * math.fsum(abs(left - right) for left, right in zip(p, q))


def kl_divergence(p: Sequence[float], q: Sequence[float]) -> float:
    if len(p) != len(q):
        raise ValueError("arrays must have equal length")
    return math.fsum(left * math.log(left / right) for left, right in zip(p, q))


def jeffreys_divergence(p: Sequence[float], q: Sequence[float]) -> float:
    return kl_divergence(p, q) + kl_divergence(q, p)


def sharp_jeffreys_lower_bound(variation: float) -> float:
    if not 0.0 <= variation < 1.0:
        raise ValueError("variation must lie in [0,1)")
    return 4.0 * variation * math.atanh(variation)


def minimum_water_displacement(carbon_fraction: float, lambda_: float) -> float:
    if lambda_ <= 0.0:
        raise ValueError("lambda must be positive")
    return sharp_jeffreys_lower_bound(abs(carbon_fraction)) / lambda_


def hydration_variation_bounds(
    variation: float, water_span: float, lambda_: float
) -> tuple[float, float]:
    """Exact allowed interval for Delta W / water_span at fixed variation.

    The state statistic is allowed to use any span no larger than ``water_span``.
    A pair is feasible precisely when its normalized displacement belongs to the
    returned interval.  The theorem treats water occupancy as real-valued.
    """
    if water_span <= 0.0:
        raise ValueError("water span must be positive")
    if lambda_ <= 0.0:
        raise ValueError("lambda must be positive")
    if not 0.0 <= variation < 1.0:
        raise ValueError("variation must lie in [0,1)")
    ceiling = maximum_carbon_fraction(water_span, lambda_)
    if variation > ceiling:
        raise ValueError("variation exceeds the bounded-span ceiling")
    if variation == 0.0:
        return 0.0, 0.0
    humidity_span = lambda_ * water_span
    lower = sharp_jeffreys_lower_bound(variation) / humidity_span
    return lower, variation


def hydration_variation_feasible(
    variation: float,
    normalized_displacement: float,
    water_span: float,
    lambda_: float,
    *,
    tolerance: float = 1e-12,
) -> bool:
    """Return whether a normalized pair lies in the exact feasible region."""
    if tolerance < 0.0:
        raise ValueError("tolerance must be nonnegative")
    if normalized_displacement < -tolerance:
        return False
    try:
        lower, upper = hydration_variation_bounds(variation, water_span, lambda_)
    except ValueError:
        return False
    return lower - tolerance <= normalized_displacement <= upper + tolerance


def binary_feasible_witness(
    variation: float,
    normalized_displacement: float,
    water_span: float,
    lambda_: float,
    *,
    tolerance: float = 1e-12,
) -> BinaryFeasibleWitness:
    """Construct the exact two-state witness from the feasible-region proof."""
    if not hydration_variation_feasible(
        variation,
        normalized_displacement,
        water_span,
        lambda_,
        tolerance=tolerance,
    ):
        raise ValueError("declared variation--hydration pair is infeasible")
    if variation == 0.0:
        reference = (0.5, 0.5)
        water = (0.0, 0.0)
        return BinaryFeasibleWitness(
            reference=reference,
            tilted=reference,
            water=water,
            variation=0.0,
            normalized_displacement=0.0,
        )

    humidity_span = lambda_ * water_span
    effective_log_span = humidity_span * normalized_displacement / variation
    local_ceiling = math.tanh(0.25 * effective_log_span)
    discriminant = (
        (local_ceiling - variation)
        * (1.0 / local_ceiling - variation)
    )
    if discriminant < -tolerance:
        raise ArithmeticError("negative witness discriminant")
    if discriminant < 0.0:
        discriminant = 0.0
    high_reference = 0.5 * (
        1.0 - variation + math.sqrt(discriminant)
    )
    reference = (1.0 - high_reference, high_reference)
    water = (0.0, effective_log_span / lambda_)
    tilted_list = exponential_tilt(reference, water, lambda_)
    tilted = (tilted_list[0], tilted_list[1])
    return BinaryFeasibleWitness(
        reference=reference,
        tilted=tilted,
        water=water,
        variation=total_variation(tilted, reference),
        normalized_displacement=(
            expectation(tilted, water) - expectation(reference, water)
        )
        / water_span,
    )


def maximum_carbon_fraction_at_displacement(
    normalized_displacement: float, water_span: float, lambda_: float
) -> float:
    """Sharp Pareto frontier at prescribed Delta W / water_span."""
    if water_span <= 0.0:
        raise ValueError("water span must be positive")
    if lambda_ <= 0.0:
        raise ValueError("lambda must be positive")
    ceiling = maximum_carbon_fraction(water_span, lambda_)
    if not 0.0 <= normalized_displacement <= ceiling:
        raise ValueError("normalized displacement lies outside its feasible range")
    if normalized_displacement == 0.0:
        return 0.0

    target = lambda_ * water_span * normalized_displacement
    low = 0.0
    high = ceiling
    for _ in range(100):
        midpoint = 0.5 * (low + high)
        if sharp_jeffreys_lower_bound(midpoint) < target:
            low = midpoint
        else:
            high = midpoint
    return 0.5 * (low + high)


def minimum_normalized_water_displacement(
    carbon_fraction: float, water_span: float, lambda_: float
) -> float:
    """Sharp normalized hydration displacement on the carbon Pareto frontier."""
    if water_span <= 0.0:
        raise ValueError("water span must be positive")
    ceiling = maximum_carbon_fraction(water_span, lambda_)
    fraction = abs(carbon_fraction)
    if fraction > ceiling:
        raise ValueError("target exceeds the bounded-span carbon ceiling")
    return minimum_water_displacement(fraction, lambda_) / water_span


def extremal_defect_decomposition(
    reference: Sequence[float],
    water: Sequence[float],
    carbon: Sequence[float],
    lambda_: float,
    *,
    allowed_water_span: float | None = None,
) -> ExtremalDefects:
    """Evaluate the exact span/balance/interiority/payload defect identity.

    ``allowed_water_span`` is the externally declared span budget. The
    observable may use less. Omitting it sets the budget equal to the actual
    span and reduces the result to the three nonzero architecture defects.
    """
    if not (len(reference) == len(water) == len(carbon)) or not reference:
        raise ValueError("arrays must have equal nonzero length")
    if lambda_ <= 0.0:
        raise ValueError("lambda must be positive")
    water_span = max(water) - min(water)
    carbon_span = max(carbon) - min(carbon)
    if water_span <= 0.0:
        raise ValueError("water must have positive span")
    if carbon_span <= 0.0:
        raise ValueError("carbon must have positive span")
    if allowed_water_span is None:
        allowed_water_span = water_span
    if allowed_water_span + 1e-14 < water_span:
        raise ValueError("allowed water span is smaller than the actual span")

    q = _normalize(reference)
    p = exponential_tilt(q, water, lambda_)
    likelihood = [left / right for left, right in zip(p, q)]
    minimum_likelihood = min(likelihood)
    maximum_likelihood = max(likelihood)
    humidity_span = lambda_ * water_span
    allowed_humidity_span = lambda_ * allowed_water_span
    span_slack = math.tanh(0.25 * allowed_humidity_span) - math.tanh(
        0.25 * humidity_span
    )
    balance_coordinate = -math.log(minimum_likelihood)
    half_offset = 0.5 * (balance_coordinate - 0.5 * humidity_span)
    likelihood_balance = (
        2.0 * math.sinh(half_offset) ** 2
        / math.sinh(0.5 * humidity_span)
    )

    def interiority(value: float) -> float:
        if value <= 1.0:
            return (
                (maximum_likelihood - 1.0)
                * (value - minimum_likelihood)
                / (maximum_likelihood - minimum_likelihood)
            )
        return (
            (1.0 - minimum_likelihood)
            * (maximum_likelihood - value)
            / (maximum_likelihood - minimum_likelihood)
        )

    endpoint_interiority = math.fsum(
        weight * interiority(value)
        for weight, value in zip(q, likelihood)
    )

    delta_carbon = expectation(p, carbon) - expectation(q, carbon)
    normalized_payload = [
        (value - min(carbon)) / carbon_span for value in carbon
    ]
    if delta_carbon < 0.0:
        normalized_payload = [1.0 - value for value in normalized_payload]
    payload_misalignment = math.fsum(
        weight
        * (
            max(value - 1.0, 0.0) * (1.0 - payload)
            + max(1.0 - value, 0.0) * payload
        )
        for weight, value, payload in zip(q, likelihood, normalized_payload)
    )

    return ExtremalDefects(
        maximum_fraction=maximum_carbon_fraction(allowed_water_span, lambda_),
        carbon_fraction=abs(delta_carbon) / carbon_span,
        variation=total_variation(p, q),
        humidity_span=humidity_span,
        allowed_humidity_span=allowed_humidity_span,
        span_slack=span_slack,
        likelihood_balance=likelihood_balance,
        endpoint_interiority=endpoint_interiority,
        payload_misalignment=payload_misalignment,
    )


def maximum_carbon_fraction(water_span: float, lambda_: float) -> float:
    """Sharp pure-tilt ceiling from the available water-statistic span."""
    if water_span < 0.0:
        raise ValueError("water span must be nonnegative")
    if lambda_ <= 0.0:
        raise ValueError("lambda must be positive")
    return math.tanh(0.25 * lambda_ * water_span)


def minimum_water_span(carbon_fraction: float, lambda_: float) -> float:
    """Minimum water-statistic span for a target range-normalized swing."""
    if not 0.0 <= abs(carbon_fraction) < 1.0:
        raise ValueError("absolute carbon fraction must lie in [0,1)")
    if lambda_ <= 0.0:
        raise ValueError("lambda must be positive")
    return 4.0 * math.atanh(abs(carbon_fraction)) / lambda_


def minimum_integer_domain_size(
    carbon_fraction: float, lambda_: float, per_site_water_span: float
) -> int:
    """Smallest integer domain not excluded by the factorized-span theorem."""
    if per_site_water_span <= 0.0:
        raise ValueError("per-site water span must be positive")
    required = minimum_water_span(carbon_fraction, lambda_) / per_site_water_span
    return math.ceil(required - 1e-14)


def minimum_large_domain_fraction(
    carbon_fraction: float,
    lambda_: float,
    small_domain_water_span: float,
    large_domain_water_span: float | None = None,
) -> float:
    """Sharp lower bound on carbon-range fraction outside small domains."""
    fraction = abs(carbon_fraction)
    if not 0.0 <= fraction < 1.0:
        raise ValueError("absolute carbon fraction must lie in [0,1)")
    small_ceiling = maximum_carbon_fraction(small_domain_water_span, lambda_)
    large_ceiling = 1.0
    if large_domain_water_span is not None:
        if large_domain_water_span <= small_domain_water_span:
            raise ValueError("large-domain span must exceed small-domain span")
        large_ceiling = maximum_carbon_fraction(large_domain_water_span, lambda_)
    if fraction <= small_ceiling:
        return 0.0
    if fraction > large_ceiling:
        raise ValueError("target exceeds the declared large-domain ceiling")
    return (fraction - small_ceiling) / (large_ceiling - small_ceiling)


def minimum_hidden_logweight_span(
    carbon_fraction: float, lambda_: float, water_span: float
) -> float:
    """Residual log-weight oscillation required beyond a declared water tilt."""
    if lambda_ < 0.0:
        raise ValueError("lambda must be nonnegative")
    if water_span < 0.0:
        raise ValueError("water span must be nonnegative")
    fraction = abs(carbon_fraction)
    if not 0.0 <= fraction < 1.0:
        raise ValueError("absolute carbon fraction must lie in [0,1)")
    return max(0.0, 4.0 * math.atanh(fraction) - lambda_ * water_span)


def pairwise_secant_decomposition(
    reference: Sequence[float],
    carbon: Sequence[float],
    water: Sequence[float],
    lambda_: float,
) -> tuple[float, list[tuple[int, int, float, float]]]:
    """Return Delta C/Delta W and its convex pair-secant decomposition."""
    if not (len(reference) == len(carbon) == len(water)) or not reference:
        raise ValueError("arrays must have equal nonzero length")
    if lambda_ <= 0.0:
        raise ValueError("lambda must be positive")
    q = _normalize(reference)
    shift = max(lambda_ * value for value in water)
    response = [math.exp(lambda_ * value - shift) for value in water]
    terms: list[tuple[int, int, float, float]] = []
    denominator = 0.0
    for left in range(len(q)):
        for right in range(left + 1, len(q)):
            water_gap = water[left] - water[right]
            if water_gap == 0.0:
                continue
            alpha = (
                q[left]
                * q[right]
                * water_gap
                * (response[left] - response[right])
            )
            if alpha < -1e-14:
                raise ArithmeticError("monotonicity failure in exponential response")
            if alpha <= 0.0:
                continue
            slope = (carbon[left] - carbon[right]) / water_gap
            terms.append((left, right, alpha, slope))
            denominator += alpha
    if denominator <= 0.0:
        raise ValueError("water displacement is zero")
    normalized = [
        (left, right, alpha / denominator, slope)
        for left, right, alpha, slope in terms
    ]
    ratio = math.fsum(weight * slope for _, _, weight, slope in normalized)
    return ratio, normalized


def _logaddexp(left: float, right: float) -> float:
    maximum = max(left, right)
    if math.isinf(maximum) and maximum < 0.0:
        return maximum
    return maximum + math.log1p(math.exp(-abs(left - right)))


def _expit(value: float) -> float:
    if value >= 0.0:
        decay = math.exp(-value)
        return 1.0 / (1.0 + decay)
    growth = math.exp(value)
    return growth / (1.0 + growth)


def four_state_carbon_occupancy(x: float, y: float, kappa: float) -> float:
    if x <= 0.0 or y < 0.0 or kappa <= 0.0:
        raise ValueError("x and kappa must be positive and y nonnegative")
    log_y = -math.inf if y == 0.0 else math.log(y)
    logit = (
        math.log(x)
        + _logaddexp(0.0, math.log(kappa) + log_y)
        - _logaddexp(0.0, log_y)
    )
    return _expit(logit)


def four_state_delta(y: float, kappa: float) -> float:
    if y < 0.0 or kappa <= 0.0:
        raise ValueError("kappa must be positive and y nonnegative")
    log_y = -math.inf if y == 0.0 else math.log(y)
    return _logaddexp(0.0, math.log(kappa) + log_y) - _logaddexp(0.0, log_y)


def four_state_optimum(y0: float, y1: float, kappa: float) -> tuple[float, float]:
    delta0 = four_state_delta(y0, kappa)
    delta1 = four_state_delta(y1, kappa)
    optimum_x = math.exp(-0.5 * (delta0 + delta1))
    maximum_swing = math.tanh(0.25 * abs(delta1 - delta0))
    return optimum_x, maximum_swing


def four_state_global_optimum(
    humidity_ratio: float, kappa: float
) -> tuple[float, float, float]:
    """Return optimal carbon bias, dry water bias, and global swing ceiling."""
    if humidity_ratio <= 1.0:
        raise ValueError("humidity ratio must exceed one")
    if kappa <= 0.0:
        raise ValueError("kappa must be positive")
    log_rho = math.log(humidity_ratio)
    log_kappa = math.log(kappa)
    optimum_y = math.exp(-0.5 * (log_kappa + log_rho))
    optimum_x = math.exp(-0.5 * log_kappa)
    ceiling = math.tanh(0.25 * log_rho) * math.tanh(
        0.25 * abs(log_kappa)
    )
    return optimum_x, optimum_y, ceiling


def minimum_four_state_interaction(
    carbon_fraction: float, humidity_ratio: float
) -> float:
    """Minimum dimensionless beta*|Delta G_int| for a four-state target."""
    if humidity_ratio <= 1.0:
        raise ValueError("humidity ratio must exceed one")
    fraction = abs(carbon_fraction)
    humidity_ceiling = math.tanh(0.25 * math.log(humidity_ratio))
    if not 0.0 <= fraction < humidity_ceiling:
        raise ValueError("target must lie below the finite-interaction ceiling")
    return 4.0 * math.atanh(fraction / humidity_ceiling)
