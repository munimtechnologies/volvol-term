# Copyright 2026 Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
"""Stage 4 of volvol-term (PREREG4.md, exploratory): which kernel family matches vol-of-vol from 1 day to 1 year?

Stage 1 fitted the rough kernel k(x) = x^(H - 1/2) on the grid H = 0.01..0.99, and every fit stopped at the lower
edge H = 0.01 (ADDENDUM-2). Two kernel families are added here, both fixed in PREREG4.md before the stage-2 and
stage-3 outputs were read:

    extended power law (rough, including hyper-rough H <= 0):   k(x) = x^(H - 1/2),            -1/2 < H < 1/2
    gamma kernel (rough with an exponential cutoff):            k(x) = x^(H - 1/2) exp(-lam x),  lam > 0

For H <= 0 the kernel is not square-integrable at 0, so spot variance is not defined, but every forward-variance
window average is (H > -1/2), which is all the variance-swap indices measure. This is the "hyper-rough" range of
Jusselin and Rosenbaum (2020). The gamma kernel is the Brownian-semistationary / "rough with mean reversion" kernel
(e.g. Bennedsen, Lunde and Pakkanen 2022): rough at short lags, exponentially forgetting beyond 1/lam days.

Its primitive is G(x) = integral_0^x s^(a-1) exp(-lam s) ds = lam^(-a) * gamma_lower(a, lam x),  a = H + 1/2,
computed below with the standard series (z < a + 1) and continued fraction (z >= a + 1). Stdlib only.
"""

from __future__ import annotations

import math

import volvol as vv

# ---- fixed in PREREG4.md before any stage-2/3/4 output was read (rates per calendar day)
P_H_GRID = tuple(round(-0.45 + 0.01 * i, 2) for i in range(95))  # extended power law: -0.45 .. 0.49
G_H_GRID = tuple(round(-0.40 + 0.02 * i, 2) for i in range(45))  # gamma kernel: -0.40 .. 0.48
G_LAM_GRID = tuple(10 ** (-2.7 + 0.2 * i) for i in range(13))  # 0.002 .. 0.5 per day (cutoff 2 to 500 days)

_EPS = 1e-16


def lower_gamma(a: float, z: float) -> float:
    """Unregularised lower incomplete gamma function gamma(a, z) = integral_0^z t^(a-1) e^(-t) dt, for a > 0."""
    if a <= 0:
        raise ValueError("a must be positive")
    if z <= 0:
        return 0.0
    if z > 800.0:  # e^(-z) z^a underflows; the integral has converged to Gamma(a)
        return math.gamma(a)
    pre = math.exp(a * math.log(z) - z)
    if z < a + 1.0:
        term = 1.0 / a
        total = term
        n = 0
        while abs(term) > abs(total) * _EPS:
            n += 1
            term *= z / (a + n)
            total += term
            if n > 100000:
                raise ArithmeticError("series did not converge")
        return pre * total
    # Upper incomplete gamma by the modified Lentz continued fraction, then gamma = Gamma(a) - upper.
    tiny = 1e-300
    b = z + 1.0 - a
    c = 1.0 / tiny
    d = 1.0 / b
    h = d
    i = 0
    while True:
        i += 1
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        step = d * c
        h *= step
        if abs(step - 1.0) < 4 * _EPS:
            break
        if i > 100000:
            raise ArithmeticError("continued fraction did not converge")
    return math.gamma(a) - pre * h


def gamma_G(H: float, lam: float):
    """Primitive of k(x) = x^(H - 1/2) exp(-lam x). lam = 0 gives volvol.power_G(H)."""
    if lam <= 0:
        return vv.power_G(H)
    a = H + 0.5
    if a <= 0:
        raise ValueError("H must exceed -1/2")
    scale = lam ** (-a)

    def G(x):
        return scale * lower_gamma(a, lam * max(x, 0.0))

    return G


def moments_power(H: float, Delta: float, delta: float):
    """(I, C1) for the extended power law (any H > -1/2), with the stage-1 far-past tail correction."""
    return vv.moments(vv.power_G(H), Delta, delta, vv.power_tail(H))


def moments_gamma(H: float, lam: float, Delta: float, delta: float):
    """(I, C1) for the gamma kernel. No tail term: beyond 2000 (Delta + 2 delta) days the kernel is below e^-4."""
    return vv.moments(gamma_G(H, lam), Delta, delta)


def half_log(I: float) -> float:
    return 0.5 * math.log(I) if I > 0 and math.isfinite(I) else float("nan")


def power_curves(tenors, delta: float, grid=P_H_GRID) -> dict:
    """{H: [0.5 ln I per tenor]} for the extended power law."""
    out = {H: [half_log(moments_power(H, t, delta)[0]) for t in tenors] for H in grid}
    return {k: v for k, v in out.items() if all(math.isfinite(x) for x in v)}


def gamma_curves(tenors, delta: float, h_grid=G_H_GRID, lam_grid=G_LAM_GRID, progress=None) -> dict:
    """{(H, lam): [0.5 ln I per tenor]} for the gamma kernel."""
    out = {}
    for n, H in enumerate(h_grid):
        for lam in lam_grid:
            out[(H, lam)] = [half_log(moments_gamma(H, lam, t, delta)[0]) for t in tenors]
        if progress is not None:
            progress(n + 1, len(h_grid))
    return {k: v for k, v in out.items() if all(math.isfinite(x) for x in v)}


# ----------------------------------------------------------------------------------------------- statistics


def local_slopes(y, tenors) -> list:
    """Model-free slopes ln(sd_{j+1}/sd_j) / ln(T_{j+1}/T_j) of adjacent tenors (y = ln sd)."""
    return [(y[j + 1] - y[j]) / math.log(tenors[j + 1] / tenors[j]) for j in range(len(y) - 1)]


def chord_slope(y, tenors, i: int, j: int) -> float:
    """Slope of ln sd against ln tenor between tenor i and tenor j."""
    return (y[j] - y[i]) / math.log(tenors[j] / tenors[i])


def on_edge(value: float, grid) -> bool:
    return value <= min(grid) + 1e-12 or value >= max(grid) - 1e-12


def holdout_reading(iv) -> str:
    """Pre-registered reading of the 90% interval of |err gamma| - |err two-factor| at the held-out 1-day tenor."""
    if iv["p95"] < 0:
        return "the rough kernel with an exponential cutoff predicts the one-day end better than the two-factor Markov kernel"
    if iv["p05"] > 0:
        return "the two-factor Markov kernel predicts the one-day end better than the rough kernel with an exponential cutoff"
    return "no clear winner at the one-day end"


def long_end_reading(iv) -> str:
    """Pre-registered reading of the 90% interval of the extended-power long-end H (tenors 30 to 365 days)."""
    if iv["p95"] < 0:
        return "long end steeper than any rough power law with H > 0 (hyper-rough H < 0, or a cutoff, is needed)"
    if iv["p05"] > 0:
        return "long end consistent with a rough power law with H > 0"
    return "long end compatible with H = 0"


def steepening_reading(iv) -> str:
    """Pre-registered reading of the 90% interval of slope(93..365 d) - slope(1..93 d), model-free."""
    if iv["p95"] < 0:
        return "the vol-of-vol term structure steepens beyond three months"
    if iv["p05"] > 0:
        return "the vol-of-vol term structure flattens beyond three months"
    return "no clear change of slope at three months"
